## @brief Alias `vibe` launching the Mistral Vibe CLI in YOLO mode.
# @details HDT levels: Level 0 argv constant (`VIBE_YOLO_COMMAND`) -> Level 1 alias
#          handler (`cmd_vibe`) -> Level 2 CLI dispatch (`main`, `print_all_help`,
#          `print_command_help`). Every PATH probe and subprocess boundary is mocked;
#          no subprocess, filesystem, or network access. Covers REQ-360, REQ-361,
#          REQ-362, and REQ-363.

import contextlib
import io
import re
import unittest
from unittest import mock

from git_alias import core

## @brief Diagnostic printed by `main` when the `vibe` executable is missing.
PATH_DIAGNOSTIC = "Required tool 'vibe' was not found in PATH."


## @brief Level 0: argv constant executed by the `vibe` alias.
# @details Pure value test with an explicit expected tuple.
class VibeCommandConstantTest(unittest.TestCase):
    ## @brief Resolve the base argv as `vibe --yolo`.
    # @details Happy path: the YOLO option follows the executable with no shell token.
    # @param self {VibeCommandConstantTest} Isolated test instance.
    # @return {None} Assert REQ-361 base argv.
    def test_vibe_yolo_command_is_vibe_with_yolo_option(self):
        self.assertEqual(core.VIBE_YOLO_COMMAND, ("vibe", "--yolo"))


## @brief Level 1: `cmd_vibe` handler contract.
# @details PATH probe and `run_command` are mocked; expected argv lists are explicit.
class CmdVibeTest(unittest.TestCase):
    ## @brief Forward every operand unchanged after `vibe --yolo`.
    # @details Happy path: positional prompt plus Vibe options keep their order.
    # @param self {CmdVibeTest} Isolated test instance.
    # @return {None} Assert REQ-361 argv with operands.
    def test_cmd_vibe_runs_vibe_yolo_with_forwarded_operands(self):
        with mock.patch.object(core.shutil, "which", return_value="/usr/bin/vibe"), \
             mock.patch.object(core, "run_command", return_value=None) as run_command:
            core.cmd_vibe(["Summarize the unstaged changes", "--model", "devstral"])
        run_command.assert_called_once_with(
            ["vibe", "--yolo", "Summarize the unstaged changes", "--model", "devstral"]
        )

    ## @brief Launch bare `vibe --yolo` when no operand is supplied.
    # @details Boundary: `None` and empty operands produce the base argv only.
    # @param self {CmdVibeTest} Isolated test instance.
    # @return {None} Assert REQ-361 argv without operands.
    def test_cmd_vibe_without_operands_runs_bare_vibe_yolo(self):
        for extra in (None, []):
            with self.subTest(extra=extra), \
                 mock.patch.object(core.shutil, "which", return_value="/usr/bin/vibe"), \
                 mock.patch.object(core, "run_command", return_value=None) as run_command:
                core.cmd_vibe(extra)
                run_command.assert_called_once_with(["vibe", "--yolo"])

    ## @brief Raise the PATH diagnostic without launching when `vibe` is missing.
    # @details Error case: unresolved executable raises RuntimeError before any subprocess.
    # @param self {CmdVibeTest} Isolated test instance.
    # @return {None} Assert REQ-362 diagnostic and absence of launch.
    def test_cmd_vibe_raises_without_launch_when_vibe_is_missing(self):
        with mock.patch.object(core.shutil, "which", return_value=None), \
             mock.patch.object(core, "run_command", return_value=None) as run_command, \
             self.assertRaisesRegex(RuntimeError, re.escape(PATH_DIAGNOSTIC)):
            core.cmd_vibe(["prompt"])
        run_command.assert_not_called()


## @brief Level 2: CLI dispatch, help exposure, and error surfacing for `vibe`.
# @details Repository-root and config-load boundaries are mocked around `main`; stdout
#          and stderr are captured in memory with update checks disabled.
class VibeDispatchTest(unittest.TestCase):
    ## @brief Map the `vibe` dispatch entry to the exact `cmd_vibe` symbol.
    # @details Happy path: REQ-039 naming and identity hold for the new alias.
    # @param self {VibeDispatchTest} Isolated test instance.
    # @return {None} Assert REQ-360 registration.
    def test_commands_map_vibe_to_cmd_vibe(self):
        self.assertIs(core.COMMANDS["vibe"], core.cmd_vibe)
        self.assertEqual(core.COMMANDS["vibe"].__name__, "cmd_vibe")

    ## @brief Render the `vibe` help line in global and per-command help.
    # @details Happy path: both help paths print `vibe - <HELP_TEXTS entry>`.
    # @param self {VibeDispatchTest} Isolated test instance.
    # @return {None} Assert REQ-360 help exposure.
    def test_help_outputs_include_vibe_entry(self):
        pattern = re.compile(
            rf"^\s*vibe\s+-\s+{re.escape(core.HELP_TEXTS['vibe'])}\s*$", re.MULTILINE
        )
        _, global_output, _ = self.run_main(["--help"])
        self.assertRegex(global_output, pattern)
        _, command_output, _ = self.run_main(["vibe", "--help"])
        self.assertRegex(command_output, pattern)

    ## @brief Document the YOLO mode contract in the `vibe` inline help.
    # @details Explicit expected phrases: Mistral Vibe CLI, YOLO mode, `--yolo`,
    #          approval without prompting, and operand forwarding.
    # @param self {VibeDispatchTest} Isolated test instance.
    # @return {None} Assert REQ-363 help content.
    def test_vibe_help_documents_yolo_mode_and_operand_forwarding(self):
        description = core.HELP_TEXTS["vibe"]
        for phrase in (
            "Mistral Vibe CLI",
            "YOLO mode",
            "--yolo",
            "approving every tool call without prompting",
            "forwarding every operand",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, description)

    ## @brief Print the PATH diagnostic to stderr and exit 1 when `vibe` is missing.
    # @details Error case through `main`: RuntimeError becomes an English stderr
    #          line plus status 1 without any subprocess launch.
    # @param self {VibeDispatchTest} Isolated test instance.
    # @return {None} Assert REQ-362 CLI exit contract.
    def test_main_prints_path_diagnostic_and_exits_when_vibe_is_missing(self):
        with mock.patch.object(core.shutil, "which", return_value=None), \
             mock.patch.object(core, "run_command", return_value=None) as run_command:
            exit_code, _, stderr = self.run_main(["vibe", "prompt"])
        self.assertEqual(exit_code, 1)
        self.assertIn(PATH_DIAGNOSTIC, stderr)
        run_command.assert_not_called()

    ## @brief Run `main` in memory and capture its exit status and streams.
    # @param args {List[str]} CLI argument vector without the program name.
    # @return {Tuple[int, str, str]} Exit status, stdout text, and stderr text.
    @staticmethod
    def run_main(args):
        out = io.StringIO()
        err = io.StringIO()
        exit_code = 0
        with mock.patch.object(core, "get_git_root", return_value=core.Path.cwd()), \
             mock.patch.object(core, "load_cli_config", return_value=None), \
             contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                core.main(args, check_updates=False)
            except SystemExit as exc:
                exit_code = int(exc.code) if isinstance(exc.code, int) else 1
        return exit_code, out.getvalue(), err.getvalue()


if __name__ == "__main__":
    unittest.main()

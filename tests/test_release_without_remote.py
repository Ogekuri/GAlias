## @brief Release commands on repositories without a usable `origin` remote.
# @details HDT levels: Level 0 origin probes (`_origin_configured`,
#          `_origin_tracks_release_branches`) -> Level 1 release gate
#          (`_ensure_release_prerequisites`, `_verify_release_remote_state`) -> Level 2
#          release flow (`_execute_release_flow`). Every Git boundary is mocked; no
#          subprocess, filesystem, or network access. Covers REQ-355, REQ-356,
#          REQ-357, and REQ-358 together with the preserved REQ-026, REQ-045,
#          REQ-072, and REQ-047 behavior whenever `origin` tracks the release branches.

import contextlib
import io
import unittest
from pathlib import Path
from unittest import mock

from git_alias import core

## @brief Configured branch map returned by the gate for every scenario.
BRANCHES = {"master": "master", "develop": "develop", "work": "work"}
## @brief REQ-358 notice printed in place of the skipped publication steps.
NOTICE = (
    "--- [release:patch] Remote publication skipped: "
    "origin has no develop or master remote-tracking branch ---"
)


## @brief Level 0: origin probes deciding whether remote verification applies.
# @details Pure predicate tests over mocked Git boundaries; expected outputs are
#          explicit booleans per scenario.
class OriginProbeTest(unittest.TestCase):
    ## @brief Report `origin` membership from the configured remote list.
    # @details Happy, absent, empty, and multi-remote lists; one `git remote` query.
    # @param self {OriginProbeTest} Isolated test instance.
    # @return {None} Assert REQ-355 origin detection.
    def test_origin_configured_reports_origin_membership(self):
        cases = [("origin\n", True), ("upstream\n", False), ("", False), ("upstream\norigin\n", True)]
        for remotes, expected_output in cases:
            with self.subTest(remotes=remotes), mock.patch.object(
                core, "run_git_text", return_value=remotes
            ) as git:
                self.assertEqual(core._origin_configured(), expected_output)
                git.assert_called_once_with(["remote"])

    ## @brief Never probe tracking refs when `origin` is not configured.
    # @details Boundary: unconfigured origin short-circuits to False.
    # @param self {OriginProbeTest} Isolated test instance.
    # @return {None} Assert REQ-357 publication predicate.
    def test_origin_tracks_release_branches_requires_configured_origin(self):
        with mock.patch.object(
            core, "_origin_configured", return_value=False
        ), mock.patch.object(core, "_remote_branch_exists") as exists:
            self.assertFalse(core._origin_tracks_release_branches(("master", "develop")))
            exists.assert_not_called()

    ## @brief Any tracked configured branch enables remote verification.
    # @details Happy path (both), boundaries (one of two), and error case (none).
    # @param self {OriginProbeTest} Isolated test instance.
    # @return {None} Assert REQ-356, REQ-357, and REQ-359 predicate.
    def test_origin_tracks_release_branches_detects_any_tracked_branch(self):
        cases = [({"master", "develop"}, True), ({"master"}, True), ({"develop"}, True), (set(), False)]
        for tracked, expected_output in cases:
            with self.subTest(tracked=tracked), mock.patch.object(
                core, "_origin_configured", return_value=True
            ), mock.patch.object(
                core, "_remote_branch_exists",
                side_effect=lambda name, tracked=tracked: name in tracked,
            ):
                self.assertEqual(
                    core._origin_tracks_release_branches(("master", "develop")), expected_output
                )


## @brief Level 1: the release gate with and without a usable `origin`.
# @details Local-branch, checkout, and status checks always pass; remote boundaries
#          are observable mocks recording which checks the gate executed.
class ReleaseGateWithoutRemoteTest(unittest.TestCase):
    ## @brief Mock every Git boundary of the gate with remote-present defaults.
    # @details O(1) fixture setup; scenario tests flip one boundary at a time.
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Populates observable mock attributes.
    def setUp(self):
        core.CONFIG.update(core.DEFAULT_CONFIG)
        self.enterContext(mock.patch.object(core, "_local_branch_exists", return_value=True))
        self.enterContext(mock.patch.object(core, "_current_branch_name", return_value="work"))
        self.enterContext(mock.patch.object(core, "_git_status_lines", return_value=[]))
        self.configured = self.enterContext(
            mock.patch.object(core, "_origin_configured", return_value=True)
        )
        self.refresh = self.enterContext(
            mock.patch.object(core, "_refresh_remote_refs", return_value=True)
        )
        self.tracked = self.enterContext(
            mock.patch.object(core, "_remote_branch_exists", return_value=True)
        )
        self.updates = self.enterContext(
            mock.patch.object(core, "has_remote_branch_updates", return_value=False)
        )

    ## @brief Skip the refresh and every remote check when `origin` is not configured.
    # @details Happy path of the remote-less repository: no network, no remote error.
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert REQ-355 skip and REQ-026 local checks.
    def test_release_gate_without_origin_skips_refresh_and_remote_checks(self):
        self.configured.return_value = False
        self.assertEqual(core._ensure_release_prerequisites(enforce_remote=False), BRANCHES)
        self.refresh.assert_not_called()
        self.updates.assert_not_called()

    ## @brief Skip the existence and update checks when `origin` tracks no release branch.
    # @details Boundary: configured but empty origin still refreshes once (REQ-020).
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert REQ-356 skip after the refresh.
    def test_release_gate_without_tracking_branches_skips_remote_checks(self):
        self.tracked.return_value = False
        self.assertEqual(core._ensure_release_prerequisites(enforce_remote=False), BRANCHES)
        self.refresh.assert_called_once_with()
        self.updates.assert_not_called()

    ## @brief Keep rejecting a partially tracked branch pair.
    # @details Error case preserved from REQ-026: one tracked branch is not remote-less.
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert unchanged missing-remote-branch rejection.
    def test_release_gate_with_partial_tracking_keeps_rejection(self):
        self.tracked.side_effect = lambda name: name == "master"
        with self.assertRaises(core.ReleaseError) as error:
            core._ensure_release_prerequisites(enforce_remote=False)
        self.assertIn("missing remote branches develop", str(error.exception))

    ## @brief Enforce every remote check when `origin` tracks both branches.
    # @details Preserved behavior: one refresh and both update checks.
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert unchanged REQ-026 enforcement.
    def test_release_gate_with_tracked_branches_enforces_remote_checks(self):
        self.assertEqual(core._ensure_release_prerequisites(enforce_remote=False), BRANCHES)
        self.refresh.assert_called_once_with()
        self.assertEqual(self.updates.call_count, 2)

    ## @brief Keep the fail-closed abort when the refresh fails.
    # @details Error case preserved from REQ-026: an unreachable origin is never skipped.
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert unchanged refresh-failure rejection.
    def test_release_gate_with_failing_refresh_keeps_fail_closed_abort(self):
        self.refresh.return_value = False
        with self.assertRaises(core.ReleaseError) as error:
            core._ensure_release_prerequisites(enforce_remote=False)
        self.assertIn("Unable to update remote references from origin", str(error.exception))

    ## @brief Keep the `backup` gate unconditional when `origin` is absent.
    # @details REQ-047: the default gate never consults the origin configuration and
    #          still aborts on the failed refresh of the missing remote.
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert unchanged backup preflight.
    def test_backup_gate_without_origin_keeps_remote_checks(self):
        self.configured.return_value = False
        self.refresh.return_value = False
        with self.assertRaises(core.ReleaseError) as error:
            core._ensure_release_prerequisites()
        self.configured.assert_not_called()
        self.refresh.assert_called_once_with()
        self.assertIn("Unable to update remote references from origin", str(error.exception))

    ## @brief Keep the `backup` gate enforcing both update checks unconditionally.
    # @details Preserved REQ-047 behavior with a healthy remote.
    # @param self {ReleaseGateWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert unchanged backup preflight.
    def test_backup_gate_enforces_remote_checks_without_consulting_origin(self):
        self.configured.return_value = False
        self.assertEqual(core._ensure_release_prerequisites(), BRANCHES)
        self.configured.assert_not_called()
        self.assertEqual(self.updates.call_count, 2)


## @brief Level 2: the release flow with and without remote publication.
# @details Orchestration only: the gate, version helpers, and every release step are
#          mocked, so the recorded step names and stdout are the observable outputs.
class ReleaseFlowWithoutRemoteTest(unittest.TestCase):
    ## @brief Mock every boundary of the flow and record release step names.
    # @details O(1) fixture setup; `self.steps` is cleared by each scenario.
    # @param self {ReleaseFlowWithoutRemoteTest} Isolated test instance.
    # @return {None} Populates the step recorder.
    def setUp(self):
        core.CONFIG.update(core.DEFAULT_CONFIG)
        self.steps = []
        self.enterContext(
            mock.patch.object(core, "_ensure_release_prerequisites", return_value=dict(BRANCHES))
        )
        self.enterContext(mock.patch.object(core, "get_version_rules", return_value=[("README.md", "x")]))
        self.enterContext(mock.patch.object(core, "get_git_root", return_value=Path("/synthetic")))
        self.enterContext(mock.patch.object(core, "_determine_canonical_version", return_value="1.2.3"))
        self.enterContext(mock.patch.object(core, "_bump_semver_version", return_value="1.2.4"))
        self.enterContext(mock.patch.object(core, "run_command"))
        self.enterContext(
            mock.patch.object(
                core, "_run_release_step", side_effect=lambda level, step, action: self.steps.append(step)
            )
        )

    ## @brief Run one patch flow with the given publication predicate.
    # @details O(1) helper; captures stdout and the predicate mock.
    # @param self {ReleaseFlowWithoutRemoteTest} Isolated test instance.
    # @param publish {bool} Value returned by `_origin_tracks_release_branches`.
    # @param dev_release {bool} Develop-scoped release selector.
    # @return {tuple[str, mock.Mock]} Captured stdout and the predicate mock.
    def run_flow(self, publish, dev_release):
        self.steps.clear()
        buffer = io.StringIO()
        with mock.patch.object(
            core, "_origin_tracks_release_branches", return_value=publish
        ) as probe, contextlib.redirect_stdout(buffer):
            core._execute_release_flow("patch", dev_release=dev_release)
        return buffer.getvalue(), probe

    ## @brief Skip every push step and print the notice once in both scopes.
    # @details Happy path of REQ-357: local integration and tagging complete, the
    #          REQ-358 notice replaces the pushes, and the completion line follows.
    # @param self {ReleaseFlowWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert REQ-357 and REQ-358.
    def test_release_without_remote_skips_pushes_and_prints_notice(self):
        for dev_release in (False, True):
            with self.subTest(dev_release=dev_release):
                output, probe = self.run_flow(False, dev_release)
                self.assertEqual([step for step in self.steps if step.startswith("push")], [])
                expected_tag = "tag release on develop" if dev_release else "tag release on master"
                self.assertIn(expected_tag, self.steps)
                self.assertEqual(self.steps[-2:], ["return to work", "show release details"])
                self.assertEqual(output.count("Remote publication skipped"), 1)
                self.assertIn(NOTICE, output)
                self.assertIn("Release 1.2.4 completed successfully.", output)
                probe.assert_called_once_with(("master", "develop"))

    ## @brief Keep every push step and print no notice when `origin` tracks the branches.
    # @details Preserved REQ-045 and REQ-072 publication in both scopes.
    # @param self {ReleaseFlowWithoutRemoteTest} Isolated test instance.
    # @return {None} Assert unchanged publication steps.
    def test_release_with_remote_keeps_push_steps_without_notice(self):
        for dev_release in (False, True):
            with self.subTest(dev_release=dev_release):
                output, _probe = self.run_flow(True, dev_release)
                expected_output = (
                    ["push develop with release tag atomically"]
                    if dev_release
                    else ["push develop branch", "push master with release tag atomically"]
                )
                self.assertEqual(
                    [step for step in self.steps if step.startswith("push")], expected_output
                )
                self.assertNotIn("Remote publication skipped", output)


if __name__ == "__main__":
    unittest.main()

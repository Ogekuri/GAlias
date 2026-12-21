# Files Structure
```
.
└── src
    └── git_alias
        ├── __init__.py
        ├── __main__.py
        ├── configuration.py
        ├── core.py
        └── forest.py
```

# __init__.py | Python | 13L | 0 symbols | 1 imports | 7 comments
> Path: `src/git_alias/__init__.py`

## Imports
```
from .core import main
```


---

# __main__.py | Python | 11L | 0 symbols | 2 imports | 5 comments
> Path: `src/git_alias/__main__.py`

## Imports
```
import sys
from .core import main
```


---

# configuration.py | Python | 1139L | 6 symbols | 9 imports | 51 comments
> Path: `src/git_alias/configuration.py`

## Imports
```
import copy
import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
```

## Definitions

### class `class Parameter` `@dataclass(frozen=True)` (L22-49)
- @brief Describe one configurable field or container.
- @details Immutable metadata node; nested dictionaries preserve display order. Construction is O(1); consumers deep-copy defaults before mutation. A dict node with a non-None item declares a dynamic map keyed by arbitrary strings whose values validate against the item schema.
- @param kind {type} Exact JSON-compatible Python type of the value.
- @param description {str} English field meaning and input constraints.
- @param default {Any} Default applied when the key is absent.
- @param fields {dict[str, Parameter]} Object field schema; empty for scalars and maps.
- @param item {Parameter | None} Array element schema, or map value schema for dict nodes.
- @param choices {tuple[tuple[str, str], ...]} Allowed values with meanings.
- @param example {str} One canonical input example for discovery output.
- @param empty {bool} Permit an empty string value.
- @param strip {bool} Strip surrounding whitespace from string values.
- @return {Parameter} Immutable schema node.
- @satisfies REQ-242, REQ-251

- var `RULE = Parameter(dict, "Version rule pairing a file selector with an extractor", fields={` (L54)
- @brief Version-rule element schema with canonical object fields.
- @details Regex is required for inclusion patterns; negation patterns may omit it.
- var `SCHEMA = {` (L70)
- @brief Canonical ordered schema for every persisted configuration field.
- @details Global keys stay contiguous in REQ-192 order; Local owns repository
branches, the conventional-commit scope, the release script hooks, and version
rules. No field defines
constrained choices or dynamic maps today; the schema and renderers fully
support both constructs for future fields.
- @satisfies DES-006, DES-010, REQ-186, REQ-191, REQ-192, REQ-242
- var `TYPE_LABELS = {str: "String", int: "Integer", float: "Float", bool: "Boolean",` (L126)
- @brief Display labels for schema types used by parameter discovery output.
- @details Selection labels constrained fields whose choices are defined.
- @satisfies REQ-251
- var `COMMAND_HELP = {` (L131)
- @brief Management command syntax and descriptions used by both help paths.
- @satisfies REQ-243, REQ-252
- var `INPUT_HELP = r"""Paths are case-sensitive and use ':' separators rooted at Global or Local:` (L142)
- @brief Shared input instructions appended to configuration command help.
- @satisfies REQ-244, REQ-247, REQ-252
## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`Parameter`|class|pub|22-49|class Parameter|
|`RULE`|var|pub|54||
|`SCHEMA`|var|pub|70||
|`TYPE_LABELS`|var|pub|126||
|`COMMAND_HELP`|var|pub|131||
|`INPUT_HELP`|var|pub|142||


---

# core.py | Python | 6286L | 72 symbols | 18 imports | 427 comments
> Path: `src/git_alias/core.py`

## Imports
```
import argparse
import importlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from git_alias import configuration
```

## Definitions

- var `CONFIG_FILENAME = ".galias.conf"` (L34)
- @brief Repository-local configuration filename resolved from repository root.
- @details Value `.galias.conf` per DES-006/REQ-014; loaded by `load_cli_config`
and managed by `configuration.execute` for the five DES-006 local
keys (`master`, `develop`, `work`, `default_commit_module`, `ver_rules`).
No `.g.conf` fallback exists: backward compatibility is not implemented.
- @satisfies DES-006, DES-009, REQ-014, REQ-017
- var `GLOBAL_CONFIG_DIRECTORY = ".config/galias"` (L40)
- @brief Global configuration directory under `$HOME`.
- @details Value `.config/galias` after the `galias` distribution rename from
`git-alias`; combined with `$HOME` by `get_global_config_path` to
locate `config.json` (CTN-003, DES-006, REQ-186).
- @satisfies CTN-003, DES-006, REQ-186
- var `GLOBAL_CONFIG_FILENAME = "config.json"` (L42)
- @brief Constant `GLOBAL_CONFIG_FILENAME` used by CLI runtime paths and policies.
- var `UV_TOOL_NAME = "galias"` (L49)
- @brief Astral uv tool and distribution name for self-management flows.
- @details Value `galias` after the distribution rename from `git-alias`;
drives `uv tool install` (REQ-001), `uv tool uninstall` (REQ-002),
and the `~/.cache/<tool>` update-check cache directory (REQ-136).
- @satisfies REQ-001, REQ-002, REQ-136
- var `PYPI_PROJECT_NAME = UV_TOOL_NAME` (L57)
- @brief PyPI project name sourcing update checks and self-upgrade installs.
- @details Canonical PyPI distribution identifier equal to `UV_TOOL_NAME`;
composes the PyPI JSON API endpoint (REQ-124) and names the
`uv tool install` self-upgrade target (REQ-001). PyPI is the only
remote source used by default version verification and upgrades
(REQ-199).
- @satisfies REQ-001, REQ-124, REQ-199
- var `PYPI_LATEST_VERSION_API = f"https://pypi.org/pypi/{PYPI_PROJECT_NAME}/json"` (L63)
- @brief PyPI JSON API endpoint resolving the latest published version.
- @details Fixed endpoint `https://pypi.org/pypi/galias/json`; the update check
parses the latest version from its `info.version` JSON field
(REQ-124) and default checks query no other remote source (REQ-199).
- @satisfies REQ-124, REQ-199
- var `GITHUB_REPOSITORY = "Ogekuri/GAlias"` (L69)
- @brief Upstream GitHub repository hosting intermediate and test releases.
- @details Value `Ogekuri/GAlias`; composes the GitHub latest-release API
endpoint (REQ-204) and the git upgrade source (REQ-201). GitHub is
queried only by REQ-201 upgrades and REQ-202 version reporting.
- @satisfies REQ-201, REQ-202, REQ-204
- var `GITHUB_LATEST_RELEASE_API = (` (L78)
- @brief GitHub latest-release API endpoint for version reporting and upgrade tag resolution.
- @details Fixed endpoint `https://api.github.com/repos/Ogekuri/GAlias/releases/latest`;
`_fetch_github_latest_version` parses the release `tag_name` JSON
field stripping one leading `v` (REQ-204), and
`_fetch_github_latest_release_tag` returns the same `tag_name`
verbatim to select the REQ-209 upgrade ref (REQ-208). This endpoint
never participates in default update checks (REQ-199).
- @satisfies REQ-202, REQ-204, REQ-208, REQ-199
- var `GITHUB_UPGRADE_SOURCE = f"git+https://github.com/{GITHUB_REPOSITORY}"` (L87)
- @brief Git source specifier base for GitHub-sourced self-upgrades.
- @details Value `git+https://github.com/Ogekuri/GAlias`; consumed only by the
REQ-201 `--upgrade --develop` (equivalent `--dev`) flow, where
`_build_github_upgrade_command` appends the REQ-208-resolved
release tag as `@<tag>` to form the uv `--from` override (REQ-209).
- @satisfies REQ-201, REQ-209
- var `UV_TOOL_UPGRADE_COMMAND = (` (L96)
- @brief Self-upgrade command installing the latest PyPI release.
- @details Executes `uv tool install galias` with no forcing options so the
standard install/update process applies (REQ-001); the default
path carries no `--from` override, keeping PyPI the only default
upgrade source (REQ-199, REQ-201). The unforced path appends
`UV_TOOL_UPGRADE_RESOLVER_OPTIONS` and forced upgrades append
`UV_TOOL_FORCE_UPGRADE_OPTIONS` (REQ-001, REQ-236).
- @satisfies REQ-001, REQ-199, REQ-236
- var `UV_TOOL_UPGRADE_RESOLVER_OPTIONS = ("--upgrade",)` (L121)
- @brief Resolver options forcing uv to install the latest PyPI release.
- @details Tuple `("--upgrade",)` appended to the self-upgrade argv on the
unforced PyPI path. `uv tool install galias` alone reuses the
already-installed tool whenever the recorded requirement `galias`
is satisfied, so an older installed release survives the command
(observed defect: PyPI 0.52.2 available, upgrade reported
`Installed 2 executables: g, galias`, installed version stayed
0.52.1). `--upgrade` makes uv re-resolve the requirement against the
index and therefore install the latest release required by REQ-001.
It is a resolver option, not a REQ-236 forcing option, so the
unforced path still performs a standard download and installation.
Not appended to the REQ-236 forced argv, whose
`--force --reinstall --refresh` options already re-resolve and
reinstall, nor to the REQ-209 tag-pinned GitHub argv.
`_build_pypi_upgrade_command` additionally pins the requirement to
the resolved latest PyPI version so a differently sourced installed
release is replaced rather than treated as already satisfied.
- @satisfies REQ-001
- var `UV_TOOL_FORCE_UPGRADE_OPTIONS = ("--force", "--reinstall", "--refresh")` (L130)
- @brief Forcing options appended to `uv tool install` for forced self-upgrades.
- @details Tuple `("--force", "--reinstall", "--refresh")` appended to the
selected upgrade argv when `--upgrade --force` (optionally with
`--develop`/`--dev`) requests a forced download plus complete
reinstallation (REQ-236, REQ-237); never appended on the standard
unforced install path (REQ-001, REQ-209).
- @satisfies REQ-236, REQ-237
- var `UV_TOOL_UNINSTALL_COMMAND = ("uv", "tool", "uninstall", UV_TOOL_NAME)` (L132)
- @brief Constant `UV_TOOL_UNINSTALL_COMMAND` used by CLI runtime paths and policies.
- var `VERSION_CHECK_CACHE_FILE = (` (L135)
- @brief Constant `VERSION_CHECK_CACHE_FILE` used by CLI runtime paths and policies.
- var `VERSION_CHECK_IDLE_DELAY_SECONDS = 3600` (L142)
- @brief Constant `VERSION_CHECK_IDLE_DELAY_SECONDS` used by CLI runtime paths and policies.
- var `VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS = 86400` (L144)
- @brief Constant `VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS` used by CLI runtime paths and policies.
- var `VERSION_CHECK_TIMEOUT_SECONDS = 2.0` (L146)
- @brief Constant `VERSION_CHECK_TIMEOUT_SECONDS` used by CLI runtime paths and policies.
- var `VERSION_AVAILABLE_COLOR = "\033[92;1m"` (L148)
- @brief Constant `VERSION_AVAILABLE_COLOR` used by CLI runtime paths and policies.
- var `VERSION_ERROR_COLOR = "\033[31;1m"` (L150)
- @brief Constant `VERSION_ERROR_COLOR` used by CLI runtime paths and policies.
- var `ANSI_COLOR_RESET = "\033[0m"` (L152)
- @brief Constant `ANSI_COLOR_RESET` used by CLI runtime paths and policies.
- var `VERSION_REPORT_LABEL_WIDTH = 18` (L160)
- @brief Label field width aligning the `--ver`/`--version` report colon separator.
- @details Every `--ver`/`--version` report line left-justifies its label in this
many characters before appending `: <version>` (REQ-241); 18 characters
fit the longest label `Current Installed` (17 characters) plus one
separating blank so every `: ` separator aligns at column 20.
- @satisfies REQ-241
- var `DEFAULT_VER_RULES = [` (L164)
- @brief Constant `DEFAULT_VER_RULES` used by CLI runtime paths and policies.
- var `VERSION_CLEANUP_REGEXES = [` (L171)
- @brief Constant `VERSION_CLEANUP_REGEXES` used by CLI runtime paths and policies.
- var `VERSION_CLEANUP_PATTERNS = [re.compile(pattern) for pattern in VERSION_CLEANUP_REGEXES]` (L182)
- @brief Constant `VERSION_CLEANUP_PATTERNS` used by CLI runtime paths and policies.
- var `ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*m")` (L183)
- var `DEFAULT_GP_COMMAND = configuration.SCHEMA["Global"].fields["gp_command"].default` (L189)
- @brief Constant `DEFAULT_GP_COMMAND` used by CLI runtime paths and policies.
- @details Default terminal commit-graph launcher for the `gp` command pair
(REQ-186); imposed default value `gitui` per REQ-191.
- @satisfies REQ-191
- var `DEFAULT_GR_COMMAND = configuration.SCHEMA["Global"].fields["gr_command"].default` (L194)
- @brief Constant `DEFAULT_GR_COMMAND` used by CLI runtime paths and policies.
- @details Default terminal tag/decoration-graph launcher for the `gr`
command pair (REQ-186); imposed default value `tig` per REQ-191.
- @satisfies REQ-191
- var `GIT_DIFFTOOL_COMMAND = ("git", "difftool", "-d")` (L199)
- var `DEFAULT_CONFIG = configuration.defaults("Global") | configuration.defaults("Local")` (L205)
- @brief Constant `DEFAULT_CONFIG` used by CLI runtime paths and policies.
- @details O(N) deep copies from the shared schema; flat consumer interface
preserves existing alias algorithms and imposed command defaults.
- @satisfies REQ-191, REQ-192, REQ-242, REQ-253
- var `CONFIG = DEFAULT_CONFIG.copy()` (L209)
- @brief Constant `CONFIG` used by CLI runtime paths and policies.
- var `BRANCH_KEYS = ("master", "develop", "work")` (L212)
- @brief Constant `BRANCH_KEYS` used by CLI runtime paths and policies.
- var `LOCAL_CONFIG_KEYS = tuple(configuration.SCHEMA["Local"].fields)` (L214)
- @brief Constant `LOCAL_CONFIG_KEYS` used by CLI runtime paths and policies.
- var `GLOBAL_CONFIG_KEYS = tuple(configuration.SCHEMA["Global"].fields)` (L218)
- @brief Constant `GLOBAL_CONFIG_KEYS` used by CLI runtime paths and policies.
- @details Ordered key inventory derived from the canonical shared schema.
- @satisfies REQ-186, REQ-192, REQ-242
- var `MANAGEMENT_HELP = list(configuration.COMMAND_HELP.items()) + [` (L221)
- @brief Constant `MANAGEMENT_HELP` used by CLI runtime paths and policies.
### fn `def get_config_value(name)` (L234-235)
- @brief Execute `get_config_value` runtime logic for Git-Alias CLI.
- @details Executes `get_config_value` using deterministic CLI control-flow and explicit error propagation.
- @param name Input parameter consumed by `get_config_value`.
- @return Result emitted by `get_config_value` according to command contract.

### fn `def get_branch(name)` (L242-245)
- @brief Execute `get_branch` runtime logic for Git-Alias CLI.
- @details Executes `get_branch` using deterministic CLI control-flow and explicit error propagation.
- @param name Input parameter consumed by `get_branch`.
- @return Result emitted by `get_branch` according to command contract.

### fn `def get_editor()` (L251-252)
- @brief Execute `get_editor` runtime logic for Git-Alias CLI.
- @details Executes `get_editor` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `get_editor` according to command contract.

### fn `def _load_config_rules(key, fallback)` `priv` (L263-286)
- @brief Load rule pairs from the active configuration for a rule-bearing config key.
- @details O(N) object traversal; strips fields and drops invalid entries.
Negation patterns accept absent regex. Internal fallback pairs remain
unchanged; configured sequence entries are ignored. Only diagnostics use I/O.
- @param key {str} Configuration key to read from `CONFIG`.
- @param fallback {List[Tuple[str, str]]} Default rule list used when no valid entry remains.
- @return {List[Tuple[str, Optional[str]]]} Parsed `(pattern, regex)` rule pairs; negation entries carry `None` regex.
- @satisfies REQ-162, REQ-207

### fn `def get_version_rules()` (L292-293)
- @brief Execute `get_version_rules` runtime logic for Git-Alias CLI.
- @details Executes `get_version_rules` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `get_version_rules` according to command contract.

### fn `def get_cli_version()` (L299-308)
- @brief Execute `get_cli_version` runtime logic for Git-Alias CLI.
- @details Executes `get_cli_version` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `get_cli_version` according to command contract.

### fn `def _normalize_semver_text(text: str) -> str` `priv` (L315-319)
- @brief Execute `_normalize_semver_text` runtime logic for Git-Alias CLI.
- @details Executes `_normalize_semver_text` using deterministic CLI control-flow and explicit error propagation.
- @param text Input parameter consumed by `_normalize_semver_text`.
- @return Result emitted by `_normalize_semver_text` according to command contract.

### fn `def _format_version_report_line(label: str, version_text: str) -> str` `priv` (L334-335)
- @brief Format one `--ver`/`--version` report line with an aligned label column.
- @details Left-justifies `label` in a `VERSION_REPORT_LABEL_WIDTH`-character field
and appends `: ` plus `version_text`, implementing the REQ-241 contract
`<label>: <version>` with every `: ` separator aligned across the three
`--ver`/`--version` report lines. Pure function: performs no I/O,
mutates no state, and never raises for string inputs.
- @param label {str} Report label: `Current Installed`, `Latest @ PyPI`, or `Latest @ GitHub`.
- @param version_text {str} Version text or degraded value (`unavailable`, `unknown (<reason>)`).
- @return {str} REQ-241-aligned report line `<label padded to 18>: <version_text>`.
- @note Complexity: O(len(label) + len(version_text)).
- @see check_for_newer_version, _fetch_github_latest_version
- @satisfies REQ-241

### fn `def _print_update_available_warning(current: tuple[int, int, int], latest_text: str,) -> None` `priv` (L346-358)
- @brief Emit the standardized bright-green update warning for newer available versions.
- @details Formats the warning using the REQ-123 contract
`Update available: <latest> (installed: <current>)`,
applies ANSI bright-green color, and writes to stderr without altering process
control-flow.
- @param current Parsed current semantic version tuple `(major, minor, patch)`.
- @param latest_text Latest available semantic version text.
- @return None.

### fn `def _print_update_check_error(detail: str) -> None` `priv` (L366-370)
- @brief Emit a standardized bright-red update-check error message.
- @details Prefixes diagnostic payload with `Version check failed:` and applies ANSI
bright-red color formatting while preserving caller control-flow.
- @param detail Human-readable diagnostic detail.
- @return None.

### fn `def _resolve_release_api_url(repo_root: Path) -> str` `priv` (L379-381)
- @brief Resolve the fixed PyPI JSON API URL for update checks.
- @details Returns the constant PyPI endpoint configured for the program package.
The `repo_root` parameter is intentionally ignored to keep call sites stable.
- @param repo_root Repository root placeholder parameter.
- @return Full PyPI JSON API URL string.
- @satisfies REQ-124

### fn `def _fetch_pypi_latest_version(timeout_seconds: float = VERSION_CHECK_TIMEOUT_SECONDS,) -> str | None` `priv` (L398-422)
- @brief Fetch the latest PyPI release version for the self-upgrade requirement.
- @details Performs exactly one HTTP GET against `PYPI_LATEST_VERSION_API`
(REQ-124, REQ-199), decodes the JSON payload, normalizes the
`info.version` field through `_normalize_semver_text`, and accepts it
only when it parses as a semantic version tuple. Every transport,
payload, or normalization failure returns `None` without raising so
`upgrade_self` can degrade to the unpinned requirement. Never mutates
the update-check idle-time cache and never prints diagnostics.
- @param timeout_seconds {float} Request timeout in seconds (REQ-125).
- @return {Optional[str]} Latest PyPI semantic version text, or `None` when the
metadata request, payload decode, or version normalization fails.
- @note Complexity: O(payload) for one HTTP GET plus one JSON decode.
- @see upgrade_self, check_for_newer_version
- @satisfies REQ-001, REQ-124, REQ-199

### fn `def _coerce_unix_timestamp(value: object) -> int | None` `priv` (L430-433)
- @brief Coerce candidate JSON timestamp values into unix-second integers.
- @details Accepts numeric values (`int`/`float`) and converts them to integer unix
seconds; all non-numeric values are rejected.
- @param value Candidate timestamp value loaded from JSON cache payload.
- @return Parsed unix timestamp integer when numeric; otherwise `None`.

### fn `def _write_version_check_state(*, last_check_unix: int, idle_until_unix: int,) -> None` `priv` (L444-470)
- @brief Persist update-check idle-time cache state to JSON file.
- @details Writes canonical fields `last_check_unix`, `last_check_human`,
`idle_until_unix`, and `idle_until_human` using second-precision
timestamps and emits standardized error diagnostics on I/O or timestamp failures.
- @param last_check_unix Unix timestamp of last successful version check.
- @param idle_until_unix Unix timestamp until next remote check is disabled.
- @return None.
- @satisfies REQ-126 REQ-131 REQ-136 REQ-137

### fn `def _write_version_check_error_state(cache_data: dict[str, object], now_unix: int,) -> None` `priv` (L482-492)
- @brief Persist the canonical extended idle-time state for version-check errors.
- @details Reuses cached `last_check_unix` when available, normalizes missing or
invalid cached values to `0`, and writes `idle_until_unix = now_unix +
VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS` to suppress repeated failing
version checks across all terminal error branches.
- @param cache_data Parsed idle-time JSON object from prior state.
- @param now_unix Current unix timestamp captured by the active release-check attempt.
- @return None.
- @satisfies REQ-130 REQ-131 REQ-137

### fn `def check_for_newer_version(*, repo_root: Path | None = None, timeout_seconds: float = VERSION_CHECK_TIMEOUT_SECONDS, ignore_idle_cache: bool = False,) -> str | None` (L508-626)
- @brief Execute `check_for_newer_version` runtime logic for Git-Alias CLI.
- @details Executes `check_for_newer_version` using deterministic CLI control-flow,
explicit error propagation, a fixed 3600-second idle window after
successful release checks, and a fixed 86400-second idle window after
terminal version-check errors while rewriting the idle-time JSON before
returning control on every error path. The remote source is exclusively
the PyPI JSON API `info.version` field (REQ-124, REQ-199).
- @param repo_root Input parameter consumed by `check_for_newer_version`.
- @param timeout_seconds Input parameter consumed by `check_for_newer_version`.
- @param ignore_idle_cache When `True`, bypasses `idle_until_unix` gating and forces an online check.
- @return {Optional[str]} Latest PyPI version text on success; None when the
check is skipped, unavailable, or failed.
- @satisfies REQ-123 REQ-124 REQ-126 REQ-127 REQ-129 REQ-130 REQ-131 REQ-137 REQ-199

### fn `def _build_github_upgrade_command(tag: str, force: bool = False) -> tuple[str, ...]` `priv` (L643-654)
- @brief Build the uv argv installing the newest GitHub release tag.
- @details Composes the REQ-209 self-upgrade command by appending the
REQ-208-resolved release tag to `GITHUB_UPGRADE_SOURCE` as the
pip/uv direct-URL reference `git+https://github.com/Ogekuri/GAlias@<tag>`,
so Astral uv installs the tool from the newest tagged release
regardless of the branch containing it (REQ-201). With `force`
enabled, `UV_TOOL_FORCE_UPGRADE_OPTIONS` is inserted before the
`--from` override so the install becomes a forced download plus
complete reinstallation (REQ-237); the unforced path carries no
forcing options (REQ-209).
- @param tag {str} Raw GitHub release tag name (REQ-208), including any leading `v`.
- @param force {bool} When True, prepend the uv forcing options (REQ-237).
- @return {Tuple[str, ...]} `uv tool install [--force --reinstall --refresh] --from <source>@<tag> galias` argv.
- @satisfies REQ-209, REQ-237, REQ-201

### fn `def _github_failure_reason(exc: BaseException) -> str` `priv` (L672-691)
- @brief Compose a non-empty English failure reason for an intercepted GitHub fetch exception.
- @details Intercepts transport and payload failures raised by the GitHub
latest-release fetch and derives a deterministic diagnostic:
`HTTPError` instances render `HTTP <code>: <reason phrase>:
<api message>`, appending the API-provided JSON `message` field
when the error body decodes to a JSON object containing a
non-empty `message` string; `URLError` instances render the
bare socket reason; every other exception renders its text,
falling back to the exception class name when the text is blank.
Never mutates state and never raises: the error-body read is
guarded so reason derivation stays total.
- @param exc {BaseException} Exception intercepted by the GitHub fetch guard.
- @return {str} Non-empty English failure reason (REQ-231).
- @note Complexity: O(1) excluding the single error-body read.
- @satisfies REQ-231

### fn `def _fetch_github_release_tag_with_reason(timeout_seconds: float = VERSION_CHECK_TIMEOUT_SECONDS,) -> tuple[str | None, str | None]` `priv` (L711-744)
- @brief Fetch the raw latest GitHub release tag together with its failure reason.
- @details Performs exactly one HTTP GET against `GITHUB_LATEST_RELEASE_API`
(REQ-208), decodes the JSON payload, and returns the `tag_name`
field verbatim including any leading `v`, so the value can be
appended to `GITHUB_UPGRADE_SOURCE` as a git ref (REQ-209).
Every transport or payload failure is intercepted and converted
by `_github_failure_reason` into a non-empty English reason
(REQ-231); no diagnostic is emitted and no exception is raised,
keeping REQ-127 reporting at the caller boundary. Never mutates
the PyPI idle-time cache.
- @param timeout_seconds {float} Request timeout in seconds (REQ-125).
- @return {Tuple[Optional[str], Optional[str]]} `(tag_name, failure_reason)`;
`failure_reason` is None on success; `tag_name` is None on transport
or decode failure and empty string when the payload lacks a
`tag_name` field.
- @note Complexity: O(payload) for one HTTP GET plus one JSON decode.
- @satisfies REQ-208, REQ-231

### fn `def _fetch_github_latest_release_tag(timeout_seconds: float = VERSION_CHECK_TIMEOUT_SECONDS,) -> str | None` `priv` (L759-768)
- @brief Fetch the raw latest GitHub release tag name for upgrade ref selection.
- @details Delegates transport, decoding, and reason derivation to
`_fetch_github_release_tag_with_reason` (REQ-208). On transport or
decode failure it prints the standardized bright-red update-check
diagnostic (REQ-127) carrying the REQ-231 failure reason and
returns None without raising; the fetch never mutates the PyPI
idle-time cache.
- @param timeout_seconds {float} Request timeout in seconds (REQ-125).
- @return {Optional[str]} Raw `tag_name` text; None on transport or decode
failure; empty string when the payload lacks a `tag_name` field.
- @see _fetch_github_release_tag_with_reason, _github_failure_reason
- @satisfies REQ-208, REQ-127, REQ-231

### fn `def _fetch_github_latest_version(timeout_seconds: float = VERSION_CHECK_TIMEOUT_SECONDS,) -> tuple[str | None, str | None]` `priv` (L787-802)
- @brief Fetch the latest GitHub release version together with its failure reason.
- @details Delegates transport and payload decoding to
`_fetch_github_release_tag_with_reason` (REQ-204), strips one
leading `v` from the raw `tag_name`, and normalizes the result as
a semantic version. Failure paths print the standardized
bright-red update-check diagnostic (REQ-127) and return a
non-empty REQ-231 failure reason so `main` renders
`GitHub latest: unknown (<reason>)` (REQ-230); the fetch is
report-only (REQ-202) and never mutates the PyPI idle-time cache.
- @param timeout_seconds {float} Request timeout in seconds (REQ-125).
- @return {Tuple[Optional[str], Optional[str]]} `(version, failure_reason)`;
normalized latest GitHub release version with None reason on
success; None version with non-empty reason on any request,
payload, or semver failure.
- @note Complexity: O(payload) for one HTTP GET plus one JSON decode.
- @satisfies REQ-202, REQ-204, REQ-230, REQ-231

### fn `def get_git_root()` (L821-842)
- @brief Resolve the repository root or the current-directory fallback.
- @details Runs `git rev-parse --show-toplevel` through `_run_checked` and
returns the reported toplevel when the command succeeds; otherwise falls
back to the process working directory so configuration resolution keeps
working outside repositories (REQ-255). When the working directory cannot
be read (deleted or inaccessible CWD, e.g. a removed worktree), prints an
explicit English diagnostic to stderr and terminates with status 1 so no
raw Python traceback escapes the CLI entrypoint (DES-002). Every command
shares this resolution path through `main`, so the explicit-error contract
covers all aliases uniformly.
- @return {Path} Absolute repository toplevel path, or the current working
directory when no repository is detectable.
- @exception SystemExit Exit code 1 when `os.getcwd()` fails with an
`OSError` (unreadable or deleted current working directory).
- @note Complexity: O(1) plus one `git rev-parse` subprocess.
- @satisfies DES-001, DES-002, DES-008, PRJ-001, REQ-031, REQ-037, REQ-255

### fn `def get_config_path(root=None)` (L849-851)
- @brief Execute `get_config_path` runtime logic for Git-Alias CLI.
- @details Executes `get_config_path` using deterministic CLI control-flow and explicit error propagation.
- @param root Input parameter consumed by `get_config_path`.
- @return Result emitted by `get_config_path` according to command contract.

### fn `def get_global_config_path(home=None)` (L858-860)
- @brief Execute `get_global_config_path` runtime logic for Git-Alias CLI.
- @details Executes `get_global_config_path` using deterministic CLI control-flow and explicit error propagation.
- @param home Input parameter consumed by `get_global_config_path`.
- @return Result emitted by `get_global_config_path` according to command contract.

### fn `def _read_config_object(config_path)` `priv` (L867-883)
- @brief Execute `_read_config_object` runtime logic for Git-Alias CLI.
- @details Executes `_read_config_object` using deterministic CLI control-flow and explicit error propagation.
- @param config_path Input parameter consumed by `_read_config_object`.
- @return Result emitted by `_read_config_object` according to command contract.

### fn `def _apply_config_values(data, keys)` `priv` (L893-905)
- @brief Apply schema-validated values to the flat alias configuration.
- @details O(N) validation; invalid values leave defaults active and emit
diagnostics. Version-rule entry filtering remains in _load_config_rules.
- @param data {dict[str, Any]} Decoded configuration object.
- @param keys {tuple[str, ...]} Allowed scope key inventory.
- @return {None} Mutates CONFIG; never writes files.
- @satisfies DES-006, REQ-097, REQ-188, REQ-190, REQ-242

### fn `def load_cli_config(root=None, home=None)` (L913-923)
- @brief Execute `load_cli_config` runtime logic for Git-Alias CLI.
- @details Executes `load_cli_config` using deterministic CLI control-flow and explicit error propagation.
- @param root Input parameter consumed by `load_cli_config`.
- @param home Input parameter consumed by `load_cli_config`.
- @return Result emitted by `load_cli_config` according to command contract.

### fn `def _parse_config_command_parts(command_line: str, config_key: str) -> list[str]` `priv` (L935-944)
- @brief Parse one configured launcher command line into argv tokens.
- @details Applies shell-like tokenization to the configured command line,
rejects malformed quoting, and rejects empty argv sequences before process
execution dispatch.
- @param command_line `str` — configured launcher command line.
- @param config_key `str` — configuration key used in error messages.
- @return `List[str]` — parsed argv tokens.
- @exception RuntimeError Raised when the configured command line is invalid or empty.
- @satisfies REQ-156, REQ-159

### fn `def _find_windows_shell_script_path(executable: str) -> str | None` `priv` (L955-976)
- @brief Resolve non-PATHEXT Windows shell-script launcher paths.
- @details Searches the configured `PATH` for an exact filename match when the
launcher is a Git Bash style script such as `gitk` with no executable
extension. This bypasses `shutil.which(...)` limitations on Windows for
shell-script launchers not covered by `PATHEXT`.
- @param executable `str` — configured launcher token before argument parsing.
- @return `Optional[str]` — POSIX-normalized script path when found; otherwise `None`.
- @satisfies CTN-002

### fn `def _resolve_windows_shell_command_prefix(executable: str) -> list[str] | None` `priv` (L988-995)
- @brief Resolve a runnable Windows shell-script launcher prefix.
- @details Converts Git Bash style PATH entries such as `gitk` into a subprocess
argv prefix executable by Python on Windows. When a shell-script launcher is
detected, the command is executed through `sh` or `bash` so `subprocess.run`
does not fail with native Win32 executable lookup errors.
- @param executable `str` — configured launcher token before argument parsing.
- @return `Optional[List[str]]` — argv prefix `[shell_path, script_path]` when a
Windows shell-script launcher is available; otherwise `None`.
- @satisfies CTN-002

### fn `def _validated_config_command_parts(key: str, default_command: str) -> list[str]` `priv` (L1008-1019)
- @brief Validate configured launcher executable availability.
- @details Resolves the first argv token against the current-platform PATH
lookup rules and aborts command execution when the executable is unavailable.
On Windows, Git Bash shell-script launchers without executable extensions are
executed through `sh`/`bash` when present in `PATH`.
- @param key `str` — configuration key containing the launcher command line.
- @param default_command `str` — fallback command line when config is empty.
- @return `List[str]` — validated argv tokens ready for subprocess execution.
- @exception RuntimeError Raised when the configured command is invalid or the executable is unavailable.
- @satisfies CTN-002, REQ-157, REQ-159

### fn `def _is_graphical_environment() -> bool` `priv` (L1029-1032)
- @brief Detect whether the current execution environment is graphical.
- @details Implements the REQ-187 environment classification: non-POSIX
platforms are graphical desktop sessions; POSIX platforms are
graphical only when `DISPLAY` or `WAYLAND_DISPLAY` is set non-empty.
- @return `bool` True for graphical environments; False for terminal environments.
- @note Complexity: O(1) environment inspection; no subprocess execution.
- @satisfies REQ-187

### fn `def _environment_config_command_parts(command_key: str, default_command: str) -> list[str]` `priv` (L1047-1056)
- @brief Resolve the environment-selected variant of a paired external command.
- @details Implements REQ-186/REQ-187/REQ-188 dual-command resolution:
graphical environments select `<command_key>_gfx` when its configured
value is non-empty; every other case uses `<command_key`; empty or
absent `_gfx` values fall back to the terminal command. The selected
command line is validated through `_validated_config_command_parts`.
- @param command_key {str} Terminal command configuration key (e.g. `gp_command`).
- @param default_command {str} Fallback command line when the key value is empty.
- @return {List[str]} Validated argv tokens of the environment-selected command.
- @exception RuntimeError Raised when the selected command is invalid or unavailable.
- @note Complexity: O(1) excluding PATH lookup inside validation.
- @satisfies REQ-186, REQ-187, REQ-188

### fn `def _editor_base_command() -> list[str]` `priv` (L1066-1069)
- @brief Resolve the editor launcher command after executable validation.
- @details Returns the environment-selected validated editor argv sequence used
by the `ed` alias, choosing `edit_command_gfx` in graphical
environments per REQ-187/REQ-188.
- @return `List[str] — validated editor argv tokens.
- @exception RuntimeError Raised when the selected editor command is invalid or unavailable.
- @satisfies REQ-156, REQ-157, REQ-159, REQ-187

### fn `def run_editor_command(args)` (L1078-1079)
- @brief Execute `run_editor_command` runtime logic for Git-Alias CLI.
- @details Executes `run_editor_command` using deterministic CLI control-flow and explicit error propagation.
- @param args Input parameter consumed by `run_editor_command`.
- @return Result emitted by `run_editor_command` according to command contract.
- @exception RuntimeError Raised when the configured editor launcher is invalid or unavailable.
- @satisfies REQ-158, REQ-159

### fn `def _config_command_parts(key: str, default_command: str) -> list[str]` `priv` (L1092-1093)
- @brief Resolve configured graph launcher command parts after validation.
- @details Normalizes the configured command line, selects the environment
variant (`<key>_gfx` in graphical environments per REQ-187/REQ-188),
validates the executable on the current platform, and returns argv
tokens without fallback execution.
- @param key Input parameter consumed by `_config_command_parts`.
- @param default_command Input parameter consumed by `_config_command_parts`.
- @return Result emitted by `_config_command_parts` according to command contract.
- @exception RuntimeError Raised when the configured launcher is invalid or unavailable.
- @satisfies REQ-156, REQ-157, REQ-159, REQ-187

- var `HELP_TEXTS = {` (L1098)
- @brief Constant `HELP_TEXTS` used by CLI runtime paths and policies.
- var `RESET_HELP = """` (L1183)
- @brief Constant `RESET_HELP` used by CLI runtime paths and policies.
## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`CONFIG_FILENAME`|var|pub|34||
|`GLOBAL_CONFIG_DIRECTORY`|var|pub|40||
|`GLOBAL_CONFIG_FILENAME`|var|pub|42||
|`UV_TOOL_NAME`|var|pub|49||
|`PYPI_PROJECT_NAME`|var|pub|57||
|`PYPI_LATEST_VERSION_API`|var|pub|63||
|`GITHUB_REPOSITORY`|var|pub|69||
|`GITHUB_LATEST_RELEASE_API`|var|pub|78||
|`GITHUB_UPGRADE_SOURCE`|var|pub|87||
|`UV_TOOL_UPGRADE_COMMAND`|var|pub|96||
|`UV_TOOL_UPGRADE_RESOLVER_OPTIONS`|var|pub|121||
|`UV_TOOL_FORCE_UPGRADE_OPTIONS`|var|pub|130||
|`UV_TOOL_UNINSTALL_COMMAND`|var|pub|132||
|`VERSION_CHECK_CACHE_FILE`|var|pub|135||
|`VERSION_CHECK_IDLE_DELAY_SECONDS`|var|pub|142||
|`VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS`|var|pub|144||
|`VERSION_CHECK_TIMEOUT_SECONDS`|var|pub|146||
|`VERSION_AVAILABLE_COLOR`|var|pub|148||
|`VERSION_ERROR_COLOR`|var|pub|150||
|`ANSI_COLOR_RESET`|var|pub|152||
|`VERSION_REPORT_LABEL_WIDTH`|var|pub|160||
|`DEFAULT_VER_RULES`|var|pub|164||
|`VERSION_CLEANUP_REGEXES`|var|pub|171||
|`VERSION_CLEANUP_PATTERNS`|var|pub|182||
|`ANSI_ESCAPE_RE`|var|pub|183||
|`DEFAULT_GP_COMMAND`|var|pub|189||
|`DEFAULT_GR_COMMAND`|var|pub|194||
|`GIT_DIFFTOOL_COMMAND`|var|pub|199||
|`DEFAULT_CONFIG`|var|pub|205||
|`CONFIG`|var|pub|209||
|`BRANCH_KEYS`|var|pub|212||
|`LOCAL_CONFIG_KEYS`|var|pub|214||
|`GLOBAL_CONFIG_KEYS`|var|pub|218||
|`MANAGEMENT_HELP`|var|pub|221||
|`get_config_value`|fn|pub|234-235|def get_config_value(name)|
|`get_branch`|fn|pub|242-245|def get_branch(name)|
|`get_editor`|fn|pub|251-252|def get_editor()|
|`_load_config_rules`|fn|priv|263-286|def _load_config_rules(key, fallback)|
|`get_version_rules`|fn|pub|292-293|def get_version_rules()|
|`get_cli_version`|fn|pub|299-308|def get_cli_version()|
|`_normalize_semver_text`|fn|priv|315-319|def _normalize_semver_text(text: str) -> str|
|`_format_version_report_line`|fn|priv|334-335|def _format_version_report_line(label: str, version_text:...|
|`_print_update_available_warning`|fn|priv|346-358|def _print_update_available_warning(current: tuple[int, i...|
|`_print_update_check_error`|fn|priv|366-370|def _print_update_check_error(detail: str) -> None|
|`_resolve_release_api_url`|fn|priv|379-381|def _resolve_release_api_url(repo_root: Path) -> str|
|`_fetch_pypi_latest_version`|fn|priv|398-422|def _fetch_pypi_latest_version(timeout_seconds: float = V...|
|`_coerce_unix_timestamp`|fn|priv|430-433|def _coerce_unix_timestamp(value: object) -> int | None|
|`_write_version_check_state`|fn|priv|444-470|def _write_version_check_state(*, last_check_unix: int, i...|
|`_write_version_check_error_state`|fn|priv|482-492|def _write_version_check_error_state(cache_data: dict[str...|
|`check_for_newer_version`|fn|pub|508-626|def check_for_newer_version(*, repo_root: Path | None = N...|
|`_build_github_upgrade_command`|fn|priv|643-654|def _build_github_upgrade_command(tag: str, force: bool =...|
|`_github_failure_reason`|fn|priv|672-691|def _github_failure_reason(exc: BaseException) -> str|
|`_fetch_github_release_tag_with_reason`|fn|priv|711-744|def _fetch_github_release_tag_with_reason(timeout_seconds...|
|`_fetch_github_latest_release_tag`|fn|priv|759-768|def _fetch_github_latest_release_tag(timeout_seconds: flo...|
|`_fetch_github_latest_version`|fn|priv|787-802|def _fetch_github_latest_version(timeout_seconds: float =...|
|`get_git_root`|fn|pub|821-842|def get_git_root()|
|`get_config_path`|fn|pub|849-851|def get_config_path(root=None)|
|`get_global_config_path`|fn|pub|858-860|def get_global_config_path(home=None)|
|`_read_config_object`|fn|priv|867-883|def _read_config_object(config_path)|
|`_apply_config_values`|fn|priv|893-905|def _apply_config_values(data, keys)|
|`load_cli_config`|fn|pub|913-923|def load_cli_config(root=None, home=None)|
|`_parse_config_command_parts`|fn|priv|935-944|def _parse_config_command_parts(command_line: str, config...|
|`_find_windows_shell_script_path`|fn|priv|955-976|def _find_windows_shell_script_path(executable: str) -> s...|
|`_resolve_windows_shell_command_prefix`|fn|priv|988-995|def _resolve_windows_shell_command_prefix(executable: str...|
|`_validated_config_command_parts`|fn|priv|1008-1019|def _validated_config_command_parts(key: str, default_com...|
|`_is_graphical_environment`|fn|priv|1029-1032|def _is_graphical_environment() -> bool|
|`_environment_config_command_parts`|fn|priv|1047-1056|def _environment_config_command_parts(command_key: str, d...|
|`_editor_base_command`|fn|priv|1066-1069|def _editor_base_command() -> list[str]|
|`run_editor_command`|fn|pub|1078-1079|def run_editor_command(args)|
|`_config_command_parts`|fn|priv|1092-1093|def _config_command_parts(key: str, default_command: str)...|
|`HELP_TEXTS`|var|pub|1098||
|`RESET_HELP`|var|pub|1183||


---

# forest.py | Python | 1629L | 34 symbols | 7 imports | 348 comments
> Path: `src/git_alias/forest.py`

## Imports
```
import os
import re
import shutil
import signal
import subprocess
import sys
from time import localtime, strftime
```

## Definitions

### fn `def _maxof(x: int, y: int) -> int` `priv` (L131-139)
- @brief Compiled matcher for ANSI SGR escape sequences.
- @brief Return the greater of two integers.
- @details Performs a single conditional comparison and returns the larger operand.
- @param x {int} First operand.
- @param y {int} Second operand.
- @return {int} max(x, y).

### fn `def _round_down2(i: int) -> int` `priv` (L142-151)
- @brief Round down to the nearest even number.
- @details Preserves negative values; for non-negative values clears the least-significant bit.
- @param i {int} Input integer.
- @return {int} Nearest even number <= i; returns i unchanged if negative.

### fn `def _str_expand(s: str, length: int) -> str` `priv` (L154-164)
- @brief Expand string to at least the given length with spaces.
- @details Appends trailing spaces only when the current length is smaller than the target.
- @param s {str} Input string.
- @param length {int} Minimum required length.
- @return {str} String padded with trailing spaces if shorter than length.

### fn `def _remove_trailing_blanks(vine: list) -> None` `priv` (L167-175)
- @brief Remove trailing None entries from vine array in place.
- @details Pops elements from the tail while the last slot is `None`.
- @param vine {list} Column array of expected parent commit IDs.
- @return None. Mutates vine in place.

### fn `def _trgen(sym_commit: str, sym_merge: str, sym_overpass: str, sym_root: str, sym_tip: str,)` `priv` (L193-213)
- @brief Build a character translation function for graph control codes.
- @brief Translate graph control markers into configured symbol glyphs.
- @details Maps single-character control codes C/M/O/r/t to the configured graph symbols.
Uses a chained replace pipeline because `str.translate` does not support
multi-codepoint replacement targets.
- @param sym_commit {str} Replacement for 'C' (commit marker).
- @param sym_merge {str} Replacement for 'M' (merge marker).
- @param sym_overpass {str} Replacement for 'O' (overpass marker).
- @param sym_root {str} Replacement for 'r' (root marker).
- @param sym_tip {str} Replacement for 't' (tip marker).
- @return {Callable[[str], str]} Translator closure that maps control strings to rendered symbols.

### fn `def translate(s: str) -> str` (L205-211)
- @brief Translate graph control markers into configured symbol glyphs.
- @details Applies deterministic single-character substitutions for commit, merge,
overpass, root, and tip tokens.
- @param s {str} Graph control-string segment to transform.
- @return {str} Transformed control string with configured symbols.

### fn `def _git_command(args: list[str], cwd: str | None = None) -> str` `priv` (L221-237)
- @brief Execute a git command and return stripped stdout.
- @details Invokes `subprocess.run(..., check=True)` and propagates non-zero exits as `CalledProcessError`.
- @param args {List[str]} Git sub-command and arguments.
- @param cwd {Optional[str]} Working directory override.
- @return {str} Stripped stdout text.
- @throws {subprocess.CalledProcessError} On non-zero git exit.

### fn `def _git_command_output_pipe(args: list[str], cwd: str | None = None) -> subprocess.Popen` `priv` (L245-254)
- @brief Open a git command subprocess with piped stdout for streaming.
- @details Spawns `git <args>` with text-mode stdout/stderr pipes and optional working-directory override.
- @param args {List[str]} Git sub-command tokens forwarded without transformation.
- @param cwd {Optional[str]} Optional command working directory.
- @return {subprocess.Popen} Process handle with readable stdout pipe.

### fn `def _get_status(repo_path: str, git_dir: str) -> str` `priv` (L262-333)
- @brief Determine working tree dirty flags and mid-flow state indicators.
- @details Checks for unstaged, staged, stash, and untracked changes, then probes git internal state files for rebase/merge/cherry-pick/revert/bisect.
- @param repo_path {str} Path to .git directory (or gitdir for worktrees).
- @param git_dir {str} GIT_DIR value used for git commands.
- @return {str} Status string like " *+$%|REBASE-i" or empty.
- @satisfies REQ-106, REQ-107

### fn `def _get_next_pick(lines: list[str], start: int) -> str | None` `priv` (L341-355)
- @brief Parse rebase-todo file lines to find the next pick target.
- @details Skips comments/blank lines and returns the second token from the first actionable row.
- @param lines {List[str]} Lines from git-rebase-todo.
- @param start {int} Starting line index.
- @return {Optional[str]} Short SHA of next pick target, or None.

### fn `def _get_refs(show_rebase: bool = True,) -> dict[str, list[str]]` `priv` (L364-446)
- @brief Build a SHA-to-ref mapping from repository references and HEAD state.
- @details Parses `git show-ref`, resolves annotated tags to target commits, and conditionally
augments the map with active rebase markers (`rebase/next`, `rebase/onto`, `rebase/new`).
- @param show_rebase {bool} Enables inclusion of rebase markers when true.
- @return {Dict[str, List[str]]} Map from full commit SHA to rendered ref labels.
- @satisfies REQ-108

### fn `def _vine_branch(vine: list, rev: str, color: dict[str, str], hash_width: int, date_width: int, graph_margin_left: int, style: int, reverse_order: bool, graph_symbol_tr, branch_colors_now: list[str], branch_colors_ref: list[str],) -> str | None` `priv` (L484-533)
- @brief Draw branch fan topology when a commit SHA appears in multiple vine columns.
- @brief Execute `_vine_branch` graph-processing logic for Foresta rendering.
- @details Scans vine slots for duplicate commit references, emits a branch fan line when needed,
and preserves branch-color continuity via `_vis_post`.
- @details Executes `_vine_branch` as deterministic commit-graph transformation/output logic.
- @param vine {list} Mutable vine columns storing expected parent SHAs.
- @param rev {str} Current commit SHA.
- @param color {Dict[str,str]} ANSI color token map.
- @param hash_width {int} Width of abbreviated hash column.
- @param date_width {int} Width of formatted date column.
- @param graph_margin_left {int} Left-side graph margin.
- @param style {int} Active graph style identifier.
- @param reverse_order {bool} Indicates reverse rendering order.
- @param graph_symbol_tr {Callable[[str], str]} Graph control-code translator.
- @param branch_colors_now {List[str]} Current branch color assignments.
- @param branch_colors_ref {List[str]} Allowed branch color palette.
- @param vine Input parameter consumed by `_vine_branch`.
- @param rev Input parameter consumed by `_vine_branch`.
- @param color Input parameter consumed by `_vine_branch`.
- @param hash_width Input parameter consumed by `_vine_branch`.
- @param date_width Input parameter consumed by `_vine_branch`.
- @param graph_margin_left Input parameter consumed by `_vine_branch`.
- @param style Input parameter consumed by `_vine_branch`.
- @param reverse_order Input parameter consumed by `_vine_branch`.
- @param graph_symbol_tr Input parameter consumed by `_vine_branch`.
- @param branch_colors_now Input parameter consumed by `_vine_branch`.
- @param branch_colors_ref Input parameter consumed by `_vine_branch`.
- @return {Optional[str]} Rendered branch line or None if no duplicate SHA columns exist.
- @return Result emitted by `_vine_branch` according to command contract.
- @satisfies REQ-109

### fn `def _vine_commit(vine: list, rev: str, parents: list[str]) -> str` `priv` (L536-583)
- @brief Draw commit node on the vine graph.
- @details Places the commit at its vine position or allocates a new tip slot. Differentiates commit types: 'C' regular, 'r' root (no parents), M' merge (multiple parents), 't' tip (new branch head).
- @param vine {list} Column array of expected parent IDs.
- @param rev {str} Current commit SHA.
- @param parents {List[str]} Parent commit SHAs.
- @return {str} Control string representing the commit line.
- @satisfies REQ-109

### fn `def _vine_merge(vine: list, rev: str, next_sha: list[str | None], parents: list, color: dict[str, str], hash_width: int, date_width: int, graph_margin_left: int, style: int, reverse_order: bool, graph_symbol_tr, branch_colors_now: list[str], branch_colors_ref: list[str],) -> str | None` `priv` (L620-760)
- @brief Draw merge fan topology and update vine state across commit parents.
- @brief Execute `_vine_merge` graph-processing logic for Foresta rendering.
- @details For single-parent commits the vine is only advanced; for merge commits a fan visualization
is generated, using lookahead heuristics to preserve adjacent branch continuity.
- @details Executes `_vine_merge` as deterministic commit-graph transformation/output logic.
- @param vine {list} Mutable vine columns storing expected parent SHAs.
- @param rev {str} Current commit SHA.
- @param next_sha {List[Optional[str]]} Lookahead SHAs used for branch-placement heuristics.
- @param parents {list} Mutable parent SHA list for merge fan rendering.
- @param color {Dict[str,str]} ANSI color token map.
- @param hash_width {int} Width of abbreviated hash column.
- @param date_width {int} Width of formatted date column.
- @param graph_margin_left {int} Left-side graph margin.
- @param style {int} Active graph style identifier.
- @param reverse_order {bool} Indicates reverse rendering order.
- @param graph_symbol_tr {Callable[[str], str]} Graph control-code translator.
- @param branch_colors_now {List[str]} Current branch color assignments.
- @param branch_colors_ref {List[str]} Allowed branch color palette.
- @param vine Input parameter consumed by `_vine_merge`.
- @param rev Input parameter consumed by `_vine_merge`.
- @param next_sha Input parameter consumed by `_vine_merge`.
- @param parents Input parameter consumed by `_vine_merge`.
- @param color Input parameter consumed by `_vine_merge`.
- @param hash_width Input parameter consumed by `_vine_merge`.
- @param date_width Input parameter consumed by `_vine_merge`.
- @param graph_margin_left Input parameter consumed by `_vine_merge`.
- @param style Input parameter consumed by `_vine_merge`.
- @param reverse_order Input parameter consumed by `_vine_merge`.
- @param graph_symbol_tr Input parameter consumed by `_vine_merge`.
- @param branch_colors_now Input parameter consumed by `_vine_merge`.
- @param branch_colors_ref Input parameter consumed by `_vine_merge`.
- @return {Optional[str]} Rendered merge line or None when no explicit merge line is emitted.
- @return Result emitted by `_vine_merge` according to command contract.
- @satisfies REQ-109

### fn `def _vis_commit(s: str, f: str | None = None) -> str` `priv` (L768-779)
- @brief Post-process commit control string.
- @details Trims trailing spaces and appends the optional suffix segment when provided.
- @param s {str} Raw control string from vine_commit.
- @param f {Optional[str]} Optional suffix.
- @return {str} Trimmed control string.

### fn `def _vis_fan(s: str, fan_type: str) -> str` `priv` (L782-854)
- @brief Transform control string for branch/merge fan visualization.
- @details Converts 's' fan markers into directional edge characters, resolves overpass sequences, and performs left/right edge transforms. Normalizes interior spaces between fan markers (`S`/`s`) to preserve continuous connector rendering.
- @param s {str} Raw control string.
- @param fan_type {str} Either "branch" or "merge".
- @return {str} Transformed control string.

### fn `def _overpass_replace(m)` `priv` (L818-819)
- @brief Expand matched overpass control segments to contiguous overpass markers.
- @details Converts regex match groups for `O[DO]+O` into equal-length `O...O` spans.
- @param m {re.Match[str]} Regex match object for the overpass control segment.
- @return {str} Replacement string composed only of `O` markers.

### fn `def _vis_fan2L(left: str) -> str` `priv` (L857-869)
- @brief Transform left side of fan visualization.
- @details Converts the first `s` marker to `e` and remaining `s` markers to `f`, preserving any leading spacing used for vine alignment.
- @param left {str} Left portion of control string.
- @return {str} Transformed left portion.

### fn `def _vis_fan2R(right: str) -> str` `priv` (L872-885)
- @brief Transform right side of fan visualization.
- @details Converts the rightmost `s` marker to `g` and remaining `s` markers to `f`, preserving trailing spacing used for vine alignment.
- @param right {str} Right portion of control string.
- @return {str} Transformed right portion.

### fn `def _vis_xfrm(s: str, spc: bool, style: int, reverse_order: bool, graph_symbol_tr,) -> str` `priv` (L920-947)
- @brief Convert graph control-string tokens into styled Unicode output.
- @details Applies optional space-filling after commit markers, reverse-order fan transformation,
style-specific Unicode translation, and final graph-symbol replacement.
- @param s {str} Graph control-string line.
- @param spc {bool} Enables post-commit-space fill when true.
- @param style {int} Style selector (`1`, `2`, `10`, `15`).
- @param reverse_order {bool} Enables reverse fan transformation when true.
- @param graph_symbol_tr {Callable[[str], str]} Control-to-symbol translator function.
- @return {str} Rendered graph line with selected style and symbols.
- @satisfies REQ-101

### fn `def _vis_post(s: str, f: str | None, style: int, reverse_order: bool, graph_symbol_tr, color: dict[str, str], branch_colors_now: list[str], branch_colors_ref: list[str],) -> str` `priv` (L973-1039)
- @brief Post-process graph control strings with style transform and branch coloring.
- @brief Execute `_vis_post` graph-processing logic for Foresta rendering.
- @details Applies `_vis_xfrm` to graph/control suffix segments, preserves ANSI spans, and injects
branch-color-specific commit glyph coloring based on tracked branch state.
- @details Executes `_vis_post` as deterministic commit-graph transformation/output logic.
- @param s {str} Primary graph control string.
- @param f {Optional[str]} Optional suffix containing refs/message text.
- @param style {int} Active graph style identifier.
- @param reverse_order {bool} Indicates reverse rendering order.
- @param graph_symbol_tr {Callable[[str], str]} Graph control-code translator.
- @param color {Dict[str,str]} ANSI color token map (empty in no-color mode).
- @param branch_colors_now {List[str]} Current branch color assignments.
- @param branch_colors_ref {List[str]} Allowed branch color palette.
- @param s Input parameter consumed by `_vis_post`.
- @param f Input parameter consumed by `_vis_post`.
- @param style Input parameter consumed by `_vis_post`.
- @param reverse_order Input parameter consumed by `_vis_post`.
- @param graph_symbol_tr Input parameter consumed by `_vis_post`.
- @param color Input parameter consumed by `_vis_post`.
- @param branch_colors_now Input parameter consumed by `_vis_post`.
- @param branch_colors_ref Input parameter consumed by `_vis_post`.
- @return {str} Final rendered line with style transformation and ANSI colors.
- @return Result emitted by `_vis_post` according to command contract.

### fn `def _update_branch_colors(s: str, branch_colors_now: list[str], branch_colors_ref: list[str],) -> None` `priv` (L1050-1082)
- @brief Update branch-color assignments using current vine control-string content.
- @details Scans even vine slots for branch indicators (`e`, `f`, `g`, `t`) and assigns colors
from the reference palette while avoiding immediate neighbor color collisions.
- @param s {str} Vine control string for the current rendered line.
- @param branch_colors_now {List[str]} Mutable current branch-color assignments.
- @param branch_colors_ref {List[str]} Fixed branch-color palette.
- @return None. Mutates `branch_colors_now` in place.
- @satisfies REQ-110

### fn `def _get_line_block(lines_iter, buffer: list, max_count: int) -> tuple[str | None, list[str | None]]` `priv` (L1097-1112)
- @brief Read one commit-log line plus bounded lookahead for subvine processing.
- @details Maintains a rolling prefetch buffer and returns the current line with up to
`max_count - 1` subsequent entries for merge lookahead heuristics.
- @param lines_iter {Iterator[str]} Iterator yielding raw git-log lines.
- @param buffer {list} Mutable rolling prefetch buffer.
- @param max_count {int} Maximum total items in returned block.
- @return {Tuple[Optional[str], List[Optional[str]]]} Current line and lookahead list.

### class `class _ReverseOutput` `priv` (L1120-1156)
- @brief Buffer that collects output and writes it in reverse line order.
- @details Used when --reverse is specified. Accumulates all printed output and flushes in reverse order on close().
- fn `def __init__(self, stream)` `priv` (L1127-1133)
  - @brief Buffer that collects output and writes it in reverse line order.
  - @brief Initialize reverse output buffer.
  - @details Used when --reverse is specified. Accumulates all printed output
and flushes in reverse order on close().
  - @param stream Output stream to write reversed content to.
- fn `def write(self, text: str) -> None` (L1135-1140)
  - @brief Accumulate text for later reversed output.
  - @param text {str} Text to buffer.
- fn `def flush(self) -> None` (L1142-1145)
  - @brief No-op flush for buffered mode.
- fn `def close(self) -> None` (L1147-1156)
  - @brief No-op flush for buffered mode.
  - @brief Write buffered content in reverse line order to the stream.

### fn `def _resolve_terminal_columns() -> int` `priv` (L1169-1170)
- @brief Resolve terminal column width for default non-wrapping rendering.
- @details Reads active terminal size using `shutil.get_terminal_size` and enforces
a minimum width of one printable column.
- @return {int} Terminal columns used for line truncation.
- @satisfies REQ-100

### fn `def _truncate_line_to_terminal_width(line: str, terminal_columns: int) -> str` `priv` (L1180-1205)
- @brief Truncate one rendered line to a visible terminal-width budget.
- @details Preserves ANSI escape sequences as zero-width tokens, truncates only
printable glyph columns, and preserves trailing newline semantics.
- @param line {str} Rendered output line with optional ANSI escape sequences.
- @param terminal_columns {int} Maximum number of visible printable columns.
- @return {str} Width-bounded line preserving ANSI tokens and newline suffix.
- @satisfies REQ-100

### fn `def _write_rendered_line(output_stream, line: str, terminal_columns: int | None,) -> None` `priv` (L1216-1224)
- @brief Write one rendered line with optional terminal-width truncation.
- @details Applies width truncation only when `terminal_columns` is provided;
otherwise writes the full input line.
- @param output_stream {IO[str]} Destination stream.
- @param line {str} Rendered output line.
- @param terminal_columns {Optional[int]} Width budget or `None` for wrapping.
- @return None.
- @satisfies REQ-100, REQ-104

### fn `def _process(refs: dict[str, list[str]], status: str, show_status: bool, pretty_fmt: str, argv: list[str], color: dict[str, str], hash_width: int, date_width: int, date_format: str, graph_margin_left: int, graph_margin_right: int, subvine_depth: int, style: int, reverse_order: bool, graph_symbol_tr, output_stream, branch_colors_now: list[str], branch_colors_ref: list[str], terminal_columns: int | None,) -> None` `priv` (L1278-1451)
- @brief Stream git log commits, render vine graph lines, and emit final output.
- @brief Execute `_process` graph-processing logic for Foresta rendering.
- @details Opens a `git log` pipe, iterates commits, executes vine_branch/vine_commit/vine_merge
rendering stages, and writes normalized lines to the configured output stream.
- @details Executes `_process` as deterministic commit-graph transformation/output logic.
- @param refs {Dict[str,List[str]]} SHA-to-reference mapping.
- @param status {str} Working-tree status token set.
- @param show_status {bool} Enables status markers in HEAD decorations.
- @param pretty_fmt {str} Git pretty-format expression.
- @param argv {List[str]} Additional passthrough arguments for `git log`.
- @param color {Dict[str,str]} ANSI color token map.
- @param hash_width {int} Width of hash output column.
- @param date_width {int} Width of date output column.
- @param date_format {str} Datetime format string for commit dates.
- @param graph_margin_left {int} Left graph margin width.
- @param graph_margin_right {int} Right graph margin width.
- @param subvine_depth {int} Maximum subvine lookahead depth.
- @param style {int} Active graph style identifier.
- @param reverse_order {bool} Enables reverse commit-output ordering.
- @param graph_symbol_tr {Callable[[str], str]} Graph symbol translator function.
- @param output_stream {IO[str]} Destination stream for rendered lines.
- @param branch_colors_now {List[str]} Mutable current branch-color state.
- @param branch_colors_ref {List[str]} Fixed branch-color palette.
- @param terminal_columns {Optional[int]} Visible-width budget; `None` disables truncation.
- @param refs Input parameter consumed by `_process`.
- @param status Input parameter consumed by `_process`.
- @param show_status Input parameter consumed by `_process`.
- @param pretty_fmt Input parameter consumed by `_process`.
- @param argv Input parameter consumed by `_process`.
- @param color Input parameter consumed by `_process`.
- @param hash_width Input parameter consumed by `_process`.
- @param date_width Input parameter consumed by `_process`.
- @param date_format Input parameter consumed by `_process`.
- @param graph_margin_left Input parameter consumed by `_process`.
- @param graph_margin_right Input parameter consumed by `_process`.
- @param subvine_depth Input parameter consumed by `_process`.
- @param style Input parameter consumed by `_process`.
- @param reverse_order Input parameter consumed by `_process`.
- @param graph_symbol_tr Input parameter consumed by `_process`.
- @param output_stream Input parameter consumed by `_process`.
- @param branch_colors_now Input parameter consumed by `_process`.
- @param branch_colors_ref Input parameter consumed by `_process`.
- @param terminal_columns Input parameter consumed by `_process`.
- @return None.
- @return Result emitted by `_process` according to command contract.
- @satisfies REQ-099, REQ-100, REQ-109

### fn `def _lines_iter()` `priv` (L1314-1316)
- @brief Yield streamed git-log lines from subprocess stdout.
- @details Wraps `proc.stdout` iteration to keep generator creation local to `_process`.
- @return {Iterator[str]} Iterator emitting raw log lines including trailing newlines.

### fn `def run(extra_args: list[str] | None = None) -> None` (L1459-1629)
- @brief Execute the tree visualization command.
- @details Parses command-line options, configures the visualization engine, and runs the main processing loop. Unrecognized options are passed through to git log.
- @param extra_args {Optional[List[str]]} CLI arguments from the dispatcher.
- @return None. Output written to stdout.
- @satisfies REQ-098, REQ-099, REQ-100, REQ-104, REQ-111

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`_maxof`|fn|priv|131-139|def _maxof(x: int, y: int) -> int|
|`_round_down2`|fn|priv|142-151|def _round_down2(i: int) -> int|
|`_str_expand`|fn|priv|154-164|def _str_expand(s: str, length: int) -> str|
|`_remove_trailing_blanks`|fn|priv|167-175|def _remove_trailing_blanks(vine: list) -> None|
|`_trgen`|fn|priv|193-213|def _trgen(sym_commit: str, sym_merge: str, sym_overpass:...|
|`translate`|fn|pub|205-211|def translate(s: str) -> str|
|`_git_command`|fn|priv|221-237|def _git_command(args: list[str], cwd: str | None = None)...|
|`_git_command_output_pipe`|fn|priv|245-254|def _git_command_output_pipe(args: list[str], cwd: str | ...|
|`_get_status`|fn|priv|262-333|def _get_status(repo_path: str, git_dir: str) -> str|
|`_get_next_pick`|fn|priv|341-355|def _get_next_pick(lines: list[str], start: int) -> str |...|
|`_get_refs`|fn|priv|364-446|def _get_refs(show_rebase: bool = True,) -> dict[str, lis...|
|`_vine_branch`|fn|priv|484-533|def _vine_branch(vine: list, rev: str, color: dict[str, s...|
|`_vine_commit`|fn|priv|536-583|def _vine_commit(vine: list, rev: str, parents: list[str]...|
|`_vine_merge`|fn|priv|620-760|def _vine_merge(vine: list, rev: str, next_sha: list[str ...|
|`_vis_commit`|fn|priv|768-779|def _vis_commit(s: str, f: str | None = None) -> str|
|`_vis_fan`|fn|priv|782-854|def _vis_fan(s: str, fan_type: str) -> str|
|`_overpass_replace`|fn|priv|818-819|def _overpass_replace(m)|
|`_vis_fan2L`|fn|priv|857-869|def _vis_fan2L(left: str) -> str|
|`_vis_fan2R`|fn|priv|872-885|def _vis_fan2R(right: str) -> str|
|`_vis_xfrm`|fn|priv|920-947|def _vis_xfrm(s: str, spc: bool, style: int, reverse_orde...|
|`_vis_post`|fn|priv|973-1039|def _vis_post(s: str, f: str | None, style: int, reverse_...|
|`_update_branch_colors`|fn|priv|1050-1082|def _update_branch_colors(s: str, branch_colors_now: list...|
|`_get_line_block`|fn|priv|1097-1112|def _get_line_block(lines_iter, buffer: list, max_count: ...|
|`_ReverseOutput`|class|priv|1120-1156|class _ReverseOutput|
|`_ReverseOutput.__init__`|fn|priv|1127-1133|def __init__(self, stream)|
|`_ReverseOutput.write`|fn|pub|1135-1140|def write(self, text: str) -> None|
|`_ReverseOutput.flush`|fn|pub|1142-1145|def flush(self) -> None|
|`_ReverseOutput.close`|fn|pub|1147-1156|def close(self) -> None|
|`_resolve_terminal_columns`|fn|priv|1169-1170|def _resolve_terminal_columns() -> int|
|`_truncate_line_to_terminal_width`|fn|priv|1180-1205|def _truncate_line_to_terminal_width(line: str, terminal_...|
|`_write_rendered_line`|fn|priv|1216-1224|def _write_rendered_line(output_stream, line: str, termin...|
|`_process`|fn|priv|1278-1451|def _process(refs: dict[str, list[str]], status: str, sho...|
|`_lines_iter`|fn|priv|1314-1316|def _lines_iter()|
|`run`|fn|pub|1459-1629|def run(extra_args: list[str] | None = None) -> None|


---

## Traceability Index (SRS -> Symbols)

| Requirement ID | Symbols |
|---|---|
| **CTN-002** | `src/git_alias/core.py:_find_windows_shell_script_path (L955)`, `src/git_alias/core.py:_resolve_windows_shell_command_prefix (L988)`, `src/git_alias/core.py:_validated_config_command_parts (L1008)` |
| **CTN-003** | `src/git_alias/core.py:GLOBAL_CONFIG_DIRECTORY (L40)` |
| **DES-001** | `src/git_alias/core.py:get_git_root (L821)` |
| **DES-002** | `src/git_alias/core.py:get_git_root (L821)` |
| **DES-006** | `src/git_alias/configuration.py:SCHEMA (L70)`, `src/git_alias/configuration.py:read_scope (L279)`, `src/git_alias/core.py (file)`, `src/git_alias/core.py:GLOBAL_CONFIG_DIRECTORY (L40)`, `src/git_alias/core.py:_apply_config_values (L893)` |
| **DES-007** | `src/git_alias/core.py (file)` |
| **DES-008** | `src/git_alias/core.py:get_git_root (L821)` |
| **DES-009** | `src/git_alias/configuration.py:render_values_tree (L781)`, `src/git_alias/core.py (file)` |
| **DES-010** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:SCHEMA (L70)` |
| **PRJ-001** | `src/git_alias/core.py:get_git_root (L821)` |
| **REQ-001** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:UV_TOOL_NAME (L49)`, `src/git_alias/core.py:PYPI_PROJECT_NAME (L57)`, `src/git_alias/core.py:UV_TOOL_UPGRADE_COMMAND (L96)`, `src/git_alias/core.py:UV_TOOL_UPGRADE_RESOLVER_OPTIONS (L121)`, `src/git_alias/core.py:_fetch_pypi_latest_version (L398)` |
| **REQ-002** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:UV_TOOL_NAME (L49)` |
| **REQ-008** | `src/git_alias/core.py (file)` |
| **REQ-014** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:write_scope (L302)`, `src/git_alias/configuration.py:execute (L1063)`, `src/git_alias/core.py (file)` |
| **REQ-015** | `src/git_alias/configuration.py:read_scope (L279)` |
| **REQ-016** | `src/git_alias/core.py (file)` |
| **REQ-017** | `src/git_alias/core.py (file)` |
| **REQ-018** | `src/git_alias/core.py (file)` |
| **REQ-019** | `src/git_alias/core.py (file)` |
| **REQ-020** | `src/git_alias/core.py (file)` |
| **REQ-021** | `src/git_alias/core.py (file)` |
| **REQ-022** | `src/git_alias/core.py (file)` |
| **REQ-025** | `src/git_alias/core.py (file)` |
| **REQ-026** | `src/git_alias/core.py (file)` |
| **REQ-030** | `src/git_alias/core.py (file)` |
| **REQ-031** | `src/git_alias/core.py:get_git_root (L821)` |
| **REQ-037** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:get_git_root (L821)` |
| **REQ-038** | `src/git_alias/core.py (file)` |
| **REQ-040** | `src/git_alias/core.py (file)` |
| **REQ-041** | `src/git_alias/core.py (file)` |
| **REQ-043** | `src/git_alias/core.py (file)` |
| **REQ-044** | `src/git_alias/core.py (file)` |
| **REQ-045** | `src/git_alias/core.py (file)` |
| **REQ-046** | `src/git_alias/core.py (file)` |
| **REQ-047** | `src/git_alias/core.py (file)` |
| **REQ-048** | `src/git_alias/core.py (file)` |
| **REQ-049** | `src/git_alias/core.py (file)` |
| **REQ-068** | `src/git_alias/core.py (file)` |
| **REQ-069** | `src/git_alias/core.py (file)` |
| **REQ-070** | `src/git_alias/core.py (file)` |
| **REQ-072** | `src/git_alias/core.py (file)` |
| **REQ-074** | `src/git_alias/core.py (file)` |
| **REQ-075** | `src/git_alias/core.py (file)` |
| **REQ-077** | `src/git_alias/core.py (file)` |
| **REQ-078** | `src/git_alias/core.py (file)` |
| **REQ-079** | `src/git_alias/core.py (file)` |
| **REQ-080** | `src/git_alias/core.py (file)` |
| **REQ-081** | `src/git_alias/core.py (file)` |
| **REQ-082** | `src/git_alias/core.py (file)` |
| **REQ-083** | `src/git_alias/core.py (file)` |
| **REQ-084** | `src/git_alias/core.py (file)` |
| **REQ-085** | `src/git_alias/core.py (file)` |
| **REQ-086** | `src/git_alias/core.py (file)` |
| **REQ-087** | `src/git_alias/core.py (file)` |
| **REQ-088** | `src/git_alias/core.py (file)` |
| **REQ-089** | `src/git_alias/core.py (file)` |
| **REQ-090** | `src/git_alias/core.py (file)` |
| **REQ-091** | `src/git_alias/core.py (file)` |
| **REQ-092** | `src/git_alias/core.py (file)` |
| **REQ-093** | `src/git_alias/core.py (file)` |
| **REQ-094** | `src/git_alias/core.py (file)` |
| **REQ-095** | `src/git_alias/core.py (file)` |
| **REQ-096** | `src/git_alias/core.py (file)` |
| **REQ-097** | `src/git_alias/configuration.py:read_scope (L279)`, `src/git_alias/configuration.py:write_scope (L302)`, `src/git_alias/configuration.py:print_raw (L958)`, `src/git_alias/core.py:_apply_config_values (L893)` |
| **REQ-098** | `src/git_alias/core.py (file)`, `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:run (L1459)` |
| **REQ-099** | `src/git_alias/core.py (file)`, `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_process (L1278)`, `src/git_alias/forest.py:run (L1459)` |
| **REQ-100** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_resolve_terminal_columns (L1169)`, `src/git_alias/forest.py:_truncate_line_to_terminal_width (L1180)`, `src/git_alias/forest.py:_write_rendered_line (L1216)`, `src/git_alias/forest.py:_process (L1278)`, `src/git_alias/forest.py:run (L1459)` |
| **REQ-101** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_vis_xfrm (L920)` |
| **REQ-102** | `src/git_alias/forest.py (file)` |
| **REQ-103** | `src/git_alias/forest.py (file)` |
| **REQ-104** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_write_rendered_line (L1216)`, `src/git_alias/forest.py:run (L1459)` |
| **REQ-105** | `src/git_alias/forest.py (file)` |
| **REQ-106** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_get_status (L262)` |
| **REQ-107** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_get_status (L262)` |
| **REQ-108** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_get_refs (L364)` |
| **REQ-109** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_vine_branch (L484)`, `src/git_alias/forest.py:_vine_commit (L536)`, `src/git_alias/forest.py:_vine_merge (L620)`, `src/git_alias/forest.py:_process (L1278)` |
| **REQ-110** | `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:_update_branch_colors (L1050)` |
| **REQ-111** | `src/git_alias/core.py (file)`, `src/git_alias/forest.py (file)`, `src/git_alias/forest.py:run (L1459)` |
| **REQ-115** | `src/git_alias/core.py (file)` |
| **REQ-116** | `src/git_alias/core.py (file)` |
| **REQ-117** | `src/git_alias/core.py (file)` |
| **REQ-119** | `src/git_alias/core.py (file)` |
| **REQ-120** | `src/git_alias/core.py (file)` |
| **REQ-121** | `src/git_alias/core.py (file)` |
| **REQ-122** | `src/git_alias/core.py (file)` |
| **REQ-123** | `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-124** | `src/git_alias/core.py:PYPI_PROJECT_NAME (L57)`, `src/git_alias/core.py:PYPI_LATEST_VERSION_API (L63)`, `src/git_alias/core.py:_resolve_release_api_url (L379)`, `src/git_alias/core.py:_fetch_pypi_latest_version (L398)`, `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-126** | `src/git_alias/core.py:_write_version_check_state (L444)`, `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-127** | `src/git_alias/core.py:check_for_newer_version (L508)`, `src/git_alias/core.py:_fetch_github_latest_release_tag (L759)` |
| **REQ-129** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-130** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:_write_version_check_error_state (L482)`, `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-131** | `src/git_alias/core.py:_write_version_check_state (L444)`, `src/git_alias/core.py:_write_version_check_error_state (L482)`, `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-132** | `src/git_alias/core.py (file)` |
| **REQ-133** | `src/git_alias/core.py (file)` |
| **REQ-134** | `src/git_alias/core.py (file)` |
| **REQ-135** | `src/git_alias/core.py (file)` |
| **REQ-136** | `src/git_alias/core.py:UV_TOOL_NAME (L49)`, `src/git_alias/core.py:_write_version_check_state (L444)` |
| **REQ-137** | `src/git_alias/core.py:_write_version_check_state (L444)`, `src/git_alias/core.py:_write_version_check_error_state (L482)`, `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-138** | `src/git_alias/core.py (file)` |
| **REQ-139** | `src/git_alias/core.py (file)` |
| **REQ-140** | `src/git_alias/core.py (file)` |
| **REQ-141** | `src/git_alias/core.py (file)` |
| **REQ-142** | `src/git_alias/core.py (file)` |
| **REQ-143** | `src/git_alias/core.py (file)` |
| **REQ-144** | `src/git_alias/core.py (file)` |
| **REQ-145** | `src/git_alias/core.py (file)` |
| **REQ-146** | `src/git_alias/core.py (file)` |
| **REQ-147** | `src/git_alias/core.py (file)` |
| **REQ-148** | `src/git_alias/core.py (file)` |
| **REQ-149** | `src/git_alias/core.py (file)` |
| **REQ-150** | `src/git_alias/core.py (file)` |
| **REQ-151** | `src/git_alias/core.py (file)` |
| **REQ-152** | `src/git_alias/core.py (file)` |
| **REQ-153** | `src/git_alias/core.py (file)` |
| **REQ-154** | `src/git_alias/core.py (file)` |
| **REQ-155** | `src/git_alias/core.py (file)` |
| **REQ-156** | `src/git_alias/core.py:_parse_config_command_parts (L935)`, `src/git_alias/core.py:_editor_base_command (L1066)`, `src/git_alias/core.py:_config_command_parts (L1092)` |
| **REQ-157** | `src/git_alias/core.py:_validated_config_command_parts (L1008)`, `src/git_alias/core.py:_editor_base_command (L1066)`, `src/git_alias/core.py:_config_command_parts (L1092)` |
| **REQ-158** | `src/git_alias/core.py:run_editor_command (L1078)` |
| **REQ-159** | `src/git_alias/core.py:_parse_config_command_parts (L935)`, `src/git_alias/core.py:_validated_config_command_parts (L1008)`, `src/git_alias/core.py:_editor_base_command (L1066)`, `src/git_alias/core.py:run_editor_command (L1078)`, `src/git_alias/core.py:_config_command_parts (L1092)` |
| **REQ-160** | `src/git_alias/core.py (file)` |
| **REQ-161** | `src/git_alias/core.py (file)` |
| **REQ-162** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:_load_config_rules (L263)` |
| **REQ-163** | `src/git_alias/core.py (file)` |
| **REQ-164** | `src/git_alias/core.py (file)` |
| **REQ-166** | `src/git_alias/core.py (file)` |
| **REQ-167** | `src/git_alias/core.py (file)` |
| **REQ-168** | `src/git_alias/core.py (file)` |
| **REQ-169** | `src/git_alias/core.py (file)` |
| **REQ-170** | `src/git_alias/core.py (file)` |
| **REQ-171** | `src/git_alias/core.py (file)` |
| **REQ-172** | `src/git_alias/core.py (file)` |
| **REQ-173** | `src/git_alias/core.py (file)` |
| **REQ-174** | `src/git_alias/core.py (file)` |
| **REQ-176** | `src/git_alias/core.py (file)` |
| **REQ-177** | `src/git_alias/core.py (file)` |
| **REQ-178** | `src/git_alias/core.py (file)` |
| **REQ-179** | `src/git_alias/core.py (file)` |
| **REQ-180** | `src/git_alias/core.py (file)` |
| **REQ-181** | `src/git_alias/core.py (file)` |
| **REQ-182** | `src/git_alias/core.py (file)` |
| **REQ-183** | `src/git_alias/core.py (file)` |
| **REQ-184** | `src/git_alias/core.py (file)` |
| **REQ-185** | `src/git_alias/core.py (file)` |
| **REQ-186** | `src/git_alias/configuration.py:SCHEMA (L70)`, `src/git_alias/core.py:GLOBAL_CONFIG_DIRECTORY (L40)`, `src/git_alias/core.py:GLOBAL_CONFIG_KEYS (L218)`, `src/git_alias/core.py:_environment_config_command_parts (L1047)` |
| **REQ-187** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:_is_graphical_environment (L1029)`, `src/git_alias/core.py:_environment_config_command_parts (L1047)`, `src/git_alias/core.py:_editor_base_command (L1066)`, `src/git_alias/core.py:_config_command_parts (L1092)` |
| **REQ-188** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:_apply_config_values (L893)`, `src/git_alias/core.py:_environment_config_command_parts (L1047)` |
| **REQ-189** | `src/git_alias/core.py (file)` |
| **REQ-190** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:_apply_config_values (L893)` |
| **REQ-191** | `src/git_alias/configuration.py:SCHEMA (L70)`, `src/git_alias/core.py:DEFAULT_GP_COMMAND (L189)`, `src/git_alias/core.py:DEFAULT_GR_COMMAND (L194)`, `src/git_alias/core.py:DEFAULT_CONFIG (L205)` |
| **REQ-192** | `src/git_alias/configuration.py:SCHEMA (L70)`, `src/git_alias/core.py (file)`, `src/git_alias/core.py:DEFAULT_CONFIG (L205)`, `src/git_alias/core.py:GLOBAL_CONFIG_KEYS (L218)` |
| **REQ-199** | `src/git_alias/core.py:PYPI_PROJECT_NAME (L57)`, `src/git_alias/core.py:PYPI_LATEST_VERSION_API (L63)`, `src/git_alias/core.py:GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py:UV_TOOL_UPGRADE_COMMAND (L96)`, `src/git_alias/core.py:_fetch_pypi_latest_version (L398)`, `src/git_alias/core.py:check_for_newer_version (L508)` |
| **REQ-200** | `src/git_alias/core.py (file)` |
| **REQ-201** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:GITHUB_REPOSITORY (L69)`, `src/git_alias/core.py:GITHUB_UPGRADE_SOURCE (L87)`, `src/git_alias/core.py:_build_github_upgrade_command (L643)` |
| **REQ-202** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:GITHUB_REPOSITORY (L69)`, `src/git_alias/core.py:GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py:_fetch_github_latest_version (L787)` |
| **REQ-203** | `src/git_alias/core.py (file)` |
| **REQ-204** | `src/git_alias/core.py:GITHUB_REPOSITORY (L69)`, `src/git_alias/core.py:GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py:_fetch_github_latest_version (L787)` |
| **REQ-207** | `src/git_alias/configuration.py:validate (L215)`, `src/git_alias/core.py:_load_config_rules (L263)` |
| **REQ-208** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py:_fetch_github_release_tag_with_reason (L711)`, `src/git_alias/core.py:_fetch_github_latest_release_tag (L759)` |
| **REQ-209** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:GITHUB_UPGRADE_SOURCE (L87)`, `src/git_alias/core.py:_build_github_upgrade_command (L643)` |
| **REQ-210** | `src/git_alias/core.py (file)` |
| **REQ-230** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:_fetch_github_latest_version (L787)` |
| **REQ-231** | `src/git_alias/core.py:_github_failure_reason (L672)`, `src/git_alias/core.py:_fetch_github_release_tag_with_reason (L711)`, `src/git_alias/core.py:_fetch_github_latest_release_tag (L759)`, `src/git_alias/core.py:_fetch_github_latest_version (L787)` |
| **REQ-232** | `src/git_alias/core.py (file)` |
| **REQ-233** | `src/git_alias/core.py (file)` |
| **REQ-234** | `src/git_alias/core.py (file)` |
| **REQ-235** | `src/git_alias/core.py (file)` |
| **REQ-236** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:UV_TOOL_UPGRADE_COMMAND (L96)`, `src/git_alias/core.py:UV_TOOL_FORCE_UPGRADE_OPTIONS (L130)` |
| **REQ-237** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:UV_TOOL_FORCE_UPGRADE_OPTIONS (L130)`, `src/git_alias/core.py:_build_github_upgrade_command (L643)` |
| **REQ-238** | `src/git_alias/core.py (file)` |
| **REQ-241** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:VERSION_REPORT_LABEL_WIDTH (L160)`, `src/git_alias/core.py:_format_version_report_line (L334)` |
| **REQ-242** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:Parameter (L22)`, `src/git_alias/configuration.py:SCHEMA (L70)`, `src/git_alias/configuration.py:defaults (L177)`, `src/git_alias/core.py:DEFAULT_CONFIG (L205)`, `src/git_alias/core.py:GLOBAL_CONFIG_KEYS (L218)`, `src/git_alias/core.py:_apply_config_values (L893)` |
| **REQ-243** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:COMMAND_HELP (L131)`, `src/git_alias/configuration.py:execute (L1063)`, `src/git_alias/core.py (file)` |
| **REQ-244** | `src/git_alias/configuration.py:INPUT_HELP (L142)`, `src/git_alias/configuration.py:resolve_path (L189)`, `src/git_alias/configuration.py:descend (L330)` |
| **REQ-245** | `src/git_alias/configuration.py:validate (L215)`, `src/git_alias/configuration.py:parse_value (L260)`, `src/git_alias/configuration.py:change_scope (L347)`, `src/git_alias/configuration.py:_assign_confirmation (L978)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-246** | `src/git_alias/configuration.py:defaults (L177)`, `src/git_alias/configuration.py:descend (L330)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-247** | `src/git_alias/configuration.py:INPUT_HELP (L142)`, `src/git_alias/configuration.py:change_scope (L347)`, `src/git_alias/configuration.py:_unset_confirmation (L1026)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-248** | `src/git_alias/configuration.py:resolve_path (L189)`, `src/git_alias/configuration.py:validate (L215)`, `src/git_alias/configuration.py:parse_value (L260)`, `src/git_alias/configuration.py:read_scope (L279)`, `src/git_alias/configuration.py:descend (L330)`, `src/git_alias/configuration.py:change_scope (L347)`, `src/git_alias/configuration.py:execute (L1063)`, `src/git_alias/core.py (file)` |
| **REQ-249** | `src/git_alias/configuration.py:print_raw (L958)` |
| **REQ-250** | `src/git_alias/configuration.py:_scalar_text (L491)`, `src/git_alias/configuration.py:table (L533)`, `src/git_alias/configuration.py:_values_array (L674)`, `src/git_alias/configuration.py:_values_map (L709)`, `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)`, `src/git_alias/configuration.py:execute (L1063)`, `src/git_alias/core.py (file)` |
| **REQ-251** | `src/git_alias/configuration.py:Parameter (L22)`, `src/git_alias/configuration.py:TYPE_LABELS (L126)`, `src/git_alias/configuration.py:table (L533)`, `src/git_alias/configuration.py:_type_label (L563)`, `src/git_alias/configuration.py:_params_node (L817)`, `src/git_alias/configuration.py:_params_array (L888)`, `src/git_alias/configuration.py:render_params_tree (L934)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-252** | `src/git_alias/configuration.py:COMMAND_HELP (L131)`, `src/git_alias/configuration.py:INPUT_HELP (L142)`, `src/git_alias/configuration.py:parse_value (L260)`, `src/git_alias/configuration.py:_command_arg (L595)` |
| **REQ-253** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:write_scope (L302)`, `src/git_alias/configuration.py:execute (L1063)`, `src/git_alias/core.py (file)`, `src/git_alias/core.py:DEFAULT_CONFIG (L205)` |
| **REQ-254** | `src/git_alias/configuration.py:write_scope (L302)` |
| **REQ-255** | `src/git_alias/core.py (file)`, `src/git_alias/core.py:get_git_root (L821)` |
| **REQ-257** | `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)` |
| **REQ-258** | `src/git_alias/configuration.py:_default_note (L510)`, `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)` |
| **REQ-259** | `src/git_alias/configuration.py:table (L533)`, `src/git_alias/configuration.py:_values_map (L709)`, `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)` |
| **REQ-260** | `src/git_alias/configuration.py:table (L533)`, `src/git_alias/configuration.py:_values_array (L674)`, `src/git_alias/configuration.py:render_values_tree (L781)` |
| **REQ-261** | `src/git_alias/configuration.py:table (L533)`, `src/git_alias/configuration.py:_values_array (L674)`, `src/git_alias/configuration.py:render_values_tree (L781)` |
| **REQ-262** | `src/git_alias/configuration.py:_values_array (L674)`, `src/git_alias/configuration.py:_values_map (L709)`, `src/git_alias/configuration.py:render_values_tree (L781)` |
| **REQ-263** | `src/git_alias/configuration.py:_params_type_label (L573)`, `src/git_alias/configuration.py:_command_arg (L595)`, `src/git_alias/configuration.py:_params_node (L817)`, `src/git_alias/configuration.py:render_params_tree (L934)` |
| **REQ-264** | `src/git_alias/configuration.py:table (L533)`, `src/git_alias/configuration.py:_command_arg (L595)`, `src/git_alias/configuration.py:_params_node (L817)`, `src/git_alias/configuration.py:_params_array (L888)`, `src/git_alias/configuration.py:render_params_tree (L934)` |
| **REQ-265** | `src/git_alias/configuration.py:_mutate_array (L415)`, `src/git_alias/configuration.py:_split_set_target (L458)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-266** | `src/git_alias/configuration.py:_mutate_array (L415)`, `src/git_alias/configuration.py:_split_set_target (L458)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-267** | `src/git_alias/configuration.py:resolve_path (L189)`, `src/git_alias/configuration.py:_assign_confirmation (L978)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-268** | `src/git_alias/configuration.py:resolve_path (L189)`, `src/git_alias/configuration.py:descend (L330)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-269** | `src/git_alias/configuration.py:change_scope (L347)`, `src/git_alias/configuration.py:_unset_confirmation (L1026)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-270** | `src/git_alias/configuration.py:change_scope (L347)`, `src/git_alias/configuration.py:_array_index (L389)` |
| **REQ-271** | `src/git_alias/configuration.py:_assign_confirmation (L978)`, `src/git_alias/configuration.py:_overwrite_confirmation (L1008)`, `src/git_alias/configuration.py:_unset_confirmation (L1026)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-272** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:write_scope (L302)`, `src/git_alias/configuration.py:_bootstrap_global (L476)`, `src/git_alias/configuration.py:execute (L1063)` |
| **REQ-274** | `src/git_alias/configuration.py:_scalar_text (L491)`, `src/git_alias/configuration.py:print_raw (L958)` |
| **REQ-275** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:_tree_prefix (L635)`, `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)`, `src/git_alias/configuration.py:_params_node (L817)`, `src/git_alias/configuration.py:render_params_tree (L934)` |
| **REQ-276** | `src/git_alias/configuration.py:_tree_prefix (L635)`, `src/git_alias/configuration.py:_append_metadata (L652)`, `src/git_alias/configuration.py:_values_array (L674)`, `src/git_alias/configuration.py:_values_map (L709)`, `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)`, `src/git_alias/configuration.py:_params_node (L817)` |
| **REQ-277** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:_append_metadata (L652)`, `src/git_alias/configuration.py:_params_node (L817)`, `src/git_alias/configuration.py:_params_array (L888)`, `src/git_alias/configuration.py:render_params_tree (L934)` |
| **REQ-278** | `src/git_alias/configuration.py:_values_array (L674)`, `src/git_alias/configuration.py:_values_map (L709)`, `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)`, `src/git_alias/configuration.py:_params_node (L817)`, `src/git_alias/configuration.py:_params_array (L888)`, `src/git_alias/configuration.py:render_params_tree (L934)` |
| **REQ-279** | `src/git_alias/configuration.py (file)`, `src/git_alias/configuration.py:_values_node (L734)`, `src/git_alias/configuration.py:render_values_tree (L781)`, `src/git_alias/configuration.py:_params_node (L817)`, `src/git_alias/configuration.py:render_params_tree (L934)` |
| **REQ-318** | `src/git_alias/core.py (file)` |
| **REQ-319** | `src/git_alias/core.py (file)` |
| **REQ-320** | `src/git_alias/core.py (file)` |
| **REQ-322** | `src/git_alias/core.py (file)` |
| **REQ-328** | `src/git_alias/core.py (file)` |
| **REQ-329** | `src/git_alias/core.py (file)` |
| **REQ-330** | `src/git_alias/core.py (file)` |
| **REQ-331** | `src/git_alias/core.py (file)` |
| **REQ-332** | `src/git_alias/core.py (file)` |
| **REQ-333** | `src/git_alias/core.py (file)` |
| **REQ-334** | `src/git_alias/core.py (file)` |
| **REQ-335** | `src/git_alias/core.py (file)` |
| **REQ-336** | `src/git_alias/core.py (file)` |
| **REQ-337** | `src/git_alias/core.py (file)` |
| **REQ-338** | `src/git_alias/core.py (file)` |
| **REQ-339** | `src/git_alias/core.py (file)` |
| **REQ-340** | `src/git_alias/core.py (file)` |
| **REQ-341** | `src/git_alias/core.py (file)` |
| **REQ-343** | `src/git_alias/core.py (file)` |
| **REQ-344** | `src/git_alias/configuration.py:table (L533)` |
| **REQ-345** | `src/git_alias/configuration.py:table (L533)` |
| **REQ-346** | `src/git_alias/configuration.py:table (L533)` |

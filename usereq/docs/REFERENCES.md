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

## `src/git_alias/__init__.py` (Python, 13L, 0 symbols)
> Imports: `.core import main`

## `src/git_alias/__main__.py` (Python, 11L, 0 symbols)
> Imports: `sys`, `.core import main`

## `src/git_alias/configuration.py` (Python, 1139L, 42 symbols)
> Imports: `copy`, `json`, `os`, `re`, `sys`, `tempfile`, `dataclasses import dataclass, field`, `pathlib import Path`, `typing import Any`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`Parameter`|class|pub|22-51|Describe one configurable field or container.|REQ-242, REQ-251|
|`RULE`|var|pub|54|Version-rule element schema with canonical object fields.||
|`SCHEMA`|var|pub|70|Canonical ordered schema for every persisted configuration field.|DES-006, DES-010, REQ-186, REQ-191, REQ-192, REQ-242|
|`TYPE_LABELS`|var|pub|126|Display labels for schema types used by parameter discovery output.|REQ-251|
|`COMMAND_HELP`|var|pub|131|Management command syntax and descriptions used by both help paths.|REQ-243, REQ-252|
|`defaults`|fn|pub|177-188|Shared input instructions appended to configuration command help.|REQ-244, REQ-247, REQ-252, REQ-242, REQ-246|
|`resolve_path`|fn|pub|189-214|Resolve a colon path against the schema without filesystem I/O.|REQ-244, REQ-248, REQ-267, REQ-268|
|`validate`|fn|pub|215-259|Validate and copy a canonical JSON value.|REQ-207, REQ-245, REQ-248|
|`parse_value`|fn|pub|260-278|Decode one CLI value using the selected field type.|REQ-245, REQ-248, REQ-252|
|`read_scope`|fn|pub|279-301|Read one scope without creating files or inserting defaults.|DES-006, REQ-015, REQ-097, REQ-248|
|`write_scope`|fn|pub|302-329|Atomically replace one validated configuration file.|REQ-014, REQ-097, REQ-253, REQ-254, REQ-272|
|`descend`|fn|pub|330-346|Traverse existing JSON fields, indices, and map keys.|REQ-244, REQ-246, REQ-248, REQ-268|
|`change_scope`|fn|pub|347-388|Compute a validated scope replacement without writing.|REQ-245, REQ-247, REQ-248, REQ-269, REQ-270|
|`_array_index`|fn|priv|389-414|Resolve one array index token with a strict bounds check.|REQ-270|
|`_mutate_array`|fn|priv|415-457|Append or insert one validated item into an array parameter.|REQ-265, REQ-266|
|`_split_set_target`|fn|priv|458-475|Split reserved append and insert tokens off a --set path.|REQ-265, REQ-266|
|`_bootstrap_global`|fn|priv|476-490|Create the global configuration file with defaults when missing.|REQ-272|
|`_scalar_text`|fn|priv|491-509|Render one value as JSON-style display text.|REQ-250, REQ-274|
|`_default_note`|fn|priv|510-523|Build the default or custom annotation for one value.|REQ-258|
|`_is_section`|fn|priv|524-532|Report whether a schema node renders as a named section.||
|`table`|fn|pub|533-562|Render a rectangular box-drawing table with rounded borders.|REQ-250, REQ-251, REQ-259, REQ-260, REQ-261, REQ-264, REQ-344, REQ-345, REQ-346|
|`_type_label`|fn|priv|563-572|Resolve the flat discovery label for one schema node.|REQ-251|
|`_params_type_label`|fn|priv|573-594|Resolve the constrained type label used by --info headers.|REQ-263|
|`_command_arg`|fn|priv|595-613|Render one example value as a shell-safe command argument.|REQ-252, REQ-263, REQ-264|
|`TREE_INDENT`|var|pub|618|Fixed four-character indentation unit of one tree depth level.|REQ-275|
|`TREE_CONTINUATION`|var|pub|624|Continuation prefix rendered below a non-last tree node.|REQ-275|
|`TREE_BRANCH`|var|pub|628|Connector prefix of a tree node followed by siblings.|REQ-277, REQ-279|
|`TREE_LAST_BRANCH`|var|pub|632|Connector prefix of the last tree node among its siblings.|REQ-277, REQ-279|
|`_tree_prefix`|fn|priv|635-651|Resolve the branch and child prefixes of one tree node.|REQ-275, REQ-276|
|`_append_metadata`|fn|priv|652-673|Append parameter metadata as fixed-depth tree children.|REQ-276, REQ-277|
|`_values_array`|fn|priv|674-708|Append the --print rendering of one array parameter.|REQ-250, REQ-260, REQ-261, REQ-262, REQ-276, REQ-278|
|`_values_map`|fn|priv|709-733|Append the --print rendering of one dynamic map parameter.|REQ-250, REQ-259, REQ-262, REQ-276, REQ-278|
|`_values_node`|fn|priv|734-780|Append the --print rendering of one configuration node.|REQ-250, REQ-257, REQ-258, REQ-259, REQ-275, REQ-276, REQ-278, REQ-279|
|`render_values_tree`|fn|pub|781-816|Render the effective configuration as an annotated box tree.|DES-009, REQ-250, REQ-257, REQ-258, REQ-259, REQ-260, REQ-261, REQ-262, REQ-275, REQ-276, REQ-278, REQ-279|
|`_params_node`|fn|priv|817-887|Append the --info documentation rendering of one node.|REQ-251, REQ-263, REQ-264, REQ-275, REQ-276, REQ-277, REQ-278, REQ-279|
|`_params_array`|fn|priv|888-933|Append the --info documentation of one array parameter.|REQ-251, REQ-264, REQ-277, REQ-278|
|`render_params_tree`|fn|pub|934-957|Render the schema-derived `--info` parameter documentation tree.|REQ-251, REQ-263, REQ-264, REQ-275, REQ-277, REQ-278, REQ-279|
|`print_raw`|fn|pub|958-977|Emit exact stored bytes with identification on stderr only.|REQ-097, REQ-249, REQ-274|
|`_assign_confirmation`|fn|priv|978-1007|Build the English confirmation line for one --set mutation.|REQ-245, REQ-267, REQ-271|
|`_overwrite_confirmation`|fn|priv|1008-1025|Build the confirmation for a whole array or map overwrite.|REQ-271|
|`_unset_confirmation`|fn|priv|1026-1062|Build the English confirmation line for one --unset mutation.|REQ-247, REQ-269, REQ-271|
|`execute`|fn|pub|1063-1139|Execute one standalone configuration command.|REQ-014, REQ-243, REQ-245, REQ-246, REQ-247, REQ-248, REQ-250, REQ-251, REQ-253, REQ-265, REQ-266, REQ-267, REQ-268, REQ-269, REQ-271, REQ-272|

## `src/git_alias/core.py` (Python, 6405L, 307 symbols)
> Imports: `argparse`, `importlib`, `json`, `os`, `re`, `shlex`, `shutil`, `subprocess`, `sys`, `collections import defaultdict`, `dataclasses import dataclass`, `datetime import datetime`, `pathlib import Path`, `typing import Any`, `urllib.error import HTTPError, URLError`, `urllib.parse import urlparse`, `urllib.request import Request, urlopen`, `git_alias import configuration`, `git_alias import forest`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`CONFIG_FILENAME`|var|pub|34|Repository-local configuration filename resolved from repository root.|DES-006, DES-009, REQ-014, REQ-017|
|`GLOBAL_CONFIG_DIRECTORY`|var|pub|40|Global configuration directory under `$HOME`.|CTN-003, DES-006, REQ-186|
|`GLOBAL_CONFIG_FILENAME`|var|pub|42|Constant `GLOBAL_CONFIG_FILENAME` used by CLI runtime paths and policies.||
|`UV_TOOL_NAME`|var|pub|49|Astral uv tool and distribution name for self-management flows.|REQ-001, REQ-002, REQ-136|
|`PYPI_PROJECT_NAME`|var|pub|57|PyPI project name sourcing update checks and self-upgrade installs.|REQ-001, REQ-124, REQ-199|
|`PYPI_LATEST_VERSION_API`|var|pub|63|PyPI JSON API endpoint resolving the latest published version.|REQ-124, REQ-199|
|`GITHUB_REPOSITORY`|var|pub|69|Upstream GitHub repository hosting intermediate and test releases.|REQ-201, REQ-202, REQ-204|
|`GITHUB_LATEST_RELEASE_API`|var|pub|78|GitHub latest-release API endpoint for version reporting and upgrade tag resolution.|REQ-202, REQ-204, REQ-208, REQ-199|
|`GITHUB_UPGRADE_SOURCE`|var|pub|87|Git source specifier base for GitHub-sourced self-upgrades.|REQ-201, REQ-209|
|`UV_TOOL_UPGRADE_COMMAND`|var|pub|96|Self-upgrade command installing the latest PyPI release.|REQ-001, REQ-199, REQ-236|
|`UV_TOOL_UPGRADE_RESOLVER_OPTIONS`|var|pub|121|Resolver options forcing uv to install the latest PyPI release.|REQ-001|
|`UV_TOOL_FORCE_UPGRADE_OPTIONS`|var|pub|130|Forcing options appended to `uv tool install` for forced self-upgrades.|REQ-236, REQ-237|
|`UV_TOOL_UNINSTALL_COMMAND`|var|pub|132|Constant `UV_TOOL_UNINSTALL_COMMAND` used by CLI runtime paths and policies.||
|`VERSION_CHECK_CACHE_FILE`|var|pub|135|Constant `VERSION_CHECK_CACHE_FILE` used by CLI runtime paths and policies.||
|`VERSION_CHECK_IDLE_DELAY_SECONDS`|var|pub|142|Constant `VERSION_CHECK_IDLE_DELAY_SECONDS` used by CLI runtime paths and policies.||
|`VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS`|var|pub|144|Constant `VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS` used by CLI runtime paths and policies.||
|`VERSION_CHECK_TIMEOUT_SECONDS`|var|pub|146|Constant `VERSION_CHECK_TIMEOUT_SECONDS` used by CLI runtime paths and policies.||
|`VERSION_AVAILABLE_COLOR`|var|pub|148|Constant `VERSION_AVAILABLE_COLOR` used by CLI runtime paths and policies.||
|`VERSION_ERROR_COLOR`|var|pub|150|Constant `VERSION_ERROR_COLOR` used by CLI runtime paths and policies.||
|`ANSI_COLOR_RESET`|var|pub|152|Constant `ANSI_COLOR_RESET` used by CLI runtime paths and policies.||
|`VERSION_REPORT_LABEL_WIDTH`|var|pub|160|Label field width aligning the `--ver`/`--version` report colon separator.|REQ-241|
|`DEFAULT_VER_RULES`|var|pub|164|Constant `DEFAULT_VER_RULES` used by CLI runtime paths and policies.||
|`VERSION_CLEANUP_REGEXES`|var|pub|171|Constant `VERSION_CLEANUP_REGEXES` used by CLI runtime paths and policies.||
|`VERSION_CLEANUP_PATTERNS`|var|pub|182|Constant `VERSION_CLEANUP_PATTERNS` used by CLI runtime paths and policies.||
|`ANSI_ESCAPE_RE`|var|pub|183|||
|`DEFAULT_GP_COMMAND`|var|pub|189|Constant `DEFAULT_GP_COMMAND` used by CLI runtime paths and policies.|REQ-191|
|`DEFAULT_GR_COMMAND`|var|pub|194|Constant `DEFAULT_GR_COMMAND` used by CLI runtime paths and policies.|REQ-191|
|`GIT_DIFFTOOL_COMMAND`|var|pub|199|Constant `GIT_DIFFTOOL_COMMAND` used by CLI runtime paths and policies.||
|`VIBE_YOLO_COMMAND`|var|pub|205|Base argv launching the Mistral Vibe CLI in YOLO mode for alias `vibe`.|REQ-361|
|`DEFAULT_CONFIG`|var|pub|211|Constant `DEFAULT_CONFIG` used by CLI runtime paths and policies.|REQ-191, REQ-192, REQ-242, REQ-253|
|`CONFIG`|var|pub|215|Constant `CONFIG` used by CLI runtime paths and policies.||
|`BRANCH_KEYS`|var|pub|218|Constant `BRANCH_KEYS` used by CLI runtime paths and policies.||
|`LOCAL_CONFIG_KEYS`|var|pub|220|Constant `LOCAL_CONFIG_KEYS` used by CLI runtime paths and policies.||
|`GLOBAL_CONFIG_KEYS`|var|pub|224|Constant `GLOBAL_CONFIG_KEYS` used by CLI runtime paths and policies.|REQ-186, REQ-192, REQ-242|
|`MANAGEMENT_HELP`|var|pub|227|Constant `MANAGEMENT_HELP` used by CLI runtime paths and policies.||
|`get_config_value`|fn|pub|240-243|Execute `get_config_value` runtime logic for Git-Alias CLI.||
|`get_branch`|fn|pub|248-253|Execute `get_branch` runtime logic for Git-Alias CLI.||
|`get_editor`|fn|pub|257-260|Execute `get_editor` runtime logic for Git-Alias CLI.||
|`_load_config_rules`|fn|priv|269-294|Load rule pairs from the active configuration for a rule-bearing config key.|REQ-162, REQ-207|
|`get_version_rules`|fn|pub|298-301|Execute `get_version_rules` runtime logic for Git-Alias CLI.||
|`get_cli_version`|fn|pub|305-316|Execute `get_cli_version` runtime logic for Git-Alias CLI.||
|`_normalize_semver_text`|fn|priv|321-327|Execute `_normalize_semver_text` runtime logic for Git-Alias CLI.||
|`_format_version_report_line`|fn|priv|340-343|Format one `--ver`/`--version` report line with an aligned label column.|REQ-241|
|`_print_update_available_warning`|fn|priv|352-354|Emit the standardized bright-green update warning for newer available versions.||
|`_print_update_check_error`|fn|priv|372-378|Emit a standardized bright-red update-check error message.||
|`_resolve_release_api_url`|fn|priv|385-389|Resolve the fixed PyPI JSON API URL for update checks.|REQ-124|
|`_fetch_pypi_latest_version`|fn|priv|404-405|Fetch the latest PyPI release version for the self-upgrade requirement.|REQ-001, REQ-124, REQ-199|
|`_coerce_unix_timestamp`|fn|priv|436-441|Coerce candidate JSON timestamp values into unix-second integers.||
|`_write_version_check_state`|fn|priv|450-453|Persist update-check idle-time cache state to JSON file.|REQ-126, REQ-131, REQ-136, REQ-137|
|`_write_version_check_error_state`|fn|priv|488-490|Persist the canonical extended idle-time state for version-check errors.|REQ-130, REQ-131, REQ-137|
|`check_for_newer_version`|fn|pub|514-518|Execute `check_for_newer_version` runtime logic for Git-Alias CLI.|REQ-123, REQ-124, REQ-126, REQ-127, REQ-129, REQ-130, REQ-131, REQ-137, REQ-199|
|`_build_github_upgrade_command`|fn|priv|649-662|Build the uv argv installing the newest GitHub release tag.|REQ-209, REQ-237, REQ-201|
|`_github_failure_reason`|fn|priv|678-699|Compose a non-empty English failure reason for an intercepted GitHub fetch exception.|REQ-231|
|`_fetch_github_release_tag_with_reason`|fn|priv|717-718|Fetch the raw latest GitHub release tag together with its failure reason.|REQ-208, REQ-231|
|`_fetch_github_latest_release_tag`|fn|priv|765-766|Fetch the raw latest GitHub release tag name for upgrade ref selection.|REQ-208, REQ-127, REQ-231|
|`_fetch_github_latest_version`|fn|priv|793-794|Fetch the latest GitHub release version together with its failure reason.|REQ-202, REQ-204, REQ-230, REQ-231|
|`get_git_root`|fn|pub|827-850|Resolve the repository root or the current-directory fallback.|DES-001, DES-002, DES-008, PRJ-001, REQ-031, REQ-037, REQ-255|
|`get_config_path`|fn|pub|855-859|Execute `get_config_path` runtime logic for Git-Alias CLI.||
|`get_global_config_path`|fn|pub|864-868|Execute `get_global_config_path` runtime logic for Git-Alias CLI.||
|`_read_config_object`|fn|priv|873-891|Execute `_read_config_object` runtime logic for Git-Alias CLI.||
|`_apply_config_values`|fn|priv|899-913|Apply schema-validated values to the flat alias configuration.|DES-006, REQ-097, REQ-188, REQ-190, REQ-242|
|`load_cli_config`|fn|pub|919-931|Execute `load_cli_config` runtime logic for Git-Alias CLI.||
|`_parse_config_command_parts`|fn|priv|941-952|Parse one configured launcher command line into argv tokens.|REQ-156, REQ-159|
|`_find_windows_shell_script_path`|fn|priv|961-984|Resolve non-PATHEXT Windows shell-script launcher paths.|CTN-002|
|`_resolve_windows_shell_command_prefix`|fn|priv|994-1003|Resolve a runnable Windows shell-script launcher prefix.|CTN-002|
|`_validated_config_command_parts`|fn|priv|1014-1027|Validate configured launcher executable availability.|CTN-002, REQ-157, REQ-159|
|`_is_graphical_environment`|fn|priv|1035-1040|Detect whether the current execution environment is graphical.|REQ-187|
|`_environment_config_command_parts`|fn|priv|1053-1054|Resolve the environment-selected variant of a paired external command.|REQ-186, REQ-187, REQ-188|
|`_editor_base_command`|fn|priv|1072-1077|Resolve the editor launcher command after executable validation.|REQ-156, REQ-157, REQ-159, REQ-187|
|`run_editor_command`|fn|pub|1084-1087|Execute `run_editor_command` runtime logic for Git-Alias CLI.|REQ-158, REQ-159|
|`_config_command_parts`|fn|priv|1098-1101|Resolve configured graph launcher command parts after validation.|REQ-156, REQ-157, REQ-159, REQ-187|
|`HELP_TEXTS`|var|pub|1105|Constant `HELP_TEXTS` used by CLI runtime paths and policies.|REQ-360, REQ-363|
|`RESET_HELP_COMMANDS`|var|pub|1273|Constant `RESET_HELP_COMMANDS` used by CLI runtime paths and policies.||
|`LSI_DEFAULT_EXCLUDED_DIRS`|var|pub|1279|Default directory/file names excluded from `lsi` output.|REQ-120|
|`LSI_DEFAULT_EXCLUDED_DIR_SUFFIXES`|var|pub|1316|Default directory-name suffixes excluded from `lsi` output.|REQ-122|
|`_to_args`|fn|priv|1323-1326|Execute `_to_args` runtime logic for Git-Alias CLI.||
|`CommandExecutionError`|class|pub|1329-1370|Class `CommandExecutionError` models a typed runtime container/error boundary.||
|`CommandExecutionError.__init__`|fn|priv|1334-1341|Execute `__init__` runtime logic for Git-Alias CLI.||
|`CommandExecutionError._format_message`|fn|priv|1345-1355|Execute `_format_message` runtime logic for Git-Alias CLI.||
|`CommandExecutionError._decode_stream`|fn|priv|1360-1370|Execute `_decode_stream` runtime logic for Git-Alias CLI.||
|`_run_checked`|fn|priv|1385-1401|Execute `_run_checked` runtime logic for Git-Alias CLI.|REQ-185|
|`VersionDetectionError`|class|pub|1404-1407|Class `VersionDetectionError` models a typed runtime container/error boundary.||
|`ReleaseError`|class|pub|1410-1413|Class `ReleaseError` models a typed runtime container/error boundary.||
|`run_git_cmd`|fn|pub|1421-1425|Execute `run_git_cmd` runtime logic for Git-Alias CLI.||
|`capture_git_output`|fn|pub|1431-1437|Execute `capture_git_output` runtime logic for Git-Alias CLI.||
|`run_command`|fn|pub|1443-1446|Execute `run_command` runtime logic for Git-Alias CLI.||
|`run_git_text`|fn|pub|1453-1470|Execute `run_git_text` runtime logic for Git-Alias CLI.||
|`run_shell`|fn|pub|1476-1479|Execute `run_shell` runtime logic for Git-Alias CLI.||
|`_git_status_lines`|fn|priv|1483-1495|Execute `_git_status_lines` runtime logic for Git-Alias CLI.||
|`has_unstaged_changes`|fn|pub|1500-1511|Execute `has_unstaged_changes` runtime logic for Git-Alias CLI.||
|`has_staged_changes`|fn|pub|1516-1525|Execute `has_staged_changes` runtime logic for Git-Alias CLI.||
|`WIP_MESSAGE_RE`|var|pub|1531|Constant `WIP_MESSAGE_RE` used by CLI runtime paths and policies.||
|`_refresh_remote_refs`|fn|priv|1546-1558|Refresh remote-tracking references for the configured `origin` remote.|REQ-020|
|`_branch_remote_divergence`|fn|priv|1564-1584|Execute `_branch_remote_divergence` runtime logic for Git-Alias CLI.||
|`has_remote_branch_updates`|fn|pub|1590-1594|Execute `has_remote_branch_updates` runtime logic for Git-Alias CLI.||
|`has_remote_develop_updates`|fn|pub|1598-1601|Execute `has_remote_develop_updates` runtime logic for Git-Alias CLI.||
|`has_remote_master_updates`|fn|pub|1605-1608|Execute `has_remote_master_updates` runtime logic for Git-Alias CLI.||
|`_head_commit_message`|fn|priv|1612-1618|Execute `_head_commit_message` runtime logic for Git-Alias CLI.||
|`_head_commit_hash`|fn|priv|1622-1628|Execute `_head_commit_hash` runtime logic for Git-Alias CLI.||
|`_commit_exists_in_branch`|fn|priv|1634-1646|Execute `_commit_exists_in_branch` runtime logic for Git-Alias CLI.||
|`_should_amend_existing_commit`|fn|priv|1650-1665|Execute `_should_amend_existing_commit` runtime logic for Git-Alias CLI.||
|`is_inside_git_repo`|fn|pub|1669-1676|Execute `is_inside_git_repo` runtime logic for Git-Alias CLI.||
|`TagInfo`|class|pub|1681-1689|Class `TagInfo` models a typed runtime container/error boundary.||
|`WorktreeInfo`|class|pub|1694-1700|Class `WorktreeInfo` models parsed worktree-to-branch association data.||
|`DELIM`|var|pub|1703|Constant `DELIM` used by CLI runtime paths and policies.||
|`RECORD`|var|pub|1706|Constant `RECORD` used by CLI runtime paths and policies.||
|`SEMVER_RE`|var|pub|1739|Constant `SEMVER_RE` used by CLI runtime paths and policies.||
|`SECTION_EMOJI`|var|pub|1742|Constant `SECTION_EMOJI` used by CLI runtime paths and policies.||
|`_tag_semver_tuple`|fn|priv|1760-1763|Execute `_tag_semver_tuple` runtime logic for Git-Alias CLI.||
|`_latest_supported_tag_name`|fn|priv|1768-1771|Execute `_latest_supported_tag_name` runtime logic for Git-Alias CLI.||
|`_is_minor_release_tag`|fn|priv|1779-1786|Predicate: tag is a minor release.|REQ-018, REQ-040|
|`_latest_patch_tag_after`|fn|priv|1795-1796|Locate the chronologically latest patch tag after a given minor release.|REQ-040|
|`list_tags_sorted_by_date`|fn|pub|1814-1815|Execute `list_tags_sorted_by_date` runtime logic for Git-Alias CLI.||
|`git_log_subjects`|fn|pub|1845-1856|Execute `git_log_subjects` runtime logic for Git-Alias CLI.||
|`parse_conventional_commit`|fn|pub|1862-1863|Execute `parse_conventional_commit` runtime logic for Git-Alias CLI.||
|`_format_changelog_description`|fn|priv|1894-1917|Normalize a commit description for readable changelog entry rendering.|REQ-044, REQ-232, REQ-234, REQ-235|
|`categorize_commit`|fn|pub|1935-1964|Map a conventional commit message to a changelog section and formatted entry.|REQ-078, REQ-232, REQ-233, REQ-234, REQ-235|
|`_extract_release_version`|fn|priv|1969-1979|Execute `_extract_release_version` runtime logic for Git-Alias CLI.||
|`_is_release_marker_commit`|fn|priv|1984-1987|Execute `_is_release_marker_commit` runtime logic for Git-Alias CLI.||
|`generate_section_for_range`|fn|pub|1996-2001|Execute `generate_section_for_range` runtime logic for Git-Alias CLI.||
|`_get_remote_name_for_branch`|fn|priv|2049-2057|Resolve the git remote name configured for a given branch.|REQ-046|
|`_extract_owner_repo`|fn|priv|2065-2088|Resolve the normalized HTTPS base URL from the master branch's configured remote.||
|`_canonical_origin_base`|fn|priv|2098-2113|Resolve normalized GitHub URL base from the master-branch configured remote.|REQ-043, REQ-046|
|`get_origin_compare_url`|fn|pub|2120-2121|Execute `get_origin_compare_url` runtime logic for Git-Alias CLI.||
|`get_release_page_url`|fn|pub|2135-2140|Execute `get_release_page_url` runtime logic for Git-Alias CLI.||
|`build_history_section`|fn|pub|2148-2152|Execute `build_history_section` runtime logic for Git-Alias CLI.||
|`generate_changelog_document`|fn|pub|2202-2203|Generate the full CHANGELOG.md document from repository tags and commits.|REQ-018, REQ-040, REQ-041, REQ-043, REQ-068, REQ-069, REQ-070|
|`VersionRuleContext`|class|pub|2275-2282|||
|`_normalize_version_rule_pattern`|fn|priv|2290-2300|Normalize a `ver_rules` pattern to the internal pathspec matching form.|REQ-160, REQ-164|
|`_split_negation_pattern`|fn|priv|2307-2313|Split a `ver_rules` pattern into its negation flag and matching base pattern.|REQ-161|
|`_version_pathspec_matches`|fn|priv|2321-2331|Evaluate pathspec membership for one repository-relative path.||
|`_build_version_negation_specs`|fn|priv|2340-2354|Compile exclusion pathspecs from negation `ver_rules` patterns.|REQ-161|
|`_version_path_is_negated`|fn|priv|2362-2368|Report whether a repository-relative path is excluded by a negation pattern.|REQ-161, REQ-163|
|`_build_version_file_inventory`|fn|priv|2374-2400|Build a deduplicated repository file inventory for version rule evaluation.||
|`_collect_version_files`|fn|priv|2411-2429|Collect repository files matched by one `ver_rules` pattern.|REQ-161, REQ-163, REQ-164|
|`_is_version_path_excluded`|fn|priv|2434-2437|Execute `_is_version_path_excluded` runtime logic for Git-Alias CLI.||
|`_iter_versions_in_text`|fn|priv|2443-2454|Execute `_iter_versions_in_text` runtime logic for Git-Alias CLI.||
|`_read_version_file_text`|fn|priv|2461-2462|Read and cache UTF-8 text content for a version-managed file.||
|`_prepare_version_rule_contexts`|fn|priv|2489-2490|Build reusable per-rule contexts for canonical version evaluation workflows.|REQ-161, REQ-162, REQ-163|
|`_determine_canonical_version`|fn|priv|2541-2548|Execute `_determine_canonical_version` runtime logic for Git-Alias CLI.||
|`_parse_semver_tuple`|fn|priv|2601-2607|Execute `_parse_semver_tuple` runtime logic for Git-Alias CLI.||
|`_replace_versions_in_text`|fn|priv|2614-2629|Execute `_replace_versions_in_text` runtime logic for Git-Alias CLI.||
|`_current_branch_name`|fn|priv|2633-2645|Execute `_current_branch_name` runtime logic for Git-Alias CLI.||
|`_ref_exists`|fn|priv|2650-2659|Execute `_ref_exists` runtime logic for Git-Alias CLI.||
|`_local_branch_exists`|fn|priv|2664-2667|Execute `_local_branch_exists` runtime logic for Git-Alias CLI.||
|`_remote_branch_exists`|fn|priv|2672-2675|Execute `_remote_branch_exists` runtime logic for Git-Alias CLI.||
|`_origin_configured`|fn|priv|2682-2685|Report whether `origin` is a configured remote of the current repository.|REQ-355, REQ-357, REQ-359|
|`_origin_tracks_release_branches`|fn|priv|2695-2700|Report whether `origin` holds any of the given release remote-tracking branches.|REQ-355, REQ-356, REQ-357, REQ-359|
|`_list_worktree_associations`|fn|priv|2708-2733|Parse worktree porcelain output into deterministic association records.|REQ-139|
|`_find_worktree_for_branch`|fn|priv|2741-2742|Resolve the association record bound to a local branch name.|REQ-139|
|`_find_association_for_worktree`|fn|priv|2757-2758|Resolve the association record bound to a target worktree path.|REQ-139|
|`_parse_bd_target`|fn|priv|2774-2788|Validate branch-delete CLI operands and optional force mode.|REQ-019|
|`_parse_wtd_target`|fn|priv|2796-2810|Validate worktree-delete CLI operands and optional force mode.|REQ-077|
|`_preflight_branch_delete`|fn|priv|2820-2851|Preflight branch deletion without mutating repository state.|REQ-138, REQ-140|
|`_preflight_worktree_delete`|fn|priv|2861-2889|Preflight worktree removal without mutating repository state.|REQ-140, REQ-143|
|`_print_paired_delete_success`|fn|priv|2897-2901|Print paired branch/worktree deletion evidence.|REQ-142|
|`_delete_associated_branch_and_worktree`|fn|priv|2912-2913|Execute coordinated deletion for an associated worktree/branch pair.|REQ-140, REQ-141, REQ-142, REQ-145|
|`_ensure_release_prerequisites`|fn|priv|2951-2982|Enforce release preflight prerequisites with fail-closed remote verification.|REQ-026, REQ-047, REQ-334, REQ-355, REQ-356|
|`_verify_release_remote_state`|fn|priv|2998-3030|Enforce the `origin` remote prerequisites of the release preflight.|REQ-026, REQ-047, REQ-355, REQ-356|
|`_bump_semver_version`|fn|priv|3036-3056|Execute `_bump_semver_version` runtime logic for Git-Alias CLI.||
|`_run_release_step`|fn|priv|3063-3089|Execute `_run_release_step` runtime logic for Git-Alias CLI.||
|`_create_release_commit_for_flow`|fn|priv|3094-3099|Execute `_create_release_commit_for_flow` runtime logic for Git-Alias CLI.||
|`_push_release_refs`|fn|priv|3119-3148|Publish selected release references once with recovery diagnostics.|REQ-045, REQ-072, REQ-179, REQ-180, REQ-181, REQ-200|
|`_resume_release_flow`|fn|priv|3166-3246|Validate and resume publication of an immutable prepared local release.|REQ-045, REQ-176, REQ-177, REQ-178, REQ-179, REQ-200, REQ-358, REQ-359|
|`_print_publication_skipped`|fn|priv|3257-3263|Print the notice replacing the skipped `origin` publication steps.|REQ-358|
|`_execute_release_flow`|fn|priv|3299-3420|Execute `_execute_release_flow` runtime logic for Git-Alias CLI.|REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200, REQ-318, REQ-319, REQ-320, REQ-334, REQ-335, REQ-336, REQ-357, REQ-358|
|`_execute_backup_flow`|fn|priv|3428-3445|Execute `_execute_backup_flow` runtime logic for Git-Alias CLI.|REQ-047, REQ-048, REQ-049|
|`_run_release_command`|fn|priv|3459-3482|Execute one release workflow command with unified error propagation to CLI exit codes.|REQ-026, REQ-045, REQ-166, REQ-168, REQ-176, REQ-200, REQ-318, REQ-319, REQ-320, REQ-336|
|`_run_backup_command`|fn|priv|3487-3494|Execute `_run_backup_command` runtime logic for Git-Alias CLI.|REQ-047, REQ-048, REQ-049|
|`_run_reset_with_help`|fn|priv|3500-3507|Execute `_run_reset_with_help` runtime logic for Git-Alias CLI.||
|`_reject_extra_arguments`|fn|priv|3513-3519|Execute `_reject_extra_arguments` runtime logic for Git-Alias CLI.||
|`_release_script_argv`|fn|priv|3531-3538|Resolve one release script configuration key into an executable argv list.|REQ-166, REQ-318|
|`_parse_release_flags`|fn|priv|3559-3595|Parse release flags and resolve the develop scope or standalone resume.|REQ-166, REQ-176, REQ-200, REQ-318, REQ-322|
|`_prepare_commit_message`|fn|priv|3601-3611|Execute `_prepare_commit_message` runtime logic for Git-Alias CLI.||
|`_normalize_conventional_description`|fn|priv|3618-3628|Normalize conventional commit description formatting.||
|`_build_conventional_message`|fn|priv|3645-3679|Build the canonical conventional commit subject for an alias invocation.|REQ-022, REQ-115, REQ-116, REQ-117, REQ-339, REQ-340, REQ-341|
|`_run_conventional_commit`|fn|priv|3697-3702|Execute `_run_conventional_commit` runtime logic for Git-Alias CLI.|REQ-022, DES-007|
|`_execute_commit`|fn|priv|3709-3741|Execute `_execute_commit` runtime logic for Git-Alias CLI.||
|`_ensure_clean_worktree_and_index`|fn|priv|3749-3765|Validate clean working tree and empty staging before rollback operations.|REQ-133|
|`_resolve_rollback_target_commit`|fn|priv|3773-3783|Resolve rollback target to an existing commit object.|REQ-134|
|`_is_commit_ancestor`|fn|priv|3790-3799|Evaluate commit reachability relation via merge-base ancestry check.||
|`_is_commit_hash_token`|fn|priv|3804-3807|Validate whether a token matches git hexadecimal commit-hash syntax.||
|`_tag_exists`|fn|priv|3812-3815|Check whether a tag exists in local repository references.||
|`_abort_rollback_version_restore`|fn|priv|3827-3847|Abort a rollback after a failed version restore and restore pre-rollback state.|REQ-174|
|`_is_linux_platform`|fn|priv|3852-3855|Determine whether local self-management commands are supported on current host.|REQ-001, REQ-002, REQ-352, REQ-353|
|`_print_non_linux_management_command`|fn|priv|3862-3864|Print manual self-management command for non-Linux runtimes.|REQ-352, REQ-353|
|`_build_pypi_upgrade_command`|fn|priv|3890-3891|Build the unforced PyPI self-upgrade argv for the resolved release.|REQ-001|
|`upgrade_self`|fn|pub|3933-3936|Execute `upgrade_self` runtime logic for Git-Alias CLI.|REQ-001, REQ-352, REQ-201, REQ-208, REQ-209, REQ-210, REQ-236, REQ-237|
|`_remove_version_check_cache_artifacts`|fn|priv|3978-3999|Remove update-check idle-time cache artifacts before Linux uninstall.|REQ-002|
|`uninstall_self`|fn|pub|4004-4011|Execute `uninstall_self` runtime logic for Git-Alias CLI.|REQ-002, REQ-353|
|`cmd_aa`|fn|pub|4016-4023|Execute `cmd_aa` runtime logic for Git-Alias CLI.||
|`cmd_ra`|fn|pub|4028-4051|Execute `cmd_ra` runtime logic for Git-Alias CLI.||
|`cmd_ar`|fn|pub|4056-4074|Execute `cmd_ar` runtime logic for Git-Alias CLI.||
|`cmd_br`|fn|pub|4079-4082|Execute `cmd_br` runtime logic for Git-Alias CLI.||
|`cmd_bd`|fn|pub|4091-4109|Execute `cmd_bd` runtime logic for Git-Alias CLI.|REQ-019, REQ-138, REQ-139, REQ-140, REQ-141, REQ-142, REQ-144, REQ-145|
|`cmd_ck`|fn|pub|4114-4117|Execute `cmd_ck` runtime logic for Git-Alias CLI.||
|`_ensure_commit_ready`|fn|priv|4122-4135|Execute `_ensure_commit_ready` runtime logic for Git-Alias CLI.||
|`_ensure_commit_ready_with_stage`|fn|priv|4153-4167|Commit-readiness guard with automatic working-tree staging for Git-Alias CLI.|REQ-021, REQ-022, DES-007|
|`cmd_cm`|fn|pub|4172-4177|Execute `cmd_cm` runtime logic for Git-Alias CLI.||
|`cmd_wip`|fn|pub|4187-4199|Execute `cmd_wip` runtime logic for Git-Alias CLI.|REQ-021, DES-007|
|`cmd_release`|fn|pub|4204-4226|Execute `cmd_release` runtime logic for Git-Alias CLI.||
|`cmd_new`|fn|pub|4231-4234|Execute `cmd_new` runtime logic for Git-Alias CLI.||
|`cmd_refactor`|fn|pub|4239-4242|Execute `cmd_refactor` runtime logic for Git-Alias CLI.||
|`cmd_fix`|fn|pub|4247-4250|Execute `cmd_fix` runtime logic for Git-Alias CLI.||
|`cmd_change`|fn|pub|4255-4258|Execute `cmd_change` runtime logic for Git-Alias CLI.||
|`cmd_implement`|fn|pub|4263-4266|Execute `cmd_implement` runtime logic for Git-Alias CLI.||
|`cmd_docs`|fn|pub|4271-4274|Execute `cmd_docs` runtime logic for Git-Alias CLI.||
|`cmd_style`|fn|pub|4279-4282|Execute `cmd_style` runtime logic for Git-Alias CLI.||
|`cmd_revert`|fn|pub|4287-4290|Execute `cmd_revert` runtime logic for Git-Alias CLI.||
|`cmd_rollback`|fn|pub|4308-4384|Execute `cmd_rollback` runtime logic for Git-Alias CLI.|REQ-132, REQ-133, REQ-134, REQ-135, REQ-169, REQ-170, REQ-171, REQ-172, REQ-173, REQ-174, REQ-343|
|`cmd_misc`|fn|pub|4389-4392|Execute `cmd_misc` runtime logic for Git-Alias CLI.||
|`cmd_cover`|fn|pub|4397-4400|Execute `cmd_cover` runtime logic for Git-Alias CLI.||
|`cmd_co`|fn|pub|4405-4408|Execute `cmd_co` runtime logic for Git-Alias CLI.||
|`_selected_diff_command_parts`|fn|priv|4422-4432|Resolve the environment-selected diff tool argv for extcmd injection.|REQ-187, REQ-188, REQ-190|
|`_run_configured_diff`|fn|priv|4450-4457|Execute `git difftool -d` with the configured tool injected as extcmd.|REQ-189, REQ-190, REQ-185, REQ-187|
|`cmd_dc`|fn|pub|4471-4484|Execute `cmd_dc` runtime logic for Git-Alias CLI.|REQ-182, REQ-183, REQ-184, REQ-189|
|`cmd_dcc`|fn|pub|4491-4494|Execute `cmd_dcc` runtime logic for Git-Alias CLI.|REQ-037, REQ-189|
|`cmd_dccc`|fn|pub|4501-4504|Execute `cmd_dccc` runtime logic for Git-Alias CLI.|REQ-038, REQ-189|
|`cmd_de`|fn|pub|4509-4512|Execute `cmd_de` runtime logic for Git-Alias CLI.||
|`cmd_di`|fn|pub|4517-4520|Execute `cmd_di` runtime logic for Git-Alias CLI.||
|`cmd_diyou`|fn|pub|4525-4528|Execute `cmd_diyou` runtime logic for Git-Alias CLI.||
|`cmd_dime`|fn|pub|4533-4536|Execute `cmd_dime` runtime logic for Git-Alias CLI.||
|`cmd_dwc`|fn|pub|4543-4546|Execute `cmd_dwc` runtime logic for Git-Alias CLI.|REQ-037, REQ-189|
|`cmd_dw`|fn|pub|4555-4562|Execute `cmd_dw` runtime logic for Git-Alias CLI.|REQ-037, REQ-189|
|`cmd_dwcc`|fn|pub|4570-4573|Execute `cmd_dwcc` runtime logic for Git-Alias CLI.|REQ-038, REQ-189|
|`cmd_dcd`|fn|pub|4580-4585|Execute `cmd_dcd` runtime logic for Git-Alias CLI.|REQ-119, REQ-189|
|`cmd_dcm`|fn|pub|4592-4597|Execute `cmd_dcm` runtime logic for Git-Alias CLI.|REQ-119, REQ-189|
|`cmd_ddm`|fn|pub|4605-4610|Execute `cmd_ddm` runtime logic for Git-Alias CLI.|REQ-119, REQ-189|
|`cmd_ed`|fn|pub|4615-4624|Execute `cmd_ed` runtime logic for Git-Alias CLI.||
|`cmd_fe`|fn|pub|4629-4632|Execute `cmd_fe` runtime logic for Git-Alias CLI.||
|`cmd_feall`|fn|pub|4637-4640|Execute `cmd_feall` runtime logic for Git-Alias CLI.||
|`_execute_get_flow`|fn|priv|4652-4726|Execute preflight verifications and fast-forward synchronization flow for `get`.|REQ-146, REQ-148, REQ-149, REQ-150, REQ-151, REQ-152, REQ-153, REQ-154, REQ-155|
|`cmd_get`|fn|pub|4733-4747|CLI entry-point for the `get` subcommand.|REQ-146, REQ-147, REQ-155|
|`cmd_gp`|fn|pub|4752-4757|Execute `cmd_gp` runtime logic for Git-Alias CLI.||
|`cmd_gr`|fn|pub|4762-4767|Execute `cmd_gr` runtime logic for Git-Alias CLI.||
|`cmd_vibe`|fn|pub|4778-4784|Launch the Mistral Vibe CLI in YOLO mode through alias `vibe`.|REQ-360, REQ-361, REQ-362|
|`OVERVIEW_COLOR_RESET`|var|pub|4786|Constant `OVERVIEW_COLOR_RESET` used by CLI runtime paths and policies.||
|`OVERVIEW_COLOR_SECTION_PURPLE`|var|pub|4788|Constant `OVERVIEW_COLOR_SECTION_PURPLE` used by CLI runtime paths and policies.||
|`OVERVIEW_COLOR_AHEAD`|var|pub|4790|Constant `OVERVIEW_COLOR_AHEAD` used by CLI runtime paths and policies.||
|`OVERVIEW_COLOR_BEHIND`|var|pub|4792|Constant `OVERVIEW_COLOR_BEHIND` used by CLI runtime paths and policies.||
|`OVERVIEW_COLOR_LABEL`|var|pub|4794|Constant `OVERVIEW_COLOR_LABEL` used by CLI runtime paths and policies.||
|`OVERVIEW_COLOR_WHITE`|var|pub|4796|Constant `OVERVIEW_COLOR_WHITE` used by CLI runtime paths and policies.||
|`OVERVIEW_COLOR_WHITE_BOLD`|var|pub|4798|Constant `OVERVIEW_COLOR_WHITE_BOLD` used by CLI runtime paths and policies.||
|`OVERVIEW_SECTION_TEMPLATE`|var|pub|4800|Constant `OVERVIEW_SECTION_TEMPLATE` used by CLI runtime paths and policies.||
|`OVERVIEW_SUBSECTION_TEMPLATE`|var|pub|4802|Constant `OVERVIEW_SUBSECTION_TEMPLATE` used by CLI runtime paths and policies.||
|`OVERVIEW_DISTANCE_TEMPLATE`|var|pub|4804|Constant `OVERVIEW_DISTANCE_TEMPLATE` used by CLI runtime paths and policies.||
|`_overview_branch_identifier`|fn|priv|4813-4816|Execute `_overview_branch_identifier` runtime logic for Git-Alias CLI.||
|`_overview_work_prefix_color`|fn|priv|4830-4837|Execute `_overview_work_prefix_color` runtime logic for Git-Alias CLI.||
|`_overview_logical_branch_name`|fn|priv|4845-4849|Execute `_overview_logical_branch_name` runtime logic for Git-Alias CLI.||
|`_overview_current_branch_display`|fn|priv|4868-4873|Execute `_overview_current_branch_display` runtime logic for Git-Alias CLI.||
|`_overview_ref_is_available`|fn|priv|4895-4904|Execute `_overview_ref_is_available` runtime logic for Git-Alias CLI.||
|`_overview_ref_latest_subject`|fn|priv|4910-4920|Resolve latest commit subject for an overview ref.||
|`_overview_discovered_branch_refs`|fn|priv|4925-4947|Collect normalized branch refs from `git branch -a` for overview rendering.||
|`_overview_branch_summary_lines`|fn|priv|4980-4991|Build section-5 aligned branch summary lines for overview output.|REQ-094, REQ-096, REQ-354|
|`_overview_relation_state`|fn|priv|5034-5043|Execute `_overview_relation_state` runtime logic for Git-Alias CLI.||
|`_overview_worktree_state`|fn|priv|5048-5060|Execute `_overview_worktree_state` runtime logic for Git-Alias CLI.||
|`_overview_distance_text`|fn|priv|5066-5074|Execute `_overview_distance_text` runtime logic for Git-Alias CLI.||
|`_overview_compare_refs`|fn|priv|5081-5123|Execute `_overview_compare_refs` runtime logic for Git-Alias CLI.||
|`_overview_ascii_topology_lines`|fn|priv|5158-5169|Build chronological-position topology tree from actual commit positions.|REQ-089, REQ-090, REQ-091, REQ-092, REQ-093, REQ-095|
|`_overview_current_branch_state_lines`|fn|priv|5261-5280|Build normalized section-6 status lines for overview output.|REQ-094|
|`cmd_o`|fn|pub|5286-5440|Execute `cmd_o` runtime logic for Git-Alias CLI.|REQ-082, REQ-083, REQ-084, REQ-085, REQ-086, REQ-087, REQ-088, REQ-089, REQ-090, REQ-091, REQ-092, REQ-093, REQ-094, REQ-095, REQ-096, REQ-354|
|`cmd_str`|fn|pub|5445-5474|Execute `cmd_str` runtime logic for Git-Alias CLI.||
|`cmd_l`|fn|pub|5483-5489|Execute `cmd_l` runtime logic for Git-Alias CLI.|REQ-098, REQ-099, REQ-111|
|`cmd_lb`|fn|pub|5494-5497|Execute `cmd_lb` runtime logic for Git-Alias CLI.||
|`cmd_lg`|fn|pub|5502-5515|Execute `cmd_lg` runtime logic for Git-Alias CLI.||
|`cmd_lh`|fn|pub|5520-5523|Execute `cmd_lh` runtime logic for Git-Alias CLI.||
|`LL_GRAPH_PREFIX_RESERVE`|var|pub|5530|Columns reserved for the `git log --graph` lane prefix of `ll`.|REQ-331|
|`_resolve_ll_wrap_width`|fn|priv|5542-5545|Resolve the `ll` body wrap width from the current console width.|REQ-331|
|`cmd_ll`|fn|pub|5565-5580|Print the commit history graph rendering every commit in full with wrapped bodies.|REQ-008, REQ-328, REQ-329, REQ-330, REQ-331, REQ-332, REQ-333|
|`cmd_lm`|fn|pub|5585-5588|Execute `cmd_lm` runtime logic for Git-Alias CLI.||
|`cmd_ls`|fn|pub|5594-5597|Execute `cmd_ls` runtime logic for Git-Alias CLI.|REQ-079|
|`cmd_lsi`|fn|pub|5615-5635|Execute `cmd_lsi` runtime logic for Git-Alias CLI.|REQ-080, REQ-121|
|`cmd_lsa`|fn|pub|5641-5644|Execute `cmd_lsa` runtime logic for Git-Alias CLI.|REQ-081|
|`cmd_lt`|fn|pub|5650-5668|Execute `cmd_lt` runtime logic for Git-Alias CLI.||
|`cmd_me`|fn|pub|5673-5676|Execute `cmd_me` runtime logic for Git-Alias CLI.||
|`cmd_pl`|fn|pub|5681-5684|Execute `cmd_pl` runtime logic for Git-Alias CLI.||
|`cmd_pt`|fn|pub|5689-5692|Execute `cmd_pt` runtime logic for Git-Alias CLI.||
|`cmd_pu`|fn|pub|5697-5700|Execute `cmd_pu` runtime logic for Git-Alias CLI.||
|`cmd_rf`|fn|pub|5705-5708|Execute `cmd_rf` runtime logic for Git-Alias CLI.||
|`cmd_rmtg`|fn|pub|5713-5723|Execute `cmd_rmtg` runtime logic for Git-Alias CLI.||
|`cmd_rmloc`|fn|pub|5728-5731|Execute `cmd_rmloc` runtime logic for Git-Alias CLI.||
|`cmd_rmstg`|fn|pub|5736-5739|Execute `cmd_rmstg` runtime logic for Git-Alias CLI.||
|`cmd_rmunt`|fn|pub|5744-5747|Execute `cmd_rmunt` runtime logic for Git-Alias CLI.||
|`cmd_rs`|fn|pub|5752-5755|Execute `cmd_rs` runtime logic for Git-Alias CLI.||
|`cmd_rssft`|fn|pub|5760-5763|Execute `cmd_rssft` runtime logic for Git-Alias CLI.||
|`cmd_rsmix`|fn|pub|5768-5771|Execute `cmd_rsmix` runtime logic for Git-Alias CLI.||
|`cmd_rshrd`|fn|pub|5776-5779|Execute `cmd_rshrd` runtime logic for Git-Alias CLI.||
|`cmd_rsmrg`|fn|pub|5784-5787|Execute `cmd_rsmrg` runtime logic for Git-Alias CLI.||
|`cmd_rskep`|fn|pub|5792-5795|Execute `cmd_rskep` runtime logic for Git-Alias CLI.||
|`cmd_st`|fn|pub|5800-5803|Execute `cmd_st` runtime logic for Git-Alias CLI.||
|`cmd_tg`|fn|pub|5808-5811|Execute `cmd_tg` runtime logic for Git-Alias CLI.||
|`cmd_unstg`|fn|pub|5816-5819|Execute `cmd_unstg` runtime logic for Git-Alias CLI.||
|`cmd_wt`|fn|pub|5829-5832|Dispatch raw `git worktree` subcommands through alias `wt`.|REQ-074|
|`cmd_wtl`|fn|pub|5842-5845|Dispatch dedicated `git worktree list` behavior through alias `wtl`.|REQ-074, REQ-075|
|`cmd_wtp`|fn|pub|5850-5853|Execute `cmd_wtp` runtime logic for Git-Alias CLI.||
|`cmd_wtd`|fn|pub|5862-5888|Execute `cmd_wtd` runtime logic for Git-Alias CLI.|REQ-077, REQ-139, REQ-140, REQ-141, REQ-142, REQ-143, REQ-144, REQ-145|
|`cmd_ver`|fn|pub|5893-5919|Execute `cmd_ver` runtime logic for Git-Alias CLI.||
|`cmd_chver`|fn|pub|5937-6025|Change the application version across every version-managed repository file.|REQ-025, REQ-337, REQ-338|
|`cmd_major`|fn|pub|6040-6046|CLI entry-point for the `major` release subcommand.|REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200|
|`cmd_minor`|fn|pub|6061-6067|CLI entry-point for the `minor` release subcommand.|REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200|
|`cmd_patch`|fn|pub|6082-6088|CLI entry-point for the `patch` release subcommand.|REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200|
|`cmd_backup`|fn|pub|6096-6106|CLI entry-point for the `backup` workflow subcommand.|REQ-047, REQ-048, REQ-049|
|`cmd_changelog`|fn|pub|6116-6153|CLI entry-point for the `changelog` subcommand.|REQ-018, REQ-040, REQ-041, REQ-043|
|`COMMANDS`|var|pub|6157|Constant `COMMANDS` used by CLI runtime paths and policies.|REQ-360|
|`print_command_help`|fn|pub|6247-6254|Execute `print_command_help` runtime logic for Git-Alias CLI.||
|`print_all_help`|fn|pub|6261-6281|Render management help, schema-derived values, and sorted aliases.|DES-009, REQ-016, REQ-192, REQ-243, REQ-250|
|`main`|fn|pub|6302-6405|Execute `main` runtime logic for Git-Alias CLI.|REQ-001, REQ-030, REQ-201, REQ-202, REQ-203, REQ-230, REQ-238, REQ-241, REQ-243, REQ-248, REQ-253, REQ-255|

## `src/git_alias/forest.py` (Python, 1629L, 34 symbols)
> Imports: `os`, `re`, `shutil`, `signal`, `subprocess`, `sys`, `time import localtime, strftime`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`_maxof`|fn|priv|131-141|Compiled matcher for ANSI SGR escape sequences.||
|`_round_down2`|fn|priv|142-153|Round down to the nearest even number.||
|`_str_expand`|fn|priv|154-166|Expand string to at least the given length with spaces.||
|`_remove_trailing_blanks`|fn|priv|167-177|Remove trailing None entries from vine array in place.||
|`_trgen`|fn|priv|193-198|Build a character translation function for graph control codes.||
|`translate`|fn|pub|205-212|Translate graph control markers into configured symbol glyphs.||
|`_git_command`|fn|priv|221-239|Execute a git command and return stripped stdout.||
|`_git_command_output_pipe`|fn|priv|245-246|Open a git command subprocess with piped stdout for streaming.||
|`_get_status`|fn|priv|262-335|Determine working tree dirty flags and mid-flow state indicators.|REQ-106, REQ-107|
|`_get_next_pick`|fn|priv|341-357|Parse rebase-todo file lines to find the next pick target.||
|`_get_refs`|fn|priv|364-365|Build a SHA-to-ref mapping from repository references and HEAD state.|REQ-108|
|`_vine_branch`|fn|priv|484-495|Draw branch fan topology when a commit SHA appears in multiple vine columns.|REQ-109|
|`_vine_commit`|fn|priv|536-585|Draw commit node on the vine graph.|REQ-109|
|`_vine_merge`|fn|priv|620-633|Draw merge fan topology and update vine state across commit parents.|REQ-109|
|`_vis_commit`|fn|priv|768-781|Post-process commit control string.||
|`_vis_fan`|fn|priv|782-856|Transform control string for branch/merge fan visualization.||
|`_overpass_replace`|fn|priv|818-820|Expand matched overpass control segments to contiguous overpass markers.||
|`_vis_fan2L`|fn|priv|857-871|Transform left side of fan visualization.||
|`_vis_fan2R`|fn|priv|872-887|Transform right side of fan visualization.||
|`_vis_xfrm`|fn|priv|920-925|Convert graph control-string tokens into styled Unicode output.|REQ-101|
|`_vis_post`|fn|priv|973-981|Post-process graph control strings with style transform and branch coloring.||
|`_update_branch_colors`|fn|priv|1050-1053|Update branch-color assignments using current vine control-string content.|REQ-110|
|`_get_line_block`|fn|priv|1097-1098|Read one commit-log line plus bounded lookahead for subvine processing.||
|`_ReverseOutput`|class|priv|1120-1158|Buffer that collects output and writes it in reverse line order.||
|`_ReverseOutput.__init__`|fn|priv|1127-1134|Buffer that collects output and writes it in reverse line order.||
|`_ReverseOutput.write`|fn|pub|1135-1141|Accumulate text for later reversed output.||
|`_ReverseOutput.flush`|fn|pub|1142-1146|No-op flush for buffered mode.||
|`_ReverseOutput.close`|fn|pub|1147-1158|Write buffered content in reverse line order to the stream.||
|`_resolve_terminal_columns`|fn|priv|1169-1172|Resolve terminal column width for default non-wrapping rendering.|REQ-100|
|`_truncate_line_to_terminal_width`|fn|priv|1180-1207|Truncate one rendered line to a visible terminal-width budget.|REQ-100|
|`_write_rendered_line`|fn|priv|1216-1219|Write one rendered line with optional terminal-width truncation.|REQ-100, REQ-104|
|`_process`|fn|priv|1278-1297|Stream git log commits, render vine graph lines, and emit final output.|REQ-099, REQ-100, REQ-109|
|`_lines_iter`|fn|priv|1314-1317|Yield streamed git-log lines from subprocess stdout.||
|`run`|fn|pub|1459-1629|Execute the tree visualization command.|REQ-098, REQ-099, REQ-100, REQ-104, REQ-111|

---

## Requirement Traceability Index

| Requirement | Implementing Symbols |
|---|---|
| `CTN-002` | `src/git_alias/core.py#_find_windows_shell_script_path (L961-984)`, `src/git_alias/core.py#_resolve_windows_shell_command_prefix (L994-1003)`, `src/git_alias/core.py#_validated_config_command_parts (L1014-1027)` |
| `CTN-003` | `src/git_alias/core.py#GLOBAL_CONFIG_DIRECTORY (L40)` |
| `DES-001` | `src/git_alias/core.py#get_git_root (L827-850)` |
| `DES-002` | `src/git_alias/core.py#get_git_root (L827-850)` |
| `DES-006` | `src/git_alias/configuration.py#SCHEMA (L70)`, `src/git_alias/configuration.py#read_scope (L279-301)`, `src/git_alias/core.py#CONFIG_FILENAME (L34)`, `src/git_alias/core.py#GLOBAL_CONFIG_DIRECTORY (L40)`, `src/git_alias/core.py#_apply_config_values (L899-913)` |
| `DES-007` | `src/git_alias/core.py#_run_conventional_commit (L3697-3702)`, `src/git_alias/core.py#_ensure_commit_ready_with_stage (L4153-4167)`, `src/git_alias/core.py#cmd_wip (L4187-4199)` |
| `DES-008` | `src/git_alias/core.py#get_git_root (L827-850)` |
| `DES-009` | `src/git_alias/configuration.py#render_values_tree (L781-816)`, `src/git_alias/core.py#CONFIG_FILENAME (L34)`, `src/git_alias/core.py#print_all_help (L6261-6281)` |
| `DES-010` | `src/git_alias/configuration.py#SCHEMA (L70)` |
| `PRJ-001` | `src/git_alias/core.py#get_git_root (L827-850)` |
| `REQ-001` | `src/git_alias/core.py#UV_TOOL_NAME (L49)`, `src/git_alias/core.py#PYPI_PROJECT_NAME (L57)`, `src/git_alias/core.py#UV_TOOL_UPGRADE_COMMAND (L96)`, `src/git_alias/core.py#UV_TOOL_UPGRADE_RESOLVER_OPTIONS (L121)`, `src/git_alias/core.py#_fetch_pypi_latest_version (L404-405)`, `src/git_alias/core.py#_is_linux_platform (L3852-3855)`, `src/git_alias/core.py#_build_pypi_upgrade_command (L3890-3891)`, `src/git_alias/core.py#upgrade_self (L3933-3936)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-002` | `src/git_alias/core.py#UV_TOOL_NAME (L49)`, `src/git_alias/core.py#_is_linux_platform (L3852-3855)`, `src/git_alias/core.py#_remove_version_check_cache_artifacts (L3978-3999)`, `src/git_alias/core.py#uninstall_self (L4004-4011)` |
| `REQ-008` | `src/git_alias/core.py#cmd_ll (L5565-5580)` |
| `REQ-014` | `src/git_alias/configuration.py#write_scope (L302-329)`, `src/git_alias/configuration.py#execute (L1063-1139)`, `src/git_alias/core.py#CONFIG_FILENAME (L34)` |
| `REQ-015` | `src/git_alias/configuration.py#read_scope (L279-301)` |
| `REQ-016` | `src/git_alias/core.py#print_all_help (L6261-6281)` |
| `REQ-017` | `src/git_alias/core.py#CONFIG_FILENAME (L34)` |
| `REQ-018` | `src/git_alias/core.py#_is_minor_release_tag (L1779-1786)`, `src/git_alias/core.py#generate_changelog_document (L2202-2203)`, `src/git_alias/core.py#cmd_changelog (L6116-6153)` |
| `REQ-019` | `src/git_alias/core.py#_parse_bd_target (L2774-2788)`, `src/git_alias/core.py#cmd_bd (L4091-4109)` |
| `REQ-020` | `src/git_alias/core.py#_refresh_remote_refs (L1546-1558)` |
| `REQ-021` | `src/git_alias/core.py#_ensure_commit_ready_with_stage (L4153-4167)`, `src/git_alias/core.py#cmd_wip (L4187-4199)` |
| `REQ-022` | `src/git_alias/core.py#_build_conventional_message (L3645-3679)`, `src/git_alias/core.py#_run_conventional_commit (L3697-3702)`, `src/git_alias/core.py#_ensure_commit_ready_with_stage (L4153-4167)` |
| `REQ-025` | `src/git_alias/core.py#cmd_chver (L5937-6025)` |
| `REQ-026` | `src/git_alias/core.py#_ensure_release_prerequisites (L2951-2982)`, `src/git_alias/core.py#_verify_release_remote_state (L2998-3030)`, `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)`, `src/git_alias/core.py#cmd_major (L6040-6046)`, `src/git_alias/core.py#cmd_minor (L6061-6067)`, `src/git_alias/core.py#cmd_patch (L6082-6088)` |
| `REQ-030` | `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-031` | `src/git_alias/core.py#get_git_root (L827-850)` |
| `REQ-037` | `src/git_alias/core.py#get_git_root (L827-850)`, `src/git_alias/core.py#cmd_dcc (L4491-4494)`, `src/git_alias/core.py#cmd_dwc (L4543-4546)`, `src/git_alias/core.py#cmd_dw (L4555-4562)` |
| `REQ-038` | `src/git_alias/core.py#cmd_dccc (L4501-4504)`, `src/git_alias/core.py#cmd_dwcc (L4570-4573)` |
| `REQ-040` | `src/git_alias/core.py#_is_minor_release_tag (L1779-1786)`, `src/git_alias/core.py#_latest_patch_tag_after (L1795-1796)`, `src/git_alias/core.py#generate_changelog_document (L2202-2203)`, `src/git_alias/core.py#cmd_changelog (L6116-6153)` |
| `REQ-041` | `src/git_alias/core.py#generate_changelog_document (L2202-2203)`, `src/git_alias/core.py#cmd_changelog (L6116-6153)` |
| `REQ-043` | `src/git_alias/core.py#_canonical_origin_base (L2098-2113)`, `src/git_alias/core.py#generate_changelog_document (L2202-2203)`, `src/git_alias/core.py#cmd_changelog (L6116-6153)` |
| `REQ-044` | `src/git_alias/core.py#_format_changelog_description (L1894-1917)` |
| `REQ-045` | `src/git_alias/core.py#_push_release_refs (L3119-3148)`, `src/git_alias/core.py#_resume_release_flow (L3166-3246)`, `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)`, `src/git_alias/core.py#cmd_major (L6040-6046)`, `src/git_alias/core.py#cmd_minor (L6061-6067)`, `src/git_alias/core.py#cmd_patch (L6082-6088)` |
| `REQ-046` | `src/git_alias/core.py#_get_remote_name_for_branch (L2049-2057)`, `src/git_alias/core.py#_canonical_origin_base (L2098-2113)` |
| `REQ-047` | `src/git_alias/core.py#_ensure_release_prerequisites (L2951-2982)`, `src/git_alias/core.py#_verify_release_remote_state (L2998-3030)`, `src/git_alias/core.py#_execute_backup_flow (L3428-3445)`, `src/git_alias/core.py#_run_backup_command (L3487-3494)`, `src/git_alias/core.py#cmd_backup (L6096-6106)` |
| `REQ-048` | `src/git_alias/core.py#_execute_backup_flow (L3428-3445)`, `src/git_alias/core.py#_run_backup_command (L3487-3494)`, `src/git_alias/core.py#cmd_backup (L6096-6106)` |
| `REQ-049` | `src/git_alias/core.py#_execute_backup_flow (L3428-3445)`, `src/git_alias/core.py#_run_backup_command (L3487-3494)`, `src/git_alias/core.py#cmd_backup (L6096-6106)` |
| `REQ-068` | `src/git_alias/core.py#generate_changelog_document (L2202-2203)` |
| `REQ-069` | `src/git_alias/core.py#generate_changelog_document (L2202-2203)` |
| `REQ-070` | `src/git_alias/core.py#generate_changelog_document (L2202-2203)` |
| `REQ-072` | `src/git_alias/core.py#_push_release_refs (L3119-3148)`, `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#cmd_major (L6040-6046)`, `src/git_alias/core.py#cmd_minor (L6061-6067)`, `src/git_alias/core.py#cmd_patch (L6082-6088)` |
| `REQ-074` | `src/git_alias/core.py#cmd_wt (L5829-5832)`, `src/git_alias/core.py#cmd_wtl (L5842-5845)` |
| `REQ-075` | `src/git_alias/core.py#cmd_wtl (L5842-5845)` |
| `REQ-077` | `src/git_alias/core.py#_parse_wtd_target (L2796-2810)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-078` | `src/git_alias/core.py#categorize_commit (L1935-1964)` |
| `REQ-079` | `src/git_alias/core.py#cmd_ls (L5594-5597)` |
| `REQ-080` | `src/git_alias/core.py#cmd_lsi (L5615-5635)` |
| `REQ-081` | `src/git_alias/core.py#cmd_lsa (L5641-5644)` |
| `REQ-082` | `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-083` | `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-084` | `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-085` | `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-086` | `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-087` | `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-088` | `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-089` | `src/git_alias/core.py#_overview_ascii_topology_lines (L5158-5169)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-090` | `src/git_alias/core.py#_overview_ascii_topology_lines (L5158-5169)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-091` | `src/git_alias/core.py#_overview_ascii_topology_lines (L5158-5169)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-092` | `src/git_alias/core.py#_overview_ascii_topology_lines (L5158-5169)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-093` | `src/git_alias/core.py#_overview_ascii_topology_lines (L5158-5169)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-094` | `src/git_alias/core.py#_overview_branch_summary_lines (L4980-4991)`, `src/git_alias/core.py#_overview_current_branch_state_lines (L5261-5280)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-095` | `src/git_alias/core.py#_overview_ascii_topology_lines (L5158-5169)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-096` | `src/git_alias/core.py#_overview_branch_summary_lines (L4980-4991)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-097` | `src/git_alias/configuration.py#read_scope (L279-301)`, `src/git_alias/configuration.py#write_scope (L302-329)`, `src/git_alias/configuration.py#print_raw (L958-977)`, `src/git_alias/core.py#_apply_config_values (L899-913)` |
| `REQ-098` | `src/git_alias/core.py#cmd_l (L5483-5489)`, `src/git_alias/forest.py#run (L1459-1629)` |
| `REQ-099` | `src/git_alias/core.py#cmd_l (L5483-5489)`, `src/git_alias/forest.py#_process (L1278-1297)`, `src/git_alias/forest.py#run (L1459-1629)` |
| `REQ-100` | `src/git_alias/forest.py#_resolve_terminal_columns (L1169-1172)`, `src/git_alias/forest.py#_truncate_line_to_terminal_width (L1180-1207)`, `src/git_alias/forest.py#_write_rendered_line (L1216-1219)`, `src/git_alias/forest.py#_process (L1278-1297)`, `src/git_alias/forest.py#run (L1459-1629)` |
| `REQ-101` | `src/git_alias/forest.py#_vis_xfrm (L920-925)` |
| `REQ-104` | `src/git_alias/forest.py#_write_rendered_line (L1216-1219)`, `src/git_alias/forest.py#run (L1459-1629)` |
| `REQ-106` | `src/git_alias/forest.py#_get_status (L262-335)` |
| `REQ-107` | `src/git_alias/forest.py#_get_status (L262-335)` |
| `REQ-108` | `src/git_alias/forest.py#_get_refs (L364-365)` |
| `REQ-109` | `src/git_alias/forest.py#_vine_branch (L484-495)`, `src/git_alias/forest.py#_vine_commit (L536-585)`, `src/git_alias/forest.py#_vine_merge (L620-633)`, `src/git_alias/forest.py#_process (L1278-1297)` |
| `REQ-110` | `src/git_alias/forest.py#_update_branch_colors (L1050-1053)` |
| `REQ-111` | `src/git_alias/core.py#cmd_l (L5483-5489)`, `src/git_alias/forest.py#run (L1459-1629)` |
| `REQ-115` | `src/git_alias/core.py#_build_conventional_message (L3645-3679)` |
| `REQ-116` | `src/git_alias/core.py#_build_conventional_message (L3645-3679)` |
| `REQ-117` | `src/git_alias/core.py#_build_conventional_message (L3645-3679)` |
| `REQ-119` | `src/git_alias/core.py#cmd_dcd (L4580-4585)`, `src/git_alias/core.py#cmd_dcm (L4592-4597)`, `src/git_alias/core.py#cmd_ddm (L4605-4610)` |
| `REQ-120` | `src/git_alias/core.py#LSI_DEFAULT_EXCLUDED_DIRS (L1279)` |
| `REQ-121` | `src/git_alias/core.py#cmd_lsi (L5615-5635)` |
| `REQ-122` | `src/git_alias/core.py#LSI_DEFAULT_EXCLUDED_DIR_SUFFIXES (L1316)` |
| `REQ-123` | `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-124` | `src/git_alias/core.py#PYPI_PROJECT_NAME (L57)`, `src/git_alias/core.py#PYPI_LATEST_VERSION_API (L63)`, `src/git_alias/core.py#_resolve_release_api_url (L385-389)`, `src/git_alias/core.py#_fetch_pypi_latest_version (L404-405)`, `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-126` | `src/git_alias/core.py#_write_version_check_state (L450-453)`, `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-127` | `src/git_alias/core.py#check_for_newer_version (L514-518)`, `src/git_alias/core.py#_fetch_github_latest_release_tag (L765-766)` |
| `REQ-129` | `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-130` | `src/git_alias/core.py#_write_version_check_error_state (L488-490)`, `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-131` | `src/git_alias/core.py#_write_version_check_state (L450-453)`, `src/git_alias/core.py#_write_version_check_error_state (L488-490)`, `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-132` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-133` | `src/git_alias/core.py#_ensure_clean_worktree_and_index (L3749-3765)`, `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-134` | `src/git_alias/core.py#_resolve_rollback_target_commit (L3773-3783)`, `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-135` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-136` | `src/git_alias/core.py#UV_TOOL_NAME (L49)`, `src/git_alias/core.py#_write_version_check_state (L450-453)` |
| `REQ-137` | `src/git_alias/core.py#_write_version_check_state (L450-453)`, `src/git_alias/core.py#_write_version_check_error_state (L488-490)`, `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-138` | `src/git_alias/core.py#_preflight_branch_delete (L2820-2851)`, `src/git_alias/core.py#cmd_bd (L4091-4109)` |
| `REQ-139` | `src/git_alias/core.py#_list_worktree_associations (L2708-2733)`, `src/git_alias/core.py#_find_worktree_for_branch (L2741-2742)`, `src/git_alias/core.py#_find_association_for_worktree (L2757-2758)`, `src/git_alias/core.py#cmd_bd (L4091-4109)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-140` | `src/git_alias/core.py#_preflight_branch_delete (L2820-2851)`, `src/git_alias/core.py#_preflight_worktree_delete (L2861-2889)`, `src/git_alias/core.py#_delete_associated_branch_and_worktree (L2912-2913)`, `src/git_alias/core.py#cmd_bd (L4091-4109)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-141` | `src/git_alias/core.py#_delete_associated_branch_and_worktree (L2912-2913)`, `src/git_alias/core.py#cmd_bd (L4091-4109)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-142` | `src/git_alias/core.py#_print_paired_delete_success (L2897-2901)`, `src/git_alias/core.py#_delete_associated_branch_and_worktree (L2912-2913)`, `src/git_alias/core.py#cmd_bd (L4091-4109)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-143` | `src/git_alias/core.py#_preflight_worktree_delete (L2861-2889)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-144` | `src/git_alias/core.py#cmd_bd (L4091-4109)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-145` | `src/git_alias/core.py#_delete_associated_branch_and_worktree (L2912-2913)`, `src/git_alias/core.py#cmd_bd (L4091-4109)`, `src/git_alias/core.py#cmd_wtd (L5862-5888)` |
| `REQ-146` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)`, `src/git_alias/core.py#cmd_get (L4733-4747)` |
| `REQ-147` | `src/git_alias/core.py#cmd_get (L4733-4747)` |
| `REQ-148` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)` |
| `REQ-149` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)` |
| `REQ-150` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)` |
| `REQ-151` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)` |
| `REQ-152` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)` |
| `REQ-153` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)` |
| `REQ-154` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)` |
| `REQ-155` | `src/git_alias/core.py#_execute_get_flow (L4652-4726)`, `src/git_alias/core.py#cmd_get (L4733-4747)` |
| `REQ-156` | `src/git_alias/core.py#_parse_config_command_parts (L941-952)`, `src/git_alias/core.py#_editor_base_command (L1072-1077)`, `src/git_alias/core.py#_config_command_parts (L1098-1101)` |
| `REQ-157` | `src/git_alias/core.py#_validated_config_command_parts (L1014-1027)`, `src/git_alias/core.py#_editor_base_command (L1072-1077)`, `src/git_alias/core.py#_config_command_parts (L1098-1101)` |
| `REQ-158` | `src/git_alias/core.py#run_editor_command (L1084-1087)` |
| `REQ-159` | `src/git_alias/core.py#_parse_config_command_parts (L941-952)`, `src/git_alias/core.py#_validated_config_command_parts (L1014-1027)`, `src/git_alias/core.py#_editor_base_command (L1072-1077)`, `src/git_alias/core.py#run_editor_command (L1084-1087)`, `src/git_alias/core.py#_config_command_parts (L1098-1101)` |
| `REQ-160` | `src/git_alias/core.py#_normalize_version_rule_pattern (L2290-2300)` |
| `REQ-161` | `src/git_alias/core.py#_split_negation_pattern (L2307-2313)`, `src/git_alias/core.py#_build_version_negation_specs (L2340-2354)`, `src/git_alias/core.py#_version_path_is_negated (L2362-2368)`, `src/git_alias/core.py#_collect_version_files (L2411-2429)`, `src/git_alias/core.py#_prepare_version_rule_contexts (L2489-2490)` |
| `REQ-162` | `src/git_alias/core.py#_load_config_rules (L269-294)`, `src/git_alias/core.py#_prepare_version_rule_contexts (L2489-2490)` |
| `REQ-163` | `src/git_alias/core.py#_version_path_is_negated (L2362-2368)`, `src/git_alias/core.py#_collect_version_files (L2411-2429)`, `src/git_alias/core.py#_prepare_version_rule_contexts (L2489-2490)` |
| `REQ-164` | `src/git_alias/core.py#_normalize_version_rule_pattern (L2290-2300)`, `src/git_alias/core.py#_collect_version_files (L2411-2429)` |
| `REQ-166` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)`, `src/git_alias/core.py#_release_script_argv (L3531-3538)`, `src/git_alias/core.py#_parse_release_flags (L3559-3595)`, `src/git_alias/core.py#cmd_major (L6040-6046)`, `src/git_alias/core.py#cmd_minor (L6061-6067)`, `src/git_alias/core.py#cmd_patch (L6082-6088)` |
| `REQ-167` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#cmd_major (L6040-6046)`, `src/git_alias/core.py#cmd_minor (L6061-6067)`, `src/git_alias/core.py#cmd_patch (L6082-6088)` |
| `REQ-168` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)`, `src/git_alias/core.py#cmd_major (L6040-6046)`, `src/git_alias/core.py#cmd_minor (L6061-6067)`, `src/git_alias/core.py#cmd_patch (L6082-6088)` |
| `REQ-169` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-170` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-171` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-172` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-173` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-174` | `src/git_alias/core.py#_abort_rollback_version_restore (L3827-3847)`, `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-176` | `src/git_alias/core.py#_resume_release_flow (L3166-3246)`, `src/git_alias/core.py#_run_release_command (L3459-3482)`, `src/git_alias/core.py#_parse_release_flags (L3559-3595)` |
| `REQ-177` | `src/git_alias/core.py#_resume_release_flow (L3166-3246)` |
| `REQ-178` | `src/git_alias/core.py#_resume_release_flow (L3166-3246)` |
| `REQ-179` | `src/git_alias/core.py#_push_release_refs (L3119-3148)`, `src/git_alias/core.py#_resume_release_flow (L3166-3246)` |
| `REQ-180` | `src/git_alias/core.py#_push_release_refs (L3119-3148)` |
| `REQ-181` | `src/git_alias/core.py#_push_release_refs (L3119-3148)` |
| `REQ-182` | `src/git_alias/core.py#cmd_dc (L4471-4484)` |
| `REQ-183` | `src/git_alias/core.py#cmd_dc (L4471-4484)` |
| `REQ-184` | `src/git_alias/core.py#cmd_dc (L4471-4484)` |
| `REQ-185` | `src/git_alias/core.py#_run_checked (L1385-1401)`, `src/git_alias/core.py#_run_configured_diff (L4450-4457)` |
| `REQ-186` | `src/git_alias/configuration.py#SCHEMA (L70)`, `src/git_alias/core.py#GLOBAL_CONFIG_DIRECTORY (L40)`, `src/git_alias/core.py#GLOBAL_CONFIG_KEYS (L224)`, `src/git_alias/core.py#_environment_config_command_parts (L1053-1054)` |
| `REQ-187` | `src/git_alias/core.py#_is_graphical_environment (L1035-1040)`, `src/git_alias/core.py#_environment_config_command_parts (L1053-1054)`, `src/git_alias/core.py#_editor_base_command (L1072-1077)`, `src/git_alias/core.py#_config_command_parts (L1098-1101)`, `src/git_alias/core.py#_selected_diff_command_parts (L4422-4432)`, `src/git_alias/core.py#_run_configured_diff (L4450-4457)` |
| `REQ-188` | `src/git_alias/core.py#_apply_config_values (L899-913)`, `src/git_alias/core.py#_environment_config_command_parts (L1053-1054)`, `src/git_alias/core.py#_selected_diff_command_parts (L4422-4432)` |
| `REQ-189` | `src/git_alias/core.py#_run_configured_diff (L4450-4457)`, `src/git_alias/core.py#cmd_dc (L4471-4484)`, `src/git_alias/core.py#cmd_dcc (L4491-4494)`, `src/git_alias/core.py#cmd_dccc (L4501-4504)`, `src/git_alias/core.py#cmd_dwc (L4543-4546)`, `src/git_alias/core.py#cmd_dw (L4555-4562)`, `src/git_alias/core.py#cmd_dwcc (L4570-4573)`, `src/git_alias/core.py#cmd_dcd (L4580-4585)`, `src/git_alias/core.py#cmd_dcm (L4592-4597)`, `src/git_alias/core.py#cmd_ddm (L4605-4610)` |
| `REQ-190` | `src/git_alias/core.py#_apply_config_values (L899-913)`, `src/git_alias/core.py#_selected_diff_command_parts (L4422-4432)`, `src/git_alias/core.py#_run_configured_diff (L4450-4457)` |
| `REQ-191` | `src/git_alias/configuration.py#SCHEMA (L70)`, `src/git_alias/core.py#DEFAULT_GP_COMMAND (L189)`, `src/git_alias/core.py#DEFAULT_GR_COMMAND (L194)`, `src/git_alias/core.py#DEFAULT_CONFIG (L211)` |
| `REQ-192` | `src/git_alias/configuration.py#SCHEMA (L70)`, `src/git_alias/core.py#DEFAULT_CONFIG (L211)`, `src/git_alias/core.py#GLOBAL_CONFIG_KEYS (L224)`, `src/git_alias/core.py#print_all_help (L6261-6281)` |
| `REQ-199` | `src/git_alias/core.py#PYPI_PROJECT_NAME (L57)`, `src/git_alias/core.py#PYPI_LATEST_VERSION_API (L63)`, `src/git_alias/core.py#GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py#UV_TOOL_UPGRADE_COMMAND (L96)`, `src/git_alias/core.py#_fetch_pypi_latest_version (L404-405)`, `src/git_alias/core.py#check_for_newer_version (L514-518)` |
| `REQ-200` | `src/git_alias/core.py#_push_release_refs (L3119-3148)`, `src/git_alias/core.py#_resume_release_flow (L3166-3246)`, `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)`, `src/git_alias/core.py#_parse_release_flags (L3559-3595)`, `src/git_alias/core.py#cmd_major (L6040-6046)`, `src/git_alias/core.py#cmd_minor (L6061-6067)`, `src/git_alias/core.py#cmd_patch (L6082-6088)` |
| `REQ-201` | `src/git_alias/core.py#GITHUB_REPOSITORY (L69)`, `src/git_alias/core.py#GITHUB_UPGRADE_SOURCE (L87)`, `src/git_alias/core.py#_build_github_upgrade_command (L649-662)`, `src/git_alias/core.py#upgrade_self (L3933-3936)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-202` | `src/git_alias/core.py#GITHUB_REPOSITORY (L69)`, `src/git_alias/core.py#GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py#_fetch_github_latest_version (L793-794)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-203` | `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-204` | `src/git_alias/core.py#GITHUB_REPOSITORY (L69)`, `src/git_alias/core.py#GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py#_fetch_github_latest_version (L793-794)` |
| `REQ-207` | `src/git_alias/configuration.py#validate (L215-259)`, `src/git_alias/core.py#_load_config_rules (L269-294)` |
| `REQ-208` | `src/git_alias/core.py#GITHUB_LATEST_RELEASE_API (L78)`, `src/git_alias/core.py#_fetch_github_release_tag_with_reason (L717-718)`, `src/git_alias/core.py#_fetch_github_latest_release_tag (L765-766)`, `src/git_alias/core.py#upgrade_self (L3933-3936)` |
| `REQ-209` | `src/git_alias/core.py#GITHUB_UPGRADE_SOURCE (L87)`, `src/git_alias/core.py#_build_github_upgrade_command (L649-662)`, `src/git_alias/core.py#upgrade_self (L3933-3936)` |
| `REQ-210` | `src/git_alias/core.py#upgrade_self (L3933-3936)` |
| `REQ-230` | `src/git_alias/core.py#_fetch_github_latest_version (L793-794)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-231` | `src/git_alias/core.py#_github_failure_reason (L678-699)`, `src/git_alias/core.py#_fetch_github_release_tag_with_reason (L717-718)`, `src/git_alias/core.py#_fetch_github_latest_release_tag (L765-766)`, `src/git_alias/core.py#_fetch_github_latest_version (L793-794)` |
| `REQ-232` | `src/git_alias/core.py#_format_changelog_description (L1894-1917)`, `src/git_alias/core.py#categorize_commit (L1935-1964)` |
| `REQ-233` | `src/git_alias/core.py#categorize_commit (L1935-1964)` |
| `REQ-234` | `src/git_alias/core.py#_format_changelog_description (L1894-1917)`, `src/git_alias/core.py#categorize_commit (L1935-1964)` |
| `REQ-235` | `src/git_alias/core.py#_format_changelog_description (L1894-1917)`, `src/git_alias/core.py#categorize_commit (L1935-1964)` |
| `REQ-236` | `src/git_alias/core.py#UV_TOOL_UPGRADE_COMMAND (L96)`, `src/git_alias/core.py#UV_TOOL_FORCE_UPGRADE_OPTIONS (L130)`, `src/git_alias/core.py#upgrade_self (L3933-3936)` |
| `REQ-237` | `src/git_alias/core.py#UV_TOOL_FORCE_UPGRADE_OPTIONS (L130)`, `src/git_alias/core.py#_build_github_upgrade_command (L649-662)`, `src/git_alias/core.py#upgrade_self (L3933-3936)` |
| `REQ-238` | `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-241` | `src/git_alias/core.py#VERSION_REPORT_LABEL_WIDTH (L160)`, `src/git_alias/core.py#_format_version_report_line (L340-343)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-242` | `src/git_alias/configuration.py#Parameter (L22-51)`, `src/git_alias/configuration.py#SCHEMA (L70)`, `src/git_alias/configuration.py#defaults (L177-188)`, `src/git_alias/core.py#DEFAULT_CONFIG (L211)`, `src/git_alias/core.py#GLOBAL_CONFIG_KEYS (L224)`, `src/git_alias/core.py#_apply_config_values (L899-913)` |
| `REQ-243` | `src/git_alias/configuration.py#COMMAND_HELP (L131)`, `src/git_alias/configuration.py#execute (L1063-1139)`, `src/git_alias/core.py#print_all_help (L6261-6281)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-244` | `src/git_alias/configuration.py#defaults (L177-188)`, `src/git_alias/configuration.py#resolve_path (L189-214)`, `src/git_alias/configuration.py#descend (L330-346)` |
| `REQ-245` | `src/git_alias/configuration.py#validate (L215-259)`, `src/git_alias/configuration.py#parse_value (L260-278)`, `src/git_alias/configuration.py#change_scope (L347-388)`, `src/git_alias/configuration.py#_assign_confirmation (L978-1007)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-246` | `src/git_alias/configuration.py#defaults (L177-188)`, `src/git_alias/configuration.py#descend (L330-346)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-247` | `src/git_alias/configuration.py#defaults (L177-188)`, `src/git_alias/configuration.py#change_scope (L347-388)`, `src/git_alias/configuration.py#_unset_confirmation (L1026-1062)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-248` | `src/git_alias/configuration.py#resolve_path (L189-214)`, `src/git_alias/configuration.py#validate (L215-259)`, `src/git_alias/configuration.py#parse_value (L260-278)`, `src/git_alias/configuration.py#read_scope (L279-301)`, `src/git_alias/configuration.py#descend (L330-346)`, `src/git_alias/configuration.py#change_scope (L347-388)`, `src/git_alias/configuration.py#execute (L1063-1139)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-249` | `src/git_alias/configuration.py#print_raw (L958-977)` |
| `REQ-250` | `src/git_alias/configuration.py#_scalar_text (L491-509)`, `src/git_alias/configuration.py#table (L533-562)`, `src/git_alias/configuration.py#_values_array (L674-708)`, `src/git_alias/configuration.py#_values_map (L709-733)`, `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)`, `src/git_alias/configuration.py#execute (L1063-1139)`, `src/git_alias/core.py#print_all_help (L6261-6281)` |
| `REQ-251` | `src/git_alias/configuration.py#Parameter (L22-51)`, `src/git_alias/configuration.py#TYPE_LABELS (L126)`, `src/git_alias/configuration.py#table (L533-562)`, `src/git_alias/configuration.py#_type_label (L563-572)`, `src/git_alias/configuration.py#_params_node (L817-887)`, `src/git_alias/configuration.py#_params_array (L888-933)`, `src/git_alias/configuration.py#render_params_tree (L934-957)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-252` | `src/git_alias/configuration.py#COMMAND_HELP (L131)`, `src/git_alias/configuration.py#defaults (L177-188)`, `src/git_alias/configuration.py#parse_value (L260-278)`, `src/git_alias/configuration.py#_command_arg (L595-613)` |
| `REQ-253` | `src/git_alias/configuration.py#write_scope (L302-329)`, `src/git_alias/configuration.py#execute (L1063-1139)`, `src/git_alias/core.py#DEFAULT_CONFIG (L211)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-254` | `src/git_alias/configuration.py#write_scope (L302-329)` |
| `REQ-255` | `src/git_alias/core.py#get_git_root (L827-850)`, `src/git_alias/core.py#main (L6302-6405)` |
| `REQ-257` | `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)` |
| `REQ-258` | `src/git_alias/configuration.py#_default_note (L510-523)`, `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)` |
| `REQ-259` | `src/git_alias/configuration.py#table (L533-562)`, `src/git_alias/configuration.py#_values_map (L709-733)`, `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)` |
| `REQ-260` | `src/git_alias/configuration.py#table (L533-562)`, `src/git_alias/configuration.py#_values_array (L674-708)`, `src/git_alias/configuration.py#render_values_tree (L781-816)` |
| `REQ-261` | `src/git_alias/configuration.py#table (L533-562)`, `src/git_alias/configuration.py#_values_array (L674-708)`, `src/git_alias/configuration.py#render_values_tree (L781-816)` |
| `REQ-262` | `src/git_alias/configuration.py#_values_array (L674-708)`, `src/git_alias/configuration.py#_values_map (L709-733)`, `src/git_alias/configuration.py#render_values_tree (L781-816)` |
| `REQ-263` | `src/git_alias/configuration.py#_params_type_label (L573-594)`, `src/git_alias/configuration.py#_command_arg (L595-613)`, `src/git_alias/configuration.py#_params_node (L817-887)`, `src/git_alias/configuration.py#render_params_tree (L934-957)` |
| `REQ-264` | `src/git_alias/configuration.py#table (L533-562)`, `src/git_alias/configuration.py#_command_arg (L595-613)`, `src/git_alias/configuration.py#_params_node (L817-887)`, `src/git_alias/configuration.py#_params_array (L888-933)`, `src/git_alias/configuration.py#render_params_tree (L934-957)` |
| `REQ-265` | `src/git_alias/configuration.py#_mutate_array (L415-457)`, `src/git_alias/configuration.py#_split_set_target (L458-475)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-266` | `src/git_alias/configuration.py#_mutate_array (L415-457)`, `src/git_alias/configuration.py#_split_set_target (L458-475)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-267` | `src/git_alias/configuration.py#resolve_path (L189-214)`, `src/git_alias/configuration.py#_assign_confirmation (L978-1007)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-268` | `src/git_alias/configuration.py#resolve_path (L189-214)`, `src/git_alias/configuration.py#descend (L330-346)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-269` | `src/git_alias/configuration.py#change_scope (L347-388)`, `src/git_alias/configuration.py#_unset_confirmation (L1026-1062)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-270` | `src/git_alias/configuration.py#change_scope (L347-388)`, `src/git_alias/configuration.py#_array_index (L389-414)` |
| `REQ-271` | `src/git_alias/configuration.py#_assign_confirmation (L978-1007)`, `src/git_alias/configuration.py#_overwrite_confirmation (L1008-1025)`, `src/git_alias/configuration.py#_unset_confirmation (L1026-1062)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-272` | `src/git_alias/configuration.py#write_scope (L302-329)`, `src/git_alias/configuration.py#_bootstrap_global (L476-490)`, `src/git_alias/configuration.py#execute (L1063-1139)` |
| `REQ-274` | `src/git_alias/configuration.py#_scalar_text (L491-509)`, `src/git_alias/configuration.py#print_raw (L958-977)` |
| `REQ-275` | `src/git_alias/configuration.py#TREE_INDENT (L618)`, `src/git_alias/configuration.py#TREE_CONTINUATION (L624)`, `src/git_alias/configuration.py#_tree_prefix (L635-651)`, `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)`, `src/git_alias/configuration.py#_params_node (L817-887)`, `src/git_alias/configuration.py#render_params_tree (L934-957)` |
| `REQ-276` | `src/git_alias/configuration.py#_tree_prefix (L635-651)`, `src/git_alias/configuration.py#_append_metadata (L652-673)`, `src/git_alias/configuration.py#_values_array (L674-708)`, `src/git_alias/configuration.py#_values_map (L709-733)`, `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)`, `src/git_alias/configuration.py#_params_node (L817-887)` |
| `REQ-277` | `src/git_alias/configuration.py#TREE_BRANCH (L628)`, `src/git_alias/configuration.py#TREE_LAST_BRANCH (L632)`, `src/git_alias/configuration.py#_append_metadata (L652-673)`, `src/git_alias/configuration.py#_params_node (L817-887)`, `src/git_alias/configuration.py#_params_array (L888-933)`, `src/git_alias/configuration.py#render_params_tree (L934-957)` |
| `REQ-278` | `src/git_alias/configuration.py#_values_array (L674-708)`, `src/git_alias/configuration.py#_values_map (L709-733)`, `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)`, `src/git_alias/configuration.py#_params_node (L817-887)`, `src/git_alias/configuration.py#_params_array (L888-933)`, `src/git_alias/configuration.py#render_params_tree (L934-957)` |
| `REQ-279` | `src/git_alias/configuration.py#TREE_BRANCH (L628)`, `src/git_alias/configuration.py#TREE_LAST_BRANCH (L632)`, `src/git_alias/configuration.py#_values_node (L734-780)`, `src/git_alias/configuration.py#render_values_tree (L781-816)`, `src/git_alias/configuration.py#_params_node (L817-887)`, `src/git_alias/configuration.py#render_params_tree (L934-957)` |
| `REQ-318` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)`, `src/git_alias/core.py#_release_script_argv (L3531-3538)`, `src/git_alias/core.py#_parse_release_flags (L3559-3595)` |
| `REQ-319` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)` |
| `REQ-320` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)` |
| `REQ-322` | `src/git_alias/core.py#_parse_release_flags (L3559-3595)` |
| `REQ-328` | `src/git_alias/core.py#cmd_ll (L5565-5580)` |
| `REQ-329` | `src/git_alias/core.py#cmd_ll (L5565-5580)` |
| `REQ-330` | `src/git_alias/core.py#cmd_ll (L5565-5580)` |
| `REQ-331` | `src/git_alias/core.py#LL_GRAPH_PREFIX_RESERVE (L5530)`, `src/git_alias/core.py#_resolve_ll_wrap_width (L5542-5545)`, `src/git_alias/core.py#cmd_ll (L5565-5580)` |
| `REQ-332` | `src/git_alias/core.py#cmd_ll (L5565-5580)` |
| `REQ-333` | `src/git_alias/core.py#cmd_ll (L5565-5580)` |
| `REQ-334` | `src/git_alias/core.py#_ensure_release_prerequisites (L2951-2982)`, `src/git_alias/core.py#_execute_release_flow (L3299-3420)` |
| `REQ-335` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)` |
| `REQ-336` | `src/git_alias/core.py#_execute_release_flow (L3299-3420)`, `src/git_alias/core.py#_run_release_command (L3459-3482)` |
| `REQ-337` | `src/git_alias/core.py#cmd_chver (L5937-6025)` |
| `REQ-338` | `src/git_alias/core.py#cmd_chver (L5937-6025)` |
| `REQ-339` | `src/git_alias/core.py#_build_conventional_message (L3645-3679)` |
| `REQ-340` | `src/git_alias/core.py#_build_conventional_message (L3645-3679)` |
| `REQ-341` | `src/git_alias/core.py#_build_conventional_message (L3645-3679)` |
| `REQ-343` | `src/git_alias/core.py#cmd_rollback (L4308-4384)` |
| `REQ-344` | `src/git_alias/configuration.py#table (L533-562)` |
| `REQ-345` | `src/git_alias/configuration.py#table (L533-562)` |
| `REQ-346` | `src/git_alias/configuration.py#table (L533-562)` |
| `REQ-352` | `src/git_alias/core.py#_is_linux_platform (L3852-3855)`, `src/git_alias/core.py#_print_non_linux_management_command (L3862-3864)`, `src/git_alias/core.py#upgrade_self (L3933-3936)` |
| `REQ-353` | `src/git_alias/core.py#_is_linux_platform (L3852-3855)`, `src/git_alias/core.py#_print_non_linux_management_command (L3862-3864)`, `src/git_alias/core.py#uninstall_self (L4004-4011)` |
| `REQ-354` | `src/git_alias/core.py#_overview_branch_summary_lines (L4980-4991)`, `src/git_alias/core.py#cmd_o (L5286-5440)` |
| `REQ-355` | `src/git_alias/core.py#_origin_configured (L2682-2685)`, `src/git_alias/core.py#_origin_tracks_release_branches (L2695-2700)`, `src/git_alias/core.py#_ensure_release_prerequisites (L2951-2982)`, `src/git_alias/core.py#_verify_release_remote_state (L2998-3030)` |
| `REQ-356` | `src/git_alias/core.py#_origin_tracks_release_branches (L2695-2700)`, `src/git_alias/core.py#_ensure_release_prerequisites (L2951-2982)`, `src/git_alias/core.py#_verify_release_remote_state (L2998-3030)` |
| `REQ-357` | `src/git_alias/core.py#_origin_configured (L2682-2685)`, `src/git_alias/core.py#_origin_tracks_release_branches (L2695-2700)`, `src/git_alias/core.py#_execute_release_flow (L3299-3420)` |
| `REQ-358` | `src/git_alias/core.py#_resume_release_flow (L3166-3246)`, `src/git_alias/core.py#_print_publication_skipped (L3257-3263)`, `src/git_alias/core.py#_execute_release_flow (L3299-3420)` |
| `REQ-359` | `src/git_alias/core.py#_origin_configured (L2682-2685)`, `src/git_alias/core.py#_origin_tracks_release_branches (L2695-2700)`, `src/git_alias/core.py#_resume_release_flow (L3166-3246)` |
| `REQ-360` | `src/git_alias/core.py#HELP_TEXTS (L1105)`, `src/git_alias/core.py#cmd_vibe (L4778-4784)`, `src/git_alias/core.py#COMMANDS (L6157)` |
| `REQ-361` | `src/git_alias/core.py#VIBE_YOLO_COMMAND (L205)`, `src/git_alias/core.py#cmd_vibe (L4778-4784)` |
| `REQ-362` | `src/git_alias/core.py#cmd_vibe (L4778-4784)` |
| `REQ-363` | `src/git_alias/core.py#HELP_TEXTS (L1105)` |

### Uncovered SRS Requirements (121)
`CPT-001`, `CPT-002`, `CPT-003`, `CPT-004`, `CPT-005`, `CPT-006`, `CPT-007`, `CPT-008`, `CTN-001`, `DES-003`, `DES-004`, `DES-005`, `PRJ-002`, `PRJ-003`, `REQ-003`, `REQ-004`, `REQ-005`, `REQ-006`, `REQ-007`, `REQ-009`, `REQ-010`, `REQ-011`, `REQ-012`, `REQ-013`, `REQ-023`, `REQ-027`, `REQ-028`, `REQ-029`, `REQ-033`, `REQ-034`, `REQ-035`, `REQ-036`, `REQ-039`, `REQ-042`, `REQ-073`, `REQ-076`, `REQ-102`, `REQ-103`, `REQ-105`, `REQ-112`, `REQ-113`, `REQ-114`, `REQ-118`, `REQ-125`, `REQ-128`, `REQ-165`, `REQ-175`, `REQ-193`, `REQ-194`, `REQ-195`, `REQ-196`, `REQ-197`, `REQ-198`, `REQ-205`, `REQ-206`, `REQ-211`, `REQ-212`, `REQ-213`, `REQ-214`, `REQ-215`, `REQ-216`, `REQ-217`, `REQ-218`, `REQ-219`, `REQ-220`, `REQ-221`, `REQ-222`, `REQ-223`, `REQ-224`, `REQ-225`, `REQ-226`, `REQ-227`, `REQ-228`, `REQ-229`, `REQ-239`, `REQ-240`, `REQ-256`, `REQ-273`, `REQ-280`, `REQ-281`, `REQ-282`, `REQ-283`, `REQ-284`, `REQ-285`, `REQ-286`, `REQ-287`, `REQ-288`, `REQ-289`, `REQ-291`, `REQ-292`, `REQ-293`, `REQ-294`, `REQ-296`, `REQ-297`, `REQ-298`, `REQ-299`, `REQ-300`, `REQ-301`, `REQ-302`, `REQ-303`, `REQ-304`, `REQ-305`, `REQ-306`, `REQ-307`, `REQ-308`, `REQ-313`, `REQ-315`, `REQ-316`, `REQ-317`, `REQ-321`, `REQ-323`, `REQ-324`, `REQ-325`, `REQ-326`, `REQ-327`, `REQ-342`, `REQ-347`, `REQ-348`, `REQ-349`, `REQ-350`, `REQ-351`

### Orphan `@satisfies` IDs (4)
- `REQ-156`: `src/git_alias/core.py#_parse_config_command_parts (L941-952)`, `src/git_alias/core.py#_editor_base_command (L1072-1077)`, `src/git_alias/core.py#_config_command_parts (L1098-1101)`
- `REQ-157`: `src/git_alias/core.py#_validated_config_command_parts (L1014-1027)`, `src/git_alias/core.py#_editor_base_command (L1072-1077)`, `src/git_alias/core.py#_config_command_parts (L1098-1101)`
- `REQ-158`: `src/git_alias/core.py#run_editor_command (L1084-1087)`
- `REQ-159`: `src/git_alias/core.py#_parse_config_command_parts (L941-952)`, `src/git_alias/core.py#_validated_config_command_parts (L1014-1027)`, `src/git_alias/core.py#_editor_base_command (L1072-1077)`, `src/git_alias/core.py#run_editor_command (L1084-1087)`, `src/git_alias/core.py#_config_command_parts (L1098-1101)`

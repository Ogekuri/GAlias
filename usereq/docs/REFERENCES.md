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
from .core import main  # noqa: F401
```


---

# __main__.py | Python | 11L | 0 symbols | 2 imports | 5 comments
> Path: `src/git_alias/__main__.py`

## Imports
```
from .core import main
import sys
```


---

# configuration.py | Python | 1135L | 42 symbols | 9 imports | 64 comments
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

### class `class Parameter` `@dataclass(frozen=True)` (L22-51)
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
### fn `def defaults(scope: str) -> dict[str, Any]` (L177-188)
- @brief Shared input instructions appended to configuration command help.
- @brief Copy the defaults belonging to one scope.
- @details O(N) deep copy protecting schema defaults from nested mutation.
- @param scope {str} Global or Local.
- @return {dict[str, Any]} Independent default configuration object.
- @throws KeyError Unknown scope.
- @satisfies REQ-244, REQ-247, REQ-252
- @satisfies REQ-242, REQ-246

### fn `def resolve_path(path: str) -> tuple[list[str], Parameter]` (L189-214)
- @brief Resolve a colon path against the schema without filesystem I/O.
- @details O(D) traversal. Array indices must be canonical non-negative decimals. A dict node with an item schema accepts any non-empty token as a dynamic map key and descends to the item schema.
- @param path {str} Scope followed by optional fields, indices, and map keys.
- @return {tuple[list[str], Parameter]} Path tokens and terminal schema node.
- @throws ValueError Unknown scope, unknown field, empty segment, or invalid index.
- @satisfies REQ-244, REQ-248, REQ-267, REQ-268

### fn `def validate(value: Any, spec: Parameter, path: str) -> Any` (L215-259)
- @brief Validate and copy a canonical JSON value.
- @details O(N) recursive validation rejecting wrong types, unknown object fields, and invalid rule structures; compiles rule regexes. Dict nodes with an item schema validate every value against that item schema and accept arbitrary string keys. Normalizes only fields marked strip; performs no I/O.
- @param value {Any} Candidate JSON value.
- @param spec {Parameter} Expected type, children, and constraints.
- @param path {str} Diagnostic path.
- @return {Any} Independent normalized value.
- @throws ValueError Wrong type, unknown key, empty required string, invalid rule.
- @satisfies REQ-207, REQ-245, REQ-248

### fn `def parse_value(text: str, spec: Parameter, path: str) -> Any` (L260-278)
- @brief Decode one CLI value using the selected field type.
- @details O(N) parsing; plain strings stay literal; JSON strings and complex JSON values (objects, arrays, integers, floats, booleans) decode without shell evaluation so CLI strings are cast to strict schema types before persistence.
- @param text {str} One argument after shell processing.
- @param spec {Parameter} Selected schema node.
- @param path {str} Diagnostic path.
- @return {Any} Validated typed value.
- @throws ValueError Malformed JSON or schema mismatch.
- @satisfies REQ-245, REQ-248, REQ-252

### fn `def read_scope(path: Path, scope: str) -> dict[str, Any]` (L279-299)
- @brief Read one scope without creating files or inserting defaults.
- @details O(N) JSON decode plus validation; absent files yield an empty object; out-of-scope stored keys are ignored; invalid data fails closed.
- @param path {Path} Configuration file.
- @param scope {str} Schema scope.
- @return {dict[str, Any]} Canonical persisted values only.
- @throws OSError File cannot be read.
- @throws ValueError Invalid JSON, encoding, root object, or field values.
- @satisfies DES-006, REQ-015, REQ-097, REQ-248

### fn `def write_scope(path: Path, data: dict[str, Any]) -> None` (L300-327)
- @brief Atomically replace one validated configuration file.
- @details O(N) serialization; writes and fsyncs a private temporary file in the target directory then renames it over the target. Cleans the temporary file on failure and creates parent directories for this explicit mutation or bootstrapping path.
- @param path {Path} Selected destination.
- @param data {dict[str, Any]} Validated canonical scope object.
- @return {None} Persisted JSON ends with one newline.
- @throws OSError Directory creation, write, flush, or replace failure.
- @satisfies REQ-014, REQ-097, REQ-253, REQ-254, REQ-272

### fn `def descend(data: Any, parts: list[str]) -> Any` (L328-344)
- @brief Traverse existing JSON fields, indices, and map keys.
- @details O(D) traversal rejecting missing members and out-of-range indices.
- @param data {Any} Effective scope or subtree.
- @param parts {list[str]} Schema-validated relative path tokens.
- @return {Any} Referenced subtree; callers copy before mutation.
- @throws ValueError Missing field, map key, or out-of-range array index.
- @satisfies REQ-244, REQ-246, REQ-248, REQ-268

### fn `def change_scope(data: dict[str, Any], parts: list[str], value: Any,` (L345-386)
- @brief Compute a validated scope replacement without writing.
- @details O(N) copy plus validation; absent top-level values use defaults for nested changes; removing top-level keys restores defaults on the next read. Array row deletion re-indexes the list contiguously from zero, and out-of-range indices fail with the valid range and the ':append' hint.
- @param data {dict[str, Any]} Persisted canonical scope values.
- @param parts {list[str]} Schema-validated full path including the scope.
- @param value {Any} Parsed replacement; ignored when unset is True.
- @param unset {bool} Delete instead of assign.
- @return {dict[str, Any]} Validated scope after mutation.
- @throws ValueError Missing nested member, out-of-range index, or invalid structure.
- @satisfies REQ-245, REQ-247, REQ-248, REQ-269, REQ-270

### fn `def _array_index(parent: list[Any], parts: list[str], unset: bool) -> int` `priv` (L387-412)
- @brief Resolve one array index token with a strict bounds check.
- @details O(1); rejects non-canonical decimals and out-of-range indices with an English diagnostic carrying the valid range and the ':append alternative so scripts can self-correct.
- @param parent {list[Any]} Target array value.
- @param parts {list[str]} Full path including the scope; the last token is the index.
- @param unset {bool} True for deletions; selects the diagnostic verb.
- @return {int} Zero-based index inside the array.
- @throws ValueError Non-canonical index or index outside 0..len(parent)-1.
- @satisfies REQ-270

### fn `def _mutate_array(data: dict[str, Any], parts: list[str], value: Any,` `priv` (L413-453)
- @brief Append or insert one validated item into an array parameter.
- @details O(N) copy; backfills a missing top-level array from defaults, appends at the end or inserts at the requested position shifting later items down, and validates the resulting scope. Insert at the length equals append.
- @param data {dict[str, Any]} Persisted canonical scope values.
- @param parts {list[str]} Schema-validated array path including the scope.
- @param value {Any} Parsed and validated item value.
- @param mode {str} 'append' or 'insert'.
- @param index {int | None} Zero-based insert position for 'insert' mode.
- @return {tuple[dict[str, Any], int]} Validated scope and the assigned index.
- @throws ValueError Out-of-range insert position or invalid resulting structure.
- @satisfies REQ-265, REQ-266

### fn `def _split_set_target(raw: str) -> tuple[str, str, int | None]` `priv` (L454-471)
- @brief Split reserved append and insert tokens off a --set path.
- @details O(len(path)); recognizes the trailing ':append' or ':+' keyword and the ':insert:<Idx>' suffix with a canonical zero-based index; every other path is an assignment target.
- @param raw {str} Raw PATH operand of --set.
- @return {tuple[str, str, int | None]} Target path, mode ('assign', 'append', insert'), and the insert index when mode is 'insert'.
- @satisfies REQ-265, REQ-266

### fn `def _bootstrap_global(paths: dict[str, Path]) -> None` `priv` (L472-486)
- @brief Create the global configuration file with defaults when missing.
- @details O(1) existence probe plus one atomic default write; creates the directory tree through write_scope before any configuration command proceeds. The local workspace file is never created here.
- @param paths {dict[str, Path]} Global and Local file destinations.
- @return {None} Global config.json exists with schema defaults on return.
- @throws OSError Directory creation, write, or replace failure.
- @satisfies REQ-272

### fn `def _scalar_text(value: Any) -> str` `priv` (L487-505)
- @brief Render one value as JSON-style display text.
- @details O(1) for scalars; strings render JSON-quoted, booleans lowercase, containers compact JSON; credentials render unmasked plain text.
- @param value {Any} Configuration value.
- @return {str} Display text without code-like decorations.
- @satisfies REQ-250, REQ-274

### fn `def _default_note(value: Any, spec: Parameter) -> str` `priv` (L506-519)
- @brief Build the default or custom annotation for one value.
- @details O(1) deep equality against the schema default; custom notes carry the JSON-rendered default so --unset restoration is explicit.
- @param value {Any} Effective value.
- @param spec {Parameter} Schema node owning the default.
- @return {str} '(default)' or '(custom | default: <default>)'.
- @satisfies REQ-258

### fn `def _is_section(spec: Parameter) -> bool` `priv` (L520-528)
- @brief Report whether a schema node renders as a named section.
- @details O(1); sections are fixed-field dict nodes, excluding dynamic maps.
- @param spec {Parameter} Schema node.
- @return {bool} True for fixed-field object nodes.

### fn `def table(headers: list[str], rows: list[list[str]]) -> list[str]` (L529-558)
- @brief Render a rectangular box-drawing table with rounded borders.
- @details O(N) cell scan; callers pre-flatten cells to plain text so no code-like syntax appears; performs no I/O or width truncation. The outer border uses the rounded corners `╭` (top-left), `╮` (top-right), `╰` (bottom-left), and `╯` (bottom-right) with `│` vertical borders and `─` horizontal segments joined by `┬` on the top border and `┴` on the bottom border (REQ-344, REQ-346); the header-to-body separator is the double line `╞` + `═` segments joined by `╪` + `╡` (REQ-345). Body rows carry no separator rows between them.
- @param headers {list[str]} Column labels.
- @param rows {list[list[str]]} Rectangular string cells.
- @return {list[str]} Rounded top border, header, double-line separator, rows, and rounded closing border.
- @satisfies REQ-250, REQ-251, REQ-259, REQ-260, REQ-261, REQ-264, REQ-344, REQ-345, REQ-346

### fn `def _type_label(spec: Parameter) -> str` `priv` (L559-568)
- @brief Resolve the flat discovery label for one schema node.
- @details O(1) lookup; constrained fields label as Selection.
- @param spec {Parameter} Schema node.
- @return {str} English input-type label.
- @satisfies REQ-251

### fn `def _params_type_label(spec: Parameter) -> str` `priv` (L569-590)
- @brief Resolve the constrained type label used by --info headers.
- @details O(1); composes Array[...] and Map[String, ...] container labels and appends non-empty and boolean constraints to scalar bases.
- @param spec {Parameter} Schema node.
- @return {str} Bracketed English type and constraint label.
- @satisfies REQ-263

### fn `def _command_arg(text: str, style: str = "str") -> str` `priv` (L591-609)
- @brief Render one example value as a shell-safe command argument.
- @details O(len(text)); 'raw' emits bare tokens, 'json' single-quotes JSON payloads, 'str' double-quotes plain strings and falls back to single quotes when the text itself contains double quotes.
- @param text {str} Example text.
- @param style {str} One of 'str', 'json', 'raw'.
- @return {str} Copy-pasteable shell argument.
- @satisfies REQ-252, REQ-263, REQ-264

- var `TREE_INDENT = "    "` (L614)
- @brief Fixed four-character indentation unit of one tree depth level.
- @details Every rendered tree node adds exactly this unit below its parent,
so indentation derives exclusively from node depth (REQ-275).
- @satisfies REQ-275
- var `TREE_CONTINUATION = "│   "` (L620)
- @brief Continuation prefix rendered below a non-last tree node.
- @details Keeps the ancestor vertical guide above later siblings; equal in
width to TREE_INDENT so sibling alignment stays depth-derived (REQ-275).
- @satisfies REQ-275
- var `TREE_BRANCH = "├── "` (L624)
- @brief Connector prefix of a tree node followed by siblings.
- @satisfies REQ-277, REQ-279
- var `TREE_LAST_BRANCH = "└── "` (L628)
- @brief Connector prefix of the last tree node among its siblings.
- @satisfies REQ-277, REQ-279
### fn `def _tree_prefix(prefix: str, is_last: bool) -> tuple[str, str]` `priv` (L631-647)
- @brief Resolve the branch and child prefixes of one tree node.
- @details O(1) concatenation; every node adds exactly one four-character indentation unit below its parent using the standard `├── ` or `└── ` connector for the node line and `│ ` or four blanks for its children. The result depends only on the ancestor prefix and the sibling position, never on node name, value, or metadata text lengths.
- @param prefix {str} Ancestor continuation prefix.
- @param is_last {bool} Selects the `└── ` connector.
- @return {tuple[str, str]} Node branch prefix and its children depth prefix.
- @satisfies REQ-275, REQ-276

### fn `def _append_metadata(lines: list[str], prefix: str, entries: list[str],` `priv` (L648-669)
- @brief Append parameter metadata as fixed-depth tree children.
- @details O(N) emission; each entry renders exactly one four-character indentation unit below the owning parameter with the standard `├── ` connector, or `└── ` for the last entry when no later sibling follows so the tree stays strictly recursive. Entry text is emitted verbatim with no name-based padding.
- @param lines {list[str]} Output line accumulator.
- @param prefix {str} Depth prefix owned by the parameter children.
- @param entries {list[str]} Metadata texts in display order.
- @param has_siblings {bool} True when later siblings follow the metadata.
- @return {None} Appends rendered lines.
- @satisfies REQ-276, REQ-277

### fn `def _values_array(lines: list[str], branch: str, child: str, name: str,` `priv` (L670-704)
- @brief Append the --print rendering of one array parameter.
- @details O(N); emits the count header with row or cell target syntax and the Idx table one depth level below the parameter, or the empty-list hint with a copy-pasteable append command.
- @param lines {list[str]} Output line accumulator.
- @param branch {str} Tree connector prefix of the parameter line.
- @param child {str} Children depth prefix of the parameter.
- @param name {str} Parameter name printed verbatim as the path token.
- @param item {Parameter} Array element schema.
- @param value {list[Any]} Effective array value.
- @param path {str} Canonical colon path of the parameter.
- @return {None} Appends rendered lines.
- @satisfies REQ-250, REQ-260, REQ-261, REQ-262, REQ-276, REQ-278

### fn `def _values_map(lines: list[str], branch: str, child: str, name: str,` `priv` (L705-729)
- @brief Append the --print rendering of one dynamic map parameter.
- @details O(N); emits the entry-count header with key target syntax and the Key/Value table one depth level below the parameter, or the empty-map hint with a copy-pasteable set command.
- @param lines {list[str]} Output line accumulator.
- @param branch {str} Tree connector prefix of the parameter line.
- @param child {str} Children depth prefix of the parameter.
- @param name {str} Parameter name printed verbatim as the path token.
- @param value {dict[str, Any]} Effective map value.
- @param path {str} Canonical colon path of the parameter.
- @return {None} Appends rendered lines.
- @satisfies REQ-250, REQ-259, REQ-262, REQ-276, REQ-278

### fn `def _values_node(lines: list[str], name: str, spec: Parameter, value: Any,` `priv` (L730-776)
- @brief Append the --print rendering of one configuration node.
- @details O(subtree); sections recurse over their fields with the node child prefix, arrays and maps delegate to their renderers, and scalars plus selections print the value with the default or custom annotation; selection values add a table one depth level below the parameter. Indentation derives only from depth (REQ-275) and no name or value is padded (REQ-276).
- @param lines {list[str]} Output line accumulator.
- @param name {str} Node name printed verbatim as its CLI path token.
- @param spec {Parameter} Schema node.
- @param value {Any} Effective value at this node.
- @param prefix {str} Tree prefix inherited from the parent section.
- @param tokens {tuple[str, ...]} Canonical path tokens including the scope.
- @param is_last {bool} Selects the └── connector.
- @param file_path {Path | None} Scope file shown on scope-level badges.
- @return {None} Appends rendered lines.
- @satisfies REQ-250, REQ-257, REQ-258, REQ-259, REQ-275, REQ-276, REQ-278, REQ-279

### fn `def render_values_tree(values: dict[str, dict[str, Any]],` (L777-812)
- @brief Render the effective configuration as an annotated box tree.
- @details O(N); without root_path prints the Application_Configuration root header plus every scope; with root_path prints only that subtree. Sections carry canonical [Path: ...] badges, scalars carry default or custom annotations, and arrays, maps, and selections render as actionable tables. Indentation derives only from node depth with four characters per level (REQ-275) and no node name or value is padded (REQ-276).
- @param values {dict[str, dict[str, Any]]} Effective values per scope.
- @param paths {dict[str, Path] | None} Scope files shown on scope badges.
- @param root_path {str | None} Optional colon path restricting the output.
- @return {str} Unicode tree without trailing newline.
- @throws ValueError Invalid root_path.
- @satisfies DES-009, REQ-250, REQ-257, REQ-258, REQ-259, REQ-260, REQ-261, REQ-262, REQ-275, REQ-276, REQ-278, REQ-279

### fn `def _params_node(lines: list[str], name: str, spec: Parameter, prefix: str,` `priv` (L813-883)
- @brief Append the --info documentation rendering of one node.
- @details O(subtree); prints the '[<type and constraints>] <description> header, renders every metadata line and table as children exactly one four-character depth level deeper with standard `├── `/`└── ` connectors, and recurses into sections so child parameters nest under their parent. Indentation derives only from depth (REQ-275) and no name or value is padded (REQ-276).
- @param lines {list[str]} Output line accumulator.
- @param name {str} Node name printed verbatim as its CLI path token.
- @param spec {Parameter} Schema node.
- @param prefix {str} Tree prefix inherited from the parent section.
- @param tokens {tuple[str, ...]} Canonical path tokens including the scope.
- @param is_last {bool} Selects the └── connector.
- @return {None} Appends rendered lines.
- @satisfies REQ-251, REQ-263, REQ-264, REQ-275, REQ-276, REQ-277, REQ-278, REQ-279

### fn `def _params_array(lines: list[str], prefix: str, path: str, spec: Parameter,` `priv` (L884-929)
- @brief Append the --info documentation of one array parameter.
- @details O(item schema); object arrays add the Item Schema table one depth level below its labelled entry and the complete append, insert, update, reset, replace, delete, overwrite, and clear command set. Every entry is a fixed-depth child of the owning parameter with standard connectors.
- @param lines {list[str]} Output line accumulator.
- @param prefix {str} Depth prefix owned by the parameter children.
- @param path {str} Canonical colon path of the array parameter.
- @param spec {Parameter} Array schema node owning the whole-value example.
- @param item {Parameter} Array element schema.
- @return {None} Appends rendered lines.
- @satisfies REQ-251, REQ-264, REQ-277, REQ-278

### fn `def render_params_tree(root_path: str | None = None) -> str` (L930-953)
- @brief Render the schema-derived `--info` parameter documentation tree.
- @details O(N); without root_path prints the whole Application_Configuration documentation tree; with root_path prints only that subtree or parameter. Indentation derives only from node depth with four characters per level (REQ-275) and metadata renders as fixed-depth children (REQ-277).
- @param root_path {str | None} Optional colon path restricting the output.
- @return {str} Unicode tree without trailing newline.
- @throws ValueError Invalid root_path.
- @satisfies REQ-251, REQ-263, REQ-264, REQ-275, REQ-277, REQ-278, REQ-279

### fn `def print_raw(paths: dict[str, Path]) -> None` (L954-973)
- @brief Emit exact stored bytes with identification on stderr only.
- @details O(N) reads; missing files are reported and skipped. No decoding, JSON parsing, masking, reformatting, or added stdout newline.
- @param paths {dict[str, Path]} Selected scope paths in output order.
- @return {None} Writes file bytes to stdout.buffer.
- @throws OSError File read or output failure.
- @satisfies REQ-097, REQ-249, REQ-274

### fn `def _assign_confirmation(parts: list[str], spec: Parameter, value: Any,` `priv` (L974-1003)
- @brief Build the English confirmation line for one --set mutation.
- @details O(D) schema walks; row, cell, map-key, array, and map overwrites name the exact assigned target and index so output matches the --print identifiers.
- @param parts {list[str]} Canonical path tokens of the mutation target.
- @param spec {Parameter} Terminal schema node of the target.
- @param value {Any} Assigned value.
- @param target {str} Raw target path text.
- @return {str} Single-line English confirmation.
- @satisfies REQ-245, REQ-267, REQ-271

### fn `def _overwrite_confirmation(parts: list[str], spec: Parameter, value: Any) -> str` `priv` (L1004-1021)
- @brief Build the confirmation for a whole array or map overwrite.
- @details O(1); reports the item or key count and the resulting index range.
- @param parts {list[str]} Canonical path tokens of the overwritten container.
- @param spec {Parameter} Container schema node.
- @param value {Any} New container value.
- @return {str} Single-line English confirmation.
- @satisfies REQ-271

### fn `def _unset_confirmation(parts: list[str], spec: Parameter,` `priv` (L1022-1058)
- @brief Build the English confirmation line for one --unset mutation.
- @details O(D) schema walks; row deletions report the contiguous re-indexing, cell resets name the restored property, and container clears print a WARNING that defaults apply again.
- @param parts {list[str]} Canonical path tokens of the unset target.
- @param spec {Parameter} Terminal schema node of the target.
- @param result {dict[str, Any]} Validated scope after the mutation.
- @return {str} Single-line English confirmation.
- @satisfies REQ-247, REQ-269, REQ-271

### fn `def execute(args: list[str], paths: dict[str, Path]) -> None` (L1059-1136)
- @brief Execute one standalone configuration command.
- @details O(N) selected-scope processing. Bootstraps the missing global configuration file before every command; help and raw output avoid JSON reads; --print and --info accept one optional colon path restricting the tree; mutations validate fully before exactly one atomic write of the selected scope and print an English confirmation.
- @param args {list[str]} Command plus operands, or command plus --help.
- @param paths {dict[str, Path]} Global and Local file destinations.
- @return {None} Emits JSON, trees, raw bytes, help, or a confirmation.
- @throws ValueError Invalid command operands, path, input, or stored JSON.
- @throws OSError Configuration read, bootstrap, or write failure.
- @satisfies REQ-014, REQ-243, REQ-245, REQ-246, REQ-247, REQ-248, REQ-250, REQ-251, REQ-253, REQ-265, REQ-266, REQ-267, REQ-268, REQ-269, REQ-271, REQ-272

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`Parameter`|class|pub|22-51|class Parameter|
|`RULE`|var|pub|54||
|`SCHEMA`|var|pub|70||
|`TYPE_LABELS`|var|pub|126||
|`COMMAND_HELP`|var|pub|131||
|`defaults`|fn|pub|177-188|def defaults(scope: str) -> dict[str, Any]|
|`resolve_path`|fn|pub|189-214|def resolve_path(path: str) -> tuple[list[str], Parameter]|
|`validate`|fn|pub|215-259|def validate(value: Any, spec: Parameter, path: str) -> Any|
|`parse_value`|fn|pub|260-278|def parse_value(text: str, spec: Parameter, path: str) ->...|
|`read_scope`|fn|pub|279-299|def read_scope(path: Path, scope: str) -> dict[str, Any]|
|`write_scope`|fn|pub|300-327|def write_scope(path: Path, data: dict[str, Any]) -> None|
|`descend`|fn|pub|328-344|def descend(data: Any, parts: list[str]) -> Any|
|`change_scope`|fn|pub|345-386|def change_scope(data: dict[str, Any], parts: list[str], ...|
|`_array_index`|fn|priv|387-412|def _array_index(parent: list[Any], parts: list[str], uns...|
|`_mutate_array`|fn|priv|413-453|def _mutate_array(data: dict[str, Any], parts: list[str],...|
|`_split_set_target`|fn|priv|454-471|def _split_set_target(raw: str) -> tuple[str, str, int | ...|
|`_bootstrap_global`|fn|priv|472-486|def _bootstrap_global(paths: dict[str, Path]) -> None|
|`_scalar_text`|fn|priv|487-505|def _scalar_text(value: Any) -> str|
|`_default_note`|fn|priv|506-519|def _default_note(value: Any, spec: Parameter) -> str|
|`_is_section`|fn|priv|520-528|def _is_section(spec: Parameter) -> bool|
|`table`|fn|pub|529-558|def table(headers: list[str], rows: list[list[str]]) -> l...|
|`_type_label`|fn|priv|559-568|def _type_label(spec: Parameter) -> str|
|`_params_type_label`|fn|priv|569-590|def _params_type_label(spec: Parameter) -> str|
|`_command_arg`|fn|priv|591-609|def _command_arg(text: str, style: str = "str") -> str|
|`TREE_INDENT`|var|pub|614||
|`TREE_CONTINUATION`|var|pub|620||
|`TREE_BRANCH`|var|pub|624||
|`TREE_LAST_BRANCH`|var|pub|628||
|`_tree_prefix`|fn|priv|631-647|def _tree_prefix(prefix: str, is_last: bool) -> tuple[str...|
|`_append_metadata`|fn|priv|648-669|def _append_metadata(lines: list[str], prefix: str, entri...|
|`_values_array`|fn|priv|670-704|def _values_array(lines: list[str], branch: str, child: s...|
|`_values_map`|fn|priv|705-729|def _values_map(lines: list[str], branch: str, child: str...|
|`_values_node`|fn|priv|730-776|def _values_node(lines: list[str], name: str, spec: Param...|
|`render_values_tree`|fn|pub|777-812|def render_values_tree(values: dict[str, dict[str, Any]],|
|`_params_node`|fn|priv|813-883|def _params_node(lines: list[str], name: str, spec: Param...|
|`_params_array`|fn|priv|884-929|def _params_array(lines: list[str], prefix: str, path: st...|
|`render_params_tree`|fn|pub|930-953|def render_params_tree(root_path: str | None = None) -> str|
|`print_raw`|fn|pub|954-973|def print_raw(paths: dict[str, Path]) -> None|
|`_assign_confirmation`|fn|priv|974-1003|def _assign_confirmation(parts: list[str], spec: Paramete...|
|`_overwrite_confirmation`|fn|priv|1004-1021|def _overwrite_confirmation(parts: list[str], spec: Param...|
|`_unset_confirmation`|fn|priv|1022-1058|def _unset_confirmation(parts: list[str], spec: Parameter,|
|`execute`|fn|pub|1059-1136|def execute(args: list[str], paths: dict[str, Path]) -> None|


---

# core.py | Python | 6285L | 301 symbols | 19 imports | 1979 comments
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
from typing import Any, Dict, List, Optional, Tuple
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from git_alias import configuration
from git_alias import forest
```

## Definitions

- var `CONFIG_FILENAME = ".galias.conf"` (L35)
- @brief Repository-local configuration filename resolved from repository root.
- @details Value `.galias.conf` per DES-006/REQ-014; loaded by `load_cli_config`
and managed by `configuration.execute` for the five DES-006 local
keys (`master`, `develop`, `work`, `default_commit_module`, `ver_rules`).
No `.g.conf` fallback exists: backward compatibility is not implemented.
- @satisfies DES-006, DES-009, REQ-014, REQ-017
- var `GLOBAL_CONFIG_DIRECTORY = ".config/galias"` (L41)
- @brief Global configuration directory under `$HOME`.
- @details Value `.config/galias` after the `galias` distribution rename from
`git-alias`; combined with `$HOME` by `get_global_config_path` to
locate `config.json` (CTN-003, DES-006, REQ-186).
- @satisfies CTN-003, DES-006, REQ-186
- var `GLOBAL_CONFIG_FILENAME = "config.json"` (L43)
- @brief Constant `GLOBAL_CONFIG_FILENAME` used by CLI runtime paths and policies.
- var `UV_TOOL_NAME = "galias"` (L50)
- @brief Astral uv tool and distribution name for self-management flows.
- @details Value `galias` after the distribution rename from `git-alias`;
drives `uv tool install` (REQ-001), `uv tool uninstall` (REQ-002),
and the `~/.cache/<tool>` update-check cache directory (REQ-136).
- @satisfies REQ-001, REQ-002, REQ-136
- var `PYPI_PROJECT_NAME = UV_TOOL_NAME` (L58)
- @brief PyPI project name sourcing update checks and self-upgrade installs.
- @details Canonical PyPI distribution identifier equal to `UV_TOOL_NAME`;
composes the PyPI JSON API endpoint (REQ-124) and names the
`uv tool install` self-upgrade target (REQ-001). PyPI is the only
remote source used by default version verification and upgrades
(REQ-199).
- @satisfies REQ-001, REQ-124, REQ-199
- var `PYPI_LATEST_VERSION_API = f"https://pypi.org/pypi/{PYPI_PROJECT_NAME}/json"` (L64)
- @brief PyPI JSON API endpoint resolving the latest published version.
- @details Fixed endpoint `https://pypi.org/pypi/galias/json`; the update check
parses the latest version from its `info.version` JSON field
(REQ-124) and default checks query no other remote source (REQ-199).
- @satisfies REQ-124, REQ-199
- var `GITHUB_REPOSITORY = "Ogekuri/GAlias"` (L70)
- @brief Upstream GitHub repository hosting intermediate and test releases.
- @details Value `Ogekuri/GAlias`; composes the GitHub latest-release API
endpoint (REQ-204) and the git upgrade source (REQ-201). GitHub is
queried only by REQ-201 upgrades and REQ-202 version reporting.
- @satisfies REQ-201, REQ-202, REQ-204
- var `GITHUB_LATEST_RELEASE_API = (` (L79)
- @brief GitHub latest-release API endpoint for version reporting and upgrade tag resolution.
- @details Fixed endpoint `https://api.github.com/repos/Ogekuri/GAlias/releases/latest`;
`_fetch_github_latest_version` parses the release `tag_name` JSON
field stripping one leading `v` (REQ-204), and
`_fetch_github_latest_release_tag` returns the same `tag_name`
verbatim to select the REQ-209 upgrade ref (REQ-208). This endpoint
never participates in default update checks (REQ-199).
- @satisfies REQ-202, REQ-204, REQ-208, REQ-199
- var `GITHUB_UPGRADE_SOURCE = f"git+https://github.com/{GITHUB_REPOSITORY}"` (L88)
- @brief Git source specifier base for GitHub-sourced self-upgrades.
- @details Value `git+https://github.com/Ogekuri/GAlias`; consumed only by the
REQ-201 `--upgrade --develop` (equivalent `--dev`) flow, where
`_build_github_upgrade_command` appends the REQ-208-resolved
release tag as `@<tag>` to form the uv `--from` override (REQ-209).
- @satisfies REQ-201, REQ-209
- var `UV_TOOL_UPGRADE_COMMAND = (` (L97)
- @brief Self-upgrade command installing the latest PyPI release.
- @details Executes `uv tool install galias` with no forcing options so the
standard install/update process applies (REQ-001); the default
path carries no `--from` override, keeping PyPI the only default
upgrade source (REQ-199, REQ-201). The unforced path appends
`UV_TOOL_UPGRADE_RESOLVER_OPTIONS` and forced upgrades append
`UV_TOOL_FORCE_UPGRADE_OPTIONS` (REQ-001, REQ-236).
- @satisfies REQ-001, REQ-199, REQ-236
- var `UV_TOOL_UPGRADE_RESOLVER_OPTIONS = ("--upgrade",)` (L122)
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
- var `UV_TOOL_FORCE_UPGRADE_OPTIONS = ("--force", "--reinstall", "--refresh")` (L131)
- @brief Forcing options appended to `uv tool install` for forced self-upgrades.
- @details Tuple `("--force", "--reinstall", "--refresh")` appended to the
selected upgrade argv when `--upgrade --force` (optionally with
`--develop`/`--dev`) requests a forced download plus complete
reinstallation (REQ-236, REQ-237); never appended on the standard
unforced install path (REQ-001, REQ-209).
- @satisfies REQ-236, REQ-237
- var `UV_TOOL_UNINSTALL_COMMAND = ("uv", "tool", "uninstall", UV_TOOL_NAME)` (L133)
- @brief Constant `UV_TOOL_UNINSTALL_COMMAND` used by CLI runtime paths and policies.
- var `VERSION_CHECK_CACHE_FILE = (` (L136)
- @brief Constant `VERSION_CHECK_CACHE_FILE` used by CLI runtime paths and policies.
- var `VERSION_CHECK_IDLE_DELAY_SECONDS = 3600` (L143)
- @brief Constant `VERSION_CHECK_IDLE_DELAY_SECONDS` used by CLI runtime paths and policies.
- var `VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS = 86400` (L145)
- @brief Constant `VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS` used by CLI runtime paths and policies.
- var `VERSION_CHECK_TIMEOUT_SECONDS = 2.0` (L147)
- @brief Constant `VERSION_CHECK_TIMEOUT_SECONDS` used by CLI runtime paths and policies.
- var `VERSION_AVAILABLE_COLOR = "\033[92;1m"` (L149)
- @brief Constant `VERSION_AVAILABLE_COLOR` used by CLI runtime paths and policies.
- var `VERSION_ERROR_COLOR = "\033[31;1m"` (L151)
- @brief Constant `VERSION_ERROR_COLOR` used by CLI runtime paths and policies.
- var `ANSI_COLOR_RESET = "\033[0m"` (L153)
- @brief Constant `ANSI_COLOR_RESET` used by CLI runtime paths and policies.
- var `VERSION_REPORT_LABEL_WIDTH = 18` (L161)
- @brief Label field width aligning the `--ver`/`--version` report colon separator.
- @details Every `--ver`/`--version` report line left-justifies its label in this
many characters before appending `: <version>` (REQ-241); 18 characters
fit the longest label `Current Installed` (17 characters) plus one
separating blank so every `: ` separator aligns at column 20.
- @satisfies REQ-241
- var `DEFAULT_VER_RULES = [` (L165)
- @brief Constant `DEFAULT_VER_RULES` used by CLI runtime paths and policies.
- var `VERSION_CLEANUP_REGEXES = [` (L172)
- @brief Constant `VERSION_CLEANUP_REGEXES` used by CLI runtime paths and policies.
- var `VERSION_CLEANUP_PATTERNS = [re.compile(pattern) for pattern in VERSION_CLEANUP_REGEXES]` (L183)
- @brief Constant `VERSION_CLEANUP_PATTERNS` used by CLI runtime paths and policies.
- var `ANSI_ESCAPE_RE = re.compile(r"\x1b\[[0-9;]*m")` (L184)
- var `DEFAULT_GP_COMMAND = configuration.SCHEMA["Global"].fields["gp_command"].default` (L190)
- @brief Constant `DEFAULT_GP_COMMAND` used by CLI runtime paths and policies.
- @details Default terminal commit-graph launcher for the `gp` command pair
(REQ-186); imposed default value `gitui` per REQ-191.
- @satisfies REQ-191
- var `DEFAULT_GR_COMMAND = configuration.SCHEMA["Global"].fields["gr_command"].default` (L195)
- @brief Constant `DEFAULT_GR_COMMAND` used by CLI runtime paths and policies.
- @details Default terminal tag/decoration-graph launcher for the `gr`
command pair (REQ-186); imposed default value `tig` per REQ-191.
- @satisfies REQ-191
- var `GIT_DIFFTOOL_COMMAND = ("git", "difftool", "-d")` (L200)
- var `DEFAULT_CONFIG = configuration.defaults("Global") | configuration.defaults("Local")` (L206)
- @brief Constant `DEFAULT_CONFIG` used by CLI runtime paths and policies.
- @details O(N) deep copies from the shared schema; flat consumer interface
preserves existing alias algorithms and imposed command defaults.
- @satisfies REQ-191, REQ-192, REQ-242, REQ-253
- var `CONFIG = DEFAULT_CONFIG.copy()` (L210)
- @brief Constant `CONFIG` used by CLI runtime paths and policies.
- var `BRANCH_KEYS = ("master", "develop", "work")` (L213)
- @brief Constant `BRANCH_KEYS` used by CLI runtime paths and policies.
- var `LOCAL_CONFIG_KEYS = tuple(configuration.SCHEMA["Local"].fields)` (L215)
- @brief Constant `LOCAL_CONFIG_KEYS` used by CLI runtime paths and policies.
- var `GLOBAL_CONFIG_KEYS = tuple(configuration.SCHEMA["Global"].fields)` (L219)
- @brief Constant `GLOBAL_CONFIG_KEYS` used by CLI runtime paths and policies.
- @details Ordered key inventory derived from the canonical shared schema.
- @satisfies REQ-186, REQ-192, REQ-242
- var `MANAGEMENT_HELP = list(configuration.COMMAND_HELP.items()) + [` (L222)
- @brief Constant `MANAGEMENT_HELP` used by CLI runtime paths and policies.
### fn `def get_config_value(name)` (L235-238)
- @brief Execute `get_config_value` runtime logic for Git-Alias CLI.
- @details Executes `get_config_value` using deterministic CLI control-flow and explicit error propagation.
- @param name Input parameter consumed by `get_config_value`.
- @return Result emitted by `get_config_value` according to command contract.

### fn `def get_branch(name)` (L243-248)
- @brief Execute `get_branch` runtime logic for Git-Alias CLI.
- @details Executes `get_branch` using deterministic CLI control-flow and explicit error propagation.
- @param name Input parameter consumed by `get_branch`.
- @return Result emitted by `get_branch` according to command contract.

### fn `def get_editor()` (L252-255)
- @brief Execute `get_editor` runtime logic for Git-Alias CLI.
- @details Executes `get_editor` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `get_editor` according to command contract.

### fn `def _load_config_rules(key, fallback)` `priv` (L264-289)
- @brief Load rule pairs from the active configuration for a rule-bearing config key.
- @details O(N) object traversal; strips fields and drops invalid entries.
Negation patterns accept absent regex. Internal fallback pairs remain
unchanged; configured sequence entries are ignored. Only diagnostics use I/O.
- @param key {str} Configuration key to read from `CONFIG`.
- @param fallback {List[Tuple[str, str]]} Default rule list used when no valid entry remains.
- @return {List[Tuple[str, Optional[str]]]} Parsed `(pattern, regex)` rule pairs; negation entries carry `None` regex.
- @satisfies REQ-162, REQ-207

### fn `def get_version_rules()` (L293-296)
- @brief Execute `get_version_rules` runtime logic for Git-Alias CLI.
- @details Executes `get_version_rules` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `get_version_rules` according to command contract.

### fn `def get_cli_version()` (L300-311)
- @brief Execute `get_cli_version` runtime logic for Git-Alias CLI.
- @details Executes `get_cli_version` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `get_cli_version` according to command contract.

### fn `def _normalize_semver_text(text: str) -> str` `priv` (L316-322)
- @brief Execute `_normalize_semver_text` runtime logic for Git-Alias CLI.
- @details Executes `_normalize_semver_text` using deterministic CLI control-flow and explicit error propagation.
- @param text Input parameter consumed by `_normalize_semver_text`.
- @return Result emitted by `_normalize_semver_text` according to command contract.

### fn `def _format_version_report_line(label: str, version_text: str) -> str` `priv` (L335-338)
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

### fn `def _print_update_available_warning(` `priv` (L347-349)
- @brief Emit the standardized bright-green update warning for newer available versions.
- @details Formats the warning using the REQ-123 contract
`Update available: <latest> (installed: <current>)`,
applies ANSI bright-green color, and writes to stderr without altering process
control-flow.
- @param current Parsed current semantic version tuple `(major, minor, patch)`.
- @param latest_text Latest available semantic version text.
- @return None.

### fn `def _print_update_check_error(detail: str) -> None` `priv` (L367-373)
- @brief Emit a standardized bright-red update-check error message.
- @details Prefixes diagnostic payload with `Version check failed:` and applies ANSI
bright-red color formatting while preserving caller control-flow.
- @param detail Human-readable diagnostic detail.
- @return None.

### fn `def _resolve_release_api_url(repo_root: Path) -> str` `priv` (L380-384)
- @brief Resolve the fixed PyPI JSON API URL for update checks.
- @details Returns the constant PyPI endpoint configured for the program package.
The `repo_root` parameter is intentionally ignored to keep call sites stable.
- @param repo_root Repository root placeholder parameter.
- @return Full PyPI JSON API URL string.
- @satisfies REQ-124

### fn `def _fetch_pypi_latest_version(` `priv` (L399-400)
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

### fn `def _coerce_unix_timestamp(value: object) -> Optional[int]` `priv` (L431-436)
- @brief Coerce candidate JSON timestamp values into unix-second integers.
- @details Accepts numeric values (`int`/`float`) and converts them to integer unix
seconds; all non-numeric values are rejected.
- @param value Candidate timestamp value loaded from JSON cache payload.
- @return Parsed unix timestamp integer when numeric; otherwise `None`.

### fn `def _write_version_check_state(` `priv` (L445-448)
- @brief Persist update-check idle-time cache state to JSON file.
- @details Writes canonical fields `last_check_unix`, `last_check_human`,
`idle_until_unix`, and `idle_until_human` using second-precision
timestamps and emits standardized error diagnostics on I/O or timestamp failures.
- @param last_check_unix Unix timestamp of last successful version check.
- @param idle_until_unix Unix timestamp until next remote check is disabled.
- @return None.
- @satisfies REQ-126 REQ-131 REQ-136 REQ-137

### fn `def _write_version_check_error_state(` `priv` (L483-485)
- @brief Persist the canonical extended idle-time state for version-check errors.
- @details Reuses cached `last_check_unix` when available, normalizes missing or
invalid cached values to `0`, and writes `idle_until_unix = now_unix +
VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS` to suppress repeated failing
version checks across all terminal error branches.
- @param cache_data Parsed idle-time JSON object from prior state.
- @param now_unix Current unix timestamp captured by the active release-check attempt.
- @return None.
- @satisfies REQ-130 REQ-131 REQ-137

### fn `def check_for_newer_version(` (L509-513)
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

### fn `def _build_github_upgrade_command(tag: str, force: bool = False) -> Tuple[str, ...]` `priv` (L644-657)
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

### fn `def _github_failure_reason(exc: BaseException) -> str` `priv` (L673-694)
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

### fn `def _fetch_github_release_tag_with_reason(` `priv` (L712-713)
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

### fn `def _fetch_github_latest_release_tag(` `priv` (L760-761)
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

### fn `def _fetch_github_latest_version(` `priv` (L788-789)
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

### fn `def get_git_root()` (L823-846)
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

### fn `def get_config_path(root=None)` (L851-855)
- @brief Execute `get_config_path` runtime logic for Git-Alias CLI.
- @details Executes `get_config_path` using deterministic CLI control-flow and explicit error propagation.
- @param root Input parameter consumed by `get_config_path`.
- @return Result emitted by `get_config_path` according to command contract.

### fn `def get_global_config_path(home=None)` (L860-864)
- @brief Execute `get_global_config_path` runtime logic for Git-Alias CLI.
- @details Executes `get_global_config_path` using deterministic CLI control-flow and explicit error propagation.
- @param home Input parameter consumed by `get_global_config_path`.
- @return Result emitted by `get_global_config_path` according to command contract.

### fn `def _read_config_object(config_path)` `priv` (L869-887)
- @brief Execute `_read_config_object` runtime logic for Git-Alias CLI.
- @details Executes `_read_config_object` using deterministic CLI control-flow and explicit error propagation.
- @param config_path Input parameter consumed by `_read_config_object`.
- @return Result emitted by `_read_config_object` according to command contract.

### fn `def _apply_config_values(data, keys)` `priv` (L895-909)
- @brief Apply schema-validated values to the flat alias configuration.
- @details O(N) validation; invalid values leave defaults active and emit
diagnostics. Version-rule entry filtering remains in _load_config_rules.
- @param data {dict[str, Any]} Decoded configuration object.
- @param keys {tuple[str, ...]} Allowed scope key inventory.
- @return {None} Mutates CONFIG; never writes files.
- @satisfies DES-006, REQ-097, REQ-188, REQ-190, REQ-242

### fn `def load_cli_config(root=None, home=None)` (L915-927)
- @brief Execute `load_cli_config` runtime logic for Git-Alias CLI.
- @details Executes `load_cli_config` using deterministic CLI control-flow and explicit error propagation.
- @param root Input parameter consumed by `load_cli_config`.
- @param home Input parameter consumed by `load_cli_config`.
- @return Result emitted by `load_cli_config` according to command contract.

### fn `def _parse_config_command_parts(command_line: str, config_key: str) -> List[str]` `priv` (L937-948)
- @brief Parse one configured launcher command line into argv tokens.
- @details Applies shell-like tokenization to the configured command line,
rejects malformed quoting, and rejects empty argv sequences before process
execution dispatch.
- @param command_line `str` — configured launcher command line.
- @param config_key `str` — configuration key used in error messages.
- @return `List[str]` — parsed argv tokens.
- @exception RuntimeError Raised when the configured command line is invalid or empty.
- @satisfies REQ-156, REQ-159

### fn `def _find_windows_shell_script_path(executable: str) -> Optional[str]` `priv` (L957-980)
- @brief Resolve non-PATHEXT Windows shell-script launcher paths.
- @details Searches the configured `PATH` for an exact filename match when the
launcher is a Git Bash style script such as `gitk` with no executable
extension. This bypasses `shutil.which(...)` limitations on Windows for
shell-script launchers not covered by `PATHEXT`.
- @param executable `str` — configured launcher token before argument parsing.
- @return `Optional[str]` — POSIX-normalized script path when found; otherwise `None`.
- @satisfies CTN-002

### fn `def _resolve_windows_shell_command_prefix(executable: str) -> Optional[List[str]]` `priv` (L990-999)
- @brief Resolve a runnable Windows shell-script launcher prefix.
- @details Converts Git Bash style PATH entries such as `gitk` into a subprocess
argv prefix executable by Python on Windows. When a shell-script launcher is
detected, the command is executed through `sh` or `bash` so `subprocess.run`
does not fail with native Win32 executable lookup errors.
- @param executable `str` — configured launcher token before argument parsing.
- @return `Optional[List[str]]` — argv prefix `[shell_path, script_path]` when a
Windows shell-script launcher is available; otherwise `None`.
- @satisfies CTN-002

### fn `def _validated_config_command_parts(key: str, default_command: str) -> List[str]` `priv` (L1010-1023)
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

### fn `def _is_graphical_environment() -> bool` `priv` (L1031-1036)
- @brief Detect whether the current execution environment is graphical.
- @details Implements the REQ-187 environment classification: non-POSIX
platforms are graphical desktop sessions; POSIX platforms are
graphical only when `DISPLAY` or `WAYLAND_DISPLAY` is set non-empty.
- @return `bool` True for graphical environments; False for terminal environments.
- @note Complexity: O(1) environment inspection; no subprocess execution.
- @satisfies REQ-187

### fn `def _environment_config_command_parts(` `priv` (L1049-1050)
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

### fn `def _editor_base_command() -> List[str]` `priv` (L1068-1073)
- @brief Resolve the editor launcher command after executable validation.
- @details Returns the environment-selected validated editor argv sequence used
by the `ed` alias, choosing `edit_command_gfx` in graphical
environments per REQ-187/REQ-188.
- @return `List[str] — validated editor argv tokens.
- @exception RuntimeError Raised when the selected editor command is invalid or unavailable.
- @satisfies REQ-156, REQ-157, REQ-159, REQ-187

### fn `def run_editor_command(args)` (L1080-1083)
- @brief Execute `run_editor_command` runtime logic for Git-Alias CLI.
- @details Executes `run_editor_command` using deterministic CLI control-flow and explicit error propagation.
- @param args Input parameter consumed by `run_editor_command`.
- @return Result emitted by `run_editor_command` according to command contract.
- @exception RuntimeError Raised when the configured editor launcher is invalid or unavailable.
- @satisfies REQ-158, REQ-159

### fn `def _config_command_parts(key: str, default_command: str) -> List[str]` `priv` (L1094-1097)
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

- var `HELP_TEXTS = {` (L1100)
- @brief Constant `HELP_TEXTS` used by CLI runtime paths and policies.
- var `RESET_HELP_COMMANDS = {"rs", "rshrd", "rskep", "rsmix", "rsmrg", "rssft"}` (L1267)
- @brief Constant `RESET_HELP_COMMANDS` used by CLI runtime paths and policies.
- var `LSI_DEFAULT_EXCLUDED_DIRS = frozenset(` (L1273)
- @brief Default directory/file names excluded from `lsi` output.
- @details Immutable set of path-component names that `cmd_lsi` filters out
by default via exact-match. Filtering is bypassed when `--include-all` is passed.
- @satisfies REQ-120
- var `LSI_DEFAULT_EXCLUDED_DIR_SUFFIXES = (".egg-info",)` (L1310)
- @brief Default directory-name suffixes excluded from `lsi` output.
- @details Tuple of suffix strings that `cmd_lsi` uses for suffix-match filtering
on each path component. A path component ending with any suffix in this tuple
is excluded. Filtering is bypassed when `--include-all` is passed.
- @satisfies REQ-122
### fn `def _to_args(extra)` `priv` (L1317-1320)
- @brief Execute `_to_args` runtime logic for Git-Alias CLI.
- @details Executes `_to_args` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `_to_args`.
- @return Result emitted by `_to_args` according to command contract.

### class `class CommandExecutionError(RuntimeError)` : RuntimeError (L1323-1364)
- @brief Class `CommandExecutionError` models a typed runtime container/error boundary.
- @brief Execute `__init__` runtime logic for Git-Alias CLI.
- @details Captures subprocess execution metadata and exposes normalized human-readable failure text.
- @param self Input parameter consumed by `__init__`.
- @param exc Input parameter consumed by `__init__`.
- fn `def __init__(self, exc: subprocess.CalledProcessError)` `priv` (L1328-1335)
  - @brief Execute `__init__` runtime logic for Git-Alias CLI.
  - @param self Input parameter consumed by `__init__`.
  - @param exc Input parameter consumed by `__init__`.
  - @return Result emitted by `__init__` according to command contract.
- fn `def _format_message(self) -> str` `priv` (L1339-1349)
  - @brief Execute `_format_message` runtime logic for Git-Alias CLI.
  - @param self Input parameter consumed by `_format_message`.
  - @return Result emitted by `_format_message` according to command contract.
- fn `def _decode_stream(data) -> str` `priv` (L1354-1364)
  - @brief Execute `_decode_stream` runtime logic for Git-Alias CLI.
  - @param data Input parameter consumed by `_decode_stream`.
  - @return Result emitted by `_decode_stream` according to command contract.

### fn `def _run_checked(*popenargs, stream=False, **kwargs) -> Any` `priv` (L1379-1394)
- @brief Execute `_run_checked` runtime logic for Git-Alias CLI.
- @details Single external-command interception point (REQ-185): every external
process spawned by `core.py` executes through this wrapper. Default
mode runs `subprocess.run` with `check=True` and converts
`CalledProcessError` into `CommandExecutionError`; `stream=True` mode
returns a `subprocess.Popen` handle for streaming pipelines and
converts launch `OSError` into an explicit English `RuntimeError`.
- @param *popenargs Positional subprocess arguments (argv list plus extras).
- @param stream {bool} When True, spawn via `subprocess.Popen` for streaming use.
- @param **kwargs Forwarded subprocess keyword arguments (cwd, check, stdio).
- @return {Any} `CompletedProcess` in default mode; `Popen` handle in stream mode.
- @exception CommandExecutionError Raised in default mode on non-zero exit with check enabled.
- @exception RuntimeError Raised in stream mode when the process cannot launch.
- @satisfies REQ-185

### class `class VersionDetectionError(RuntimeError)` : RuntimeError (L1397-1400)
- @brief Class `VersionDetectionError` models a typed runtime container/error boundary.
- @details Represents deterministic failures encountered while resolving semantic versions from repository files.

### class `class ReleaseError(RuntimeError)` : RuntimeError (L1403-1406)
- @brief Class `ReleaseError` models a typed runtime container/error boundary.
- @details Represents release-flow precondition or orchestration failures.

### fn `def run_git_cmd(base_args, extra=None, cwd=None, **kwargs)` (L1414-1418)
- @brief Execute `run_git_cmd` runtime logic for Git-Alias CLI.
- @details Executes `run_git_cmd` using deterministic CLI control-flow and explicit error propagation.
- @param base_args Input parameter consumed by `run_git_cmd`.
- @param extra Input parameter consumed by `run_git_cmd`.
- @param cwd Input parameter consumed by `run_git_cmd`.
- @param **kwargs Input parameter consumed by `run_git_cmd`.
- @return Result emitted by `run_git_cmd` according to command contract.

### fn `def capture_git_output(base_args, cwd=None)` (L1424-1430)
- @brief Execute `capture_git_output` runtime logic for Git-Alias CLI.
- @details Executes `capture_git_output` using deterministic CLI control-flow and explicit error propagation.
- @param base_args Input parameter consumed by `capture_git_output`.
- @param cwd Input parameter consumed by `capture_git_output`.
- @return Result emitted by `capture_git_output` according to command contract.

### fn `def run_command(cmd, cwd=None)` (L1436-1439)
- @brief Execute `run_command` runtime logic for Git-Alias CLI.
- @details Executes `run_command` using deterministic CLI control-flow and explicit error propagation.
- @param cmd Input parameter consumed by `run_command`.
- @param cwd Input parameter consumed by `run_command`.
- @return Result emitted by `run_command` according to command contract.

### fn `def run_git_text(args, cwd=None, check=True)` (L1446-1463)
- @brief Execute `run_git_text` runtime logic for Git-Alias CLI.
- @details Executes `run_git_text` using deterministic CLI control-flow and explicit error propagation.
- @param args Input parameter consumed by `run_git_text`.
- @param cwd Input parameter consumed by `run_git_text`.
- @param check Input parameter consumed by `run_git_text`.
- @return Result emitted by `run_git_text` according to command contract.

### fn `def run_shell(command, cwd=None)` (L1469-1472)
- @brief Execute `run_shell` runtime logic for Git-Alias CLI.
- @details Executes `run_shell` using deterministic CLI control-flow and explicit error propagation.
- @param command Input parameter consumed by `run_shell`.
- @param cwd Input parameter consumed by `run_shell`.
- @return Result emitted by `run_shell` according to command contract.

### fn `def _git_status_lines()` `priv` (L1476-1488)
- @brief Execute `_git_status_lines` runtime logic for Git-Alias CLI.
- @details Executes `_git_status_lines` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `_git_status_lines` according to command contract.

### fn `def has_unstaged_changes(status_lines=None)` (L1493-1504)
- @brief Execute `has_unstaged_changes` runtime logic for Git-Alias CLI.
- @details Executes `has_unstaged_changes` using deterministic CLI control-flow and explicit error propagation.
- @param status_lines Input parameter consumed by `has_unstaged_changes`.
- @return Result emitted by `has_unstaged_changes` according to command contract.

### fn `def has_staged_changes(status_lines=None)` (L1509-1518)
- @brief Execute `has_staged_changes` runtime logic for Git-Alias CLI.
- @details Executes `has_staged_changes` using deterministic CLI control-flow and explicit error propagation.
- @param status_lines Input parameter consumed by `has_staged_changes`.
- @return Result emitted by `has_staged_changes` according to command contract.

- var `WIP_MESSAGE_RE = re.compile(r"^wip: work in progress\.$")` (L1524)
- @brief Constant `WIP_MESSAGE_RE` used by CLI runtime paths and policies.
### fn `def _refresh_remote_refs()` `priv` (L1539-1551)
- @brief Refresh remote-tracking references for the configured `origin` remote.
- @details Executes `git remote update origin` scoped to the single configured
remote instead of updating every configured remote (`git remote -v update`
updated all remotes and failed whenever any unrelated remote was
unreachable). Success is cached in `_REMOTE_REFS_UPDATED` so the fetch
runs at most once per CLI invocation; failure prints a non-fatal English
warning and leaves the cache unset so tolerant callers may retry.
- @return {bool} True when `origin` references were refreshed; False when the
update command failed (callers enforcing remote-state prerequisites
MUST treat False as fatal).
- @exception None; failures are reported via the boolean result and a stderr warning.
- @satisfies REQ-020

### fn `def _branch_remote_divergence(branch_key, remote="origin")` `priv` (L1557-1577)
- @brief Execute `_branch_remote_divergence` runtime logic for Git-Alias CLI.
- @details Executes `_branch_remote_divergence` using deterministic CLI control-flow and explicit error propagation.
- @param branch_key Input parameter consumed by `_branch_remote_divergence`.
- @param remote Input parameter consumed by `_branch_remote_divergence`.
- @return Result emitted by `_branch_remote_divergence` according to command contract.

### fn `def has_remote_branch_updates(branch_key, remote="origin")` (L1583-1587)
- @brief Execute `has_remote_branch_updates` runtime logic for Git-Alias CLI.
- @details Executes `has_remote_branch_updates` using deterministic CLI control-flow and explicit error propagation.
- @param branch_key Input parameter consumed by `has_remote_branch_updates`.
- @param remote Input parameter consumed by `has_remote_branch_updates`.
- @return Result emitted by `has_remote_branch_updates` according to command contract.

### fn `def has_remote_develop_updates()` (L1591-1594)
- @brief Execute `has_remote_develop_updates` runtime logic for Git-Alias CLI.
- @details Executes `has_remote_develop_updates` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `has_remote_develop_updates` according to command contract.

### fn `def has_remote_master_updates()` (L1598-1601)
- @brief Execute `has_remote_master_updates` runtime logic for Git-Alias CLI.
- @details Executes `has_remote_master_updates` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `has_remote_master_updates` according to command contract.

### fn `def _head_commit_message()` `priv` (L1605-1611)
- @brief Execute `_head_commit_message` runtime logic for Git-Alias CLI.
- @details Executes `_head_commit_message` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `_head_commit_message` according to command contract.

### fn `def _head_commit_hash()` `priv` (L1615-1621)
- @brief Execute `_head_commit_hash` runtime logic for Git-Alias CLI.
- @details Executes `_head_commit_hash` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `_head_commit_hash` according to command contract.

### fn `def _commit_exists_in_branch(commit_hash, branch_name)` `priv` (L1627-1639)
- @brief Execute `_commit_exists_in_branch` runtime logic for Git-Alias CLI.
- @details Executes `_commit_exists_in_branch` using deterministic CLI control-flow and explicit error propagation.
- @param commit_hash Input parameter consumed by `_commit_exists_in_branch`.
- @param branch_name Input parameter consumed by `_commit_exists_in_branch`.
- @return Result emitted by `_commit_exists_in_branch` according to command contract.

### fn `def _should_amend_existing_commit()` `priv` (L1643-1658)
- @brief Execute `_should_amend_existing_commit` runtime logic for Git-Alias CLI.
- @details Executes `_should_amend_existing_commit` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `_should_amend_existing_commit` according to command contract.

### fn `def is_inside_git_repo()` (L1662-1669)
- @brief Execute `is_inside_git_repo` runtime logic for Git-Alias CLI.
- @details Executes `is_inside_git_repo` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `is_inside_git_repo` according to command contract.

### class `class TagInfo` (L1674-1682)
- @brief Class `TagInfo` models a typed runtime container/error boundary.
- @brief Store raw tag name including `v` prefix when present.
- @brief Store ISO date string used for changelog section headers.
- @details Encapsulates tag identity, tag date, and resolved Git object identifier for changelog assembly.

### class `class WorktreeInfo` (L1687-1693)
- @brief Store normalized absolute worktree path.
- @brief Store associated local branch name or `None` for detached worktrees.

- var `DELIM = "\x1f"` (L1696)
- @brief Constant `DELIM` used by CLI runtime paths and policies.
- var `RECORD = "\x1e"` (L1699)
- @brief Constant `RECORD` used by CLI runtime paths and policies.
- var `SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")` (L1732)
- @brief Constant `SEMVER_RE` used by CLI runtime paths and policies.
- var `SECTION_EMOJI = {` (L1735)
- @brief Constant `SECTION_EMOJI` used by CLI runtime paths and policies.
### fn `def _tag_semver_tuple(tag_name: str) -> Optional[Tuple[int, int, int]]` `priv` (L1753-1756)
- @brief Execute `_tag_semver_tuple` runtime logic for Git-Alias CLI.
- @details Executes `_tag_semver_tuple` using deterministic CLI control-flow and explicit error propagation.
- @param tag_name Input parameter consumed by `_tag_semver_tuple`.
- @return Result emitted by `_tag_semver_tuple` according to command contract.

### fn `def _latest_supported_tag_name(tags: List[TagInfo]) -> Optional[str]` `priv` (L1761-1764)
- @brief Execute `_latest_supported_tag_name` runtime logic for Git-Alias CLI.
- @details Executes `_latest_supported_tag_name` using deterministic CLI control-flow and explicit error propagation.
- @param tags Input parameter consumed by `_latest_supported_tag_name`.
- @return Result emitted by `_latest_supported_tag_name` according to command contract.

### fn `def _is_minor_release_tag(tag_name: str) -> bool` `priv` (L1772-1779)
- @brief Predicate: tag is a minor release.
- @details Returns `True` when `tag_name` is a semver tag where `patch==0` AND `(major>=1 OR minor>=1)`,
i.e. version `>=0.1.0` with no patch component.
Patch releases (`patch>0`) and pre-0.1.0 tags (`0.0.x`) return `False`.
- @param tag_name Semver tag string, optionally prefixed with `v` (e.g. `v0.1.0`, `0.2.0`).
- @return `True` iff tag represents a minor release; `False` otherwise.
- @satisfies REQ-018, REQ-040

### fn `def _latest_patch_tag_after(` `priv` (L1788-1789)
- @brief Locate the chronologically latest patch tag after a given minor release.
- @details Scans `all_tags` (sorted chronologically, ascending) for tags that are NOT minor releases
and appear after `last_minor` in the list. When `last_minor` is `None`, scans all tags.
Returns the last qualifying `TagInfo` (most recent), or `None` if no patch exists.
- @param all_tags Full list of `TagInfo` sorted by date ascending (from `list_tags_sorted_by_date`).
- @param last_minor The last minor-release `TagInfo` to anchor the search; `None` means no minor exists.
- @return Most recent `TagInfo` that is not a minor release and appears after `last_minor`, or `None`.
- @satisfies REQ-040

### fn `def list_tags_sorted_by_date(` (L1807-1808)
- @brief Execute `list_tags_sorted_by_date` runtime logic for Git-Alias CLI.
- @details Executes `list_tags_sorted_by_date` using deterministic CLI control-flow and explicit error propagation.
- @param repo_root Input parameter consumed by `list_tags_sorted_by_date`.
- @param merged_ref Input parameter consumed by `list_tags_sorted_by_date`.
- @return Result emitted by `list_tags_sorted_by_date` according to command contract.

### fn `def git_log_subjects(repo_root: Path, rev_range: str) -> List[str]` (L1838-1849)
- @brief Execute `git_log_subjects` runtime logic for Git-Alias CLI.
- @details Executes `git_log_subjects` using deterministic CLI control-flow and explicit error propagation.
Reads full commit messages (subject + body) to preserve multiline conventional descriptions.
- @param repo_root Input parameter consumed by `git_log_subjects`.
- @param rev_range Input parameter consumed by `git_log_subjects`.
- @return Result emitted by `git_log_subjects` according to command contract.

### fn `def parse_conventional_commit(` (L1855-1856)
- @brief Execute `parse_conventional_commit` runtime logic for Git-Alias CLI.
- @details Parses a conventional-commit header with optional scope and optional breaking marker (`!`),
then returns extracted type/scope/breaking/description fields for changelog rendering.
- @param message Raw commit message text (subject and optional body).
- @return Tuple `(type, scope, breaking, description)` when message is parseable; otherwise `None`.

### fn `def _format_changelog_description(desc: str) -> List[str]` `priv` (L1887-1910)
- @brief Normalize a commit description for readable changelog entry rendering.
- @details Removes `Co-authored-by:` trailer lines (REQ-044), drops empty lines (REQ-044),
and trims surrounding whitespace on every line. The first line is kept verbatim.
From the second line on, non-bullet lines are preserved verbatim (REQ-232); every
line starting with a markdown bullet marker (`-`, `*`, `+`, `1.`, `1)` plus
whitespace) has its marker stripped (REQ-234), and each maximal run of
consecutive bullet items is collapsed into one line whose item texts are
joined by `'; '` (REQ-235) so multiline commit text stays readable inside
the changelog top-level bullet.
- @param desc {str} Parsed commit description text (subject remainder plus body).
- @return {List[str]} Ordered non-empty rendered description lines; no continuation
line carries a leading markdown bullet marker.
- @note Complexity: O(L) where L is the number of description lines.
- @note A lone bullet marker without trailing whitespace does not match the marker
regex and is treated as non-bullet text.
- @see categorize_commit
- @satisfies REQ-044, REQ-232, REQ-234, REQ-235

### fn `def categorize_commit(subject: str) -> Tuple[Optional[str], str]` (L1928-1957)
- @brief Map a conventional commit message to a changelog section and formatted entry.
- @details Parses the conventional header and renders one top-level bullet:
`- <description> *(<scope>)*` when scope is present, `- <description>`
otherwise (REQ-078). Cleaned description lines after the first are
indented by two spaces to align with the bullet text (REQ-232); markdown
bullet-marker runs are flattened into `'; '`-joined lines
(REQ-234, REQ-235); entry blocks
never carry blank separator lines because `generate_section_for_range`
appends entries contiguously (REQ-233). When the breaking marker is
present, the first description line is prefixed with `BREAKING CHANGE: `.
- @param subject {str} Conventional commit message string (subject plus optional body).
- @return {Tuple[Optional[str], str]} `(section, line)`: `section` is the changelog
section name or `None` if type is unmapped or ignored; `line` is the
formatted entry string or `""` when section is `None`.
- @note Complexity: O(L) where L is the number of description lines.
- @see _format_changelog_description, generate_section_for_range
- @satisfies REQ-078, REQ-232, REQ-233, REQ-234, REQ-235

### fn `def _extract_release_version(subject: str) -> Optional[str]` `priv` (L1962-1972)
- @brief Execute `_extract_release_version` runtime logic for Git-Alias CLI.
- @details Executes `_extract_release_version` using deterministic CLI control-flow and explicit error propagation.
- @param subject Input parameter consumed by `_extract_release_version`.
- @return Result emitted by `_extract_release_version` according to command contract.

### fn `def _is_release_marker_commit(subject: str) -> bool` `priv` (L1977-1980)
- @brief Execute `_is_release_marker_commit` runtime logic for Git-Alias CLI.
- @details Executes `_is_release_marker_commit` using deterministic CLI control-flow and explicit error propagation.
- @param subject Input parameter consumed by `_is_release_marker_commit`.
- @return Result emitted by `_is_release_marker_commit` according to command contract.

### fn `def generate_section_for_range(` (L1989-1994)
- @brief Execute `generate_section_for_range` runtime logic for Git-Alias CLI.
- @details Executes `generate_section_for_range` using deterministic CLI control-flow and explicit error propagation.
- @param repo_root Input parameter consumed by `generate_section_for_range`.
- @param title Input parameter consumed by `generate_section_for_range`.
- @param date_s Input parameter consumed by `generate_section_for_range`.
- @param rev_range Input parameter consumed by `generate_section_for_range`.
- @param expected_version Input parameter consumed by `generate_section_for_range`.
- @return Result emitted by `generate_section_for_range` according to command contract.

### fn `def _get_remote_name_for_branch(branch_name: str, repo_root: Path) -> str` `priv` (L2042-2050)
- @brief Resolve the git remote name configured for a given branch.
- @details Queries `git config branch.<branch_name>.remote` via a local git command.
Returns `origin` as fallback when the config key is absent or the command fails.
No network operations are performed.
- @param branch_name Local branch name whose configured remote is requested (e.g. `"master"`).
- @param repo_root Absolute path used as CWD for the git config query.
- @return Remote name string; never empty (falls back to `"origin"`).
- @satisfies REQ-046

### fn `def _extract_owner_repo(remote_url: str) -> Optional[Tuple[str, str]]` `priv` (L2058-2082)
- @brief Resolve the normalized HTTPS base URL from the master branch's configured remote.
- @details Parses both SSH (`git@<host>:<owner>/<repo>[.git]`) and HTTPS
(`https://<host>/<owner>/<repo>[.git]`) formats, plus URI-style SSH forms
(`ssh://git@<host>/<owner>/<repo>[.git]`, `git+ssh://...`), and extracts
`<owner>` and `<repo>` through deterministic string parsing.
- @param remote_url Raw git remote URL string.
- @return Tuple `(owner, repo)` when parsing succeeds; otherwise `None`.

### fn `def _canonical_origin_base(repo_root: Path) -> Optional[str]` `priv` (L2092-2107)
- @brief Resolve normalized GitHub URL base from the master-branch configured remote.
- @details Determines remote name using `_get_remote_name_for_branch` with the configured
master branch, then executes local `git remote get-url <remote>` command.
If command execution fails or URL parsing fails, returns `None`.
On success, always emits `https://github.com/<owner>/<repo>` for changelog templates.
No network operation is performed; all data is derived from local git metadata.
- @param repo_root Absolute path to the repository root used as CWD for all git commands.
- @return Normalized HTTPS base URL string (no trailing `.git`), or `None` on failure.
- @satisfies REQ-043, REQ-046

### fn `def get_origin_compare_url(` (L2114-2115)
- @brief Execute `get_origin_compare_url` runtime logic for Git-Alias CLI.
- @details Executes `get_origin_compare_url` using deterministic CLI control-flow and explicit error propagation.
- @param base_url Input parameter consumed by `get_origin_compare_url`.
- @param prev_tag Input parameter consumed by `get_origin_compare_url`.
- @param tag Input parameter consumed by `get_origin_compare_url`.
- @return Result emitted by `get_origin_compare_url` according to command contract.

### fn `def get_release_page_url(base_url: Optional[str], tag: str) -> Optional[str]` (L2129-2134)
- @brief Execute `get_release_page_url` runtime logic for Git-Alias CLI.
- @details Executes `get_release_page_url` using deterministic CLI control-flow and explicit error propagation.
- @param base_url Input parameter consumed by `get_release_page_url`.
- @param tag Input parameter consumed by `get_release_page_url`.
- @return Result emitted by `get_release_page_url` according to command contract.

### fn `def build_history_section(` (L2142-2146)
- @brief Execute `build_history_section` runtime logic for Git-Alias CLI.
- @details Executes `build_history_section` using deterministic CLI control-flow and explicit error propagation.
- @param repo_root Input parameter consumed by `build_history_section`.
- @param tags Input parameter consumed by `build_history_section`.
- @param include_unreleased Input parameter consumed by `build_history_section`.
- @param include_unreleased_link Input parameter consumed by `build_history_section`.
- @return Result emitted by `build_history_section` according to command contract.

### fn `def generate_changelog_document(` (L2196-2197)
- @brief Generate the full CHANGELOG.md document from repository tags and commits.
- @brief Execute `generate_changelog_document` runtime logic for Git-Alias CLI.
- @details Groups commits by minor release (semver where `patch=0` AND version `>=0.1.0`).
By default only minor releases appear; the document body is empty when none exist.
With `include_patch=True`, prepends the latest patch release after the last minor
(or the latest patch overall when no minor exists) including all commits in that range.
Releases are ordered reverse-chronologically in the output.
`# History` contains only the version tags present in the changelog body:
minor tags when `include_patch=False`; minor tags plus the latest patch when
`include_patch=True`. Diff links in `# History` use the same ranges as the
corresponding changelog sections. History generation can be disabled by flag.
- @details Executes `generate_changelog_document` using deterministic CLI control-flow and explicit error propagation.
- @param repo_root Absolute path to the repository root used as CWD for all git commands.
- @param include_patch When `True`, prepend the latest patch release section to the document.
- @param disable_history When `True`, omit `# History` section from output.
- @param repo_root Input parameter consumed by `generate_changelog_document`.
- @param include_patch Input parameter consumed by `generate_changelog_document`.
- @param disable_history Input parameter consumed by `generate_changelog_document`.
- @return Complete `CHANGELOG.md` string content, terminated with a newline.
- @return Result emitted by `generate_changelog_document` according to command contract.
- @satisfies REQ-018, REQ-040, REQ-041, REQ-043, REQ-068, REQ-069, REQ-070

### class `class VersionRuleContext` `@dataclass(frozen=True)` (L2269-2276)

### fn `def _normalize_version_rule_pattern(pattern: str) -> str` `priv` (L2284-2295)
- @brief Normalize a `ver_rules` pattern to the internal pathspec matching form.
- @details Strips surrounding blanks, strips a leading `./`, and anchors patterns containing `/`
to repository root by prefixing `/` when missing. Backslash sequences are preserved
verbatim so pathspec gitignore-style matching applies gitignore(5) escape semantics.
- @param pattern {str} Input pattern string from configuration.
- @return {str} Normalized pathspec-compatible pattern string; empty string when input is blank.
- @satisfies REQ-160, REQ-164

### fn `def _split_negation_pattern(pattern: str) -> Tuple[bool, str]` `priv` (L2302-2308)
- @brief Split a `ver_rules` pattern into its negation flag and matching base pattern.
- @details Detects the gitignore(5)-style negation prefix `!` in the raw pattern text and
returns the remainder used for exclusion matching.
- @param pattern {str} Raw pattern string from configuration.
- @return {Tuple[bool, str]} `(True, remainder)` when the pattern starts with `!`; `(False, pattern)` otherwise.
- @satisfies REQ-161

### fn `def _version_pathspec_matches(spec, normalized_pattern: str, relative: str) -> bool` `priv` (L2316-2326)
- @brief Evaluate pathspec membership for one repository-relative path.
- @details Applies the spec match and retries with a leading `/` for root-anchored patterns,
mirroring the anchored-pattern matching contract of the inventory walker.
- @param spec {pathspec.PathSpec} Compiled pathspec used for matching.
- @param normalized_pattern {str} Normalized pattern that produced `spec`.
- @param relative {str} Repository-relative POSIX path under evaluation.
- @return {bool} True when the path matches the spec.

### fn `def _build_version_negation_specs(rules) -> List` `priv` (L2335-2349)
- @brief Compile exclusion pathspecs from negation `ver_rules` patterns.
- @details Collects every rule pattern starting with `!`, strips the prefix, normalizes the
remainder with the shared normalization contract, and compiles each base pattern
as a positive gitignore-style spec via the supported pathspec `gitignore`
registered style (the legacy `gitwildmatch` name is deprecated by pathspec).
- @param rules {List[Tuple[str, Optional[str]]]} Parsed `(pattern, regex)` rule pairs.
- @return {List[pathspec.PathSpec]} Compiled exclusion pathspecs; empty when no negation pattern is configured.
- @satisfies REQ-161

### fn `def _version_path_is_negated(relative: str, negation_specs) -> bool` `priv` (L2357-2363)
- @brief Report whether a repository-relative path is excluded by a negation pattern.
- @details Evaluates each compiled negation spec directly and with a leading `/` prefix so
root-anchored exclusion bases match repository-relative paths.
- @param relative {str} Repository-relative POSIX path under evaluation.
- @param negation_specs {List[pathspec.PathSpec]} Compiled exclusion pathspecs.
- @return {bool} True when any negation spec matches the path.
- @satisfies REQ-161, REQ-163

### fn `def _build_version_file_inventory(root: Path) -> List[Tuple[Path, str]]` `priv` (L2369-2396)
- @brief Build a deduplicated repository file inventory for version rule evaluation.
- @details Executes a single `git ls-files` query from repository root, filters to existing files only,
applies hardcoded exclusion regexes, normalizes relative paths, and deduplicates by resolved path.
- @param root Repository root path used as traversal anchor.
- @return List of tuples `(absolute_path, normalized_relative_path)` used by downstream matchers.

### fn `def _collect_version_files(root, pattern, *, inventory=None, negation_specs=())` `priv` (L2407-2425)
- @brief Collect repository files matched by one `ver_rules` pattern.
- @details Normalizes the pattern, applies pathspec gitignore-style matching over the tracked-file
inventory, and drops candidates excluded by any compiled negation spec. Uses the
precomputed inventory when provided to avoid repeated repository traversals.
- @param root {Path} Repository root path used as traversal anchor.
- @param pattern {str} Inclusion pattern string from configuration (never starting with `!`).
- @param inventory {Optional[List[Tuple[Path, str]]]} Precomputed `(path, normalized_relative_path)` list.
- @param negation_specs {List[pathspec.PathSpec]} Compiled exclusion pathspecs applied before matching.
- @return {List[Path]} Matched, non-excluded file paths in inventory order.
- @satisfies REQ-161, REQ-163, REQ-164

### fn `def _is_version_path_excluded(relative_path: str) -> bool` `priv` (L2430-2433)
- @brief Execute `_is_version_path_excluded` runtime logic for Git-Alias CLI.
- @details Executes `_is_version_path_excluded` using deterministic CLI control-flow and explicit error propagation.
- @param relative_path Input parameter consumed by `_is_version_path_excluded`.
- @return Result emitted by `_is_version_path_excluded` according to command contract.

### fn `def _iter_versions_in_text(text, compiled_regexes)` `priv` (L2439-2450)
- @brief Execute `_iter_versions_in_text` runtime logic for Git-Alias CLI.
- @details Executes `_iter_versions_in_text` using deterministic CLI control-flow and explicit error propagation.
- @param text Input parameter consumed by `_iter_versions_in_text`.
- @param compiled_regexes Input parameter consumed by `_iter_versions_in_text`.
- @return Result emitted by `_iter_versions_in_text` according to command contract.

### fn `def _read_version_file_text(` `priv` (L2457-2458)
- @brief Read and cache UTF-8 text content for a version-managed file.
- @details Loads file content with UTF-8 decoding; falls back to `errors="ignore"` on decode failures.
Emits deterministic stderr diagnostics on I/O failure and returns `None` for caller-managed skip logic.
- @param file_path Absolute path of the file to read.
- @param text_cache Optional mutable cache keyed by `Path` to avoid duplicate reads across phases.
- @return File text payload or `None` when file cannot be read.

### fn `def _prepare_version_rule_contexts(` `priv` (L2485-2486)
- @brief Build reusable per-rule contexts for canonical version evaluation workflows.
- @details Compiles exclusion pathspecs from negation rules, skips negation rules from context
generation, and resolves matched files plus compiled regex for each inclusion rule.
Preserves error contracts for unmatched patterns and invalid regex declarations.
- @param root {Path} Repository root path used for relative-path rendering.
- @param rules {List[Tuple[str, Optional[str]]]} Sequence of `(pattern, regex)` tuples; negation
patterns (`!` prefix) contribute exclusions and never produce contexts.
- @param inventory {Optional[List[Tuple[Path, str]]]} Precomputed inventory to avoid repeated filesystem traversal.
- @return {List[VersionRuleContext]} Ordered list of `VersionRuleContext` objects aligned to inclusion rule order.
- @throws VersionDetectionError when a rule matches no files or contains an invalid regex.
- @satisfies REQ-161, REQ-162, REQ-163

### fn `def _determine_canonical_version(` `priv` (L2537-2544)
- @brief Execute `_determine_canonical_version` runtime logic for Git-Alias CLI.
- @details Executes `_determine_canonical_version` using deterministic CLI control-flow and explicit error propagation.
- @param root Input parameter consumed by `_determine_canonical_version`.
- @param rules Input parameter consumed by `_determine_canonical_version`.
- @param verbose Input parameter consumed by `_determine_canonical_version`.
- @param debug Input parameter consumed by `_determine_canonical_version`.
- @param contexts Optional precomputed `VersionRuleContext` list for reuse across phases.
- @param text_cache Optional mutable cache keyed by file path to avoid duplicate reads.
- @return Result emitted by `_determine_canonical_version` according to command contract.

### fn `def _parse_semver_tuple(text: str) -> Optional[Tuple[int, int, int]]` `priv` (L2597-2603)
- @brief Execute `_parse_semver_tuple` runtime logic for Git-Alias CLI.
- @details Executes `_parse_semver_tuple` using deterministic CLI control-flow and explicit error propagation.
- @param text Input parameter consumed by `_parse_semver_tuple`.
- @return Result emitted by `_parse_semver_tuple` according to command contract.

### fn `def _replace_versions_in_text(text, compiled_regex, replacement)` `priv` (L2610-2625)
- @brief Execute `_replace_versions_in_text` runtime logic for Git-Alias CLI.
- @details Executes `_replace_versions_in_text` using deterministic CLI control-flow and explicit error propagation.
- @param text Input parameter consumed by `_replace_versions_in_text`.
- @param compiled_regex Input parameter consumed by `_replace_versions_in_text`.
- @param replacement Input parameter consumed by `_replace_versions_in_text`.
- @return Result emitted by `_replace_versions_in_text` according to command contract.

### fn `def _current_branch_name()` `priv` (L2629-2641)
- @brief Execute `_current_branch_name` runtime logic for Git-Alias CLI.
- @details Executes `_current_branch_name` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `_current_branch_name` according to command contract.

### fn `def _ref_exists(ref_name)` `priv` (L2646-2655)
- @brief Execute `_ref_exists` runtime logic for Git-Alias CLI.
- @details Executes `_ref_exists` using deterministic CLI control-flow and explicit error propagation.
- @param ref_name Input parameter consumed by `_ref_exists`.
- @return Result emitted by `_ref_exists` according to command contract.

### fn `def _local_branch_exists(branch_name)` `priv` (L2660-2663)
- @brief Execute `_local_branch_exists` runtime logic for Git-Alias CLI.
- @details Executes `_local_branch_exists` using deterministic CLI control-flow and explicit error propagation.
- @param branch_name Input parameter consumed by `_local_branch_exists`.
- @return Result emitted by `_local_branch_exists` according to command contract.

### fn `def _remote_branch_exists(branch_name)` `priv` (L2668-2671)
- @brief Execute `_remote_branch_exists` runtime logic for Git-Alias CLI.
- @details Executes `_remote_branch_exists` using deterministic CLI control-flow and explicit error propagation.
- @param branch_name Input parameter consumed by `_remote_branch_exists`.
- @return Result emitted by `_remote_branch_exists` according to command contract.

### fn `def _list_worktree_associations() -> List[WorktreeInfo]` `priv` (L2679-2704)
- @brief Parse worktree porcelain output into deterministic association records.
- @details Executes `git worktree list --porcelain`, extracts `worktree <path>` and optional
`branch refs/heads/<name>` fields, normalizes paths via `Path.resolve()`, and preserves
entry order for deterministic downstream matching and diagnostics.
- @return `List[WorktreeInfo]` parsed from repository worktree metadata.
- @exception RuntimeError Propagates git query failures from `run_git_text`.
- @satisfies REQ-139

### fn `def _find_worktree_for_branch(` `priv` (L2712-2713)
- @brief Resolve the association record bound to a local branch name.
- @details Scans parsed worktree metadata and returns the first worktree whose `branch_name`
equals the requested local branch.
- @param branch_name `str` — local branch name to resolve.
- @param associations `List[WorktreeInfo]` — parsed worktree metadata snapshot.
- @return `Optional[WorktreeInfo]` matching association or `None`.
- @satisfies REQ-139

### fn `def _find_association_for_worktree(` `priv` (L2728-2729)
- @brief Resolve the association record bound to a target worktree path.
- @details Normalizes the user-provided path via `Path.resolve()` and returns the matching parsed
worktree record when present.
- @param worktree_arg `str` — CLI worktree operand.
- @param associations `List[WorktreeInfo]` — parsed worktree metadata snapshot.
- @return `Optional[WorktreeInfo]` matching association or `None`.
- @satisfies REQ-139

### fn `def _parse_bd_target(args: List[str]) -> Tuple[str, bool]` `priv` (L2745-2759)
- @brief Validate branch-delete CLI operands and optional force mode.
- @details Accepts exactly one branch operand with an optional leading `--force`, rejects all other
flags and extra operands, and emits deterministic English diagnostics on invalid input.
- @param args `List[str]` — CLI operands after `bd`.
- @return `Tuple[str, bool]` normalized branch target and force-mode flag.
- @exception SystemExit Exit code 1 on invalid operands.
- @satisfies REQ-019

### fn `def _parse_wtd_target(args: List[str]) -> Tuple[str, bool]` `priv` (L2767-2781)
- @brief Validate worktree-delete CLI operands and optional force mode.
- @details Accepts exactly one worktree operand with an optional leading `--force`, rejects all
other flags and extra operands, and emits deterministic English diagnostics on invalid input.
- @param args `List[str]` — CLI operands after `wtd`.
- @return `Tuple[str, bool]` normalized worktree target operand and force-mode flag.
- @exception SystemExit Exit code 1 on invalid operands.
- @satisfies REQ-077

### fn `def _preflight_branch_delete(branch_name: str, alias: str) -> None` `priv` (L2791-2822)
- @brief Preflight branch deletion without mutating repository state.
- @details Resolves the branch tip commit, verifies that an upstream branch exists and contains the
tip or that the tip is reachable from `HEAD`, and converts any git failure into deterministic
English diagnostics suitable for the all-or-nothing coordinated deletion flow.
- @param branch_name `str` — local branch target.
- @param alias `str` — user-facing alias token used in diagnostics.
- @return `None` when branch deletion is safe without force.
- @exception SystemExit Exit code 1 when the branch cannot be deleted without force.
- @satisfies REQ-138, REQ-140

### fn `def _preflight_worktree_delete(worktree_path: Path, alias: str) -> None` `priv` (L2832-2860)
- @brief Preflight worktree removal without mutating repository state.
- @details Rejects deletion of the main repository worktree, ensures the target path is a registered
linked worktree, and verifies that `git status --porcelain` executed inside the worktree
is empty so `git worktree remove` can proceed without force.
- @param worktree_path `Path` — normalized absolute worktree target.
- @param alias `str` — user-facing alias token used in diagnostics.
- @return `None` when worktree removal is safe without force.
- @exception SystemExit Exit code 1 when the worktree cannot be deleted without force.
- @satisfies REQ-140, REQ-143

### fn `def _print_paired_delete_success(worktree_path: Path, branch_name: str) -> None` `priv` (L2868-2872)
- @brief Print paired branch/worktree deletion evidence.
- @details Emits deterministic English stdout lines identifying both deleted resources after the
coordinated deletion path completes successfully.
- @param worktree_path `Path` — deleted worktree path.
- @param branch_name `str` — deleted local branch name.
- @return `None`; side-effect: stdout output.
- @satisfies REQ-142

### fn `def _delete_associated_branch_and_worktree(` `priv` (L2883-2884)
- @brief Execute coordinated deletion for an associated worktree/branch pair.
- @details When `force_delete` is disabled, preflights both deletion operations before mutating
repository state. Always removes the worktree first and the branch second because the
branch cannot be deleted while an associated worktree still exists.
- @param worktree_info `WorktreeInfo` — resolved association record with branch binding.
- @param alias `str` — user-facing alias token used in diagnostics.
- @param force_delete `bool` — when `True`, bypass non-force preflight checks and execute forced git deletion flags.
- @return `None`; side-effects: git delete commands and stdout evidence.
- @exception RuntimeError Raised when the association lacks a branch binding.
- @satisfies REQ-140, REQ-141, REQ-142, REQ-145

### fn `def _ensure_release_prerequisites()` `priv` (L2917-2970)
- @brief Enforce release preflight prerequisites with fail-closed remote verification.
- @details Validates configured local branches, then requires a successful
`origin` remote-reference refresh before evaluating any remote state;
when `_refresh_remote_refs()` reports failure the preflight raises
immediately so no local release mutation can proceed against
unverifiable remote data. Subsequent checks enforce remote-branch
existence, remote update status for master and develop, current branch
equal to configured work, and a clean working tree and index. Runs after
the REQ-319 `pre_release_check` script step so the whole pre-build check
phase completes before the release flow performs its first repository
mutation (REQ-334); the `origin` remote-reference refresh belongs to the
pre-build check phase and is not a release mutation.
- @return {Dict[str, str]} Branch map with keys `master`, `develop`, `work`.
- @throws ReleaseError Missing local/remote branches, failed remote refresh,
pending remote updates, non-work checkout, or dirty state.
- @satisfies REQ-026, REQ-047, REQ-334

### fn `def _bump_semver_version(current_version, level)` `priv` (L2976-2996)
- @brief Execute `_bump_semver_version` runtime logic for Git-Alias CLI.
- @details Executes `_bump_semver_version` using deterministic CLI control-flow and explicit error propagation.
- @param current_version Input parameter consumed by `_bump_semver_version`.
- @param level Input parameter consumed by `_bump_semver_version`.
- @return Result emitted by `_bump_semver_version` according to command contract.

### fn `def _run_release_step(level, step_name, action)` `priv` (L3003-3029)
- @brief Execute `_run_release_step` runtime logic for Git-Alias CLI.
- @details Executes `_run_release_step` using deterministic CLI control-flow and explicit error propagation.
- @param level Input parameter consumed by `_run_release_step`.
- @param step_name Input parameter consumed by `_run_release_step`.
- @param action Input parameter consumed by `_run_release_step`.
- @return Result emitted by `_run_release_step` according to command contract.

### fn `def _create_release_commit_for_flow(target_version)` `priv` (L3034-3039)
- @brief Execute `_create_release_commit_for_flow` runtime logic for Git-Alias CLI.
- @details Executes release-flow first-commit creation with WIP amend semantics reused from `_execute_commit`.
- @param target_version Input parameter consumed by `_create_release_commit_for_flow`.
- @return Result emitted by `_create_release_commit_for_flow` according to command contract.

### fn `def _push_release_refs(level, version, branch, include_branch=True, include_tag=False,` `priv` (L3059-3088)
- @brief Publish selected release references once with recovery diagnostics.
- @brief Exact reference names for publication and diagnostics.
- @details O(1) refspec construction; one Git push; no automatic retries. The push
executes through the shared inherited-stdio git wrapper (`run_git_cmd`) so
push output and transport errors reach the user terminal and interactive
SSH/credential authentication remains possible (restores the pre-8e4abd26
publication transport; piped stdio caused `Permission denied (publickey)`
rejections in sessions whose interactive fetch succeeded). Tag publication
requires atomic support; --no-follow-tags excludes unrelated tags. Failure
preserves local objects and reports Git's rejection live on stderr.
- @param level {str} Release command: major, minor, or patch.
- @param version {str} Prepared semantic version.
- @param branch {str} Configured destination branch name.
- @param include_branch {bool} Publish branch when True.
- @param include_tag {bool} Publish exact release tag atomically when True.
- @param dev_release {bool} Develop-scoped release (REQ-045, REQ-200); selects the
`g <level> --dev --resume` recovery command and develop-only tips.
- @return {None} No operation when both selectors are False.
- @throws ReleaseError Push failed; includes rejection and recovery references.
- @satisfies REQ-045, REQ-072, REQ-179, REQ-180, REQ-181, REQ-200

### fn `def _resume_release_flow(level, dev_release=False)` `priv` (L3103-3179)
- @brief Validate and resume publication of an immutable prepared local release.
- @brief Configured branch map; develop-scoped releases exclude master.
- @details O(1) Git queries excluding ancestry traversal. Require clean checkout,
matching work/integration tips, release subject/version, and annotated tag identity.
Query the single origin push URL before any push; reject missing remote branches,
conflicting tags, and non-ancestor remote tips. Publish missing refs only, then
checkout work. Preserve version files, commits, tags, and external build outputs.
- @param level {str} Release command: major, minor, or patch.
- @param dev_release {bool} Develop-scoped release (REQ-045, REQ-200); excludes
master from integration and publication validation.
- @return {None} Completes missing publication and restores work checkout.
- @throws ReleaseError Invalid release state or publication rejection.
- @throws RuntimeError Git inspection failed.
- @throws VersionDetectionError Version-managed files disagree.
- @satisfies REQ-045, REQ-176, REQ-177, REQ-178, REQ-179, REQ-200

### fn `def _execute_release_flow(level, changelog_args=None, dev_release=False)` `priv` (L3210-3317)
- @brief Execute `_execute_release_flow` runtime logic for Git-Alias CLI.
- @details Orchestrates the full release pipeline for `major`, `minor`, and `patch` levels.
Branch integration is scope-dependent (REQ-045, REQ-072, REQ-200):
- `dev_release=True`: merges `work` into `develop` and pushes `develop`
with the exact release tag atomically; skips `master` entirely.
- default: integrates work/develop/master and prepares the tag,
pushes develop alone, then atomically publishes master and the exact tag.
Changelog flags always include `--force-write`; `patch` auto-adds `--include-patch`.
Release script hooks come from the local configuration (REQ-166, REQ-318):
a non-empty `pre_release_check` runs as the first release-flow operation,
before the release-prerequisites gate and the version update, so the
complete pre-build check phase observes the repository exactly as the
command received it (REQ-319, REQ-334); a non-empty `build_script` runs
after the version update and before the release-version commit so build
artifacts are staged by `git add --all` and included in that commit.
Both execute through `run_command(...)` without shell, with repository
root as CWD and inherited stdio; a non-zero exit aborts the release with
non-zero status before any staging, commit, tag, merge, push, or
version-file write, leaving the repository unmodified because the whole
pre-build check phase mutates no release state (REQ-168, REQ-320,
REQ-335, REQ-336).
The temporary changelog tag is deleted before integration. The definitive
tag is prepared before any push; final publication is atomic and tag-scoped.
Complexity: O(F + C) version-file and changelog traversal plus Git operations.
- @param level {str} Release level string: `"major"`, `"minor"`, or `"patch"`.
- @param changelog_args {List[str] | None} Optional extra changelog flags forwarded alongside `--force-write`.
- @param dev_release {bool} Develop-scoped release (REQ-045, REQ-200); integrates and
publishes configured `develop` only, leaving `master` unchanged.
- @return None; raises `ReleaseError` or `VersionDetectionError` on failure.
- @satisfies REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200, REQ-318, REQ-319, REQ-320, REQ-334, REQ-335, REQ-336

### fn `def _execute_backup_flow()` `priv` (L3325-3342)
- @brief Execute `_execute_backup_flow` runtime logic for Git-Alias CLI.
- @details Executes the `backup` workflow by reusing the release preflight checks, then
fast-forward merges configured `work` into configured `develop`, pushes `develop`
to its configured remote tracking branch, checks out back to `work`, and prints
an explicit success confirmation.
- @return None; raises `ReleaseError` on preflight or workflow failure.
- @satisfies REQ-047, REQ-048, REQ-049

### fn `def _run_release_command(level, changelog_args=None, dev_release=False)` `priv` (L3356-3379)
- @brief Execute one release workflow command with unified error propagation to CLI exit codes.
- @details Routes standalone --resume to immutable publication recovery; otherwise
delegates to `_execute_release_flow`. O(1) dispatch; converts `ReleaseError`,
`VersionDetectionError`, and `CommandExecutionError` into English stderr
diagnostics plus non-zero exit status.
- @param level {str} Release level string: `"major"`, `"minor"`, or `"patch"`.
- @param changelog_args {List[str] | None} Optional extra changelog flags forwarded alongside `--force-write`.
- @param dev_release {bool} Develop-scoped release (REQ-045, REQ-200); forwarded to both
`_resume_release_flow` and `_execute_release_flow`.
- @return None; side-effects: release workflow execution and stderr diagnostics on failure.
- @return Result emitted by `_run_release_command` according to command contract.
- @exception SystemExit Exit code 1 (or the failing command return code) on workflow failure.
- @satisfies REQ-026, REQ-045, REQ-166, REQ-168, REQ-176, REQ-200, REQ-318, REQ-319, REQ-320, REQ-336

### fn `def _run_backup_command()` `priv` (L3384-3391)
- @brief Execute `_run_backup_command` runtime logic for Git-Alias CLI.
- @details Runs the `backup` workflow with the same error propagation strategy used by release commands.
- @return None; exits with status 1 on `ReleaseError`.
- @satisfies REQ-047, REQ-048, REQ-049

### fn `def _run_reset_with_help(base_args, extra)` `priv` (L3397-3404)
- @brief Execute `_run_reset_with_help` runtime logic for Git-Alias CLI.
- @details Executes `_run_reset_with_help` using deterministic CLI control-flow and explicit error propagation.
- @param base_args Input parameter consumed by `_run_reset_with_help`.
- @param extra Input parameter consumed by `_run_reset_with_help`.
- @return Result emitted by `_run_reset_with_help` according to command contract.

### fn `def _reject_extra_arguments(extra, alias)` `priv` (L3410-3416)
- @brief Execute `_reject_extra_arguments` runtime logic for Git-Alias CLI.
- @details Executes `_reject_extra_arguments` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `_reject_extra_arguments`.
- @param alias Input parameter consumed by `_reject_extra_arguments`.
- @return Result emitted by `_reject_extra_arguments` according to command contract.

### fn `def _release_script_argv(config_key: str) -> Optional[List[str]]` `priv` (L3428-3435)
- @brief Resolve one release script configuration key into an executable argv list.
- @details Implements REQ-166 and REQ-318: reads the local configuration key,
treats blank values as unconfigured, and tokenizes the remaining
command line with shell-like quoting into an argv list never
evaluated by a shell. Resolution is pure: no subprocess, no file I/O.
- @param config_key {str} Local configuration key holding the script command line.
- @return {Optional[List[str]]} Tokenized argv, or None when the key value is empty.
- @return Result emitted by `_release_script_argv` according to command contract.
- @exception RuntimeError Raised when the configured command line is malformed or empty.
- @note Complexity: O(len(value)) tokenization.
- @satisfies REQ-166, REQ-318

### fn `def _parse_release_flags(extra, alias)` `priv` (L3456-3492)
- @brief Parse release flags and resolve the develop scope or standalone resume.
- @details Operands are validated against the whitelist
`{"--include-patch", "--dev", "--develop"}` and deduplicated preserving
first-occurrence order. Equivalent flags `--dev` and `--develop`
(REQ-200) select the develop-scoped workflow (REQ-045) and are never
forwarded to the `changelog` step. The removed `--exec` option is
rejected by the same whitelist (REQ-322) because the release build and
readiness commands come from the local `build_script` and
`pre_release_check` keys (REQ-166, REQ-318).
- @param extra {List[str] | None} Raw CLI operands following the release alias token.
- @param alias {str} Release alias name used in English diagnostics (`major`, `minor`, `patch`).
- @return {Tuple[List[str], bool]} `(changelog_args, dev_release)`; the develop scope
is True when `--dev`/`--develop` was supplied.
- @return Result emitted by `_parse_release_flags` according to command contract.
- @exception SystemExit Exit code 1 on unknown or removed options and on an invalid
`--resume` combination.
- @note Standalone --resume, optionally combined with --dev/--develop, returns
(["--resume"], True/False); any other resume combination fails.
- @note Complexity: O(N) argv traversal; release step commands come from configuration.
- @satisfies REQ-166, REQ-176, REQ-200, REQ-318, REQ-322

### fn `def _prepare_commit_message(extra, alias)` `priv` (L3498-3508)
- @brief Execute `_prepare_commit_message` runtime logic for Git-Alias CLI.
- @details Executes `_prepare_commit_message` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `_prepare_commit_message`.
- @param alias Input parameter consumed by `_prepare_commit_message`.
- @return Result emitted by `_prepare_commit_message` according to command contract.

### fn `def _normalize_conventional_description(description: str) -> str` `priv` (L3515-3525)
- @brief Normalize conventional commit description formatting.
- @details Applies canonical description normalization for conventional aliases:
uppercases the first character unless it is numeric and appends a trailing
period when missing.
- @param description Input parameter consumed by `_normalize_conventional_description`.
- @return Result emitted by `_normalize_conventional_description` according to command contract.

### fn `def _build_conventional_message(kind: str, extra, alias: str) -> str` `priv` (L3542-3576)
- @brief Build the canonical conventional commit subject for an alias invocation.
- @details Resolves the module specifier and breaking marker from the joined operand text
via `_MODULE_SPEC_RE`, then constructs `<type>(<module>): <description>` or
`<type>: <description>` (REQ-115, REQ-116, REQ-339). A resolved `!` breaking
marker is emitted after the effective scope: `<type>(<module>)!: <description>`
or `<type>!: <description>` (REQ-340, REQ-341). Specifier precedence:
parenthesized `(<module>)`, bare `<module>:` prefix, leading `!` marker;
unmatched text uses the `default_commit_module` configuration value and no marker.
The description is normalized by `_normalize_conventional_description` (REQ-117).
- @param kind `str` — conventional commit type token (e.g., `"fix"`, `"new"`).
- @param extra `list | None` — raw CLI extra operands forwarded to `_prepare_commit_message`.
- @param alias `str` — alias name used in error messages and help dispatch.
- @return `str` — canonical conventional commit subject with the normalized description.
- @exception SystemExit Exit code 1 when operands are empty or the specifier body is empty.
- @see _prepare_commit_message, _normalize_conventional_description, get_config_value, _run_conventional_commit
- @satisfies REQ-022, REQ-115, REQ-116, REQ-117, REQ-339, REQ-340, REQ-341

### fn `def _run_conventional_commit(kind: str, alias: str, extra)` `priv` (L3594-3599)
- @brief Execute `_run_conventional_commit` runtime logic for Git-Alias CLI.
- @brief Execute `_run_conventional_commit` runtime logic for Git-Alias CLI.
- @details Builds the conventional commit message via `_build_conventional_message`, then validates
commitability via `_ensure_commit_ready_with_stage` (auto-stages working-tree changes when
staging is empty), then delegates to `_execute_commit` with WIP-amend semantics.
- @details Executes `_run_conventional_commit` using deterministic CLI control-flow and explicit error propagation.
- @param kind `str` — commit type token (e.g., `"fix"`, `"new"`, `"refactor"`).
- @param alias `str` — alias name used in error messages and dispatch.
- @param extra `list | None` — raw CLI extra arguments forwarded to `_build_conventional_message`.
- @param kind Input parameter consumed by `_run_conventional_commit`.
- @param alias Input parameter consumed by `_run_conventional_commit`.
- @param extra Input parameter consumed by `_run_conventional_commit`.
- @return Return value of `_execute_commit`.
- @return Result emitted by `_run_conventional_commit` according to command contract.
- @exception SystemExit Exit code 1 on message validation failure or no-data failure.
- @see _build_conventional_message, _ensure_commit_ready_with_stage, _execute_commit, cmd_aa
- @satisfies REQ-022, DES-007

### fn `def _execute_commit(message, alias, allow_amend=True)` `priv` (L3606-3638)
- @brief Execute `_execute_commit` runtime logic for Git-Alias CLI.
- @details Executes `_execute_commit` using deterministic CLI control-flow and explicit error propagation.
- @param message Input parameter consumed by `_execute_commit`.
- @param alias Input parameter consumed by `_execute_commit`.
- @param allow_amend Input parameter consumed by `_execute_commit`.
- @return Result emitted by `_execute_commit` according to command contract.

### fn `def _ensure_clean_worktree_and_index(alias: str) -> bool` `priv` (L3646-3662)
- @brief Validate clean working tree and empty staging before rollback operations.
- @details Evaluates porcelain status and rejects command execution when unstaged,
untracked, or staged entries are present in repository state.
- @param alias `str` — alias name used in user-facing diagnostics.
- @return `True` when both working tree and index are clean.
- @exception SystemExit Exit code 1 when repository is not fully clean.
- @satisfies REQ-133

### fn `def _resolve_rollback_target_commit(target: str) -> str` `priv` (L3670-3680)
- @brief Resolve rollback target to an existing commit object.
- @details Runs `git rev-parse --verify <target>^{commit}` to support both commit
hashes and tag names while normalizing to a full commit hash.
- @param target `str` — user-provided rollback target token.
- @return `str` normalized full commit hash.
- @exception SystemExit Exit code 1 when target does not resolve to a commit.
- @satisfies REQ-134

### fn `def _is_commit_ancestor(ancestor_commit: str, descendant_ref: str) -> bool` `priv` (L3687-3696)
- @brief Evaluate commit reachability relation via merge-base ancestry check.
- @details Executes `git merge-base --is-ancestor <ancestor> <descendant>` and
returns boolean reachability without raising on non-zero status.
- @param ancestor_commit `str` — commit expected to be ancestor.
- @param descendant_ref `str` — descendant git reference.
- @return `True` when `ancestor_commit` is reachable from `descendant_ref`.

### fn `def _is_commit_hash_token(token: str) -> bool` `priv` (L3701-3704)
- @brief Validate whether a token matches git hexadecimal commit-hash syntax.
- @details Accepts abbreviated/full hexadecimal hashes with length 4..40.
- @param token `str` — CLI token to validate.
- @return `True` when token is a hexadecimal commit-hash candidate.

### fn `def _tag_exists(tag_name: str) -> bool` `priv` (L3709-3712)
- @brief Check whether a tag exists in local repository references.
- @details Verifies `refs/tags/<tag_name>` presence using internal ref lookup.
- @param tag_name `str` — tag name token.
- @return `True` when local tag reference exists.

### fn `def _abort_rollback_version_restore(failure)` `priv` (L3724-3744)
- @brief Abort a rollback after a failed version restore and restore pre-rollback state.
- @details Executes `git revert --abort` to discard already applied inverse revert
changes, prints an explicit English diagnostic prefixed with
`Unable to run git rollback: the version restore failed`, and terminates
with exit code 1 before the revert commit is created. Prefers
`CommandExecutionError` stderr payload as diagnostic detail when present.
- @param failure `BaseException` — `SystemExit` or `RuntimeError` raised by the
version restore pipeline (`cmd_chver` or the staging step).
- @return None; side-effects: `git revert --abort` subprocess and stderr output.
- @exception SystemExit Always exits with status 1.
- @satisfies REQ-174

### fn `def _is_linux_platform() -> bool` `priv` (L3749-3752)
- @brief Determine whether local self-management commands are supported on current host.
- @details Evaluates the current Python platform token and accepts only Linux hosts.
- @return `True` when runtime platform is Linux; otherwise `False`.
- @satisfies REQ-001 REQ-002 REQ-129 REQ-130

### fn `def _print_non_linux_management_command(` `priv` (L3759-3761)
- @brief Print manual self-management command for non-Linux runtimes.
- @details Emits deterministic guidance without executing local `uv tool` commands.
- @param action `str` — management action token (`upgrade` or `uninstall`).
- @param command_tokens `Tuple[str, ...]` — command token sequence to print verbatim.
- @return None.
- @satisfies REQ-129 REQ-130

### fn `def _build_pypi_upgrade_command(` `priv` (L3787-3788)
- @brief Build the unforced PyPI self-upgrade argv for the resolved release.
- @details Implements the REQ-001 requirement contract by substituting the
last `UV_TOOL_UPGRADE_COMMAND` token `galias` with the exact
`galias==<latest_version>` requirement when the latest PyPI version
was resolved. uv treats a differently sourced or newer installed
release as satisfying an unpinned requirement, so the exact pin is
what makes `--upgrade` install the latest PyPI publication (observed
defect: GitHub-sourced 0.52.4 installed, PyPI latest 0.52.3, argv
`uv tool install galias --upgrade` audited without changing the tool).
An unresolved version keeps the unpinned requirement, and the
`--upgrade` resolver option is always appended. Performs no I/O.
- @param latest_version {Optional[str]} Latest PyPI semantic version text, or
`None` when resolution failed.
- @return {Tuple[str, ...]} `uv tool install galias[==<latest>] --upgrade` argv.
- @note Complexity: O(1) string composition.
- @see upgrade_self, _fetch_pypi_latest_version
- @satisfies REQ-001

### fn `def upgrade_self(` (L3830-3833)
- @brief Execute `upgrade_self` runtime logic for Git-Alias CLI.
- @details Selects the GitHub tagged-release source (REQ-201) when `github` is
True and the PyPI default release (REQ-001) otherwise. The GitHub
path resolves the newest release tag via
`_fetch_github_latest_release_tag` (REQ-208) and installs through
`_build_github_upgrade_command` (REQ-209); resolution failure
aborts with an explicit English error and non-zero exit before any
install (REQ-210). The unforced PyPI path pins the requirement to the
latest PyPI version resolved by `_fetch_pypi_latest_version` and runs
the `--upgrade` resolver option, so uv installs that PyPI publication
even when a differently sourced or newer release is installed
(REQ-001); an unresolved version keeps the unpinned requirement.
When `force` is True the executed argv appends
`UV_TOOL_FORCE_UPGRADE_OPTIONS` (`--force --reinstall --refresh`)
so uv performs a forced download plus complete reinstallation
(REQ-236, REQ-237) without the resolver option and without the pin.
Non-Linux hosts receive the exact manual command matching the
selected source and force mode without local execution (REQ-129).
- @param repo_root Input parameter consumed by `upgrade_self`.
- @param github {bool} When True, upgrade from the newest GitHub release tag
(REQ-201, REQ-208, REQ-209) instead of the default PyPI release
(REQ-001).
- @param force {bool} When True, append the uv forcing options
`--force --reinstall --refresh` to the selected install argv
(REQ-236, REQ-237); when False, run the standard install that
installs the latest PyPI release (REQ-001, REQ-209).
- @return None; side-effect: uv tool install subprocess, manual-command
guidance, or English abort diagnostic with non-zero exit.
- @exception SystemExit Exit code 1 when REQ-208 tag resolution fails (REQ-210).
- @satisfies REQ-001, REQ-129, REQ-201, REQ-208, REQ-209, REQ-210, REQ-236, REQ-237

### fn `def _remove_version_check_cache_artifacts() -> None` `priv` (L3875-3896)
- @brief Remove update-check idle-time cache artifacts before Linux uninstall.
- @details Deletes `VERSION_CHECK_CACHE_FILE` when present and then removes the
parent directory, enforcing deterministic failure on invalid path types
or non-empty cache directory state.
- @return None.
- @satisfies REQ-002

### fn `def uninstall_self()` (L3901-3908)
- @brief Execute `uninstall_self` runtime logic for Git-Alias CLI.
- @details Executes `uninstall_self` using deterministic CLI control-flow and explicit error propagation.
- @return Result emitted by `uninstall_self` according to command contract.
- @satisfies REQ-002 REQ-130

### fn `def cmd_aa(extra)` (L3913-3920)
- @brief Execute `cmd_aa` runtime logic for Git-Alias CLI.
- @details Executes `cmd_aa` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_aa`.
- @return Result emitted by `cmd_aa` according to command contract.

### fn `def cmd_ra(extra)` (L3925-3948)
- @brief Execute `cmd_ra` runtime logic for Git-Alias CLI.
- @details Executes `cmd_ra` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_ra`.
- @return Result emitted by `cmd_ra` according to command contract.

### fn `def cmd_ar(extra)` (L3953-3971)
- @brief Execute `cmd_ar` runtime logic for Git-Alias CLI.
- @details Executes `cmd_ar` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_ar`.
- @return Result emitted by `cmd_ar` according to command contract.

### fn `def cmd_br(extra)` (L3976-3979)
- @brief Execute `cmd_br` runtime logic for Git-Alias CLI.
- @details Executes `cmd_br` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_br`.
- @return Result emitted by `cmd_br` according to command contract.

### fn `def cmd_bd(extra)` (L3988-4006)
- @brief Execute `cmd_bd` runtime logic for Git-Alias CLI.
- @details Accepts one branch target with optional `--force`, resolves worktree associations,
deletes an associated worktree before deleting the branch, and uses forced git delete
flags only when explicitly requested.
- @param extra `list | None` — requires exactly one branch target or `--help`.
- @return Return value from `run_git_cmd` when only the branch is deleted; otherwise `None`.
- @exception SystemExit Exit code 1 on invalid operands or preflight failure.
- @satisfies REQ-019, REQ-138, REQ-139, REQ-140, REQ-141, REQ-142, REQ-144, REQ-145

### fn `def cmd_ck(extra)` (L4011-4014)
- @brief Execute `cmd_ck` runtime logic for Git-Alias CLI.
- @details Executes `cmd_ck` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_ck`.
- @return Result emitted by `cmd_ck` according to command contract.

### fn `def _ensure_commit_ready(alias)` `priv` (L4019-4032)
- @brief Execute `_ensure_commit_ready` runtime logic for Git-Alias CLI.
- @details Executes `_ensure_commit_ready` using deterministic CLI control-flow and explicit error propagation.
- @param alias Input parameter consumed by `_ensure_commit_ready`.
- @return Result emitted by `_ensure_commit_ready` according to command contract.

### fn `def _ensure_commit_ready_with_stage(alias)` `priv` (L4050-4064)
- @brief Commit-readiness guard with automatic working-tree staging for Git-Alias CLI.
- @brief Execute `_ensure_commit_ready_with_stage` runtime logic for Git-Alias CLI.
- @details Evaluates working-tree and staging state via `_git_status_lines()`.
Control flow:
1. Both staging and working-tree empty → print error and `sys.exit(1)`.
2. Staging empty AND working-tree dirty → invoke `cmd_aa([])` to stage all changes.
3. Staging non-empty → return `True` immediately.
Satisfies REQ-021, REQ-022, DES-007: auto-stage path for `wip` and conventional commit aliases.
Does NOT enforce "no unstaged changes" constraint; that constraint belongs to `_ensure_commit_ready`.
- @details Executes `_ensure_commit_ready_with_stage` using deterministic CLI control-flow and explicit error propagation.
- @param alias `str` — alias name used in error messages.
- @param alias Input parameter consumed by `_ensure_commit_ready_with_stage`.
- @return `True` when staging is confirmed non-empty after optional `cmd_aa` execution.
- @return Result emitted by `_ensure_commit_ready_with_stage` according to command contract.
- @exception SystemExit Exit code 1 when both working-tree and staging have no committable data.
- @see _ensure_commit_ready, cmd_aa, has_staged_changes, has_unstaged_changes
- @satisfies REQ-021, REQ-022, DES-007

### fn `def cmd_cm(extra)` (L4069-4074)
- @brief Execute `cmd_cm` runtime logic for Git-Alias CLI.
- @details Executes `cmd_cm` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_cm`.
- @return Result emitted by `cmd_cm` according to command contract.

### fn `def cmd_wip(extra)` (L4084-4096)
- @brief Execute `cmd_wip` runtime logic for Git-Alias CLI.
- @details Validates commitability via `_ensure_commit_ready_with_stage` (auto-stages working-tree changes
when staging is empty); rejects positional arguments except `--help`; emits fixed message
`wip: work in progress.` and delegates to `_execute_commit` with WIP-amend semantics.
- @param extra `list | None` — CLI extra arguments; only `["--help"]` is accepted.
- @return Return value of `_execute_commit`, or `None` on `--help`.
- @exception SystemExit Exit code 1 on positional argument or no-data failure; exit code 0 on `--help`.
- @see _ensure_commit_ready_with_stage, _execute_commit, cmd_aa
- @satisfies REQ-021, DES-007

### fn `def cmd_release(extra)` (L4101-4123)
- @brief Execute `cmd_release` runtime logic for Git-Alias CLI.
- @details Executes `cmd_release` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_release`.
- @return Result emitted by `cmd_release` according to command contract.

### fn `def cmd_new(extra)` (L4128-4131)
- @brief Execute `cmd_new` runtime logic for Git-Alias CLI.
- @details Executes `cmd_new` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_new`.
- @return Result emitted by `cmd_new` according to command contract.

### fn `def cmd_refactor(extra)` (L4136-4139)
- @brief Execute `cmd_refactor` runtime logic for Git-Alias CLI.
- @details Executes `cmd_refactor` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_refactor`.
- @return Result emitted by `cmd_refactor` according to command contract.

### fn `def cmd_fix(extra)` (L4144-4147)
- @brief Execute `cmd_fix` runtime logic for Git-Alias CLI.
- @details Executes `cmd_fix` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_fix`.
- @return Result emitted by `cmd_fix` according to command contract.

### fn `def cmd_change(extra)` (L4152-4155)
- @brief Execute `cmd_change` runtime logic for Git-Alias CLI.
- @details Executes `cmd_change` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_change`.
- @return Result emitted by `cmd_change` according to command contract.

### fn `def cmd_implement(extra)` (L4160-4163)
- @brief Execute `cmd_implement` runtime logic for Git-Alias CLI.
- @details Executes `cmd_implement` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_implement`.
- @return Result emitted by `cmd_implement` according to command contract.

### fn `def cmd_docs(extra)` (L4168-4171)
- @brief Execute `cmd_docs` runtime logic for Git-Alias CLI.
- @details Executes `cmd_docs` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_docs`.
- @return Result emitted by `cmd_docs` according to command contract.

### fn `def cmd_style(extra)` (L4176-4179)
- @brief Execute `cmd_style` runtime logic for Git-Alias CLI.
- @details Executes `cmd_style` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_style`.
- @return Result emitted by `cmd_style` according to command contract.

### fn `def cmd_revert(extra)` (L4184-4187)
- @brief Execute `cmd_revert` runtime logic for Git-Alias CLI.
- @details Executes `cmd_revert` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_revert`.
- @return Result emitted by `cmd_revert` according to command contract.

### fn `def cmd_rollback(extra)` (L4205-4281)
- @brief Execute `cmd_rollback` runtime logic for Git-Alias CLI.
- @details Validates clean preconditions, resolves a reachable commit target from
current branch, runs the release-style canonical version detection as
pre-flight check, applies inverse changes with `git revert --no-commit
<target>..HEAD`, restores the pre-rollback application version through
the `chver` flow, stages restored files with `git add --all`, and creates
one non-amend conventional `revert` commit preserving the pre-rollback
version. A failed version restore aborts via `git revert --abort`. A
failed or rule-less version detection is non-fatal (REQ-170): the
diagnostic is printed and the rollback continues without the version
restore, leaving version-managed files at the inverse-revert state
(REQ-343).
- @param extra `list | None` — requires exactly one rollback target or `--help`.
- @return Return value emitted by `_execute_commit`.
- @exception SystemExit Exit code 1 on argument, precondition, resolution, ancestry,
revert, or version-restore failures.
- @satisfies REQ-132, REQ-133, REQ-134, REQ-135, REQ-169, REQ-170, REQ-171, REQ-172, REQ-173, REQ-174, REQ-343

### fn `def cmd_misc(extra)` (L4286-4289)
- @brief Execute `cmd_misc` runtime logic for Git-Alias CLI.
- @details Executes `cmd_misc` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_misc`.
- @return Result emitted by `cmd_misc` according to command contract.

### fn `def cmd_cover(extra)` (L4294-4297)
- @brief Execute `cmd_cover` runtime logic for Git-Alias CLI.
- @details Executes `cmd_cover` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_cover`.
- @return Result emitted by `cmd_cover` according to command contract.

### fn `def cmd_co(extra)` (L4302-4305)
- @brief Execute `cmd_co` runtime logic for Git-Alias CLI.
- @details Executes `cmd_co` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_co`.
- @return Result emitted by `cmd_co` according to command contract.

### fn `def _selected_diff_command_parts() -> List[str]` `priv` (L4319-4329)
- @brief Resolve the environment-selected diff tool argv for extcmd injection.
- @details Applies the REQ-186/REQ-187/REQ-188 selection to the
`diff_command`/`diff_command_gfx` pair: graphical environments
select `diff_command_gfx` when non-empty, otherwise the terminal
`diff_command` applies. Unlike `_environment_config_command_parts`,
an empty effective value returns `[]` per REQ-190 so the caller runs
plain `git difftool -d` without overriding git's configured tool.
Non-empty values are tokenized and validated through
`_validated_config_command_parts`.
- @return {List[str]} Validated argv tokens of the selected diff tool; `[]` when unconfigured.
- @exception RuntimeError Raised when the selected non-empty command is invalid or unavailable.
- @note Complexity: O(1) excluding PATH lookup inside validation.
- @satisfies REQ-187, REQ-188, REQ-190

### fn `def _run_configured_diff(refs, extra=None)` `priv` (L4347-4354)
- @brief Execute `git difftool -d` with the configured tool injected as extcmd.
- @details Implements REQ-189/REQ-190: builds the `git difftool -d` base argv,
appends `--extcmd=<selected command>` when
`_selected_diff_command_parts` returns a non-empty tool so the
environment-selected galias tool overrides git's configured diff
tool, then appends the ordered ref operands and forwarded extras.
An empty tool runs plain `git difftool -d` (REQ-190). Execution goes
through `run_command` so every visual diff alias passes the same
environment-detection and subprocess-interception path (REQ-185).
- @param refs {List[str]} Ordered git ref operands appended after the difftool argv.
- @param extra {Optional[List[str]]} Additional CLI operands forwarded unchanged.
- @return Result of `run_command` for the delegated `git difftool` subprocess.
- @exception RuntimeError Raised when the selected diff command is invalid or unavailable.
- @note `--extcmd` tokens are joined with single spaces; embedded whitespace
inside tokens is not re-quoted.
- @note Complexity: O(1) excluding PATH lookup and subprocess runtime.
- @satisfies REQ-189, REQ-190, REQ-185, REQ-187

### fn `def cmd_dc(extra)` (L4368-4381)
- @brief Execute `cmd_dc` runtime logic for Git-Alias CLI.
- @details Validates the REQ-182 arity contract (exactly one required `<ref>`
plus at most one optional `<ref_prev>`), resolves an omitted `<ref_prev>` to
the commit preceding `<ref>` via the git revision expression `<ref>~1` per
REQ-184, and delegates to `_run_configured_diff([<ref_prev>, <ref>])` so the
rendered diff direction is always `<ref_prev>` -> `<ref>` and never inverted
per REQ-183, using the environment-resolved diff command per REQ-189.
- @param extra {Optional[List[str]]} CLI operands after `dc`; accepted arity is
1 or 2 positional git refs (`--help` is intercepted by `main` before dispatch).
- @return Result of `_run_configured_diff` for the delegated diff subprocess.
- @exception SystemExit Exit code 1 on zero or more than two positional refs.
- @note Complexity: O(1); no CLI-side ref resolution or transformation.
- @satisfies REQ-182, REQ-183, REQ-184, REQ-189

### fn `def cmd_dcc(extra)` (L4388-4391)
- @brief Execute `cmd_dcc` runtime logic for Git-Alias CLI.
- @details Delegates refs `HEAD~1 HEAD` to `_run_configured_diff` so the diff
runs through the environment-resolved configured diff command per REQ-189.
- @param extra Input parameter consumed by `cmd_dcc`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @satisfies REQ-037, REQ-189

### fn `def cmd_dccc(extra)` (L4398-4401)
- @brief Execute `cmd_dccc` runtime logic for Git-Alias CLI.
- @details Delegates refs `HEAD~2 HEAD` to `_run_configured_diff` so the diff
runs through the environment-resolved configured diff command per REQ-189.
- @param extra Input parameter consumed by `cmd_dccc`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @satisfies REQ-038, REQ-189

### fn `def cmd_de(extra)` (L4406-4409)
- @brief Execute `cmd_de` runtime logic for Git-Alias CLI.
- @details Executes `cmd_de` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_de`.
- @return Result emitted by `cmd_de` according to command contract.

### fn `def cmd_di(extra)` (L4414-4417)
- @brief Execute `cmd_di` runtime logic for Git-Alias CLI.
- @details Executes `cmd_di` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_di`.
- @return Result emitted by `cmd_di` according to command contract.

### fn `def cmd_diyou(extra)` (L4422-4425)
- @brief Execute `cmd_diyou` runtime logic for Git-Alias CLI.
- @details Executes `cmd_diyou` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_diyou`.
- @return Result emitted by `cmd_diyou` according to command contract.

### fn `def cmd_dime(extra)` (L4430-4433)
- @brief Execute `cmd_dime` runtime logic for Git-Alias CLI.
- @details Executes `cmd_dime` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_dime`.
- @return Result emitted by `cmd_dime` according to command contract.

### fn `def cmd_dwc(extra)` (L4440-4443)
- @brief Execute `cmd_dwc` runtime logic for Git-Alias CLI.
- @details Delegates ref `HEAD` to `_run_configured_diff` so the working-tree
vs HEAD diff runs through the environment-resolved diff command per REQ-189.
- @param extra Input parameter consumed by `cmd_dwc`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @satisfies REQ-037, REQ-189

### fn `def cmd_dw(extra)` (L4452-4459)
- @brief Execute `cmd_dw` runtime logic for Git-Alias CLI.
- @details Validates exactly one positional git ref, then delegates `<ref>` to
`_run_configured_diff` for the working-tree vs ref diff through the
environment-resolved diff command per REQ-189.
- @param extra Input parameter consumed by `cmd_dw`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @exception SystemExit Exit code 1 on zero or multiple positional refs.
- @satisfies REQ-037, REQ-189

### fn `def cmd_dwcc(extra)` (L4467-4470)
- @brief Execute `cmd_dwcc` runtime logic for Git-Alias CLI.
- @details Delegates ref `HEAD~1` to `_run_configured_diff` so the working-tree
vs penultimate-commit diff runs through the environment-resolved diff
command per REQ-189.
- @param extra Input parameter consumed by `cmd_dwcc`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @satisfies REQ-038, REQ-189

### fn `def cmd_dcd(extra)` (L4477-4482)
- @brief Execute `cmd_dcd` runtime logic for Git-Alias CLI.
- @details Resolves configured `develop` and `work` branch names, then delegates
refs `<develop> <work>` to `_run_configured_diff` per REQ-119/REQ-189.
- @param extra Input parameter consumed by `cmd_dcd`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @satisfies REQ-119, REQ-189

### fn `def cmd_dcm(extra)` (L4489-4494)
- @brief Execute `cmd_dcm` runtime logic for Git-Alias CLI.
- @details Resolves configured `master` and `work` branch names, then delegates
refs `<master> <work>` to `_run_configured_diff` per REQ-119/REQ-189.
- @param extra Input parameter consumed by `cmd_dcm`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @satisfies REQ-119, REQ-189

### fn `def cmd_ddm(extra)` (L4502-4507)
- @brief Execute `cmd_ddm` runtime logic for Git-Alias CLI.
- @details Resolves configured `master` and `develop` branch names, then
delegates refs `<master> <develop>` to `_run_configured_diff` per
REQ-119/REQ-189.
- @param extra Input parameter consumed by `cmd_ddm`.
- @return Result emitted by `_run_configured_diff` according to command contract.
- @satisfies REQ-119, REQ-189

### fn `def cmd_ed(extra)` (L4512-4521)
- @brief Execute `cmd_ed` runtime logic for Git-Alias CLI.
- @details Executes `cmd_ed` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_ed`.
- @return Result emitted by `cmd_ed` according to command contract.

### fn `def cmd_fe(extra)` (L4526-4529)
- @brief Execute `cmd_fe` runtime logic for Git-Alias CLI.
- @details Executes `cmd_fe` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_fe`.
- @return Result emitted by `cmd_fe` according to command contract.

### fn `def cmd_feall(extra)` (L4534-4537)
- @brief Execute `cmd_feall` runtime logic for Git-Alias CLI.
- @details Executes `cmd_feall` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_feall`.
- @return Result emitted by `cmd_feall` according to command contract.

### fn `def _execute_get_flow()` `priv` (L4549-4623)
- @brief Execute preflight verifications and fast-forward synchronization flow for `get`.
- @details Validates clean index/worktree, current-branch=work, develop contains work HEAD,
local develop and master aligned on same commit, local develop/master HEADs already
present on their origin counterparts, and origin/develop strictly ahead of local
develop. Then fetches origin master into local master fast-forward (with tags),
fetches origin develop into local develop fast-forward (with tags), and finally
fast-forward merges local develop into the currently checked out work branch.
Any verification failure or git step error raises `ReleaseError` with an explicit
English diagnostic.
- @return None; raises `ReleaseError` on any verification or execution failure.
- @satisfies REQ-146, REQ-148, REQ-149, REQ-150, REQ-151, REQ-152, REQ-153, REQ-154, REQ-155

### fn `def cmd_get(extra)` (L4630-4644)
- @brief CLI entry-point for the `get` subcommand.
- @details Rejects positional arguments, supports `--help`, and delegates to `_execute_get_flow`.
Converts `ReleaseError` into stderr output plus non-zero exit.
- @param extra Iterable of CLI argument strings following the `get` subcommand token.
- @return None; side-effects: fast-forwards local branches and tags from origin.
- @satisfies REQ-146, REQ-147, REQ-155

### fn `def cmd_gp(extra)` (L4649-4654)
- @brief Execute `cmd_gp` runtime logic for Git-Alias CLI.
- @details Executes `cmd_gp` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_gp`.
- @return Result emitted by `cmd_gp` according to command contract.

### fn `def cmd_gr(extra)` (L4659-4664)
- @brief Execute `cmd_gr` runtime logic for Git-Alias CLI.
- @details Executes `cmd_gr` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_gr`.
- @return Result emitted by `cmd_gr` according to command contract.

- var `OVERVIEW_COLOR_RESET = "\033[0m"` (L4666)
- @brief Constant `OVERVIEW_COLOR_RESET` used by CLI runtime paths and policies.
- var `OVERVIEW_COLOR_SECTION_PURPLE = "\033[35;1m"` (L4668)
- @brief Constant `OVERVIEW_COLOR_SECTION_PURPLE` used by CLI runtime paths and policies.
- var `OVERVIEW_COLOR_AHEAD = "\033[92m"` (L4670)
- @brief Constant `OVERVIEW_COLOR_AHEAD` used by CLI runtime paths and policies.
- var `OVERVIEW_COLOR_BEHIND = "\033[31;1m"` (L4672)
- @brief Constant `OVERVIEW_COLOR_BEHIND` used by CLI runtime paths and policies.
- var `OVERVIEW_COLOR_LABEL = "\033[38;5;226m"` (L4674)
- @brief Constant `OVERVIEW_COLOR_LABEL` used by CLI runtime paths and policies.
- var `OVERVIEW_COLOR_WHITE = "\033[97m"` (L4676)
- @brief Constant `OVERVIEW_COLOR_WHITE` used by CLI runtime paths and policies.
- var `OVERVIEW_COLOR_WHITE_BOLD = "\033[97;1m"` (L4678)
- @brief Constant `OVERVIEW_COLOR_WHITE_BOLD` used by CLI runtime paths and policies.
- var `OVERVIEW_SECTION_TEMPLATE = "{color}=== {title} ==={reset}"` (L4680)
- @brief Constant `OVERVIEW_SECTION_TEMPLATE` used by CLI runtime paths and policies.
- var `OVERVIEW_SUBSECTION_TEMPLATE = "{color}--- {title} ---{reset}"` (L4682)
- @brief Constant `OVERVIEW_SUBSECTION_TEMPLATE` used by CLI runtime paths and policies.
- var `OVERVIEW_DISTANCE_TEMPLATE = "{text_color}{label}{reset} | {ahead} | {behind}"` (L4684)
- @brief Constant `OVERVIEW_DISTANCE_TEMPLATE` used by CLI runtime paths and policies.
### fn `def _overview_branch_identifier(` `priv` (L4693-4696)
- @brief Execute `_overview_branch_identifier` runtime logic for Git-Alias CLI.
- @details Executes `_overview_branch_identifier` using deterministic CLI control-flow and explicit error propagation.
- @param logical_name Input parameter consumed by `_overview_branch_identifier`.
- @param ref_name Input parameter consumed by `_overview_branch_identifier`.
- @param prefix_color Input parameter consumed by `_overview_branch_identifier`.
- @return Result emitted by `_overview_branch_identifier` according to command contract.

### fn `def _overview_work_prefix_color(worktree_state: str) -> str` `priv` (L4710-4717)
- @brief Execute `_overview_work_prefix_color` runtime logic for Git-Alias CLI.
- @details Executes `_overview_work_prefix_color` using deterministic CLI control-flow and explicit error propagation.
- @param worktree_state Input parameter consumed by `_overview_work_prefix_color`.
- @return Result emitted by `_overview_work_prefix_color` according to command contract.

### fn `def _overview_logical_branch_name(` `priv` (L4725-4729)
- @brief Execute `_overview_logical_branch_name` runtime logic for Git-Alias CLI.
- @details Executes `_overview_logical_branch_name` using deterministic CLI control-flow and explicit error propagation.
- @param current_branch Input parameter consumed by `_overview_logical_branch_name`.
- @param work_branch Input parameter consumed by `_overview_logical_branch_name`.
- @param develop_branch Input parameter consumed by `_overview_logical_branch_name`.
- @param master_branch Input parameter consumed by `_overview_logical_branch_name`.
- @return Result emitted by `_overview_logical_branch_name` according to command contract.

### fn `def _overview_current_branch_display(` `priv` (L4748-4753)
- @brief Execute `_overview_current_branch_display` runtime logic for Git-Alias CLI.
- @details Executes `_overview_current_branch_display` using deterministic CLI control-flow and explicit error propagation.
- @param current_branch Input parameter consumed by `_overview_current_branch_display`.
- @param work_branch Input parameter consumed by `_overview_current_branch_display`.
- @param develop_branch Input parameter consumed by `_overview_current_branch_display`.
- @param master_branch Input parameter consumed by `_overview_current_branch_display`.
- @param worktree_state Input parameter consumed by `_overview_current_branch_display`.
- @return Result emitted by `_overview_current_branch_display` according to command contract.

### fn `def _overview_ref_is_available(ref_name: str) -> bool` `priv` (L4775-4784)
- @brief Execute `_overview_ref_is_available` runtime logic for Git-Alias CLI.
- @details Executes `_overview_ref_is_available` using deterministic CLI control-flow and explicit error propagation.
- @param ref_name Input parameter consumed by `_overview_ref_is_available`.
- @return Result emitted by `_overview_ref_is_available` according to command contract.

### fn `def _overview_ref_latest_subject(ref_name: str) -> str` `priv` (L4790-4800)
- @brief Resolve latest commit subject for an overview ref.
- @details Returns the `%s` subject of `git log -1` for the input ref, or `n/a`
when the ref is unavailable or the lookup fails.
- @param ref_name Input parameter consumed by `_overview_ref_latest_subject`.
- @return Result emitted by `_overview_ref_latest_subject` according to command contract.

### fn `def _overview_discovered_branch_refs() -> List[str]` `priv` (L4805-4828)
- @brief Collect normalized branch refs from `git branch -a` for overview rendering.
- @details Returns ordered unique branch refs, stripping current-branch marker and
`remotes/` prefix and excluding symbolic-ref redirect rows.
- @return Result emitted by `_overview_discovered_branch_refs` according to command contract.

### fn `def _overview_branch_summary_lines(` `priv` (L4861-4872)
- @brief Build section-5 aligned branch summary lines for overview output.
- @brief Execute `_overview_branch_summary_lines` runtime logic for Git-Alias CLI.
- @details Produces one row for each configured branch/ref identifier using
`<Identifier> | <latest commit subject>` formatting, aligned by visible
identifier width and with commit subject in bright white bold; appends rows
for additional branch refs after configured rows.
- @details Executes `_overview_branch_summary_lines` using deterministic CLI control-flow and explicit error propagation.
- @param work_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param develop_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param master_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_develop_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_master_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param work_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param develop_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param master_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_develop_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_master_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param additional_refs Input parameter consumed by `_overview_branch_summary_lines`.
- @param work_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param develop_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param master_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_develop_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_master_ref Input parameter consumed by `_overview_branch_summary_lines`.
- @param work_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param develop_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param master_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_develop_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param remote_master_display Input parameter consumed by `_overview_branch_summary_lines`.
- @param additional_refs Input parameter consumed by `_overview_branch_summary_lines`.
- @return Result emitted by `_overview_branch_summary_lines` according to command contract.
- @return Result emitted by `_overview_branch_summary_lines` according to command contract.
- @satisfies REQ-094, REQ-096, REQ-115

### fn `def _overview_relation_state(ahead: int, behind: int) -> str` `priv` (L4915-4924)
- @brief Execute `_overview_relation_state` runtime logic for Git-Alias CLI.
- @details Executes `_overview_relation_state` using deterministic CLI control-flow and explicit error propagation.
- @param ahead Input parameter consumed by `_overview_relation_state`.
- @param behind Input parameter consumed by `_overview_relation_state`.
- @return Result emitted by `_overview_relation_state` according to command contract.

### fn `def _overview_worktree_state(status_lines=None) -> str` `priv` (L4929-4941)
- @brief Execute `_overview_worktree_state` runtime logic for Git-Alias CLI.
- @details Executes `_overview_worktree_state` using deterministic CLI control-flow and explicit error propagation.
- @param status_lines Input parameter consumed by `_overview_worktree_state`.
- @return Result emitted by `_overview_worktree_state` according to command contract.

### fn `def _overview_distance_text(is_ahead: bool, count: int) -> str` `priv` (L4947-4955)
- @brief Execute `_overview_distance_text` runtime logic for Git-Alias CLI.
- @details Executes `_overview_distance_text` using deterministic CLI control-flow and explicit error propagation.
- @param is_ahead Input parameter consumed by `_overview_distance_text`.
- @param count Input parameter consumed by `_overview_distance_text`.
- @return Result emitted by `_overview_distance_text` according to command contract.

### fn `def _overview_compare_refs(base_ref: str, target_ref: str, label: str) -> str` `priv` (L4962-5004)
- @brief Execute `_overview_compare_refs` runtime logic for Git-Alias CLI.
- @details Executes `_overview_compare_refs` using deterministic CLI control-flow and explicit error propagation.
- @param base_ref Input parameter consumed by `_overview_compare_refs`.
- @param target_ref Input parameter consumed by `_overview_compare_refs`.
- @param label Input parameter consumed by `_overview_compare_refs`.
- @return Result emitted by `_overview_compare_refs` according to command contract.

### fn `def _overview_ascii_topology_lines(` `priv` (L5039-5050)
- @brief Build chronological-position topology tree from actual commit positions.
- @brief Execute `_overview_ascii_topology_lines` runtime logic for Git-Alias CLI.
- @details Resolves commit hashes for each ref, computes commit counts from
octopus merge-base, groups refs sharing the same hash on one output line,
and orders nodes from most-ahead (root) to most-behind (deepest child).
WorkingTree always occupies a dedicated line above the line that contains
Work when tied or dirty. Complexity O(R) git
subprocess calls where R is the number of available refs.
- @details Executes `_overview_ascii_topology_lines` using deterministic CLI control-flow and explicit error propagation.
- @param work_ref {str} Git ref name for work branch.
- @param develop_ref {str} Git ref name for develop branch.
- @param master_ref {str} Git ref name for master branch.
- @param remote_develop_ref {str} Git ref name for remote develop (e.g., origin/develop).
- @param remote_master_ref {str} Git ref name for remote master (e.g., origin/master).
- @param work_display {str} Rendered display string for Work identifier.
- @param develop_display {str} Rendered display string for Develop identifier.
- @param master_display {str} Rendered display string for Master identifier.
- @param remote_develop_display {str} Rendered display string for RemoteDevelop identifier.
- @param remote_master_display {str} Rendered display string for RemoteMaster identifier.
- @param worktree_state {str} Working tree state (clean/unstaged/staged/mixed).
- @param work_ref Input parameter consumed by `_overview_ascii_topology_lines`.
- @param develop_ref Input parameter consumed by `_overview_ascii_topology_lines`.
- @param master_ref Input parameter consumed by `_overview_ascii_topology_lines`.
- @param remote_develop_ref Input parameter consumed by `_overview_ascii_topology_lines`.
- @param remote_master_ref Input parameter consumed by `_overview_ascii_topology_lines`.
- @param work_display Input parameter consumed by `_overview_ascii_topology_lines`.
- @param develop_display Input parameter consumed by `_overview_ascii_topology_lines`.
- @param master_display Input parameter consumed by `_overview_ascii_topology_lines`.
- @param remote_develop_display Input parameter consumed by `_overview_ascii_topology_lines`.
- @param remote_master_display Input parameter consumed by `_overview_ascii_topology_lines`.
- @param worktree_state Input parameter consumed by `_overview_ascii_topology_lines`.
- @return {List[str]} Rendered topology lines with ANSI color codes.
- @return Result emitted by `_overview_ascii_topology_lines` according to command contract.
- @satisfies REQ-089, REQ-090, REQ-091, REQ-092, REQ-093, REQ-095

### fn `def _overview_current_branch_state_lines(current_branch_display: str) -> List[str]` `priv` (L5142-5161)
- @brief Build normalized section-6 status lines for overview output.
- @details Executes `git status -sb`, rewrites the header line from
`## <branch>` to `## <Logical>(⎇ <branch>)` with the same color formatting
used by section-1 current-branch output, and preserves all other lines.
- @param current_branch_display Input parameter consumed by `_overview_current_branch_state_lines`.
- @return {List[str]} Result emitted by `_overview_current_branch_state_lines` according to command contract.
- @satisfies REQ-094

### fn `def cmd_o(extra)` (L5167-5321)
- @brief Execute `cmd_o` runtime logic for Git-Alias CLI.
- @details Executes `cmd_o` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_o`.
- @return Result emitted by `cmd_o` according to command contract.
- @satisfies REQ-082, REQ-083, REQ-084, REQ-085, REQ-086, REQ-087, REQ-088, REQ-089, REQ-090, REQ-091, REQ-092, REQ-093, REQ-094, REQ-095, REQ-096, REQ-115

### fn `def cmd_str(extra)` (L5326-5355)
- @brief Execute `cmd_str` runtime logic for Git-Alias CLI.
- @details Executes `cmd_str` using deterministic CLI control-flow and explicit error propagation.
- @details Query git remotes with transport metadata.
- @param extra Input parameter consumed by `cmd_str`.
- @return Result emitted by `cmd_str` according to command contract.

### fn `def cmd_l(extra)` (L5364-5370)
- @brief Execute `cmd_l` runtime logic for Git-Alias CLI.
- @details Delegates to `forest.run()` which renders a text-based tree visualization
of git commit history using a vine-based graph algorithm with configurable styles,
symbols, colors, and margins. Injects `-n 25` only when invoked without
user arguments; otherwise forwards provided arguments unchanged.
- @param extra {list} Additional CLI arguments forwarded to the forest engine.
- @return None.
- @satisfies REQ-098, REQ-099, REQ-111

### fn `def cmd_lb(extra)` (L5375-5378)
- @brief Execute `cmd_lb` runtime logic for Git-Alias CLI.
- @details Executes `cmd_lb` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_lb`.
- @return Result emitted by `cmd_lb` according to command contract.

### fn `def cmd_lg(extra)` (L5383-5396)
- @brief Execute `cmd_lg` runtime logic for Git-Alias CLI.
- @details Executes `cmd_lg` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_lg`.
- @return Result emitted by `cmd_lg` according to command contract.

### fn `def cmd_lh(extra)` (L5401-5404)
- @brief Execute `cmd_lh` runtime logic for Git-Alias CLI.
- @details Executes `cmd_lh` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_lh`.
- @return Result emitted by `cmd_lh` according to command contract.

- var `LL_GRAPH_PREFIX_RESERVE = 2` (L5411)
- @brief Columns reserved for the `git log --graph` lane prefix of `ll`.
- @details Value `2`, matching the typical rendered lane prefix width (`| ` or
`* `); subtracted from the resolved console columns by
`_resolve_ll_wrap_width` so wrapped body text plus the graph prefix stays
inside the console (REQ-331).
- @satisfies REQ-331
### fn `def _resolve_ll_wrap_width() -> int` `priv` (L5423-5426)
- @brief Resolve the `ll` body wrap width from the current console width.
- @details Reads `shutil.get_terminal_size().columns` (honoring the `COLUMNS`
environment variable, then the active terminal, falling back to 80 columns)
and subtracts `LL_GRAPH_PREFIX_RESERVE` so wrapped body text plus the graph
lane prefix stays inside the console; the result never drops below one
column (REQ-331). Pure function: no subprocess execution.
- @return {int} Body text wrap width in columns, at least 1.
- @note Complexity: O(1).
- @see cmd_ll, LL_GRAPH_PREFIX_RESERVE
- @satisfies REQ-331

### fn `def cmd_ll(extra)` (L5446-5461)
- @brief Print the commit history graph rendering every commit in full with wrapped bodies.
- @details Executes `git log --graph --decorate --all` with a pretty format
rendering the full hash, author date, relative date, decorations, subject,
and author name per commit (REQ-328), then appends the complete commit body
after the subject line so multi-line commit comments are printed entirely
(REQ-329). A `%w(<width>,0,0)` placeholder placed immediately before the
body placeholder hard-wraps body lines longer than `<width>` at the width
resolved by `_resolve_ll_wrap_width` (REQ-330, REQ-331); header and subject
lines stay unwrapped and `--graph` re-emits the lane prefix characters and
their colors on every wrapped continuation line (REQ-332). The `--no-wrap`
operand disables body wrapping by selecting wrap width 0 and is omitted
from the forwarded git arguments (REQ-333); any other operand is forwarded
unchanged. The `%+b` placeholder inserts the separating blank line only
when the body is non-empty, so single-line commits add no body section.
- @param extra {list | None} CLI operands; `--no-wrap` disables body wrapping, every other operand is forwarded unchanged.
- @return Result emitted by `run_git_cmd` for the delegated git subprocess.
- @note Complexity: O(1) argv construction excluding the delegated git process runtime.
- @see run_git_cmd, _to_args, _resolve_ll_wrap_width, cmd_l, cmd_lg
- @satisfies REQ-008, REQ-328, REQ-329, REQ-330, REQ-331, REQ-332, REQ-333

### fn `def cmd_lm(extra)` (L5466-5469)
- @brief Execute `cmd_lm` runtime logic for Git-Alias CLI.
- @details Executes `cmd_lm` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_lm`.
- @return Result emitted by `cmd_lm` according to command contract.

### fn `def cmd_ls(extra)` (L5475-5478)
- @brief Execute `cmd_ls` runtime logic for Git-Alias CLI.
- @details Executes `cmd_ls` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_ls`.
- @return Result emitted by `cmd_ls` according to command contract.
- @satisfies REQ-079

### fn `def cmd_lsi(extra)` (L5496-5516)
- @brief Execute `cmd_lsi` runtime logic for Git-Alias CLI.
- @brief Execute `cmd_lsi` runtime logic for Git-Alias CLI.
- @details Runs `git ls-files --others --ignored --exclude-standard` and filters
output by excluding paths where any path component matches any entry in
`LSI_DEFAULT_EXCLUDED_DIRS` (exact match) or ends with any suffix in
`LSI_DEFAULT_EXCLUDED_DIR_SUFFIXES` (suffix match). When `--include-all`
is present in @p extra, both filtering mechanisms are bypassed and all
output is printed. Additional arguments are forwarded to the underlying
git command unchanged. Exact-match uses `frozenset.intersection` for
O(min(n,m)) lookup per line; suffix-match iterates path components
against the suffix tuple via `str.endswith`.
- @details Executes `cmd_lsi` using deterministic CLI control-flow and explicit error propagation.
- @param extra List[str] CLI arguments passed after the alias name.
- @param extra Input parameter consumed by `cmd_lsi`.
- @return None. Filtered output is printed to stdout.
- @return Result emitted by `cmd_lsi` according to command contract.
- @satisfies REQ-080, REQ-121

### fn `def cmd_lsa(extra)` (L5522-5525)
- @brief Execute `cmd_lsa` runtime logic for Git-Alias CLI.
- @details Executes `cmd_lsa` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_lsa`.
- @return Result emitted by `cmd_lsa` according to command contract.
- @satisfies REQ-081

### fn `def cmd_lt(extra)` (L5531-5550)
- @brief Execute `cmd_lt` runtime logic for Git-Alias CLI.
- @details Enumerates tags via `git tag -l`, resolves containing refs via `git branch -a --contains <tag>`,
trims branch markers/prefixes from git output, and prints deterministic `<tag>: <branch_1>, <branch_2>, ...` lines.
- @param extra Input parameter consumed by `cmd_lt`.
- @return Result emitted by `cmd_lt` according to command contract.

### fn `def cmd_me(extra)` (L5555-5558)
- @brief Execute `cmd_me` runtime logic for Git-Alias CLI.
- @details Executes `cmd_me` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_me`.
- @return Result emitted by `cmd_me` according to command contract.

### fn `def cmd_pl(extra)` (L5563-5566)
- @brief Execute `cmd_pl` runtime logic for Git-Alias CLI.
- @details Executes `cmd_pl` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_pl`.
- @return Result emitted by `cmd_pl` according to command contract.

### fn `def cmd_pt(extra)` (L5571-5574)
- @brief Execute `cmd_pt` runtime logic for Git-Alias CLI.
- @details Executes `cmd_pt` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_pt`.
- @return Result emitted by `cmd_pt` according to command contract.

### fn `def cmd_pu(extra)` (L5579-5582)
- @brief Execute `cmd_pu` runtime logic for Git-Alias CLI.
- @details Executes `cmd_pu` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_pu`.
- @return Result emitted by `cmd_pu` according to command contract.

### fn `def cmd_rf(extra)` (L5587-5590)
- @brief Execute `cmd_rf` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rf` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rf`.
- @return Result emitted by `cmd_rf` according to command contract.

### fn `def cmd_rmtg(extra)` (L5595-5605)
- @brief Execute `cmd_rmtg` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rmtg` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rmtg`.
- @return Result emitted by `cmd_rmtg` according to command contract.

### fn `def cmd_rmloc(extra)` (L5610-5613)
- @brief Execute `cmd_rmloc` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rmloc` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rmloc`.
- @return Result emitted by `cmd_rmloc` according to command contract.

### fn `def cmd_rmstg(extra)` (L5618-5621)
- @brief Execute `cmd_rmstg` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rmstg` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rmstg`.
- @return Result emitted by `cmd_rmstg` according to command contract.

### fn `def cmd_rmunt(extra)` (L5626-5629)
- @brief Execute `cmd_rmunt` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rmunt` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rmunt`.
- @return Result emitted by `cmd_rmunt` according to command contract.

### fn `def cmd_rs(extra)` (L5634-5637)
- @brief Execute `cmd_rs` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rs` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rs`.
- @return Result emitted by `cmd_rs` according to command contract.

### fn `def cmd_rssft(extra)` (L5642-5645)
- @brief Execute `cmd_rssft` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rssft` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rssft`.
- @return Result emitted by `cmd_rssft` according to command contract.

### fn `def cmd_rsmix(extra)` (L5650-5653)
- @brief Execute `cmd_rsmix` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rsmix` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rsmix`.
- @return Result emitted by `cmd_rsmix` according to command contract.

### fn `def cmd_rshrd(extra)` (L5658-5661)
- @brief Execute `cmd_rshrd` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rshrd` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rshrd`.
- @return Result emitted by `cmd_rshrd` according to command contract.

### fn `def cmd_rsmrg(extra)` (L5666-5669)
- @brief Execute `cmd_rsmrg` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rsmrg` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rsmrg`.
- @return Result emitted by `cmd_rsmrg` according to command contract.

### fn `def cmd_rskep(extra)` (L5674-5677)
- @brief Execute `cmd_rskep` runtime logic for Git-Alias CLI.
- @details Executes `cmd_rskep` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_rskep`.
- @return Result emitted by `cmd_rskep` according to command contract.

### fn `def cmd_st(extra)` (L5682-5685)
- @brief Execute `cmd_st` runtime logic for Git-Alias CLI.
- @details Executes `cmd_st` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_st`.
- @return Result emitted by `cmd_st` according to command contract.

### fn `def cmd_tg(extra)` (L5690-5693)
- @brief Execute `cmd_tg` runtime logic for Git-Alias CLI.
- @details Executes `cmd_tg` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_tg`.
- @return Result emitted by `cmd_tg` according to command contract.

### fn `def cmd_unstg(extra)` (L5698-5701)
- @brief Execute `cmd_unstg` runtime logic for Git-Alias CLI.
- @details Executes `cmd_unstg` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_unstg`.
- @return Result emitted by `cmd_unstg` according to command contract.

### fn `def cmd_wt(extra)` (L5711-5714)
- @brief Dispatch raw `git worktree` subcommands through alias `wt`.
- @details Delegates to native `git worktree` so subcommands such as `list`,
`add`, and `prune` remain reachable through the alias. Forwards every
operand unchanged and performs no CLI-side interpretation before subprocess
execution.
- @param extra {List[str] | None} CLI operands appended after `git worktree`.
- @return Result emitted by `run_git_cmd` for the delegated git subprocess.
- @note Complexity: O(1) excluding delegated git process runtime.
- @satisfies REQ-074

### fn `def cmd_wtl(extra)` (L5724-5727)
- @brief Dispatch dedicated `git worktree list` behavior through alias `wtl`.
- @details Delegates to native `git worktree list` while preserving every user
operand unchanged, including verbosity and porcelain flags handled by git
itself.
- @param extra {List[str] | None} CLI operands appended after
`git worktree list`.
- @return Result emitted by `run_git_cmd` for the delegated git subprocess.
- @note Complexity: O(1) excluding delegated git process runtime.
- @satisfies REQ-074, REQ-075

### fn `def cmd_wtp(extra)` (L5732-5735)
- @brief Execute `cmd_wtp` runtime logic for Git-Alias CLI.
- @details Executes `cmd_wtp` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_wtp`.
- @return Result emitted by `cmd_wtp` according to command contract.

### fn `def cmd_wtd(extra)` (L5744-5770)
- @brief Execute `cmd_wtd` runtime logic for Git-Alias CLI.
- @details Accepts one worktree target with optional `--force`, resolves worktree associations,
deletes an associated worktree before deleting the branch, and uses forced git delete
flags only when explicitly requested.
- @param extra `list | None` — requires exactly one worktree target or `--help`.
- @return Return value from `run_git_cmd` when only the worktree is deleted; otherwise `None`.
- @exception SystemExit Exit code 1 on invalid operands or preflight failure.
- @satisfies REQ-077, REQ-139, REQ-140, REQ-141, REQ-142, REQ-143, REQ-144, REQ-145

### fn `def cmd_ver(extra)` (L5775-5801)
- @brief Execute `cmd_ver` runtime logic for Git-Alias CLI.
- @details Executes `cmd_ver` using deterministic CLI control-flow and explicit error propagation.
- @param extra Input parameter consumed by `cmd_ver`.
- @return Result emitted by `cmd_ver` according to command contract.

### fn `def cmd_chver(extra)` (L5819-5907)
- @brief Change the application version across every version-managed repository file.
- @details Requires exactly one `<major.minor.patch>` operand (REQ-025). Detects the current
canonical version from active `ver_rules`, skips with an informational line when the
requested version equals the current one, rewrites every matching occurrence with
`_replace_versions_in_text`, re-runs the canonical version detection to confirm the
target version, and on success prints the completion line followed by an
`Updated files:` list with one repository-relative line per rewritten file
(REQ-337). Zero rewrites, confirmation mismatch, and detection failures exit
with status 1 without printing the file list. Every `major`, `minor`, and `patch`
release and the `rollback` version restore reuse this command, so they print
the same list (REQ-338).
- @param extra {list | None} CLI operands; exactly one `<major.minor.patch>` token is accepted.
- @return {None} On success prints `{action} completed: version is now <confirmed>.` followed by
the `Updated files:` list; on failure writes English diagnostics to stderr.
- @exception SystemExit Exit code 1 on wrong operand count, malformed target, missing rules,
version-detection failure, zero rewrites, or confirmation mismatch.
- @satisfies REQ-025, REQ-337, REQ-338

### fn `def cmd_major(extra)` (L5922-5928)
- @brief CLI entry-point for the `major` release subcommand.
- @details Increments the major semver index (resets minor and patch to 0), merges and pushes
to both configured `develop` and `master` branches, regenerates changelog via a
temporary local tag on `work`, and creates the definitive release tag on `master`
before publication; pushes develop alone, then master and the exact tag atomically.
`--dev`/`--develop` limits the workflow to configured `develop` (REQ-045, REQ-200).
Standalone --resume, optionally with --dev/--develop, validates and publishes
existing release objects unchanged.
- @param extra {List[str] | None} CLI argument strings; accepted flags: `--include-patch`,
`--dev`/`--develop` (REQ-200); release scripts come from the local
`build_script` and `pre_release_check` keys (REQ-166, REQ-318).
- @return None; delegates to `_run_release_command("major", ...)`.
- @exception SystemExit Exit code 1 on invalid operands or release-flow failure.
- @satisfies REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200

### fn `def cmd_minor(extra)` (L5943-5949)
- @brief CLI entry-point for the `minor` release subcommand.
- @details Increments the minor semver index (resets patch to 0), merges and pushes to both
configured `develop` and `master` branches, regenerates changelog via a temporary local
tag on `work`, and creates the definitive release tag on `master` immediately before
publication; pushes develop alone, then master and the exact tag atomically.
`--dev`/`--develop` limits the workflow to configured `develop` (REQ-045, REQ-200).
Standalone --resume, optionally with --dev/--develop, validates and publishes
existing release objects unchanged.
- @param extra {List[str] | None} CLI argument strings; accepted flags: `--include-patch`,
`--dev`/`--develop` (REQ-200); release scripts come from the local
`build_script` and `pre_release_check` keys (REQ-166, REQ-318).
- @return None; delegates to `_run_release_command("minor", ...)`.
- @exception SystemExit Exit code 1 on invalid operands or release-flow failure.
- @satisfies REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200

### fn `def cmd_patch(extra)` (L5964-5970)
- @brief CLI entry-point for the `patch` release subcommand.
- @details Increments the patch semver index and runs the same default workflow as `major`
and `minor`: integrates work/develop/master, tags configured `master`, pushes
develop alone, then master and the exact tag atomically (REQ-072).
`--dev`/`--develop` limits the workflow to configured `develop` (REQ-045, REQ-200);
--include-patch is auto-included in the changelog regeneration step.
Standalone --resume, optionally with --dev/--develop, validates and publishes
existing release objects unchanged.
- @param extra {List[str] | None} CLI argument strings; accepted flags: `--include-patch`,
`--dev`/`--develop` (REQ-200); release scripts come from the local
`build_script` and `pre_release_check` keys (REQ-166, REQ-318).
- @return None; delegates to `_run_release_command("patch", ...)`.
- @exception SystemExit Exit code 1 on invalid operands or release-flow failure.
- @satisfies REQ-026, REQ-045, REQ-072, REQ-166, REQ-167, REQ-168, REQ-200

### fn `def cmd_backup(extra)` (L5978-5988)
- @brief CLI entry-point for the `backup` workflow subcommand.
- @details Runs the same preflight checks used by `major`/`minor`/`patch`, then integrates the
configured `work` branch into the configured `develop` branch and pushes `develop`
to its remote tracking branch before returning to `work`.
- @param extra Iterable of CLI argument strings; accepted token: `--help` only.
- @return None; delegates to `_run_backup_command()`.
- @satisfies REQ-047, REQ-048, REQ-049

### fn `def cmd_changelog(extra)` (L5998-6035)
- @brief CLI entry-point for the `changelog` subcommand.
- @details Parses flags, delegates to `generate_changelog_document`, and writes or prints the result.
Accepted flags: `--include-patch`, `--force-write`, `--print-only`,
`--disable-history`, `--help`.
Exits with status 2 on argument errors or when not inside a git repository.
Exits with status 1 when `CHANGELOG.md` already exists and `--force-write` was not supplied.
- @param extra Iterable of CLI argument strings following the `changelog` subcommand token.
- @return None; side-effects: writes `CHANGELOG.md` to disk or prints to stdout.
- @satisfies REQ-018, REQ-040, REQ-041, REQ-043

- var `COMMANDS = {` (L6038)
- @brief Constant `COMMANDS` used by CLI runtime paths and policies.
### fn `def print_command_help(name, width=None)` (L6127-6134)
- @brief Execute `print_command_help` runtime logic for Git-Alias CLI.
- @details Executes `print_command_help` using deterministic CLI control-flow and explicit error propagation.
- @param name Input parameter consumed by `print_command_help`.
- @param width Input parameter consumed by `print_command_help`.
- @return Result emitted by `print_command_help` according to command contract.

### fn `def print_all_help()` (L6141-6161)
- @brief Render management help, schema-derived values, and sorted aliases.
- @details O(N) output; retains section order and delegates the configuration
tree to the annotated values renderer. Reads CONFIG without changing files
or state.
- @return {None} Writes English help to stdout.
- @satisfies DES-009, REQ-016, REQ-192, REQ-243, REQ-250

### fn `def main(argv=None, *, check_updates: bool = True)` (L6182-6286)
- @brief Execute `main` runtime logic for Git-Alias CLI.
- @details Executes `main` using deterministic CLI control-flow and explicit error propagation.
Management dispatch: `--ver`/`--version` prints the installed version
plus the latest PyPI and GitHub versions as three REQ-241-aligned
`Current Installed`/`Latest @ PyPI`/`Latest @ GitHub` lines (REQ-202);
the GitHub failure path renders the REQ-241 `Latest @ GitHub` line
with `unknown (<reason>)` value (REQ-230); `--upgrade`
selects the PyPI default source or the GitHub source via
`--develop` (equivalent `--dev`) (REQ-001, REQ-201) and rejects
`--develop`/`--dev` outside `--upgrade`/`major`/`minor`/`patch`
(REQ-203); rejects a first-token `--force` outside `--upgrade`
(REQ-238) and forwards the `--force` selector so the install argv
carries the uv forcing options when requested (REQ-236, REQ-237).
Configuration commands route before alias flag validation so values
remain opaque arguments. O(N) dispatch plus delegated I/O; no migration.
- @param argv {list[str] | None} Explicit argv or process arguments.
- @param check_updates {bool} Enable ordinary startup checks.
- @return {None} Delegated output or command completion.
- @throws SystemExit Invalid operands, configuration failure, or command failure.
- @satisfies REQ-001, REQ-030, REQ-201, REQ-202, REQ-203, REQ-230, REQ-238, REQ-241, REQ-243, REQ-248, REQ-253, REQ-255

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`CONFIG_FILENAME`|var|pub|35||
|`GLOBAL_CONFIG_DIRECTORY`|var|pub|41||
|`GLOBAL_CONFIG_FILENAME`|var|pub|43||
|`UV_TOOL_NAME`|var|pub|50||
|`PYPI_PROJECT_NAME`|var|pub|58||
|`PYPI_LATEST_VERSION_API`|var|pub|64||
|`GITHUB_REPOSITORY`|var|pub|70||
|`GITHUB_LATEST_RELEASE_API`|var|pub|79||
|`GITHUB_UPGRADE_SOURCE`|var|pub|88||
|`UV_TOOL_UPGRADE_COMMAND`|var|pub|97||
|`UV_TOOL_UPGRADE_RESOLVER_OPTIONS`|var|pub|122||
|`UV_TOOL_FORCE_UPGRADE_OPTIONS`|var|pub|131||
|`UV_TOOL_UNINSTALL_COMMAND`|var|pub|133||
|`VERSION_CHECK_CACHE_FILE`|var|pub|136||
|`VERSION_CHECK_IDLE_DELAY_SECONDS`|var|pub|143||
|`VERSION_CHECK_ERROR_IDLE_DELAY_SECONDS`|var|pub|145||
|`VERSION_CHECK_TIMEOUT_SECONDS`|var|pub|147||
|`VERSION_AVAILABLE_COLOR`|var|pub|149||
|`VERSION_ERROR_COLOR`|var|pub|151||
|`ANSI_COLOR_RESET`|var|pub|153||
|`VERSION_REPORT_LABEL_WIDTH`|var|pub|161||
|`DEFAULT_VER_RULES`|var|pub|165||
|`VERSION_CLEANUP_REGEXES`|var|pub|172||
|`VERSION_CLEANUP_PATTERNS`|var|pub|183||
|`ANSI_ESCAPE_RE`|var|pub|184||
|`DEFAULT_GP_COMMAND`|var|pub|190||
|`DEFAULT_GR_COMMAND`|var|pub|195||
|`GIT_DIFFTOOL_COMMAND`|var|pub|200||
|`DEFAULT_CONFIG`|var|pub|206||
|`CONFIG`|var|pub|210||
|`BRANCH_KEYS`|var|pub|213||
|`LOCAL_CONFIG_KEYS`|var|pub|215||
|`GLOBAL_CONFIG_KEYS`|var|pub|219||
|`MANAGEMENT_HELP`|var|pub|222||
|`get_config_value`|fn|pub|235-238|def get_config_value(name)|
|`get_branch`|fn|pub|243-248|def get_branch(name)|
|`get_editor`|fn|pub|252-255|def get_editor()|
|`_load_config_rules`|fn|priv|264-289|def _load_config_rules(key, fallback)|
|`get_version_rules`|fn|pub|293-296|def get_version_rules()|
|`get_cli_version`|fn|pub|300-311|def get_cli_version()|
|`_normalize_semver_text`|fn|priv|316-322|def _normalize_semver_text(text: str) -> str|
|`_format_version_report_line`|fn|priv|335-338|def _format_version_report_line(label: str, version_text:...|
|`_print_update_available_warning`|fn|priv|347-349|def _print_update_available_warning(|
|`_print_update_check_error`|fn|priv|367-373|def _print_update_check_error(detail: str) -> None|
|`_resolve_release_api_url`|fn|priv|380-384|def _resolve_release_api_url(repo_root: Path) -> str|
|`_fetch_pypi_latest_version`|fn|priv|399-400|def _fetch_pypi_latest_version(|
|`_coerce_unix_timestamp`|fn|priv|431-436|def _coerce_unix_timestamp(value: object) -> Optional[int]|
|`_write_version_check_state`|fn|priv|445-448|def _write_version_check_state(|
|`_write_version_check_error_state`|fn|priv|483-485|def _write_version_check_error_state(|
|`check_for_newer_version`|fn|pub|509-513|def check_for_newer_version(|
|`_build_github_upgrade_command`|fn|priv|644-657|def _build_github_upgrade_command(tag: str, force: bool =...|
|`_github_failure_reason`|fn|priv|673-694|def _github_failure_reason(exc: BaseException) -> str|
|`_fetch_github_release_tag_with_reason`|fn|priv|712-713|def _fetch_github_release_tag_with_reason(|
|`_fetch_github_latest_release_tag`|fn|priv|760-761|def _fetch_github_latest_release_tag(|
|`_fetch_github_latest_version`|fn|priv|788-789|def _fetch_github_latest_version(|
|`get_git_root`|fn|pub|823-846|def get_git_root()|
|`get_config_path`|fn|pub|851-855|def get_config_path(root=None)|
|`get_global_config_path`|fn|pub|860-864|def get_global_config_path(home=None)|
|`_read_config_object`|fn|priv|869-887|def _read_config_object(config_path)|
|`_apply_config_values`|fn|priv|895-909|def _apply_config_values(data, keys)|
|`load_cli_config`|fn|pub|915-927|def load_cli_config(root=None, home=None)|
|`_parse_config_command_parts`|fn|priv|937-948|def _parse_config_command_parts(command_line: str, config...|
|`_find_windows_shell_script_path`|fn|priv|957-980|def _find_windows_shell_script_path(executable: str) -> O...|
|`_resolve_windows_shell_command_prefix`|fn|priv|990-999|def _resolve_windows_shell_command_prefix(executable: str...|
|`_validated_config_command_parts`|fn|priv|1010-1023|def _validated_config_command_parts(key: str, default_com...|
|`_is_graphical_environment`|fn|priv|1031-1036|def _is_graphical_environment() -> bool|
|`_environment_config_command_parts`|fn|priv|1049-1050|def _environment_config_command_parts(|
|`_editor_base_command`|fn|priv|1068-1073|def _editor_base_command() -> List[str]|
|`run_editor_command`|fn|pub|1080-1083|def run_editor_command(args)|
|`_config_command_parts`|fn|priv|1094-1097|def _config_command_parts(key: str, default_command: str)...|
|`HELP_TEXTS`|var|pub|1100||
|`RESET_HELP_COMMANDS`|var|pub|1267||
|`LSI_DEFAULT_EXCLUDED_DIRS`|var|pub|1273||
|`LSI_DEFAULT_EXCLUDED_DIR_SUFFIXES`|var|pub|1310||
|`_to_args`|fn|priv|1317-1320|def _to_args(extra)|
|`CommandExecutionError`|class|pub|1323-1364|class CommandExecutionError(RuntimeError)|
|`CommandExecutionError.__init__`|fn|priv|1328-1335|def __init__(self, exc: subprocess.CalledProcessError)|
|`CommandExecutionError._format_message`|fn|priv|1339-1349|def _format_message(self) -> str|
|`CommandExecutionError._decode_stream`|fn|priv|1354-1364|def _decode_stream(data) -> str|
|`_run_checked`|fn|priv|1379-1394|def _run_checked(*popenargs, stream=False, **kwargs) -> Any|
|`VersionDetectionError`|class|pub|1397-1400|class VersionDetectionError(RuntimeError)|
|`ReleaseError`|class|pub|1403-1406|class ReleaseError(RuntimeError)|
|`run_git_cmd`|fn|pub|1414-1418|def run_git_cmd(base_args, extra=None, cwd=None, **kwargs)|
|`capture_git_output`|fn|pub|1424-1430|def capture_git_output(base_args, cwd=None)|
|`run_command`|fn|pub|1436-1439|def run_command(cmd, cwd=None)|
|`run_git_text`|fn|pub|1446-1463|def run_git_text(args, cwd=None, check=True)|
|`run_shell`|fn|pub|1469-1472|def run_shell(command, cwd=None)|
|`_git_status_lines`|fn|priv|1476-1488|def _git_status_lines()|
|`has_unstaged_changes`|fn|pub|1493-1504|def has_unstaged_changes(status_lines=None)|
|`has_staged_changes`|fn|pub|1509-1518|def has_staged_changes(status_lines=None)|
|`WIP_MESSAGE_RE`|var|pub|1524||
|`_refresh_remote_refs`|fn|priv|1539-1551|def _refresh_remote_refs()|
|`_branch_remote_divergence`|fn|priv|1557-1577|def _branch_remote_divergence(branch_key, remote="origin")|
|`has_remote_branch_updates`|fn|pub|1583-1587|def has_remote_branch_updates(branch_key, remote="origin")|
|`has_remote_develop_updates`|fn|pub|1591-1594|def has_remote_develop_updates()|
|`has_remote_master_updates`|fn|pub|1598-1601|def has_remote_master_updates()|
|`_head_commit_message`|fn|priv|1605-1611|def _head_commit_message()|
|`_head_commit_hash`|fn|priv|1615-1621|def _head_commit_hash()|
|`_commit_exists_in_branch`|fn|priv|1627-1639|def _commit_exists_in_branch(commit_hash, branch_name)|
|`_should_amend_existing_commit`|fn|priv|1643-1658|def _should_amend_existing_commit()|
|`is_inside_git_repo`|fn|pub|1662-1669|def is_inside_git_repo()|
|`TagInfo`|class|pub|1674-1682|class TagInfo|
|`WorktreeInfo`|class|pub|1687-1693|class WorktreeInfo|
|`DELIM`|var|pub|1696||
|`RECORD`|var|pub|1699||
|`SEMVER_RE`|var|pub|1732||
|`SECTION_EMOJI`|var|pub|1735||
|`_tag_semver_tuple`|fn|priv|1753-1756|def _tag_semver_tuple(tag_name: str) -> Optional[Tuple[in...|
|`_latest_supported_tag_name`|fn|priv|1761-1764|def _latest_supported_tag_name(tags: List[TagInfo]) -> Op...|
|`_is_minor_release_tag`|fn|priv|1772-1779|def _is_minor_release_tag(tag_name: str) -> bool|
|`_latest_patch_tag_after`|fn|priv|1788-1789|def _latest_patch_tag_after(|
|`list_tags_sorted_by_date`|fn|pub|1807-1808|def list_tags_sorted_by_date(|
|`git_log_subjects`|fn|pub|1838-1849|def git_log_subjects(repo_root: Path, rev_range: str) -> ...|
|`parse_conventional_commit`|fn|pub|1855-1856|def parse_conventional_commit(|
|`_format_changelog_description`|fn|priv|1887-1910|def _format_changelog_description(desc: str) -> List[str]|
|`categorize_commit`|fn|pub|1928-1957|def categorize_commit(subject: str) -> Tuple[Optional[str...|
|`_extract_release_version`|fn|priv|1962-1972|def _extract_release_version(subject: str) -> Optional[str]|
|`_is_release_marker_commit`|fn|priv|1977-1980|def _is_release_marker_commit(subject: str) -> bool|
|`generate_section_for_range`|fn|pub|1989-1994|def generate_section_for_range(|
|`_get_remote_name_for_branch`|fn|priv|2042-2050|def _get_remote_name_for_branch(branch_name: str, repo_ro...|
|`_extract_owner_repo`|fn|priv|2058-2082|def _extract_owner_repo(remote_url: str) -> Optional[Tupl...|
|`_canonical_origin_base`|fn|priv|2092-2107|def _canonical_origin_base(repo_root: Path) -> Optional[str]|
|`get_origin_compare_url`|fn|pub|2114-2115|def get_origin_compare_url(|
|`get_release_page_url`|fn|pub|2129-2134|def get_release_page_url(base_url: Optional[str], tag: st...|
|`build_history_section`|fn|pub|2142-2146|def build_history_section(|
|`generate_changelog_document`|fn|pub|2196-2197|def generate_changelog_document(|
|`VersionRuleContext`|class|pub|2269-2276|class VersionRuleContext|
|`_normalize_version_rule_pattern`|fn|priv|2284-2295|def _normalize_version_rule_pattern(pattern: str) -> str|
|`_split_negation_pattern`|fn|priv|2302-2308|def _split_negation_pattern(pattern: str) -> Tuple[bool, ...|
|`_version_pathspec_matches`|fn|priv|2316-2326|def _version_pathspec_matches(spec, normalized_pattern: s...|
|`_build_version_negation_specs`|fn|priv|2335-2349|def _build_version_negation_specs(rules) -> List|
|`_version_path_is_negated`|fn|priv|2357-2363|def _version_path_is_negated(relative: str, negation_spec...|
|`_build_version_file_inventory`|fn|priv|2369-2396|def _build_version_file_inventory(root: Path) -> List[Tup...|
|`_collect_version_files`|fn|priv|2407-2425|def _collect_version_files(root, pattern, *, inventory=No...|
|`_is_version_path_excluded`|fn|priv|2430-2433|def _is_version_path_excluded(relative_path: str) -> bool|
|`_iter_versions_in_text`|fn|priv|2439-2450|def _iter_versions_in_text(text, compiled_regexes)|
|`_read_version_file_text`|fn|priv|2457-2458|def _read_version_file_text(|
|`_prepare_version_rule_contexts`|fn|priv|2485-2486|def _prepare_version_rule_contexts(|
|`_determine_canonical_version`|fn|priv|2537-2544|def _determine_canonical_version(|
|`_parse_semver_tuple`|fn|priv|2597-2603|def _parse_semver_tuple(text: str) -> Optional[Tuple[int,...|
|`_replace_versions_in_text`|fn|priv|2610-2625|def _replace_versions_in_text(text, compiled_regex, repla...|
|`_current_branch_name`|fn|priv|2629-2641|def _current_branch_name()|
|`_ref_exists`|fn|priv|2646-2655|def _ref_exists(ref_name)|
|`_local_branch_exists`|fn|priv|2660-2663|def _local_branch_exists(branch_name)|
|`_remote_branch_exists`|fn|priv|2668-2671|def _remote_branch_exists(branch_name)|
|`_list_worktree_associations`|fn|priv|2679-2704|def _list_worktree_associations() -> List[WorktreeInfo]|
|`_find_worktree_for_branch`|fn|priv|2712-2713|def _find_worktree_for_branch(|
|`_find_association_for_worktree`|fn|priv|2728-2729|def _find_association_for_worktree(|
|`_parse_bd_target`|fn|priv|2745-2759|def _parse_bd_target(args: List[str]) -> Tuple[str, bool]|
|`_parse_wtd_target`|fn|priv|2767-2781|def _parse_wtd_target(args: List[str]) -> Tuple[str, bool]|
|`_preflight_branch_delete`|fn|priv|2791-2822|def _preflight_branch_delete(branch_name: str, alias: str...|
|`_preflight_worktree_delete`|fn|priv|2832-2860|def _preflight_worktree_delete(worktree_path: Path, alias...|
|`_print_paired_delete_success`|fn|priv|2868-2872|def _print_paired_delete_success(worktree_path: Path, bra...|
|`_delete_associated_branch_and_worktree`|fn|priv|2883-2884|def _delete_associated_branch_and_worktree(|
|`_ensure_release_prerequisites`|fn|priv|2917-2970|def _ensure_release_prerequisites()|
|`_bump_semver_version`|fn|priv|2976-2996|def _bump_semver_version(current_version, level)|
|`_run_release_step`|fn|priv|3003-3029|def _run_release_step(level, step_name, action)|
|`_create_release_commit_for_flow`|fn|priv|3034-3039|def _create_release_commit_for_flow(target_version)|
|`_push_release_refs`|fn|priv|3059-3088|def _push_release_refs(level, version, branch, include_br...|
|`_resume_release_flow`|fn|priv|3103-3179|def _resume_release_flow(level, dev_release=False)|
|`_execute_release_flow`|fn|priv|3210-3317|def _execute_release_flow(level, changelog_args=None, dev...|
|`_execute_backup_flow`|fn|priv|3325-3342|def _execute_backup_flow()|
|`_run_release_command`|fn|priv|3356-3379|def _run_release_command(level, changelog_args=None, dev_...|
|`_run_backup_command`|fn|priv|3384-3391|def _run_backup_command()|
|`_run_reset_with_help`|fn|priv|3397-3404|def _run_reset_with_help(base_args, extra)|
|`_reject_extra_arguments`|fn|priv|3410-3416|def _reject_extra_arguments(extra, alias)|
|`_release_script_argv`|fn|priv|3428-3435|def _release_script_argv(config_key: str) -> Optional[Lis...|
|`_parse_release_flags`|fn|priv|3456-3492|def _parse_release_flags(extra, alias)|
|`_prepare_commit_message`|fn|priv|3498-3508|def _prepare_commit_message(extra, alias)|
|`_normalize_conventional_description`|fn|priv|3515-3525|def _normalize_conventional_description(description: str)...|
|`_build_conventional_message`|fn|priv|3542-3576|def _build_conventional_message(kind: str, extra, alias: ...|
|`_run_conventional_commit`|fn|priv|3594-3599|def _run_conventional_commit(kind: str, alias: str, extra)|
|`_execute_commit`|fn|priv|3606-3638|def _execute_commit(message, alias, allow_amend=True)|
|`_ensure_clean_worktree_and_index`|fn|priv|3646-3662|def _ensure_clean_worktree_and_index(alias: str) -> bool|
|`_resolve_rollback_target_commit`|fn|priv|3670-3680|def _resolve_rollback_target_commit(target: str) -> str|
|`_is_commit_ancestor`|fn|priv|3687-3696|def _is_commit_ancestor(ancestor_commit: str, descendant_...|
|`_is_commit_hash_token`|fn|priv|3701-3704|def _is_commit_hash_token(token: str) -> bool|
|`_tag_exists`|fn|priv|3709-3712|def _tag_exists(tag_name: str) -> bool|
|`_abort_rollback_version_restore`|fn|priv|3724-3744|def _abort_rollback_version_restore(failure)|
|`_is_linux_platform`|fn|priv|3749-3752|def _is_linux_platform() -> bool|
|`_print_non_linux_management_command`|fn|priv|3759-3761|def _print_non_linux_management_command(|
|`_build_pypi_upgrade_command`|fn|priv|3787-3788|def _build_pypi_upgrade_command(|
|`upgrade_self`|fn|pub|3830-3833|def upgrade_self(|
|`_remove_version_check_cache_artifacts`|fn|priv|3875-3896|def _remove_version_check_cache_artifacts() -> None|
|`uninstall_self`|fn|pub|3901-3908|def uninstall_self()|
|`cmd_aa`|fn|pub|3913-3920|def cmd_aa(extra)|
|`cmd_ra`|fn|pub|3925-3948|def cmd_ra(extra)|
|`cmd_ar`|fn|pub|3953-3971|def cmd_ar(extra)|
|`cmd_br`|fn|pub|3976-3979|def cmd_br(extra)|
|`cmd_bd`|fn|pub|3988-4006|def cmd_bd(extra)|
|`cmd_ck`|fn|pub|4011-4014|def cmd_ck(extra)|
|`_ensure_commit_ready`|fn|priv|4019-4032|def _ensure_commit_ready(alias)|
|`_ensure_commit_ready_with_stage`|fn|priv|4050-4064|def _ensure_commit_ready_with_stage(alias)|
|`cmd_cm`|fn|pub|4069-4074|def cmd_cm(extra)|
|`cmd_wip`|fn|pub|4084-4096|def cmd_wip(extra)|
|`cmd_release`|fn|pub|4101-4123|def cmd_release(extra)|
|`cmd_new`|fn|pub|4128-4131|def cmd_new(extra)|
|`cmd_refactor`|fn|pub|4136-4139|def cmd_refactor(extra)|
|`cmd_fix`|fn|pub|4144-4147|def cmd_fix(extra)|
|`cmd_change`|fn|pub|4152-4155|def cmd_change(extra)|
|`cmd_implement`|fn|pub|4160-4163|def cmd_implement(extra)|
|`cmd_docs`|fn|pub|4168-4171|def cmd_docs(extra)|
|`cmd_style`|fn|pub|4176-4179|def cmd_style(extra)|
|`cmd_revert`|fn|pub|4184-4187|def cmd_revert(extra)|
|`cmd_rollback`|fn|pub|4205-4281|def cmd_rollback(extra)|
|`cmd_misc`|fn|pub|4286-4289|def cmd_misc(extra)|
|`cmd_cover`|fn|pub|4294-4297|def cmd_cover(extra)|
|`cmd_co`|fn|pub|4302-4305|def cmd_co(extra)|
|`_selected_diff_command_parts`|fn|priv|4319-4329|def _selected_diff_command_parts() -> List[str]|
|`_run_configured_diff`|fn|priv|4347-4354|def _run_configured_diff(refs, extra=None)|
|`cmd_dc`|fn|pub|4368-4381|def cmd_dc(extra)|
|`cmd_dcc`|fn|pub|4388-4391|def cmd_dcc(extra)|
|`cmd_dccc`|fn|pub|4398-4401|def cmd_dccc(extra)|
|`cmd_de`|fn|pub|4406-4409|def cmd_de(extra)|
|`cmd_di`|fn|pub|4414-4417|def cmd_di(extra)|
|`cmd_diyou`|fn|pub|4422-4425|def cmd_diyou(extra)|
|`cmd_dime`|fn|pub|4430-4433|def cmd_dime(extra)|
|`cmd_dwc`|fn|pub|4440-4443|def cmd_dwc(extra)|
|`cmd_dw`|fn|pub|4452-4459|def cmd_dw(extra)|
|`cmd_dwcc`|fn|pub|4467-4470|def cmd_dwcc(extra)|
|`cmd_dcd`|fn|pub|4477-4482|def cmd_dcd(extra)|
|`cmd_dcm`|fn|pub|4489-4494|def cmd_dcm(extra)|
|`cmd_ddm`|fn|pub|4502-4507|def cmd_ddm(extra)|
|`cmd_ed`|fn|pub|4512-4521|def cmd_ed(extra)|
|`cmd_fe`|fn|pub|4526-4529|def cmd_fe(extra)|
|`cmd_feall`|fn|pub|4534-4537|def cmd_feall(extra)|
|`_execute_get_flow`|fn|priv|4549-4623|def _execute_get_flow()|
|`cmd_get`|fn|pub|4630-4644|def cmd_get(extra)|
|`cmd_gp`|fn|pub|4649-4654|def cmd_gp(extra)|
|`cmd_gr`|fn|pub|4659-4664|def cmd_gr(extra)|
|`OVERVIEW_COLOR_RESET`|var|pub|4666||
|`OVERVIEW_COLOR_SECTION_PURPLE`|var|pub|4668||
|`OVERVIEW_COLOR_AHEAD`|var|pub|4670||
|`OVERVIEW_COLOR_BEHIND`|var|pub|4672||
|`OVERVIEW_COLOR_LABEL`|var|pub|4674||
|`OVERVIEW_COLOR_WHITE`|var|pub|4676||
|`OVERVIEW_COLOR_WHITE_BOLD`|var|pub|4678||
|`OVERVIEW_SECTION_TEMPLATE`|var|pub|4680||
|`OVERVIEW_SUBSECTION_TEMPLATE`|var|pub|4682||
|`OVERVIEW_DISTANCE_TEMPLATE`|var|pub|4684||
|`_overview_branch_identifier`|fn|priv|4693-4696|def _overview_branch_identifier(|
|`_overview_work_prefix_color`|fn|priv|4710-4717|def _overview_work_prefix_color(worktree_state: str) -> str|
|`_overview_logical_branch_name`|fn|priv|4725-4729|def _overview_logical_branch_name(|
|`_overview_current_branch_display`|fn|priv|4748-4753|def _overview_current_branch_display(|
|`_overview_ref_is_available`|fn|priv|4775-4784|def _overview_ref_is_available(ref_name: str) -> bool|
|`_overview_ref_latest_subject`|fn|priv|4790-4800|def _overview_ref_latest_subject(ref_name: str) -> str|
|`_overview_discovered_branch_refs`|fn|priv|4805-4828|def _overview_discovered_branch_refs() -> List[str]|
|`_overview_branch_summary_lines`|fn|priv|4861-4872|def _overview_branch_summary_lines(|
|`_overview_relation_state`|fn|priv|4915-4924|def _overview_relation_state(ahead: int, behind: int) -> str|
|`_overview_worktree_state`|fn|priv|4929-4941|def _overview_worktree_state(status_lines=None) -> str|
|`_overview_distance_text`|fn|priv|4947-4955|def _overview_distance_text(is_ahead: bool, count: int) -...|
|`_overview_compare_refs`|fn|priv|4962-5004|def _overview_compare_refs(base_ref: str, target_ref: str...|
|`_overview_ascii_topology_lines`|fn|priv|5039-5050|def _overview_ascii_topology_lines(|
|`_overview_current_branch_state_lines`|fn|priv|5142-5161|def _overview_current_branch_state_lines(current_branch_d...|
|`cmd_o`|fn|pub|5167-5321|def cmd_o(extra)|
|`cmd_str`|fn|pub|5326-5355|def cmd_str(extra)|
|`cmd_l`|fn|pub|5364-5370|def cmd_l(extra)|
|`cmd_lb`|fn|pub|5375-5378|def cmd_lb(extra)|
|`cmd_lg`|fn|pub|5383-5396|def cmd_lg(extra)|
|`cmd_lh`|fn|pub|5401-5404|def cmd_lh(extra)|
|`LL_GRAPH_PREFIX_RESERVE`|var|pub|5411||
|`_resolve_ll_wrap_width`|fn|priv|5423-5426|def _resolve_ll_wrap_width() -> int|
|`cmd_ll`|fn|pub|5446-5461|def cmd_ll(extra)|
|`cmd_lm`|fn|pub|5466-5469|def cmd_lm(extra)|
|`cmd_ls`|fn|pub|5475-5478|def cmd_ls(extra)|
|`cmd_lsi`|fn|pub|5496-5516|def cmd_lsi(extra)|
|`cmd_lsa`|fn|pub|5522-5525|def cmd_lsa(extra)|
|`cmd_lt`|fn|pub|5531-5550|def cmd_lt(extra)|
|`cmd_me`|fn|pub|5555-5558|def cmd_me(extra)|
|`cmd_pl`|fn|pub|5563-5566|def cmd_pl(extra)|
|`cmd_pt`|fn|pub|5571-5574|def cmd_pt(extra)|
|`cmd_pu`|fn|pub|5579-5582|def cmd_pu(extra)|
|`cmd_rf`|fn|pub|5587-5590|def cmd_rf(extra)|
|`cmd_rmtg`|fn|pub|5595-5605|def cmd_rmtg(extra)|
|`cmd_rmloc`|fn|pub|5610-5613|def cmd_rmloc(extra)|
|`cmd_rmstg`|fn|pub|5618-5621|def cmd_rmstg(extra)|
|`cmd_rmunt`|fn|pub|5626-5629|def cmd_rmunt(extra)|
|`cmd_rs`|fn|pub|5634-5637|def cmd_rs(extra)|
|`cmd_rssft`|fn|pub|5642-5645|def cmd_rssft(extra)|
|`cmd_rsmix`|fn|pub|5650-5653|def cmd_rsmix(extra)|
|`cmd_rshrd`|fn|pub|5658-5661|def cmd_rshrd(extra)|
|`cmd_rsmrg`|fn|pub|5666-5669|def cmd_rsmrg(extra)|
|`cmd_rskep`|fn|pub|5674-5677|def cmd_rskep(extra)|
|`cmd_st`|fn|pub|5682-5685|def cmd_st(extra)|
|`cmd_tg`|fn|pub|5690-5693|def cmd_tg(extra)|
|`cmd_unstg`|fn|pub|5698-5701|def cmd_unstg(extra)|
|`cmd_wt`|fn|pub|5711-5714|def cmd_wt(extra)|
|`cmd_wtl`|fn|pub|5724-5727|def cmd_wtl(extra)|
|`cmd_wtp`|fn|pub|5732-5735|def cmd_wtp(extra)|
|`cmd_wtd`|fn|pub|5744-5770|def cmd_wtd(extra)|
|`cmd_ver`|fn|pub|5775-5801|def cmd_ver(extra)|
|`cmd_chver`|fn|pub|5819-5907|def cmd_chver(extra)|
|`cmd_major`|fn|pub|5922-5928|def cmd_major(extra)|
|`cmd_minor`|fn|pub|5943-5949|def cmd_minor(extra)|
|`cmd_patch`|fn|pub|5964-5970|def cmd_patch(extra)|
|`cmd_backup`|fn|pub|5978-5988|def cmd_backup(extra)|
|`cmd_changelog`|fn|pub|5998-6035|def cmd_changelog(extra)|
|`COMMANDS`|var|pub|6038||
|`print_command_help`|fn|pub|6127-6134|def print_command_help(name, width=None)|
|`print_all_help`|fn|pub|6141-6161|def print_all_help()|
|`main`|fn|pub|6182-6286|def main(argv=None, *, check_updates: bool = True)|


---

# forest.py | Python | 1639L | 34 symbols | 8 imports | 349 comments
> Path: `src/git_alias/forest.py`

## Imports
```
import os
import re
import signal
import shutil
import subprocess
import sys
from time import localtime, strftime
from typing import Dict, List, Optional, Tuple
```

## Definitions

### fn `def _maxof(x: int, y: int) -> int` `priv` (L134-144)
- @brief Compiled matcher for ANSI SGR escape sequences.
- @brief Return the greater of two integers.
- @details Performs a single conditional comparison and returns the larger operand.
- @param x {int} First operand.
- @param y {int} Second operand.
- @return {int} max(x, y).

### fn `def _round_down2(i: int) -> int` `priv` (L145-156)
- @brief Round down to the nearest even number.
- @details Preserves negative values; for non-negative values clears the least-significant bit.
- @param i {int} Input integer.
- @return {int} Nearest even number <= i; returns i unchanged if negative.

### fn `def _str_expand(s: str, length: int) -> str` `priv` (L157-169)
- @brief Expand string to at least the given length with spaces.
- @details Appends trailing spaces only when the current length is smaller than the target.
- @param s {str} Input string.
- @param length {int} Minimum required length.
- @return {str} String padded with trailing spaces if shorter than length.

### fn `def _remove_trailing_blanks(vine: list) -> None` `priv` (L170-180)
- @brief Remove trailing None entries from vine array in place.
- @details Pops elements from the tail while the last slot is `None`.
- @param vine {list} Column array of expected parent commit IDs.
- @return None. Mutates vine in place.

### fn `def _trgen(` `priv` (L196-201)
- @brief Build a character translation function for graph control codes.
- @details Maps single-character control codes C/M/O/r/t to the configured graph symbols.
Uses a chained replace pipeline because `str.translate` does not support
multi-codepoint replacement targets.
- @param sym_commit {str} Replacement for 'C' (commit marker).
- @param sym_merge {str} Replacement for 'M' (merge marker).
- @param sym_overpass {str} Replacement for 'O' (overpass marker).
- @param sym_root {str} Replacement for 'r' (root marker).
- @param sym_tip {str} Replacement for 't' (tip marker).
- @return {Callable[[str], str]} Translator closure that maps control strings to rendered symbols.

### fn `def translate(s: str) -> str` (L208-215)
- @brief Translate graph control markers into configured symbol glyphs.
- @details Applies deterministic single-character substitutions for commit, merge,
overpass, root, and tip tokens.
- @param s {str} Graph control-string segment to transform.
- @return {str} Transformed control string with configured symbols.

### fn `def _git_command(args: List[str], cwd: Optional[str] = None) -> str` `priv` (L224-243)
- @brief Execute a git command and return stripped stdout.
- @details Invokes `subprocess.run(..., check=True)` and propagates non-zero exits as `CalledProcessError`.
- @param args {List[str]} Git sub-command and arguments.
- @param cwd {Optional[str]} Working directory override.
- @return {str} Stripped stdout text.
- @throws {subprocess.CalledProcessError} On non-zero git exit.

### fn `def _git_command_output_pipe(` `priv` (L249-250)
- @brief Open a git command subprocess with piped stdout for streaming.
- @details Spawns `git <args>` with text-mode stdout/stderr pipes and optional working-directory override.
- @param args {List[str]} Git sub-command tokens forwarded without transformation.
- @param cwd {Optional[str]} Optional command working directory.
- @return {subprocess.Popen} Process handle with readable stdout pipe.

### fn `def _get_status(repo_path: str, git_dir: str) -> str` `priv` (L266-339)
- @brief Determine working tree dirty flags and mid-flow state indicators.
- @details Checks for unstaged, staged, stash, and untracked changes, then probes git internal state files for rebase/merge/cherry-pick/revert/bisect.
- @param repo_path {str} Path to .git directory (or gitdir for worktrees).
- @param git_dir {str} GIT_DIR value used for git commands.
- @return {str} Status string like " *+$%|REBASE-i" or empty.
- @satisfies REQ-106, REQ-107

### fn `def _get_next_pick(lines: List[str], start: int) -> Optional[str]` `priv` (L345-361)
- @brief Parse rebase-todo file lines to find the next pick target.
- @details Skips comments/blank lines and returns the second token from the first actionable row.
- @param lines {List[str]} Lines from git-rebase-todo.
- @param start {int} Starting line index.
- @return {Optional[str]} Short SHA of next pick target, or None.

### fn `def _get_refs(` `priv` (L368-369)
- @brief Build a SHA-to-ref mapping from repository references and HEAD state.
- @details Parses `git show-ref`, resolves annotated tags to target commits, and conditionally
augments the map with active rebase markers (`rebase/next`, `rebase/onto`, `rebase/new`).
- @param show_rebase {bool} Enables inclusion of rebase markers when true.
- @return {Dict[str, List[str]]} Map from full commit SHA to rendered ref labels.
- @satisfies REQ-108

### fn `def _vine_branch(` `priv` (L488-499)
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

### fn `def _vine_commit(vine: list, rev: str, parents: List[str]) -> str` `priv` (L540-589)
- @brief Draw commit node on the vine graph.
- @details Places the commit at its vine position or allocates a new tip slot. Differentiates commit types: 'C' regular, 'r' root (no parents), M' merge (multiple parents), 't' tip (new branch head).
- @param vine {list} Column array of expected parent IDs.
- @param rev {str} Current commit SHA.
- @param parents {List[str]} Parent commit SHAs.
- @return {str} Control string representing the commit line.
- @satisfies REQ-109

### fn `def _vine_merge(` `priv` (L624-637)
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

### fn `def _vis_commit(s: str, f: Optional[str] = None) -> str` `priv` (L772-785)
- @brief Post-process commit control string.
- @details Trims trailing spaces and appends the optional suffix segment when provided.
- @param s {str} Raw control string from vine_commit.
- @param f {Optional[str]} Optional suffix.
- @return {str} Trimmed control string.

### fn `def _vis_fan(s: str, fan_type: str) -> str` `priv` (L786-860)
- @brief Transform control string for branch/merge fan visualization.
- @details Converts 's' fan markers into directional edge characters, resolves overpass sequences, and performs left/right edge transforms. Normalizes interior spaces between fan markers (`S`/`s`) to preserve continuous connector rendering.
- @param s {str} Raw control string.
- @param fan_type {str} Either "branch" or "merge".
- @return {str} Transformed control string.

### fn `def _overpass_replace(m)` `priv` (L822-824)
- @brief Expand matched overpass control segments to contiguous overpass markers.
- @details Converts regex match groups for `O[DO]+O` into equal-length `O...O` spans.
- @param m {re.Match[str]} Regex match object for the overpass control segment.
- @return {str} Replacement string composed only of `O` markers.

### fn `def _vis_fan2L(left: str) -> str` `priv` (L861-875)
- @brief Transform left side of fan visualization.
- @details Converts the first `s` marker to `e` and remaining `s` markers to `f`, preserving any leading spacing used for vine alignment.
- @param left {str} Left portion of control string.
- @return {str} Transformed left portion.

### fn `def _vis_fan2R(right: str) -> str` `priv` (L876-891)
- @brief Transform right side of fan visualization.
- @details Converts the rightmost `s` marker to `g` and remaining `s` markers to `f`, preserving trailing spacing used for vine alignment.
- @param right {str} Right portion of control string.
- @return {str} Transformed right portion.

### fn `def _vis_xfrm(` `priv` (L924-929)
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

### fn `def _vis_post(` `priv` (L977-985)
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

### fn `def _update_branch_colors(` `priv` (L1054-1057)
- @brief Update branch-color assignments using current vine control-string content.
- @details Scans even vine slots for branch indicators (`e`, `f`, `g`, `t`) and assigns colors
from the reference palette while avoiding immediate neighbor color collisions.
- @param s {str} Vine control string for the current rendered line.
- @param branch_colors_now {List[str]} Mutable current branch-color assignments.
- @param branch_colors_ref {List[str]} Fixed branch-color palette.
- @return None. Mutates `branch_colors_now` in place.
- @satisfies REQ-110

### fn `def _get_line_block(` `priv` (L1101-1102)
- @brief Read one commit-log line plus bounded lookahead for subvine processing.
- @details Maintains a rolling prefetch buffer and returns the current line with up to
`max_count - 1` subsequent entries for merge lookahead heuristics.
- @param lines_iter {Iterator[str]} Iterator yielding raw git-log lines.
- @param buffer {list} Mutable rolling prefetch buffer.
- @param max_count {int} Maximum total items in returned block.
- @return {Tuple[Optional[str], List[Optional[str]]]} Current line and lookahead list.

### class `class _ReverseOutput` `priv` (L1124-1163)
- @brief Buffer that collects output and writes it in reverse line order.
- @details Used when --reverse is specified. Accumulates all printed output and flushes in reverse order on close().
- fn `def __init__(self, stream)` `priv` (L1131-1138)
  - @brief Buffer that collects output and writes it in reverse line order.
  - @brief Initialize reverse output buffer.
  - @details Used when --reverse is specified. Accumulates all printed output
and flushes in reverse order on close().
  - @param stream Output stream to write reversed content to.
- fn `def write(self, text: str) -> None` (L1139-1145)
  - @brief Accumulate text for later reversed output.
  - @param text {str} Text to buffer.
- fn `def flush(self) -> None` (L1146-1151)
  - @brief No-op flush for buffered mode.
- fn `def close(self) -> None` (L1152-1163)
  - @brief Write buffered content in reverse line order to the stream.

### fn `def _resolve_terminal_columns() -> int` `priv` (L1174-1177)
- @brief Resolve terminal column width for default non-wrapping rendering.
- @details Reads active terminal size using `shutil.get_terminal_size` and enforces
a minimum width of one printable column.
- @return {int} Terminal columns used for line truncation.
- @satisfies REQ-100

### fn `def _truncate_line_to_terminal_width(line: str, terminal_columns: int) -> str` `priv` (L1185-1213)
- @brief Truncate one rendered line to a visible terminal-width budget.
- @details Preserves ANSI escape sequences as zero-width tokens, truncates only
printable glyph columns, and preserves trailing newline semantics.
- @param line {str} Rendered output line with optional ANSI escape sequences.
- @param terminal_columns {int} Maximum number of visible printable columns.
- @return {str} Width-bounded line preserving ANSI tokens and newline suffix.
- @satisfies REQ-100

### fn `def _write_rendered_line(` `priv` (L1222-1225)
- @brief Write one rendered line with optional terminal-width truncation.
- @details Applies width truncation only when `terminal_columns` is provided;
otherwise writes the full input line.
- @param output_stream {IO[str]} Destination stream.
- @param line {str} Rendered output line.
- @param terminal_columns {Optional[int]} Width budget or `None` for wrapping.
- @return None.
- @satisfies REQ-100, REQ-104

### fn `def _process(` `priv` (L1284-1303)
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

### fn `def _lines_iter()` `priv` (L1320-1324)
- @brief Yield streamed git-log lines from subprocess stdout.
- @details Wraps `proc.stdout` iteration to keep generator creation local to `_process`.
- @return {Iterator[str]} Iterator emitting raw log lines including trailing newlines.

### fn `def run(extra_args: Optional[List[str]] = None) -> None` (L1467-1640)
- @brief Execute the tree visualization command.
- @details Parses command-line options, configures the visualization engine, and runs the main processing loop. Unrecognized options are passed through to git log.
- @param extra_args {Optional[List[str]]} CLI arguments from the dispatcher.
- @return None. Output written to stdout.
- @satisfies REQ-098, REQ-099, REQ-100, REQ-104, REQ-111

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`_maxof`|fn|priv|134-144|def _maxof(x: int, y: int) -> int|
|`_round_down2`|fn|priv|145-156|def _round_down2(i: int) -> int|
|`_str_expand`|fn|priv|157-169|def _str_expand(s: str, length: int) -> str|
|`_remove_trailing_blanks`|fn|priv|170-180|def _remove_trailing_blanks(vine: list) -> None|
|`_trgen`|fn|priv|196-201|def _trgen(|
|`translate`|fn|pub|208-215|def translate(s: str) -> str|
|`_git_command`|fn|priv|224-243|def _git_command(args: List[str], cwd: Optional[str] = No...|
|`_git_command_output_pipe`|fn|priv|249-250|def _git_command_output_pipe(|
|`_get_status`|fn|priv|266-339|def _get_status(repo_path: str, git_dir: str) -> str|
|`_get_next_pick`|fn|priv|345-361|def _get_next_pick(lines: List[str], start: int) -> Optio...|
|`_get_refs`|fn|priv|368-369|def _get_refs(|
|`_vine_branch`|fn|priv|488-499|def _vine_branch(|
|`_vine_commit`|fn|priv|540-589|def _vine_commit(vine: list, rev: str, parents: List[str]...|
|`_vine_merge`|fn|priv|624-637|def _vine_merge(|
|`_vis_commit`|fn|priv|772-785|def _vis_commit(s: str, f: Optional[str] = None) -> str|
|`_vis_fan`|fn|priv|786-860|def _vis_fan(s: str, fan_type: str) -> str|
|`_overpass_replace`|fn|priv|822-824|def _overpass_replace(m)|
|`_vis_fan2L`|fn|priv|861-875|def _vis_fan2L(left: str) -> str|
|`_vis_fan2R`|fn|priv|876-891|def _vis_fan2R(right: str) -> str|
|`_vis_xfrm`|fn|priv|924-929|def _vis_xfrm(|
|`_vis_post`|fn|priv|977-985|def _vis_post(|
|`_update_branch_colors`|fn|priv|1054-1057|def _update_branch_colors(|
|`_get_line_block`|fn|priv|1101-1102|def _get_line_block(|
|`_ReverseOutput`|class|priv|1124-1163|class _ReverseOutput|
|`_ReverseOutput.__init__`|fn|priv|1131-1138|def __init__(self, stream)|
|`_ReverseOutput.write`|fn|pub|1139-1145|def write(self, text: str) -> None|
|`_ReverseOutput.flush`|fn|pub|1146-1151|def flush(self) -> None|
|`_ReverseOutput.close`|fn|pub|1152-1163|def close(self) -> None|
|`_resolve_terminal_columns`|fn|priv|1174-1177|def _resolve_terminal_columns() -> int|
|`_truncate_line_to_terminal_width`|fn|priv|1185-1213|def _truncate_line_to_terminal_width(line: str, terminal_...|
|`_write_rendered_line`|fn|priv|1222-1225|def _write_rendered_line(|
|`_process`|fn|priv|1284-1303|def _process(|
|`_lines_iter`|fn|priv|1320-1324|def _lines_iter()|
|`run`|fn|pub|1467-1640|def run(extra_args: Optional[List[str]] = None) -> None|


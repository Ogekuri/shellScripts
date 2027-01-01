# Files Structure
```
.
└── src
    └── shell_scripts
        ├── __init__.py
        ├── __main__.py
        ├── commands
        │   ├── __init__.py
        │   ├── _dc_common.py
        │   ├── _yolo_common.py
        │   ├── agy.py
        │   ├── cargo_bootstrap_trust.py
        │   ├── chrome_debug.py
        │   ├── claude.py
        │   ├── clean.py
        │   ├── codex.py
        │   ├── copilot.py
        │   ├── dicom2jpg.py
        │   ├── dicomviewer.py
        │   ├── diff_cmd.py
        │   ├── doxygen_cmd.py
        │   ├── edit_cmd.py
        │   ├── meld_highlight_theme.py
        │   ├── net_cmd.py
        │   ├── npm_bootstrap_trust.py
        │   ├── opencode.py
        │   ├── pdf_crop.py
        │   ├── pdf_merge.py
        │   ├── pdf_split_by_format.py
        │   ├── pdf_split_by_toc.py
        │   ├── pdf_tiler_090.py
        │   ├── pdf_tiler_100.py
        │   ├── pdf_toc_clean.py
        │   ├── shellinit.py
        │   ├── tests_cmd.py
        │   ├── ubuntu_dark_theme.py
        │   ├── venv_cmd.py
        │   ├── vibe.py
        │   ├── video2h264.py
        │   ├── video2h265.py
        │   ├── view_cmd.py
        │   ├── vscode_cmd.py
        │   └── vsinsider_cmd.py
        ├── config_cli.py
        ├── config.py
        ├── core.py
        ├── utils.py
        └── version_check.py
```

## `src/shell_scripts/__init__.py` (Python, 5L, 0 symbols)
> Imports: `.core import main`

## `src/shell_scripts/__main__.py` (Python, 6L, 0 symbols)
> Imports: `sys`, `.core import main`

## `src/shell_scripts/commands/__init__.py` (Python, 85L, 2 symbols)
> Imports: `importlib`, `types import ModuleType`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`get_command`|fn|pub|55-70|Static map from CLI command names to importable module paths.|PRJ-003, PRJ-011, DES-001, DES-078, REQ-211, PRJ-001, DES-008, DES-069, REQ-057, REQ-058|
|`get_all_commands`|fn|pub|71-85|Build command-description index for help rendering.|PRJ-002, DES-001, DES-008, DES-069, REQ-057, REQ-058, REQ-211|

## `src/shell_scripts/commands/_dc_common.py` (Python, 137L, 9 symbols)
> Imports: `os`, `subprocess  # nosec B404 # intentional subprocess delegation`, `shell_scripts.utils import is_executable_command, print_e...`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`CODE_EXTENSIONS`|var|pub|13|||
|`MARKDOWN_EXTENSIONS`|var|pub|21|||
|`HTML_EXTENSIONS`|var|pub|22|||
|`IMAGE_EXTENSIONS`|var|pub|23|||
|`get_extension`|fn|pub|26-32|||
|`detect_mime`|fn|pub|33-59|Detect file MIME type with external tools.|REQ-024, REQ-056|
|`categorize`|fn|pub|60-97|||
|`pick_cmd`|fn|pub|98-113|Select primary command when executable, else fallback.|REQ-024, REQ-055|
|`dispatch`|fn|pub|114-137|Dispatch diff/edit/view command by detected file category.|REQ-024, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/_yolo_common.py` (Python, 189L, 5 symbols)
> Imports: `__future__ import annotations`, `subprocess  # nosec B404 # intentional subprocess delegation`, `dataclasses import dataclass`, `shell_scripts.utils import require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|20|Base CLI program name used in help output.||
|`YoloCliSpec`|class|pub|24-51|Declarative definition of one YOLO-mode external AI CLI.|DES-030|
|`get_yolo_spec`|fn|pub|117-129|O(1) command-token lookup index over `YOLO_CLI_REGISTRY`.|DES-030|
|`print_yolo_help`|fn|pub|130-168|Render YOLO command help documenting the full YOLO CLI registry.|DES-008, REQ-086, REQ-092, REQ-093|
|`run_yolo_cli`|fn|pub|169-189|Launch one registered YOLO CLI after executable validation.|REQ-014, REQ-015, REQ-017, REQ-018, REQ-085, REQ-211, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/agy.py` (Python, 49L, 4 symbols)
> Imports: `shell_scripts.commands._yolo_common import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`DESCRIPTION`|var|pub|18|One-line command description for dispatcher help surfaces.||
|`SPEC`|var|pub|22|Declarative YOLO CLI record bound to the `agy` command token.|DES-030, REQ-085|
|`print_help`|fn|pub|25-37|Print command-specific help for `agy`.|DES-008, REQ-086, REQ-092|
|`run`|fn|pub|38-49|Launch Antigravity CLI in YOLO mode after executable validation.|REQ-085, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/cargo_bootstrap_trust.py` (Python, 701L, 39 symbols)
> Imports: `argparse`, `http.client`, `json`, `os`, `re`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `sys`, `tempfile`, `tomllib`, `urllib.error`, `urllib.request`, `pathlib import Path`, `typing import NoReturn`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|33|||
|`DESCRIPTION`|var|pub|34|||
|`CRATES_API`|var|pub|41|Canonical crates.io API base URL used by every registry request.|REQ-187, REQ-188, REQ-191|
|`USER_AGENT`|var|pub|46|HTTP User-Agent header value sent with every crates.io request.||
|`HTTP_TIMEOUT`|var|pub|50|Timeout in seconds applied to every crates.io HTTP request.||
|`TOKEN_ENV_VARIABLE`|var|pub|56|Environment variable holding the crates.io token override.|REQ-186|
|`TOKEN_CREDENTIALS_KEY`|var|pub|63|JSON key of the crates.io token inside the cargo credentials file.|REQ-186|
|`TOKEN_TOML_FILE`|var|pub|72|Filename of the modern TOML cargo credentials file.|REQ-186|
|`TOML_REGISTRY_TOKEN_PATH`|var|pub|80|Dotted TOML path of the default-registry token inside `credentials.toml`.|REQ-186|
|`TOML_REGISTRIES_TOKEN_PATH`|var|pub|88|Dotted TOML path of the named-registry token inside `credentials.toml`.|REQ-186|
|`WEBSITE_ONLY_DETAIL`|var|pub|96|Upstream crates.io `/me` error detail proving token authentication.|REQ-187|
|`WEBSITE_ONLY_AUTH_EVIDENCE`|var|pub|104|English evidence line printed when the website-only 403 classifies the token as authenticated.|REQ-187, REQ-193|
|`MIN_RUSTC_VERSION`|var|pub|110|Minimum supported rustc version tuple `(1, 89, 0)`.|REQ-185|
|`MIN_CARGO_VERSION`|var|pub|117|Minimum supported cargo version tuple `(1, 89, 0)`.|REQ-185|
|`CRATE_NAME_PATTERN`|var|pub|124|Anchored conservative crate-name regex `^[a-z0-9][a-z0-9_-]*$`.|REQ-183|
|`MAX_CRATE_NAME_LENGTH`|var|pub|129|Maximum accepted crate-name length matching the crates.io limit.|REQ-183|
|`GITHUB_REPO_PATTERN`|var|pub|136|Anchored `owner/repo` validation regex `^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+$`.|REQ-184|
|`WORKFLOW_FILE_PATTERN`|var|pub|143|Anchored bare workflow-filename regex `^[A-Za-z0-9][A-Za-z0-9._-]*\.(yml\|yaml)$`.|REQ-184|
|`VERSION_PATTERN`|var|pub|150|Anchored strict `X.Y.Z` semantic-version regex.|REQ-185|
|`PLACEHOLDER_LICENSE`|var|pub|159|SPDX license expression written into the placeholder `Cargo.toml`.|REQ-189, REQ-190|
|`_UsageParser`|class|priv|162-186|`argparse` parser variant preserving the legacy exit code.|REQ-182|
|`_UsageParser.error`|fn|pub|172-186|Terminate argument parsing with the legacy failure contract.|REQ-182|
|`_build_parser`|fn|priv|187-215|Build the `cargo-bootstrap-trust` argument parser.|REQ-182|
|`_die`|fn|priv|216-231|Print an error line and terminate with exit code `1`.|REQ-182, REQ-183, REQ-184, REQ-185, REQ-187, REQ-188, REQ-190, REQ-191, REQ-193|
|`_validate_inputs`|fn|priv|232-260|Validate the conservative crate, repository, and workflow tokens.|REQ-183, REQ-184|
|`_parse_version`|fn|priv|261-279|Extract one strict `X.Y.Z` version tuple from tool output.|REQ-185|
|`_require_toolchain`|fn|priv|280-312|Validate rustc and cargo presence plus minimum versions.|REQ-185, CTN-003, REQ-056|
|`_resolve_registry_token`|fn|priv|313-335|Resolve the crates.io authentication token.|REQ-186|
|`_read_toml_credentials_token`|fn|priv|336-362|Read the crates.io token from the modern TOML credentials file.|REQ-186|
|`_lookup_toml_token_path`|fn|priv|363-381|Walk one dotted TOML path and return its non-empty string leaf.||
|`_read_legacy_json_token`|fn|priv|382-402|Read the crates.io token from the legacy JSON credentials file.|REQ-186|
|`_http_request`|fn|priv|403-432|Execute one crates.io HTTP request and decode the JSON body.|REQ-187, REQ-188, REQ-191|
|`_verify_crates_io_auth`|fn|priv|433-465|Verify crates.io authentication through the `/me` endpoint.|REQ-187, REQ-193|
|`_is_website_only_auth_probe`|fn|priv|466-487|Test whether one `/me` HTTP error proves a valid token.|REQ-187|
|`_check_crate_availability`|fn|priv|488-515|Verify that the crate name is still available on crates.io.|REQ-188|
|`_write_placeholder_crate`|fn|priv|516-554|Create the placeholder crate skeleton in the temporary directory.|REQ-189, REQ-190|
|`_register_trusted_publisher`|fn|priv|555-602|Register the GitHub trusted publisher through the crates.io API.|REQ-191, REQ-195|
|`print_help`|fn|pub|603-623|Print command-specific help text.|PRJ-002, REQ-182|
|`run`|fn|pub|624-701|Execute the five-phase crates.io bootstrap and trust pipeline.|REQ-182, REQ-183, REQ-184, REQ-185, REQ-186, REQ-187, REQ-188, REQ-189, REQ-190, REQ-191, REQ-192, REQ-193, REQ-194, REQ-195|

## `src/shell_scripts/commands/chrome_debug.py` (Python, 86L, 6 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `pathlib import Path`, `shell_scripts.utils import print_info, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|15|||
|`DESCRIPTION`|var|pub|16|||
|`DEBUG_PORT`|var|pub|23|Fixed Chrome remote-debugging TCP port.|REQ-169|
|`USER_DATA_SUBDIR`|var|pub|30|Home-relative Chrome user-data directory path.|REQ-169|
|`print_help`|fn|pub|33-51|Print command-specific help text.|PRJ-002, REQ-169|
|`run`|fn|pub|52-86|Spawn the detached Chrome remote-debugging instance.|REQ-169, REQ-170, CTN-003, REQ-056|

## `src/shell_scripts/commands/claude.py` (Python, 49L, 4 symbols)
> Imports: `shell_scripts.commands._yolo_common import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`DESCRIPTION`|var|pub|18|One-line command description for dispatcher help surfaces.||
|`SPEC`|var|pub|22|Declarative YOLO CLI record bound to the `claude` command token.|DES-030, REQ-017|
|`print_help`|fn|pub|25-37|Print command-specific help for `claude`.|DES-008, REQ-086, REQ-092|
|`run`|fn|pub|38-49|Launch Claude CLI in YOLO mode after executable validation.|REQ-017, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/clean.py` (Python, 97L, 5 symbols)
> Imports: `os`, `shutil`, `pathlib import Path`, `shell_scripts.utils import print_error, require_project_root`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|7|||
|`DESCRIPTION`|var|pub|8|||
|`CACHE_DIRS`|var|pub|10|||
|`print_help`|fn|pub|24-32|||
|`run`|fn|pub|33-97|||

## `src/shell_scripts/commands/codex.py` (Python, 49L, 4 symbols)
> Imports: `shell_scripts.commands._yolo_common import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`DESCRIPTION`|var|pub|19|One-line command description for dispatcher help surfaces.||
|`SPEC`|var|pub|23|Declarative YOLO CLI record bound to the `codex` command token.|DES-030, REQ-014|
|`print_help`|fn|pub|26-38|Print command-specific help for `codex`.|DES-008, REQ-086, REQ-092|
|`run`|fn|pub|39-49|Launch Codex CLI in YOLO mode after executable validation.|REQ-014, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/copilot.py` (Python, 50L, 4 symbols)
> Imports: `shell_scripts.commands._yolo_common import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`DESCRIPTION`|var|pub|19|One-line command description for dispatcher help surfaces.||
|`SPEC`|var|pub|23|Declarative YOLO CLI record bound to the `copilot` command token.|DES-030, REQ-015, REQ-093|
|`print_help`|fn|pub|26-39|Print command-specific help for `copilot`.|DES-008, REQ-086, REQ-092, REQ-093|
|`run`|fn|pub|40-50|Launch Copilot CLI in YOLO mode after executable validation.|REQ-015, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/dicom2jpg.py` (Python, 97L, 7 symbols)
> Imports: `os`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|14|||
|`DESCRIPTION`|var|pub|15|||
|`JAVA_WRAPPERS`|var|pub|17|||
|`print_help`|fn|pub|20-28|||
|`_find_java`|fn|priv|29-35|||
|`_find_jars`|fn|priv|36-47|||
|`run`|fn|pub|48-97|Run PixelMed converter after executable validation.|REQ-026, REQ-055, REQ-056|

## `src/shell_scripts/commands/dicomviewer.py` (Python, 82L, 7 symbols)
> Imports: `os`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|14|||
|`DESCRIPTION`|var|pub|15|||
|`JAVA_WRAPPERS`|var|pub|17|||
|`print_help`|fn|pub|20-27|||
|`_find_java`|fn|priv|28-34|||
|`_find_jars`|fn|priv|35-46|||
|`run`|fn|pub|47-82|Run PixelMed DICOM viewer after executable validation.|REQ-025, REQ-055, REQ-056|

## `src/shell_scripts/commands/diff_cmd.py` (Python, 49L, 4 symbols)
> Imports: `sys`, `shell_scripts.commands._dc_common import dispatch`, `shell_scripts.config import get_dispatch_profile`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|13|||
|`DESCRIPTION`|var|pub|14|||
|`print_help`|fn|pub|17-33|Render command help for `diff`.|DES-008|
|`run`|fn|pub|34-49|Execute MIME-routed diff dispatch.|REQ-023, REQ-024|

## `src/shell_scripts/commands/doxygen_cmd.py` (Python, 159L, 7 symbols)
> Imports: `os`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `tempfile`, `xml.etree.ElementTree as ET  # nosec B405 # parses local ...`, `pathlib import Path`, `shell_scripts.utils import print_error, require_commands,...`, `shell_scripts.utils import command_exists`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|10|||
|`DESCRIPTION`|var|pub|11|||
|`print_help`|fn|pub|14-23|||
|`_supports_generate_markdown`|fn|priv|24-38|||
|`_write_doxyfile`|fn|priv|39-40|||
|`_generate_markdown_fallback`|fn|priv|76-98|||
|`run`|fn|pub|99-159|||

## `src/shell_scripts/commands/edit_cmd.py` (Python, 49L, 4 symbols)
> Imports: `sys`, `shell_scripts.commands._dc_common import dispatch`, `shell_scripts.config import get_dispatch_profile`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|13|||
|`DESCRIPTION`|var|pub|14|||
|`print_help`|fn|pub|17-33|Render command help for `edit`.|DES-008|
|`run`|fn|pub|34-49|Execute MIME-routed edit dispatch.|REQ-023, REQ-024|

## `src/shell_scripts/commands/meld_highlight_theme.py` (Python, 388L, 15 symbols)
> Imports: `argparse`, `copy`, `importlib`, `os`, `re`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `tempfile`, `xml.etree.ElementTree as ET  # nosec B405 # parses local ...`, `datetime import datetime`, `pathlib import Path`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|24|||
|`DESCRIPTION`|var|pub|25|||
|`TARGET_SUBDIRS`|var|pub|32|Home-relative style-directory suffixes receiving generated schemes.|REQ-166|
|`SOURCE_SYSTEM_SUBDIRS`|var|pub|48|Absolute system style directories scanned for candidate schemes.|REQ-157|
|`TARGET_DIRS`|var|pub|61|Resolved writable style directories under the user home.|REQ-166|
|`SOURCE_DIRS`|var|pub|69|Resolved scheme discovery directories (system first, user last).|REQ-157|
|`RED_BG`|var|pub|75|Background color applied to the injected `meld:inline` style.|REQ-160|
|`WHITE_FG`|var|pub|81|Foreground color applied to the injected `meld:inline` style.|REQ-160|
|`_build_parser`|fn|priv|103-130|ASCII scheme-id validation pattern `[\w.-]+` with full match semantics.|REQ-157, REQ-156|
|`all_schemes`|fn|pub|131-161|Discover candidate style schemes across all source directories.|REQ-157|
|`setting`|fn|pub|162-182|Read one GNOME `gsettings` value.|REQ-163|
|`using_dark_theme`|fn|pub|183-221|Auto-detect whether the desktop currently uses a dark theme.|REQ-163|
|`build_xml`|fn|pub|222-285|Build the serialized `<id>-highlight` XML payload for one scheme.|REQ-159, REQ-160, REQ-161, REQ-162, REQ-165|
|`print_help`|fn|pub|286-308|Print command-specific help text.|PRJ-002, REQ-156|
|`run`|fn|pub|309-388|Execute the highlight-theme generation pipeline.|REQ-156, REQ-157, REQ-158, REQ-159, REQ-160, REQ-161, REQ-162, REQ-163, REQ-164, REQ-165, REQ-166, REQ-167, REQ-168|

## `src/shell_scripts/commands/net_cmd.py` (Python, 277L, 20 symbols)
> Imports: `re`, `subprocess  # nosec B404 # intentional subprocess delegation`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|15|||
|`DESCRIPTION`|var|pub|16|||
|`GREEN`|var|pub|22|ANSI bright-green SGR prefix for status box borders.|REQ-171|
|`BLUE`|var|pub|28|ANSI bright-blue SGR prefix for the DNS section box.|REQ-171|
|`MAGENTA`|var|pub|34|ANSI bright-magenta SGR prefix for the routing section box.|REQ-171|
|`LIGHT_GRAY`|var|pub|40|ANSI light-gray SGR prefix for the journal section box.|REQ-171|
|`WHITE`|var|pub|46|ANSI bright-white SGR prefix for box titles and usage header.|REQ-171|
|`RESET`|var|pub|52|ANSI SGR reset suffix restoring default attributes.|REQ-171|
|`RED`|var|pub|58|ANSI bright-red SGR prefix for error lines.|REQ-173|
|`YELLOW`|var|pub|64|ANSI bright-yellow SGR prefix for deactivation notice lines.|REQ-172|
|`BOX_WIDTH`|var|pub|71|Fixed inner width in dash glyphs for every section box.|REQ-171|
|`JOURNAL_TAIL_LINES`|var|pub|77|Number of trailing journal lines printed by the status report.|REQ-171|
|`VLAN_ADDRESS_AFTER_LINES`|var|pub|83|Context lines printed after each matching VLAN address line.|REQ-172|
|`print_box`|fn|pub|86-110|Print one centered-title ASCII box header.|REQ-171|
|`cmd_status`|fn|pub|111-152|Print the full network status report.|REQ-171, REQ-056|
|`_print_vlan_addresses`|fn|priv|153-174||REQ-172|
|`cmd_vlan`|fn|pub|175-216|Activate or deactivate one VLAN connection.|REQ-172, REQ-173|
|`print_usage`|fn|pub|217-231|Print the English command usage block.|REQ-173|
|`print_help`|fn|pub|232-251|Print command-specific help text.|PRJ-002, REQ-171|
|`run`|fn|pub|252-277|Route `net` subcommands.|REQ-171, REQ-172, REQ-173|

## `src/shell_scripts/commands/npm_bootstrap_trust.py` (Python, 377L, 19 symbols)
> Imports: `argparse`, `re`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `sys`, `tempfile`, `pathlib import Path`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|22|||
|`DESCRIPTION`|var|pub|23|||
|`REGISTRY`|var|pub|30|Canonical npm registry URL used by every npm invocation.|REQ-177|
|`MIN_NODE_VERSION`|var|pub|36|Minimum supported Node.js version tuple `(22, 14, 0)`.|REQ-176|
|`MIN_NPM_VERSION`|var|pub|42|Minimum supported npm version tuple `(11, 15, 0)`.|REQ-176|
|`NPM_NAME_PATTERN`|var|pub|50|Conservative npm-name validation patterns.|REQ-175|
|`GITHUB_REPO_PATTERN`|var|pub|60|Anchored `owner/repo` validation regex `^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+$`.|REQ-175|
|`WORKFLOW_FILE_PATTERN`|var|pub|67|Anchored bare workflow-filename regex `^[A-Za-z0-9][A-Za-z0-9._-]*\.(yml\|yaml)$`.|REQ-175|
|`VERSION_PATTERN`|var|pub|74|Anchored strict `X.Y.Z` semantic-version regex.|REQ-176|
|`_UsageParser`|class|priv|77-100|`argparse` parser variant preserving the legacy exit code.|REQ-174|
|`_UsageParser.error`|fn|pub|86-100|Terminate argument parsing with the legacy failure contract.|REQ-174|
|`_build_parser`|fn|priv|101-127|Build the `npm-bootstrap-trust` argument parser.|REQ-174|
|`_die`|fn|priv|128-142|Print an error line and terminate with exit code `1`.|REQ-174, REQ-175, REQ-176, REQ-177, REQ-178, REQ-179, REQ-180|
|`_validate_inputs`|fn|priv|143-171|Validate the conservative package, repository, and workflow tokens.|REQ-175|
|`_parse_version`|fn|priv|172-187|Parse one strict `X.Y.Z` version string.|REQ-176|
|`_require_toolchain`|fn|priv|188-219|Validate Node.js and npm presence plus minimum versions.|REQ-176, CTN-003, REQ-056|
|`_write_placeholder_package`|fn|priv|220-254|Write the placeholder `package.json` and `index.js` files.|REQ-179|
|`print_help`|fn|pub|255-275|Print command-specific help text.|PRJ-002, REQ-174|
|`run`|fn|pub|276-377|Execute the five-phase npm bootstrap and trust pipeline.|REQ-174, REQ-175, REQ-176, REQ-177, REQ-178, REQ-179, REQ-180, REQ-181|

## `src/shell_scripts/commands/opencode.py` (Python, 48L, 4 symbols)
> Imports: `shell_scripts.commands._yolo_common import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`DESCRIPTION`|var|pub|18|One-line command description for dispatcher help surfaces.||
|`SPEC`|var|pub|22|Declarative YOLO CLI record bound to the `opencode` command token.|DES-030, REQ-018|
|`print_help`|fn|pub|25-37|Print command-specific help for `opencode`.|DES-008, REQ-086, REQ-092|
|`run`|fn|pub|38-48|Launch OpenCode CLI in auto-approval mode after validation.|REQ-018, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/pdf_crop.py` (Python, 522L, 27 symbols)
> Imports: `os`, `re`, `subprocess  # nosec B404 # intentional subprocess delegation`, `sys`, `time`, `typing import NoReturn`, `shell_scripts.utils import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|22|||
|`DESCRIPTION`|var|pub|23|||
|`LABEL_WIDTH`|var|pub|25|||
|`TERM_COLS`|var|pub|26|||
|`_init_ui`|fn|priv|29-37|||
|`TERM_COLS`|var|pub|32|||
|`TERM_COLS`|var|pub|34|||
|`TERM_COLS`|var|pub|35|||
|`_use_unicode`|fn|priv|38-44|||
|`_icons`|fn|priv|45-64|||
|`print_help`|fn|pub|65-77|||
|`_fmt`|fn|priv|78-81|||
|`_fmt_quad`|fn|priv|82-85|||
|`_fmt_size`|fn|priv|86-89|||
|`_fmt_bbox_line`|fn|priv|90-93|||
|`_hr`|fn|priv|94-98|||
|`_section`|fn|priv|99-105|||
|`_kv`|fn|priv|106-114|||
|`_die`|fn|priv|115-119|||
|`_warn`|fn|priv|120-124|||
|`_parse_page_range`|fn|priv|125-164|||
|`_get_page_count`|fn|priv|165-172|||
|`_get_mediabox`|fn|priv|173-186|||
|`_compute_auto_bbox`|fn|priv|187-231|||
|`_render_progress`|fn|priv|232-271|||
|`_convert_pdf_with_progress`|fn|priv|272-314|||
|`run`|fn|pub|315-522|||

## `src/shell_scripts/commands/pdf_merge.py` (Python, 183L, 6 symbols)
> Imports: `os`, `subprocess  # nosec B404 # intentional subprocess delegation`, `tempfile`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|7|||
|`DESCRIPTION`|var|pub|8|||
|`print_help`|fn|pub|11-21|||
|`_parse_bookmarks`|fn|priv|22-42|||
|`_get_num_pages`|fn|priv|43-50|||
|`run`|fn|pub|51-183|||

## `src/shell_scripts/commands/pdf_split_by_format.py` (Python, 293L, 10 symbols)
> Imports: `errno`, `os`, `re`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `tempfile`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|10|||
|`DESCRIPTION`|var|pub|11|||
|`print_help`|fn|pub|14-23|||
|`_get_page_formats`|fn|priv|24-39|||
|`_get_total_pages`|fn|priv|40-53|||
|`_has_toc`|fn|priv|54-74|||
|`_extract_toc_for_range`|fn|priv|75-109|||
|`_promote_temp_output`|fn|priv|110-133|Promote one pdftk-produced temporary artifact onto the final output path.|REQ-031, REQ-032|
|`_apply_toc`|fn|priv|134-185|Reapply in-range TOC data to one generated chunk file.|REQ-032|
|`run`|fn|pub|186-293|||

## `src/shell_scripts/commands/pdf_split_by_toc.py` (Python, 243L, 9 symbols)
> Imports: `errno`, `os`, `re`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `tempfile`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|10|||
|`DESCRIPTION`|var|pub|11|||
|`print_help`|fn|pub|14-21|||
|`_parse_level1_toc`|fn|priv|22-40|||
|`_extract_toc_for_range`|fn|priv|41-73|||
|`_sanitize_title`|fn|priv|74-79|||
|`_promote_temp_output`|fn|priv|80-103|Promote one pdftk-produced temporary artifact onto the final output path.|REQ-031, REQ-032|
|`_apply_toc_to_file`|fn|priv|104-152|Reapply rebased TOC data to one generated chunk file.|REQ-031|
|`run`|fn|pub|153-243|||

## `src/shell_scripts/commands/pdf_tiler_090.py` (Python, 60L, 4 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `pathlib import Path`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|6|||
|`DESCRIPTION`|var|pub|7|||
|`print_help`|fn|pub|10-19|||
|`run`|fn|pub|20-60|Execute `pdf-tiler-090` command with blocking subprocess launch.|REQ-029, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/pdf_tiler_100.py` (Python, 60L, 4 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `pathlib import Path`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|6|||
|`DESCRIPTION`|var|pub|7|||
|`print_help`|fn|pub|10-19|||
|`run`|fn|pub|20-60|Execute `pdf-tiler-100` command with blocking subprocess launch.|REQ-029, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/pdf_toc_clean.py` (Python, 179L, 8 symbols)
> Imports: `os`, `subprocess  # nosec B404 # intentional subprocess delegation`, `tempfile`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|7|||
|`DESCRIPTION`|var|pub|8|||
|`print_help`|fn|pub|11-21|||
|`_filter_bookmarks`|fn|priv|22-47|||
|`_get_num_pages`|fn|priv|48-54|||
|`_has_out_of_range`|fn|priv|55-72|||
|`_clean_one`|fn|priv|73-165|||
|`run`|fn|pub|166-179|||

## `src/shell_scripts/commands/shellinit.py` (Python, 213L, 8 symbols)
> Imports: `os`, `re`, `stat`, `contextlib import ExitStack`, `importlib.resources import files`, `pathlib import Path`, `tempfile import TemporaryDirectory`, `shell_scripts import __version__`, `shell_scripts.utils import print_error, print_success, pr...`, `shell_scripts.version_check import _compare_versions`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`DESCRIPTION`|var|pub|23|Command description displayed in global CLI help.|PRJ-011|
|`print_help`|fn|pub|60-77|Package resource names and their corresponding home directory names.|DES-079, REQ-205, PRJ-011, REQ-208|
|`_read_version`|fn|priv|78-91|Parse a first-line release comment or return the migration label.|DES-080, REQ-205, REQ-207, REQ-209, REQ-210|
|`_local_version`|fn|priv|92-116|Inspect a local version without following a symbolic link.|REQ-205, REQ-206, REQ-207, REQ-210|
|`_is_on_path`|fn|priv|117-129|Test whether one directory is listed in a `PATH` search value.|REQ-213|
|`_print_activation_hint`|fn|priv|130-144|Print the activation hint and warn when the user bin directory is off `PATH`.|PRJ-012, REQ-212, REQ-213|
|`_install_dotfiles`|fn|priv|145-188|Validate the bundle, stage updates, and report completed operations.|DES-078, DES-080, REQ-205, REQ-206, REQ-207, REQ-209, REQ-210|
|`run`|fn|pub|189-213|Install selected dotfiles on an argumentless invocation or show help.|PRJ-011, REQ-205, REQ-207, REQ-208, REQ-210, REQ-212, REQ-213|

## `src/shell_scripts/commands/tests_cmd.py` (Python, 86L, 4 symbols)
> Imports: `os`, `subprocess  # nosec B404 # intentional subprocess delegation`, `sys`, `shell_scripts.utils import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|19|||
|`DESCRIPTION`|var|pub|20|||
|`print_help`|fn|pub|23-30|||
|`run`|fn|pub|31-86|Execute managed pytest workflow with executable pre-checks.|REQ-036, REQ-037, REQ-055, REQ-056|

## `src/shell_scripts/commands/ubuntu_dark_theme.py` (Python, 68L, 4 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `shell_scripts.utils import (`, `os`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|16|||
|`DESCRIPTION`|var|pub|17|||
|`print_help`|fn|pub|20-29|||
|`run`|fn|pub|30-68|Apply dark-theme settings with conditional executable checks.|REQ-022, REQ-055, REQ-056|

## `src/shell_scripts/commands/venv_cmd.py` (Python, 81L, 4 symbols)
> Imports: `os`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `sys`, `shell_scripts.utils import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|20|||
|`DESCRIPTION`|var|pub|21|||
|`print_help`|fn|pub|24-31|||
|`run`|fn|pub|32-81|Recreate virtual environment with executable pre-checks.|REQ-038, REQ-055, REQ-056|

## `src/shell_scripts/commands/vibe.py` (Python, 50L, 4 symbols)
> Imports: `shell_scripts.commands._yolo_common import (`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`DESCRIPTION`|var|pub|19|One-line command description for dispatcher help surfaces.||
|`SPEC`|var|pub|23|Declarative YOLO CLI record bound to the `vibe` command token.|DES-030, REQ-211|
|`print_help`|fn|pub|26-38|Print command-specific help for `vibe`.|DES-008, REQ-086, REQ-092|
|`run`|fn|pub|39-50|Launch Mistral Vibe CLI in YOLO mode after executable validation.|REQ-211, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/video2h264.py` (Python, 88L, 4 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `pathlib import Path`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|17|CLI program identifier used in usage text.|DES-008|
|`DESCRIPTION`|var|pub|21|Command description exposed in global help index.|PRJ-002, DES-008, REQ-057|
|`print_help`|fn|pub|24-42|Print command usage for `video2h264`.|DES-008, REQ-057|
|`run`|fn|pub|43-88|Execute H.264 transcode command with fixed FFmpeg parameters.|REQ-057, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/video2h265.py` (Python, 86L, 4 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `pathlib import Path`, `shell_scripts.utils import print_error, require_commands`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|17|CLI program identifier used in usage text.|DES-008|
|`DESCRIPTION`|var|pub|21|Command description exposed in global help index.|PRJ-002, DES-008, REQ-058|
|`print_help`|fn|pub|24-42|Print command usage for `video2h265`.|DES-008, REQ-058|
|`run`|fn|pub|43-86|Execute H.265 transcode command with fixed FFmpeg parameters.|REQ-058, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/view_cmd.py` (Python, 49L, 4 symbols)
> Imports: `sys`, `shell_scripts.commands._dc_common import dispatch`, `shell_scripts.config import get_dispatch_profile`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|13|||
|`DESCRIPTION`|var|pub|14|||
|`print_help`|fn|pub|17-33|Render command help for `view`.|DES-008|
|`run`|fn|pub|34-49|Execute MIME-routed view dispatch.|REQ-023, REQ-024|

## `src/shell_scripts/commands/vscode_cmd.py` (Python, 38L, 4 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `shell_scripts.utils import require_commands, require_proj...`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|12|||
|`DESCRIPTION`|var|pub|13|||
|`print_help`|fn|pub|16-23|||
|`run`|fn|pub|24-38|Launch VS Code after executable validation.|REQ-020, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/commands/vsinsider_cmd.py` (Python, 38L, 4 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `shell_scripts.utils import require_commands, require_proj...`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|12|||
|`DESCRIPTION`|var|pub|13|||
|`print_help`|fn|pub|16-23|||
|`run`|fn|pub|24-38|Launch VS Code Insiders after executable validation.|REQ-020, REQ-055, REQ-056, REQ-064|

## `src/shell_scripts/config.py` (Python, 262L, 9 symbols)
> Imports: `__future__ import annotations`, `copy`, `json`, `pathlib import Path`, `typing import Any`, `shell_scripts.utils import print_warn`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`get_config_path`|fn|pub|78-89|In-memory runtime configuration snapshot.|DES-011, REQ-045, DES-012, REQ-046|
|`get_default_runtime_config`|fn|pub|90-101|Return deep-copied default configuration payload.|DES-011, DES-012|
|`_deep_merge_dict`|fn|priv|102-121|Recursively merge nested mapping values.|DES-011, REQ-045|
|`_normalize_command_vector`|fn|priv|122-138|Validate and normalize an executable argv vector.|DES-011, REQ-045|
|`_normalize_categories`|fn|priv|139-161|Validate category-to-command mapping payload.|DES-011, REQ-024, REQ-045|
|`load_runtime_config`|fn|pub|162-201|Load runtime configuration file and merge into defaults.|DES-011, REQ-045|
|`get_management_command`|fn|pub|202-218|Resolve management command string with safe default fallback.|REQ-004, REQ-005, REQ-045|
|`get_dispatch_profile`|fn|pub|219-244|Resolve dispatch profile for diff/edit/view command wrappers.|DES-007, REQ-024, REQ-045|
|`write_default_runtime_config`|fn|pub|245-262|Write default runtime configuration file to disk.|DES-012, REQ-046|

## `src/shell_scripts/config_cli.py` (Python, 2321L, 65 symbols)
> Imports: `__future__ import annotations`, `json`, `math`, `os`, `re`, `tempfile`, `dataclasses import dataclass`, `pathlib import Path`, `typing import Any`, `shell_scripts.config import (`, `shell_scripts.utils import print_error, print_info, print...`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|48|CLI program token used in inline usage help output.||
|`ROOT_LABEL`|var|pub|54|Visual-only root label rendered by `--print` and `--info` trees.||
|`NAME_COLUMN_WIDTH`|var|pub|60|Fixed option-name column width for tree rendering.||
|`VALUE_COLUMN_WIDTH`|var|pub|66|Minimum value column width before default/custom indicators.||
|`PATH_SEPARATOR`|var|pub|70|Hierarchical path separator accepted by the configuration commands.||
|`APPEND_TOKENS`|var|pub|74|Reserved array path tokens that append one validated item.||
|`INSERT_TOKEN`|var|pub|78|Reserved array path token introducing an insert index.||
|`INDEX_TOKEN_RE`|var|pub|82|Pattern matching one optional-sign decimal integer path token.||
|`SCALAR_KINDS`|var|pub|86|Schema kinds whose JSON value is a scalar.||
|`ChoiceSpec`|class|pub|94-106|One allowed value of a selection-type option.|REQ-097, REQ-108|
|`FieldSpec`|class|pub|108-124|One declared field of an object-row item schema.|REQ-120, REQ-127, REQ-130|
|`OptionSpec`|class|pub|126-147|Declarative metadata of one configurable leaf option.|DES-032, DES-036, DES-038, REQ-096, REQ-097, REQ-098, REQ-101, REQ-102, REQ-107, REQ-110, REQ-118, REQ-119, REQ-120|
|`GroupSpec`|class|pub|149-160|Declarative metadata of one configuration subtree group.|DES-032, REQ-095, REQ-107, REQ-117|
|`TargetSpec`|class|pub|162-181|One resolved CLI path target.|DES-038, REQ-122, REQ-124, REQ-125, REQ-126, REQ-127|
|`_split_path`|fn|priv|324-342|Declarative configuration schema registry.|DES-032, DES-033, DES-034, REQ-099, REQ-109|
|`_walk_schema`|fn|priv|343-372|Walk the schema registry along a path prefix.|DES-038|
|`_find_schema_node`|fn|priv|373-389|Resolve one full path against the schema registry.|DES-032, REQ-100|
|`_is_index_token`|fn|priv|390-403|Test whether one path token is a decimal integer index.|DES-038, REQ-122|
|`_resolve_target`|fn|priv|404-495|Resolve one CLI path into a typed operation target.|DES-038, REQ-122, REQ-123, REQ-124, REQ-125, REQ-126, REQ-127, REQ-128|
|`_resolve_value`|fn|priv|496-514|Navigate a nested mapping by path segments.|REQ-099|
|`_set_nested`|fn|priv|515-536|Write one value into a nested mapping by path segments.|REQ-101, REQ-103, DES-039|
|`_pop_nested`|fn|priv|537-558|Remove one key from a nested mapping by path segments.|REQ-105, REQ-106|
|`_iter_schema_leaf_paths`|fn|priv|559-561|||
|`_iter_default_leaf_paths`|fn|priv|581-583||DES-034|
|`find_schema_mismatches`|fn|pub|604-634|Verify schema registry parity with configuration defaults.|DES-034, DES-033|
|`_fail_on_schema_mismatch`|fn|priv|640-658|Import-time snapshot of schema/defaults divergence descriptions.|DES-034|
|`_render_box_table`|fn|priv|659-660|||
|`_row`|fn|priv|682-693|Render one padded table row line.|REQ-097, REQ-108, REQ-118, REQ-119, REQ-120, DES-071, DES-072, DES-073|
|`_render_json`|fn|priv|703-715|Render one configuration value as compact JSON.|REQ-096, REQ-099|
|`_render_default_value`|fn|priv|716-730|Resolve one schema default value by path segments.|REQ-096|
|`_render_indicator`|fn|priv|731-749|Render the default or custom indicator for one leaf value.|REQ-096|
|`_render_print_leaf`|fn|priv|750-758|||
|`_render_print_children`|fn|priv|858-863||REQ-096, REQ-097, REQ-115, REQ-118, REQ-119, REQ-120, REQ-121, REQ-133|
|`_plain_kind_label`|fn|priv|909-928|Render one capitalized schema kind label.|REQ-095, REQ-096, REQ-097, REQ-098, REQ-115, REQ-117, REQ-118, REQ-119, REQ-120, REQ-121, REQ-133, REQ-107|
|`_render_kind_label`|fn|priv|929-964|Render the composite `--info` type label of one option.|REQ-107, REQ-112, REQ-113|
|`_first_default_collection_sample`|fn|priv|965-988|Derive one concrete copy-pasteable collection sample.|REQ-110, REQ-113, REQ-133|
|`_render_info_leaf`|fn|priv|989-996|||
|`_render_object_row_template`|fn|priv|1129-1151|Build one ready-to-use JSON row template for an object array.|REQ-107, REQ-108, REQ-110, REQ-111, REQ-112, REQ-113, REQ-117, REQ-133|
|`_render_info_children`|fn|priv|1152-1156|||
|`_atomic_write_text`|fn|priv|1191-1230|Write one text file atomically via a same-directory temporary.|REQ-107, REQ-108, REQ-110, REQ-111, REQ-112, REQ-113, REQ-117, REQ-133, DES-037, REQ-103, REQ-105|
|`_render_default_config_text`|fn|priv|1231-1248|Render the system default configuration file content.|REQ-116|
|`_ensure_bootstrap`|fn|priv|1249-1272|Initialize the configuration file with defaults when missing.|REQ-116|
|`_load_overrides`|fn|priv|1273-1298|Load on-disk configuration overrides.|REQ-101, REQ-103, REQ-105|
|`_write_overrides`|fn|priv|1299-1317|Persist configuration overrides to the canonical config file.|DES-037, REQ-103, REQ-105|
|`_validate_scalar_kind`|fn|priv|1318-1361|Validate one already-typed scalar against a schema kind.|REQ-101, REQ-102|
|`_validate_array_payload`|fn|priv|1362-1386|Validate one decoded array payload against its item schema.|REQ-102, REQ-124, REQ-128|
|`_validate_object_row`|fn|priv|1387-1416|Validate one object-array row against its declared fields.|REQ-102, REQ-124, REQ-128|
|`_validate_map_payload`|fn|priv|1417-1443|Validate one decoded map payload against its value kind.|REQ-102, REQ-127, REQ-128|
|`_validate_string_vector`|fn|priv|1444-1461|Validate one vector of non-empty strings.|REQ-102, REQ-127|
|`_coerce_token`|fn|priv|1462-1520|Coerce one raw CLI token into a strict schema-typed value. @detailss Maps `boolean` tokens to JSON booleans, `integer` tokens to JSON num...|REQ-101, REQ-102|
|`_coerce_value`|fn|priv|1521-1534|Coerce one raw CLI token by the option schema kind.|REQ-101, REQ-102|
|`_ensure_choice_allowed`|fn|priv|1535-1559|Validate one value against declared selection choices.|REQ-102|
|`_index_out_of_bounds_message`|fn|priv|1560-1561|||
|`_find_item_field`|fn|priv|1587-1603|Locate one declared item field by name.|REQ-122, REQ-126, REQ-131, REQ-127, REQ-130|
|`_coerce_array_item`|fn|priv|1604-1605|||
|`_overwrite_message_array`|fn|priv|1632-1651|Build the whole-array overwrite confirmation message.|REQ-124, REQ-125, REQ-126, REQ-128|
|`_append_message`|fn|priv|1652-1668|Build the append confirmation message with the assigned index.|REQ-124|
|`print_config_cli_help`|fn|pub|1669-1740|Print command-specific inline usage help.|REQ-109, DES-038|
|`_resolve_subtree_node`|fn|priv|1741-1742|||
|`do_print_raw`|fn|pub|1765-1792|Print the on-disk configuration file verbatim.|REQ-095, REQ-107, DES-032, DES-034, REQ-094, REQ-098, REQ-114, REQ-116, REQ-132|
|`do_print`|fn|pub|1793-1844|Render the effective configuration as an options tree.|DES-034, REQ-095, REQ-096, REQ-097, REQ-098, REQ-115, REQ-116, REQ-117, REQ-118, REQ-119, REQ-120, REQ-121, REQ-132, REQ-133|
|`do_info`|fn|pub|1845-1881|Render the configurable parameter hierarchy with descriptions.|DES-034, DES-036, REQ-107, REQ-108, REQ-110, REQ-111, REQ-112, REQ-113, REQ-116, REQ-117, REQ-132, REQ-133|
|`do_get`|fn|pub|1882-1975|Read one configuration value by hierarchical path.|DES-034, DES-038, REQ-098, REQ-099, REQ-100, REQ-109, REQ-116, REQ-122, REQ-123, REQ-131, REQ-132|
|`do_set`|fn|pub|1976-2174|Set one configuration value by hierarchical path.|DES-034, DES-037, DES-038, DES-039, REQ-101, REQ-102, REQ-103, REQ-104, REQ-109, REQ-116, REQ-124, REQ-125, REQ-126, REQ-127, REQ-128, REQ-131, REQ-132|
|`do_unset`|fn|pub|2175-2305|Remove one configuration override by hierarchical path.|DES-034, DES-037, DES-038, DES-039, REQ-105, REQ-106, REQ-109, REQ-116, REQ-129, REQ-130, REQ-131, REQ-132|

## `src/shell_scripts/core.py` (Python, 407L, 10 symbols)
> Imports: `subprocess  # nosec B404 # intentional subprocess delegation`, `sys`, `shell_scripts import __version__`, `shell_scripts.commands import get_command`, `shell_scripts.config import (`, `shell_scripts.utils import (`, `shell_scripts.version_check import (`, `shell_scripts import config_cli`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|39|||
|`HELP_COMMAND_COLUMN_WIDTH`|var|pub|45|Fixed command-name column width for grouped help rendering.|REQ-066|
|`FORCED_REINSTALL_OPTIONS`|var|pub|53|Option suffix appended to upgrade commands when `--force` is active.|REQ-088, REQ-089|
|`HELP_SECTION_COMMANDS`|var|pub|63|Ordered command groups for global help rendering.|PRJ-011, DES-014, REQ-066, REQ-196, REQ-197|
|`print_help`|fn|pub|140-210|Print global or command-specific help text.|PRJ-002, DES-014, REQ-001, REQ-002, REQ-066, REQ-068, REQ-069, REQ-196, REQ-197|
|`_build_develop_upgrade_command`|fn|priv|211-226|Compose the develop upgrade command for one GitHub release tag.|REQ-076, DES-019|
|`do_upgrade`|fn|pub|227-266|Execute Linux-only upgrade command resolved from runtime config.|REQ-004, REQ-076, REQ-078, REQ-087, REQ-088, REQ-089, REQ-045, REQ-056|
|`do_uninstall`|fn|pub|267-289|Execute Linux-only uninstall command resolved from runtime config.|REQ-005, REQ-045, REQ-056|
|`do_write_config`|fn|pub|290-305|Persist default runtime configuration file to disk.|REQ-046|
|`main`|fn|pub|306-407|Entrypoint for shellscripts argument dispatch.|PRJ-001, REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-045, REQ-046, REQ-047, REQ-064, REQ-065, REQ-066, REQ-068, REQ-069, REQ-075, REQ-076, REQ-077, REQ-078, REQ-087, REQ-088, REQ-089, REQ-090, REQ-091, REQ-094, REQ-095, REQ-096, REQ-097, REQ-098, REQ-099, REQ-100, REQ-101, REQ-102, REQ-103, REQ-104, REQ-105, REQ-106, REQ-107, REQ-108, REQ-109, REQ-114, REQ-115, REQ-116, REQ-117, REQ-118, REQ-119, REQ-120, REQ-121, REQ-122, REQ-123, REQ-124, REQ-125, REQ-126, REQ-127, REQ-128, REQ-129, REQ-130, REQ-131, REQ-132, REQ-133|

## `src/shell_scripts/utils.py` (Python, 454L, 42 symbols)
> Imports: `os`, `shlex`, `shutil`, `subprocess  # nosec B404 # intentional subprocess delegation`, `sys`, `pathlib import Path`, `typing import overload`, `termios`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`RESET`|var|pub|22|||
|`BOLD`|var|pub|23|||
|`RED`|var|pub|24|||
|`GREEN`|var|pub|25|||
|`YELLOW`|var|pub|26|||
|`BLUE`|var|pub|27|||
|`MAGENTA`|var|pub|28|||
|`CYAN`|var|pub|29|||
|`WHITE`|var|pub|30|||
|`BRIGHT_RED`|var|pub|31|||
|`BRIGHT_GREEN`|var|pub|32|||
|`BRIGHT_YELLOW`|var|pub|33|||
|`BRIGHT_BLUE`|var|pub|34|||
|`BRIGHT_CYAN`|var|pub|35|||
|`BRIGHT_WHITE`|var|pub|36|||
|`color_enabled`|fn|pub|65-70|Escape-sequence payload that disables known xterm mouse-reporting modes.|REQ-064, REQ-065|
|`c`|fn|pub|71-76|||
|`print_info`|fn|pub|77-80|||
|`print_error`|fn|pub|81-84|||
|`print_warn`|fn|pub|85-88|||
|`print_success`|fn|pub|89-92|||
|`get_project_root`|fn|pub|93-105|||
|`require_project_root`|fn|pub|106-114|||
|`detect_runtime_os`|fn|pub|115-137|Detect and cache runtime operating-system token.|DES-002, REQ-047|
|`get_runtime_os`|fn|pub|138-151|Return cached runtime operating-system token.|DES-002, REQ-047|
|`is_windows`|fn|pub|152-162|Check whether runtime operating system is Windows.|REQ-047|
|`is_linux`|fn|pub|163-173|Check whether runtime operating system is Linux.|CTN-004, REQ-004, REQ-005, REQ-047|
|`_is_executable_file`|fn|priv|174-187|Validate executable-file capability for a filesystem path.|CTN-003, REQ-055|
|`_resolve_executable_file`|fn|priv|188-217|Resolve an executable filesystem path for the runtime OS.|CTN-003, REQ-055|
|`resolve_executable_command`|fn|pub|218-239|Resolve a runnable command token to an executable path.|CTN-003, REQ-055|
|`is_executable_command`|fn|pub|240-253|Determine whether an external command is executable on runtime OS.|CTN-003, REQ-055|
|`command_exists`|fn|pub|254-257|||
|`require_commands`|fn|pub|259-262|||
|`require_commands`|fn|pub|264-267|||
|`require_commands`|fn|pub|268-280|||
|`_is_shell_assignment_token`|fn|priv|281-296|Check whether a token is a shell variable assignment.|REQ-056|
|`extract_shell_executables`|fn|pub|297-340|Extract executable tokens from a shell command line.|REQ-056|
|`require_shell_command_executables`|fn|pub|341-357|Validate executable availability for a shell command line.|REQ-056|
|`_is_tty_stream`|fn|priv|358-377|Determine whether a stream is an attached TTY.|REQ-064|
|`capture_terminal_state`|fn|pub|378-402|Capture current stdin terminal attributes when available.|REQ-064|
|`reset_terminal_state`|fn|pub|403-452|Restore terminal raw/cbreak and mouse-tracking state.|REQ-064, REQ-065|
|`run_cmd`|fn|pub|453-454|||

## `src/shell_scripts/version_check.py` (Python, 352L, 31 symbols)
> Imports: `json`, `sys`, `time`, `urllib.error`, `urllib.request`, `datetime import UTC, datetime`, `pathlib import Path`, `typing import Any`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PROGRAM`|var|pub|21|||
|`OWNER`|var|pub|22|||
|`REPOSITORY`|var|pub|23|||
|`IDLE_DELAY`|var|pub|24|||
|`HTTP_ERROR_IDLE_DELAY`|var|pub|25|||
|`HTTP_TIMEOUT`|var|pub|26|||
|`GITHUB_API_URL`|var|pub|27|||
|`PYPI_API_URL`|var|pub|28|||
|`CACHE_DIR`|var|pub|29|||
|`IDLE_TIME_FILE`|var|pub|30|||
|`BRIGHT_GREEN`|var|pub|32|||
|`BRIGHT_RED`|var|pub|33|||
|`RESET`|var|pub|34|||
|`_read_idle_config`|fn|priv|37-55|Load cached cooldown metadata for the version check.|DES-003, REQ-059|
|`_write_idle_config`|fn|priv|56-85|Persist cooldown timestamps for the next version-check gate.|DES-003, DES-004, DES-005, REQ-061|
|`_is_forced_version_check`|fn|priv|86-98|Detect CLI flags that force the version-check HTTP request.|REQ-003, REQ-059|
|`_format_request_error`|fn|priv|99-121|Convert a request exception into terminal output detail text.|DES-005, DES-006, REQ-061|
|`_handle_request_error`|fn|priv|122-138|Persist cooldown metadata and print the request error line.|DES-003, DES-005, DES-006, REQ-061|
|`_should_check`|fn|priv|139-160|Evaluate whether the GitHub version-check request should run.|REQ-003, REQ-059|
|`_parse_version`|fn|priv|161-174|Convert a semantic-version string into an integer tuple.|PRJ-004|
|`_compare_versions`|fn|priv|175-192|Compare installed and latest semantic versions.|PRJ-004, REQ-060|
|`_fetch_json_payload`|fn|priv|193-194|||
|`fetch_pypi_latest_version`|fn|pub|218-238|Resolve the latest published version from the PyPI registry.|DES-018, DES-019, PRJ-004|
|`fetch_github_latest_release`|fn|pub|239-259|Resolve the latest GitHub release tag regardless of its branch.|DES-019, REQ-076|
|`BRIGHT_GREEN`|var|pub|260|||
|`BRIGHT_RED`|var|pub|261|||
|`RESET`|var|pub|262|||
|`REPORT_LABEL_WIDTH`|var|pub|269|Fixed label column width for aligned `--version` report lines.|REQ-091|
|`format_version_report_line`|fn|pub|272-286|Render one aligned `--version` report line.|REQ-075, REQ-091|
|`print_remote_latest_versions`|fn|pub|287-316|Print PyPI and GitHub latest-version report lines.|REQ-003, REQ-075, REQ-084, REQ-091, DES-020|
|`check_for_updates`|fn|pub|317-352|Execute the startup PyPI registry version check.|PRJ-004, DES-004, DES-005, DES-006, DES-018, REQ-003, REQ-059, REQ-060, REQ-061|

---

## Requirement Traceability Index

| Requirement | Implementing Symbols |
|---|---|
| `CTN-003` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#_require_toolchain (L280-312)`, `src/shell_scripts/commands/chrome_debug.py#run (L52-86)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_require_toolchain (L188-219)`, `src/shell_scripts/utils.py#_is_executable_file (L174-187)`, `src/shell_scripts/utils.py#_resolve_executable_file (L188-217)`, `src/shell_scripts/utils.py#resolve_executable_command (L218-239)`, `src/shell_scripts/utils.py#is_executable_command (L240-253)` |
| `CTN-004` | `src/shell_scripts/utils.py#is_linux (L163-173)` |
| `DES-001` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/__init__.py#get_all_commands (L71-85)` |
| `DES-002` | `src/shell_scripts/utils.py#detect_runtime_os (L115-137)`, `src/shell_scripts/utils.py#get_runtime_os (L138-151)` |
| `DES-003` | `src/shell_scripts/version_check.py#_read_idle_config (L37-55)`, `src/shell_scripts/version_check.py#_write_idle_config (L56-85)`, `src/shell_scripts/version_check.py#_handle_request_error (L122-138)` |
| `DES-004` | `src/shell_scripts/version_check.py#_write_idle_config (L56-85)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `DES-005` | `src/shell_scripts/version_check.py#_write_idle_config (L56-85)`, `src/shell_scripts/version_check.py#_format_request_error (L99-121)`, `src/shell_scripts/version_check.py#_handle_request_error (L122-138)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `DES-006` | `src/shell_scripts/version_check.py#_format_request_error (L99-121)`, `src/shell_scripts/version_check.py#_handle_request_error (L122-138)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `DES-007` | `src/shell_scripts/config.py#get_dispatch_profile (L219-244)` |
| `DES-008` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/__init__.py#get_all_commands (L71-85)`, `src/shell_scripts/commands/_yolo_common.py#print_yolo_help (L130-168)`, `src/shell_scripts/commands/agy.py#print_help (L25-37)`, `src/shell_scripts/commands/claude.py#print_help (L25-37)`, `src/shell_scripts/commands/codex.py#print_help (L26-38)`, `src/shell_scripts/commands/copilot.py#print_help (L26-39)`, `src/shell_scripts/commands/diff_cmd.py#print_help (L17-33)`, `src/shell_scripts/commands/edit_cmd.py#print_help (L17-33)`, `src/shell_scripts/commands/opencode.py#print_help (L25-37)`, `src/shell_scripts/commands/vibe.py#print_help (L26-38)`, `src/shell_scripts/commands/video2h264.py#PROGRAM (L17)`, `src/shell_scripts/commands/video2h264.py#DESCRIPTION (L21)`, `src/shell_scripts/commands/video2h264.py#print_help (L24-42)`, `src/shell_scripts/commands/video2h265.py#PROGRAM (L17)`, `src/shell_scripts/commands/video2h265.py#DESCRIPTION (L21)`, `src/shell_scripts/commands/video2h265.py#print_help (L24-42)`, `src/shell_scripts/commands/view_cmd.py#print_help (L17-33)` |
| `DES-011` | `src/shell_scripts/config.py#get_config_path (L78-89)`, `src/shell_scripts/config.py#get_default_runtime_config (L90-101)`, `src/shell_scripts/config.py#_deep_merge_dict (L102-121)`, `src/shell_scripts/config.py#_normalize_command_vector (L122-138)`, `src/shell_scripts/config.py#_normalize_categories (L139-161)`, `src/shell_scripts/config.py#load_runtime_config (L162-201)` |
| `DES-012` | `src/shell_scripts/config.py#get_config_path (L78-89)`, `src/shell_scripts/config.py#get_default_runtime_config (L90-101)`, `src/shell_scripts/config.py#write_default_runtime_config (L245-262)` |
| `DES-014` | `src/shell_scripts/core.py#HELP_SECTION_COMMANDS (L63)`, `src/shell_scripts/core.py#print_help (L140-210)` |
| `DES-018` | `src/shell_scripts/version_check.py#fetch_pypi_latest_version (L218-238)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `DES-019` | `src/shell_scripts/core.py#_build_develop_upgrade_command (L211-226)`, `src/shell_scripts/version_check.py#fetch_pypi_latest_version (L218-238)`, `src/shell_scripts/version_check.py#fetch_github_latest_release (L239-259)` |
| `DES-020` | `src/shell_scripts/version_check.py#print_remote_latest_versions (L287-316)` |
| `DES-030` | `src/shell_scripts/commands/_yolo_common.py#YoloCliSpec (L24-51)`, `src/shell_scripts/commands/_yolo_common.py#get_yolo_spec (L117-129)`, `src/shell_scripts/commands/agy.py#SPEC (L22)`, `src/shell_scripts/commands/claude.py#SPEC (L22)`, `src/shell_scripts/commands/codex.py#SPEC (L23)`, `src/shell_scripts/commands/copilot.py#SPEC (L23)`, `src/shell_scripts/commands/opencode.py#SPEC (L22)`, `src/shell_scripts/commands/vibe.py#SPEC (L23)` |
| `DES-032` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#GroupSpec (L149-160)`, `src/shell_scripts/config_cli.py#_split_path (L324-342)`, `src/shell_scripts/config_cli.py#_find_schema_node (L373-389)`, `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)` |
| `DES-033` | `src/shell_scripts/config_cli.py#_split_path (L324-342)`, `src/shell_scripts/config_cli.py#find_schema_mismatches (L604-634)` |
| `DES-034` | `src/shell_scripts/config_cli.py#_split_path (L324-342)`, `src/shell_scripts/config_cli.py#_iter_default_leaf_paths (L581-583)`, `src/shell_scripts/config_cli.py#find_schema_mismatches (L604-634)`, `src/shell_scripts/config_cli.py#_fail_on_schema_mismatch (L640-658)`, `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)` |
| `DES-036` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)` |
| `DES-037` | `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#_write_overrides (L1299-1317)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)` |
| `DES-038` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#TargetSpec (L162-181)`, `src/shell_scripts/config_cli.py#_walk_schema (L343-372)`, `src/shell_scripts/config_cli.py#_is_index_token (L390-403)`, `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#print_config_cli_help (L1669-1740)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)` |
| `DES-039` | `src/shell_scripts/config_cli.py#_set_nested (L515-536)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)` |
| `DES-069` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/__init__.py#get_all_commands (L71-85)` |
| `DES-071` | `src/shell_scripts/config_cli.py#_row (L682-693)` |
| `DES-072` | `src/shell_scripts/config_cli.py#_row (L682-693)` |
| `DES-073` | `src/shell_scripts/config_cli.py#_row (L682-693)` |
| `DES-078` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/shellinit.py#_install_dotfiles (L145-188)` |
| `DES-079` | `src/shell_scripts/commands/shellinit.py#print_help (L60-77)` |
| `DES-080` | `src/shell_scripts/commands/shellinit.py#_read_version (L78-91)`, `src/shell_scripts/commands/shellinit.py#_install_dotfiles (L145-188)` |
| `PRJ-001` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/core.py#main (L306-407)` |
| `PRJ-002` | `src/shell_scripts/commands/__init__.py#get_all_commands (L71-85)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#print_help (L603-623)`, `src/shell_scripts/commands/chrome_debug.py#print_help (L33-51)`, `src/shell_scripts/commands/meld_highlight_theme.py#print_help (L286-308)`, `src/shell_scripts/commands/net_cmd.py#print_help (L232-251)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#print_help (L255-275)`, `src/shell_scripts/commands/video2h264.py#DESCRIPTION (L21)`, `src/shell_scripts/commands/video2h265.py#DESCRIPTION (L21)`, `src/shell_scripts/core.py#print_help (L140-210)` |
| `PRJ-003` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)` |
| `PRJ-004` | `src/shell_scripts/version_check.py#_parse_version (L161-174)`, `src/shell_scripts/version_check.py#_compare_versions (L175-192)`, `src/shell_scripts/version_check.py#fetch_pypi_latest_version (L218-238)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `PRJ-011` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/shellinit.py#DESCRIPTION (L23)`, `src/shell_scripts/commands/shellinit.py#print_help (L60-77)`, `src/shell_scripts/commands/shellinit.py#run (L189-213)`, `src/shell_scripts/core.py#HELP_SECTION_COMMANDS (L63)` |
| `PRJ-012` | `src/shell_scripts/commands/shellinit.py#_print_activation_hint (L130-144)` |
| `REQ-001` | `src/shell_scripts/core.py#print_help (L140-210)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-002` | `src/shell_scripts/core.py#print_help (L140-210)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-003` | `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/version_check.py#_is_forced_version_check (L86-98)`, `src/shell_scripts/version_check.py#_should_check (L139-160)`, `src/shell_scripts/version_check.py#print_remote_latest_versions (L287-316)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `REQ-004` | `src/shell_scripts/config.py#get_management_command (L202-218)`, `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/utils.py#is_linux (L163-173)` |
| `REQ-005` | `src/shell_scripts/config.py#get_management_command (L202-218)`, `src/shell_scripts/core.py#do_uninstall (L267-289)`, `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/utils.py#is_linux (L163-173)` |
| `REQ-014` | `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/codex.py#SPEC (L23)`, `src/shell_scripts/commands/codex.py#run (L39-49)` |
| `REQ-015` | `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/copilot.py#SPEC (L23)`, `src/shell_scripts/commands/copilot.py#run (L40-50)` |
| `REQ-017` | `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/claude.py#SPEC (L22)`, `src/shell_scripts/commands/claude.py#run (L38-49)` |
| `REQ-018` | `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/opencode.py#SPEC (L22)`, `src/shell_scripts/commands/opencode.py#run (L38-48)` |
| `REQ-020` | `src/shell_scripts/commands/vscode_cmd.py#run (L24-38)`, `src/shell_scripts/commands/vsinsider_cmd.py#run (L24-38)` |
| `REQ-022` | `src/shell_scripts/commands/ubuntu_dark_theme.py#run (L30-68)` |
| `REQ-023` | `src/shell_scripts/commands/diff_cmd.py#run (L34-49)`, `src/shell_scripts/commands/edit_cmd.py#run (L34-49)`, `src/shell_scripts/commands/view_cmd.py#run (L34-49)` |
| `REQ-024` | `src/shell_scripts/commands/_dc_common.py#detect_mime (L33-59)`, `src/shell_scripts/commands/_dc_common.py#pick_cmd (L98-113)`, `src/shell_scripts/commands/_dc_common.py#dispatch (L114-137)`, `src/shell_scripts/commands/diff_cmd.py#run (L34-49)`, `src/shell_scripts/commands/edit_cmd.py#run (L34-49)`, `src/shell_scripts/commands/view_cmd.py#run (L34-49)`, `src/shell_scripts/config.py#_normalize_categories (L139-161)`, `src/shell_scripts/config.py#get_dispatch_profile (L219-244)` |
| `REQ-025` | `src/shell_scripts/commands/dicomviewer.py#run (L47-82)` |
| `REQ-026` | `src/shell_scripts/commands/dicom2jpg.py#run (L48-97)` |
| `REQ-029` | `src/shell_scripts/commands/pdf_tiler_090.py#run (L20-60)`, `src/shell_scripts/commands/pdf_tiler_100.py#run (L20-60)` |
| `REQ-031` | `src/shell_scripts/commands/pdf_split_by_format.py#_promote_temp_output (L110-133)`, `src/shell_scripts/commands/pdf_split_by_toc.py#_promote_temp_output (L80-103)`, `src/shell_scripts/commands/pdf_split_by_toc.py#_apply_toc_to_file (L104-152)` |
| `REQ-032` | `src/shell_scripts/commands/pdf_split_by_format.py#_promote_temp_output (L110-133)`, `src/shell_scripts/commands/pdf_split_by_format.py#_apply_toc (L134-185)`, `src/shell_scripts/commands/pdf_split_by_toc.py#_promote_temp_output (L80-103)` |
| `REQ-036` | `src/shell_scripts/commands/tests_cmd.py#run (L31-86)` |
| `REQ-037` | `src/shell_scripts/commands/tests_cmd.py#run (L31-86)` |
| `REQ-038` | `src/shell_scripts/commands/venv_cmd.py#run (L32-81)` |
| `REQ-045` | `src/shell_scripts/config.py#get_config_path (L78-89)`, `src/shell_scripts/config.py#_deep_merge_dict (L102-121)`, `src/shell_scripts/config.py#_normalize_command_vector (L122-138)`, `src/shell_scripts/config.py#_normalize_categories (L139-161)`, `src/shell_scripts/config.py#load_runtime_config (L162-201)`, `src/shell_scripts/config.py#get_management_command (L202-218)`, `src/shell_scripts/config.py#get_dispatch_profile (L219-244)`, `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#do_uninstall (L267-289)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-046` | `src/shell_scripts/config.py#get_config_path (L78-89)`, `src/shell_scripts/config.py#write_default_runtime_config (L245-262)`, `src/shell_scripts/core.py#do_write_config (L290-305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-047` | `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/utils.py#detect_runtime_os (L115-137)`, `src/shell_scripts/utils.py#get_runtime_os (L138-151)`, `src/shell_scripts/utils.py#is_windows (L152-162)`, `src/shell_scripts/utils.py#is_linux (L163-173)` |
| `REQ-055` | `src/shell_scripts/commands/_dc_common.py#pick_cmd (L98-113)`, `src/shell_scripts/commands/_dc_common.py#dispatch (L114-137)`, `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/agy.py#run (L38-49)`, `src/shell_scripts/commands/claude.py#run (L38-49)`, `src/shell_scripts/commands/codex.py#run (L39-49)`, `src/shell_scripts/commands/copilot.py#run (L40-50)`, `src/shell_scripts/commands/dicom2jpg.py#run (L48-97)`, `src/shell_scripts/commands/dicomviewer.py#run (L47-82)`, `src/shell_scripts/commands/opencode.py#run (L38-48)`, `src/shell_scripts/commands/pdf_tiler_090.py#run (L20-60)`, `src/shell_scripts/commands/pdf_tiler_100.py#run (L20-60)`, `src/shell_scripts/commands/tests_cmd.py#run (L31-86)`, `src/shell_scripts/commands/ubuntu_dark_theme.py#run (L30-68)`, `src/shell_scripts/commands/venv_cmd.py#run (L32-81)`, `src/shell_scripts/commands/vibe.py#run (L39-50)`, `src/shell_scripts/commands/video2h264.py#run (L43-88)`, `src/shell_scripts/commands/video2h265.py#run (L43-86)`, `src/shell_scripts/commands/vscode_cmd.py#run (L24-38)`, `src/shell_scripts/commands/vsinsider_cmd.py#run (L24-38)`, `src/shell_scripts/utils.py#_is_executable_file (L174-187)`, `src/shell_scripts/utils.py#_resolve_executable_file (L188-217)`, `src/shell_scripts/utils.py#resolve_executable_command (L218-239)`, `src/shell_scripts/utils.py#is_executable_command (L240-253)` |
| `REQ-056` | `src/shell_scripts/commands/_dc_common.py#detect_mime (L33-59)`, `src/shell_scripts/commands/_dc_common.py#dispatch (L114-137)`, `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/agy.py#run (L38-49)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_require_toolchain (L280-312)`, `src/shell_scripts/commands/chrome_debug.py#run (L52-86)`, `src/shell_scripts/commands/claude.py#run (L38-49)`, `src/shell_scripts/commands/codex.py#run (L39-49)`, `src/shell_scripts/commands/copilot.py#run (L40-50)`, `src/shell_scripts/commands/dicom2jpg.py#run (L48-97)`, `src/shell_scripts/commands/dicomviewer.py#run (L47-82)`, `src/shell_scripts/commands/net_cmd.py#cmd_status (L111-152)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_require_toolchain (L188-219)`, `src/shell_scripts/commands/opencode.py#run (L38-48)`, `src/shell_scripts/commands/pdf_tiler_090.py#run (L20-60)`, `src/shell_scripts/commands/pdf_tiler_100.py#run (L20-60)`, `src/shell_scripts/commands/tests_cmd.py#run (L31-86)`, `src/shell_scripts/commands/ubuntu_dark_theme.py#run (L30-68)`, `src/shell_scripts/commands/venv_cmd.py#run (L32-81)`, `src/shell_scripts/commands/vibe.py#run (L39-50)`, `src/shell_scripts/commands/video2h264.py#run (L43-88)`, `src/shell_scripts/commands/video2h265.py#run (L43-86)`, `src/shell_scripts/commands/vscode_cmd.py#run (L24-38)`, `src/shell_scripts/commands/vsinsider_cmd.py#run (L24-38)`, `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#do_uninstall (L267-289)`, `src/shell_scripts/utils.py#_is_shell_assignment_token (L281-296)`, `src/shell_scripts/utils.py#extract_shell_executables (L297-340)`, `src/shell_scripts/utils.py#require_shell_command_executables (L341-357)` |
| `REQ-057` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/__init__.py#get_all_commands (L71-85)`, `src/shell_scripts/commands/video2h264.py#DESCRIPTION (L21)`, `src/shell_scripts/commands/video2h264.py#print_help (L24-42)`, `src/shell_scripts/commands/video2h264.py#run (L43-88)` |
| `REQ-058` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/__init__.py#get_all_commands (L71-85)`, `src/shell_scripts/commands/video2h265.py#DESCRIPTION (L21)`, `src/shell_scripts/commands/video2h265.py#print_help (L24-42)`, `src/shell_scripts/commands/video2h265.py#run (L43-86)` |
| `REQ-059` | `src/shell_scripts/version_check.py#_read_idle_config (L37-55)`, `src/shell_scripts/version_check.py#_is_forced_version_check (L86-98)`, `src/shell_scripts/version_check.py#_should_check (L139-160)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `REQ-060` | `src/shell_scripts/version_check.py#_compare_versions (L175-192)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `REQ-061` | `src/shell_scripts/version_check.py#_write_idle_config (L56-85)`, `src/shell_scripts/version_check.py#_format_request_error (L99-121)`, `src/shell_scripts/version_check.py#_handle_request_error (L122-138)`, `src/shell_scripts/version_check.py#check_for_updates (L317-352)` |
| `REQ-064` | `src/shell_scripts/commands/_dc_common.py#dispatch (L114-137)`, `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/agy.py#run (L38-49)`, `src/shell_scripts/commands/claude.py#run (L38-49)`, `src/shell_scripts/commands/codex.py#run (L39-49)`, `src/shell_scripts/commands/copilot.py#run (L40-50)`, `src/shell_scripts/commands/opencode.py#run (L38-48)`, `src/shell_scripts/commands/pdf_tiler_090.py#run (L20-60)`, `src/shell_scripts/commands/pdf_tiler_100.py#run (L20-60)`, `src/shell_scripts/commands/vibe.py#run (L39-50)`, `src/shell_scripts/commands/video2h264.py#run (L43-88)`, `src/shell_scripts/commands/video2h265.py#run (L43-86)`, `src/shell_scripts/commands/vscode_cmd.py#run (L24-38)`, `src/shell_scripts/commands/vsinsider_cmd.py#run (L24-38)`, `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/utils.py#color_enabled (L65-70)`, `src/shell_scripts/utils.py#_is_tty_stream (L358-377)`, `src/shell_scripts/utils.py#capture_terminal_state (L378-402)`, `src/shell_scripts/utils.py#reset_terminal_state (L403-452)` |
| `REQ-065` | `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/utils.py#color_enabled (L65-70)`, `src/shell_scripts/utils.py#reset_terminal_state (L403-452)` |
| `REQ-066` | `src/shell_scripts/core.py#HELP_COMMAND_COLUMN_WIDTH (L45)`, `src/shell_scripts/core.py#HELP_SECTION_COMMANDS (L63)`, `src/shell_scripts/core.py#print_help (L140-210)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-068` | `src/shell_scripts/core.py#print_help (L140-210)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-069` | `src/shell_scripts/core.py#print_help (L140-210)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-075` | `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/version_check.py#format_version_report_line (L272-286)`, `src/shell_scripts/version_check.py#print_remote_latest_versions (L287-316)` |
| `REQ-076` | `src/shell_scripts/core.py#_build_develop_upgrade_command (L211-226)`, `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/version_check.py#fetch_github_latest_release (L239-259)` |
| `REQ-077` | `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-078` | `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-084` | `src/shell_scripts/version_check.py#print_remote_latest_versions (L287-316)` |
| `REQ-085` | `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/agy.py#SPEC (L22)`, `src/shell_scripts/commands/agy.py#run (L38-49)` |
| `REQ-086` | `src/shell_scripts/commands/_yolo_common.py#print_yolo_help (L130-168)`, `src/shell_scripts/commands/agy.py#print_help (L25-37)`, `src/shell_scripts/commands/claude.py#print_help (L25-37)`, `src/shell_scripts/commands/codex.py#print_help (L26-38)`, `src/shell_scripts/commands/copilot.py#print_help (L26-39)`, `src/shell_scripts/commands/opencode.py#print_help (L25-37)`, `src/shell_scripts/commands/vibe.py#print_help (L26-38)` |
| `REQ-087` | `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-088` | `src/shell_scripts/core.py#FORCED_REINSTALL_OPTIONS (L53)`, `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-089` | `src/shell_scripts/core.py#FORCED_REINSTALL_OPTIONS (L53)`, `src/shell_scripts/core.py#do_upgrade (L227-266)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-090` | `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-091` | `src/shell_scripts/core.py#main (L306-407)`, `src/shell_scripts/version_check.py#REPORT_LABEL_WIDTH (L269)`, `src/shell_scripts/version_check.py#format_version_report_line (L272-286)`, `src/shell_scripts/version_check.py#print_remote_latest_versions (L287-316)` |
| `REQ-092` | `src/shell_scripts/commands/_yolo_common.py#print_yolo_help (L130-168)`, `src/shell_scripts/commands/agy.py#print_help (L25-37)`, `src/shell_scripts/commands/claude.py#print_help (L25-37)`, `src/shell_scripts/commands/codex.py#print_help (L26-38)`, `src/shell_scripts/commands/copilot.py#print_help (L26-39)`, `src/shell_scripts/commands/opencode.py#print_help (L25-37)`, `src/shell_scripts/commands/vibe.py#print_help (L26-38)` |
| `REQ-093` | `src/shell_scripts/commands/_yolo_common.py#print_yolo_help (L130-168)`, `src/shell_scripts/commands/copilot.py#SPEC (L23)`, `src/shell_scripts/commands/copilot.py#print_help (L26-39)` |
| `REQ-094` | `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-095` | `src/shell_scripts/config_cli.py#GroupSpec (L149-160)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-096` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_render_json (L703-715)`, `src/shell_scripts/config_cli.py#_render_default_value (L716-730)`, `src/shell_scripts/config_cli.py#_render_indicator (L731-749)`, `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-097` | `src/shell_scripts/config_cli.py#ChoiceSpec (L94-106)`, `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_row (L682-693)`, `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-098` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-099` | `src/shell_scripts/config_cli.py#_split_path (L324-342)`, `src/shell_scripts/config_cli.py#_resolve_value (L496-514)`, `src/shell_scripts/config_cli.py#_render_json (L703-715)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-100` | `src/shell_scripts/config_cli.py#_find_schema_node (L373-389)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-101` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_set_nested (L515-536)`, `src/shell_scripts/config_cli.py#_load_overrides (L1273-1298)`, `src/shell_scripts/config_cli.py#_validate_scalar_kind (L1318-1361)`, `src/shell_scripts/config_cli.py#_coerce_token (L1462-1520)`, `src/shell_scripts/config_cli.py#_coerce_value (L1521-1534)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-102` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_validate_scalar_kind (L1318-1361)`, `src/shell_scripts/config_cli.py#_validate_array_payload (L1362-1386)`, `src/shell_scripts/config_cli.py#_validate_object_row (L1387-1416)`, `src/shell_scripts/config_cli.py#_validate_map_payload (L1417-1443)`, `src/shell_scripts/config_cli.py#_validate_string_vector (L1444-1461)`, `src/shell_scripts/config_cli.py#_coerce_token (L1462-1520)`, `src/shell_scripts/config_cli.py#_coerce_value (L1521-1534)`, `src/shell_scripts/config_cli.py#_ensure_choice_allowed (L1535-1559)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-103` | `src/shell_scripts/config_cli.py#_set_nested (L515-536)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#_load_overrides (L1273-1298)`, `src/shell_scripts/config_cli.py#_write_overrides (L1299-1317)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-104` | `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-105` | `src/shell_scripts/config_cli.py#_pop_nested (L537-558)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#_load_overrides (L1273-1298)`, `src/shell_scripts/config_cli.py#_write_overrides (L1299-1317)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-106` | `src/shell_scripts/config_cli.py#_pop_nested (L537-558)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-107` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#GroupSpec (L149-160)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#_render_kind_label (L929-964)`, `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-108` | `src/shell_scripts/config_cli.py#ChoiceSpec (L94-106)`, `src/shell_scripts/config_cli.py#_row (L682-693)`, `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-109` | `src/shell_scripts/config_cli.py#_split_path (L324-342)`, `src/shell_scripts/config_cli.py#print_config_cli_help (L1669-1740)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-110` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_first_default_collection_sample (L965-988)`, `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)` |
| `REQ-111` | `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)` |
| `REQ-112` | `src/shell_scripts/config_cli.py#_render_kind_label (L929-964)`, `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)` |
| `REQ-113` | `src/shell_scripts/config_cli.py#_render_kind_label (L929-964)`, `src/shell_scripts/config_cli.py#_first_default_collection_sample (L965-988)`, `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)` |
| `REQ-114` | `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-115` | `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-116` | `src/shell_scripts/config_cli.py#_render_default_config_text (L1231-1248)`, `src/shell_scripts/config_cli.py#_ensure_bootstrap (L1249-1272)`, `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-117` | `src/shell_scripts/config_cli.py#GroupSpec (L149-160)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-118` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_row (L682-693)`, `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-119` | `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_row (L682-693)`, `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-120` | `src/shell_scripts/config_cli.py#FieldSpec (L108-124)`, `src/shell_scripts/config_cli.py#OptionSpec (L126-147)`, `src/shell_scripts/config_cli.py#_row (L682-693)`, `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-121` | `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-122` | `src/shell_scripts/config_cli.py#TargetSpec (L162-181)`, `src/shell_scripts/config_cli.py#_is_index_token (L390-403)`, `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#_find_item_field (L1587-1603)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-123` | `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-124` | `src/shell_scripts/config_cli.py#TargetSpec (L162-181)`, `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#_validate_array_payload (L1362-1386)`, `src/shell_scripts/config_cli.py#_validate_object_row (L1387-1416)`, `src/shell_scripts/config_cli.py#_overwrite_message_array (L1632-1651)`, `src/shell_scripts/config_cli.py#_append_message (L1652-1668)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-125` | `src/shell_scripts/config_cli.py#TargetSpec (L162-181)`, `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#_overwrite_message_array (L1632-1651)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-126` | `src/shell_scripts/config_cli.py#TargetSpec (L162-181)`, `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#_find_item_field (L1587-1603)`, `src/shell_scripts/config_cli.py#_overwrite_message_array (L1632-1651)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-127` | `src/shell_scripts/config_cli.py#FieldSpec (L108-124)`, `src/shell_scripts/config_cli.py#TargetSpec (L162-181)`, `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#_validate_map_payload (L1417-1443)`, `src/shell_scripts/config_cli.py#_validate_string_vector (L1444-1461)`, `src/shell_scripts/config_cli.py#_find_item_field (L1587-1603)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-128` | `src/shell_scripts/config_cli.py#_resolve_target (L404-495)`, `src/shell_scripts/config_cli.py#_validate_array_payload (L1362-1386)`, `src/shell_scripts/config_cli.py#_validate_object_row (L1387-1416)`, `src/shell_scripts/config_cli.py#_validate_map_payload (L1417-1443)`, `src/shell_scripts/config_cli.py#_overwrite_message_array (L1632-1651)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-129` | `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-130` | `src/shell_scripts/config_cli.py#FieldSpec (L108-124)`, `src/shell_scripts/config_cli.py#_find_item_field (L1587-1603)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-131` | `src/shell_scripts/config_cli.py#_find_item_field (L1587-1603)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-132` | `src/shell_scripts/config_cli.py#do_print_raw (L1765-1792)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)`, `src/shell_scripts/config_cli.py#do_get (L1882-1975)`, `src/shell_scripts/config_cli.py#do_set (L1976-2174)`, `src/shell_scripts/config_cli.py#do_unset (L2175-2305)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-133` | `src/shell_scripts/config_cli.py#_render_print_children (L858-863)`, `src/shell_scripts/config_cli.py#_plain_kind_label (L909-928)`, `src/shell_scripts/config_cli.py#_first_default_collection_sample (L965-988)`, `src/shell_scripts/config_cli.py#_render_object_row_template (L1129-1151)`, `src/shell_scripts/config_cli.py#_atomic_write_text (L1191-1230)`, `src/shell_scripts/config_cli.py#do_print (L1793-1844)`, `src/shell_scripts/config_cli.py#do_info (L1845-1881)`, `src/shell_scripts/core.py#main (L306-407)` |
| `REQ-156` | `src/shell_scripts/commands/meld_highlight_theme.py#_build_parser (L103-130)`, `src/shell_scripts/commands/meld_highlight_theme.py#print_help (L286-308)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-157` | `src/shell_scripts/commands/meld_highlight_theme.py#SOURCE_SYSTEM_SUBDIRS (L48)`, `src/shell_scripts/commands/meld_highlight_theme.py#SOURCE_DIRS (L69)`, `src/shell_scripts/commands/meld_highlight_theme.py#_build_parser (L103-130)`, `src/shell_scripts/commands/meld_highlight_theme.py#all_schemes (L131-161)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-158` | `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-159` | `src/shell_scripts/commands/meld_highlight_theme.py#build_xml (L222-285)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-160` | `src/shell_scripts/commands/meld_highlight_theme.py#RED_BG (L75)`, `src/shell_scripts/commands/meld_highlight_theme.py#WHITE_FG (L81)`, `src/shell_scripts/commands/meld_highlight_theme.py#build_xml (L222-285)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-161` | `src/shell_scripts/commands/meld_highlight_theme.py#build_xml (L222-285)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-162` | `src/shell_scripts/commands/meld_highlight_theme.py#build_xml (L222-285)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-163` | `src/shell_scripts/commands/meld_highlight_theme.py#setting (L162-182)`, `src/shell_scripts/commands/meld_highlight_theme.py#using_dark_theme (L183-221)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-164` | `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-165` | `src/shell_scripts/commands/meld_highlight_theme.py#build_xml (L222-285)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-166` | `src/shell_scripts/commands/meld_highlight_theme.py#TARGET_SUBDIRS (L32)`, `src/shell_scripts/commands/meld_highlight_theme.py#TARGET_DIRS (L61)`, `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-167` | `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-168` | `src/shell_scripts/commands/meld_highlight_theme.py#run (L309-388)` |
| `REQ-169` | `src/shell_scripts/commands/chrome_debug.py#DEBUG_PORT (L23)`, `src/shell_scripts/commands/chrome_debug.py#USER_DATA_SUBDIR (L30)`, `src/shell_scripts/commands/chrome_debug.py#print_help (L33-51)`, `src/shell_scripts/commands/chrome_debug.py#run (L52-86)` |
| `REQ-170` | `src/shell_scripts/commands/chrome_debug.py#run (L52-86)` |
| `REQ-171` | `src/shell_scripts/commands/net_cmd.py#GREEN (L22)`, `src/shell_scripts/commands/net_cmd.py#BLUE (L28)`, `src/shell_scripts/commands/net_cmd.py#MAGENTA (L34)`, `src/shell_scripts/commands/net_cmd.py#LIGHT_GRAY (L40)`, `src/shell_scripts/commands/net_cmd.py#WHITE (L46)`, `src/shell_scripts/commands/net_cmd.py#RESET (L52)`, `src/shell_scripts/commands/net_cmd.py#BOX_WIDTH (L71)`, `src/shell_scripts/commands/net_cmd.py#JOURNAL_TAIL_LINES (L77)`, `src/shell_scripts/commands/net_cmd.py#print_box (L86-110)`, `src/shell_scripts/commands/net_cmd.py#cmd_status (L111-152)`, `src/shell_scripts/commands/net_cmd.py#print_help (L232-251)`, `src/shell_scripts/commands/net_cmd.py#run (L252-277)` |
| `REQ-172` | `src/shell_scripts/commands/net_cmd.py#YELLOW (L64)`, `src/shell_scripts/commands/net_cmd.py#VLAN_ADDRESS_AFTER_LINES (L83)`, `src/shell_scripts/commands/net_cmd.py#_print_vlan_addresses (L153-174)`, `src/shell_scripts/commands/net_cmd.py#cmd_vlan (L175-216)`, `src/shell_scripts/commands/net_cmd.py#run (L252-277)` |
| `REQ-173` | `src/shell_scripts/commands/net_cmd.py#RED (L58)`, `src/shell_scripts/commands/net_cmd.py#cmd_vlan (L175-216)`, `src/shell_scripts/commands/net_cmd.py#print_usage (L217-231)`, `src/shell_scripts/commands/net_cmd.py#run (L252-277)` |
| `REQ-174` | `src/shell_scripts/commands/npm_bootstrap_trust.py#_UsageParser (L77-100)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_UsageParser.error (L86-100)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_build_parser (L101-127)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_die (L128-142)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#print_help (L255-275)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-175` | `src/shell_scripts/commands/npm_bootstrap_trust.py#NPM_NAME_PATTERN (L50)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#GITHUB_REPO_PATTERN (L60)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#WORKFLOW_FILE_PATTERN (L67)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_die (L128-142)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_validate_inputs (L143-171)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-176` | `src/shell_scripts/commands/npm_bootstrap_trust.py#MIN_NODE_VERSION (L36)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#MIN_NPM_VERSION (L42)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#VERSION_PATTERN (L74)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_die (L128-142)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_parse_version (L172-187)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_require_toolchain (L188-219)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-177` | `src/shell_scripts/commands/npm_bootstrap_trust.py#REGISTRY (L30)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_die (L128-142)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-178` | `src/shell_scripts/commands/npm_bootstrap_trust.py#_die (L128-142)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-179` | `src/shell_scripts/commands/npm_bootstrap_trust.py#_die (L128-142)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#_write_placeholder_package (L220-254)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-180` | `src/shell_scripts/commands/npm_bootstrap_trust.py#_die (L128-142)`, `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-181` | `src/shell_scripts/commands/npm_bootstrap_trust.py#run (L276-377)` |
| `REQ-182` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#_UsageParser (L162-186)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_UsageParser.error (L172-186)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_build_parser (L187-215)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#print_help (L603-623)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-183` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#CRATE_NAME_PATTERN (L124)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#MAX_CRATE_NAME_LENGTH (L129)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_validate_inputs (L232-260)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-184` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#GITHUB_REPO_PATTERN (L136)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#WORKFLOW_FILE_PATTERN (L143)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_validate_inputs (L232-260)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-185` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#MIN_RUSTC_VERSION (L110)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#MIN_CARGO_VERSION (L117)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#VERSION_PATTERN (L150)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_parse_version (L261-279)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_require_toolchain (L280-312)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-186` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#TOKEN_ENV_VARIABLE (L56)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#TOKEN_CREDENTIALS_KEY (L63)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#TOKEN_TOML_FILE (L72)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#TOML_REGISTRY_TOKEN_PATH (L80)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#TOML_REGISTRIES_TOKEN_PATH (L88)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_resolve_registry_token (L313-335)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_read_toml_credentials_token (L336-362)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_read_legacy_json_token (L382-402)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-187` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#CRATES_API (L41)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#WEBSITE_ONLY_DETAIL (L96)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#WEBSITE_ONLY_AUTH_EVIDENCE (L104)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_http_request (L403-432)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_verify_crates_io_auth (L433-465)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_is_website_only_auth_probe (L466-487)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-188` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#CRATES_API (L41)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_http_request (L403-432)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_check_crate_availability (L488-515)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-189` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#PLACEHOLDER_LICENSE (L159)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_write_placeholder_crate (L516-554)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-190` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#PLACEHOLDER_LICENSE (L159)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_write_placeholder_crate (L516-554)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-191` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#CRATES_API (L41)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_http_request (L403-432)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_register_trusted_publisher (L555-602)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-192` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-193` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#WEBSITE_ONLY_AUTH_EVIDENCE (L104)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_die (L216-231)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#_verify_crates_io_auth (L433-465)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-194` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-195` | `src/shell_scripts/commands/cargo_bootstrap_trust.py#_register_trusted_publisher (L555-602)`, `src/shell_scripts/commands/cargo_bootstrap_trust.py#run (L624-701)` |
| `REQ-196` | `src/shell_scripts/core.py#HELP_SECTION_COMMANDS (L63)`, `src/shell_scripts/core.py#print_help (L140-210)` |
| `REQ-197` | `src/shell_scripts/core.py#HELP_SECTION_COMMANDS (L63)`, `src/shell_scripts/core.py#print_help (L140-210)` |
| `REQ-205` | `src/shell_scripts/commands/shellinit.py#print_help (L60-77)`, `src/shell_scripts/commands/shellinit.py#_read_version (L78-91)`, `src/shell_scripts/commands/shellinit.py#_local_version (L92-116)`, `src/shell_scripts/commands/shellinit.py#_install_dotfiles (L145-188)`, `src/shell_scripts/commands/shellinit.py#run (L189-213)` |
| `REQ-206` | `src/shell_scripts/commands/shellinit.py#_local_version (L92-116)`, `src/shell_scripts/commands/shellinit.py#_install_dotfiles (L145-188)` |
| `REQ-207` | `src/shell_scripts/commands/shellinit.py#_read_version (L78-91)`, `src/shell_scripts/commands/shellinit.py#_local_version (L92-116)`, `src/shell_scripts/commands/shellinit.py#_install_dotfiles (L145-188)`, `src/shell_scripts/commands/shellinit.py#run (L189-213)` |
| `REQ-208` | `src/shell_scripts/commands/shellinit.py#print_help (L60-77)`, `src/shell_scripts/commands/shellinit.py#run (L189-213)` |
| `REQ-209` | `src/shell_scripts/commands/shellinit.py#_read_version (L78-91)`, `src/shell_scripts/commands/shellinit.py#_install_dotfiles (L145-188)` |
| `REQ-210` | `src/shell_scripts/commands/shellinit.py#_read_version (L78-91)`, `src/shell_scripts/commands/shellinit.py#_local_version (L92-116)`, `src/shell_scripts/commands/shellinit.py#_install_dotfiles (L145-188)`, `src/shell_scripts/commands/shellinit.py#run (L189-213)` |
| `REQ-211` | `src/shell_scripts/commands/__init__.py#get_command (L55-70)`, `src/shell_scripts/commands/__init__.py#get_all_commands (L71-85)`, `src/shell_scripts/commands/_yolo_common.py#run_yolo_cli (L169-189)`, `src/shell_scripts/commands/vibe.py#SPEC (L23)`, `src/shell_scripts/commands/vibe.py#run (L39-50)` |
| `REQ-212` | `src/shell_scripts/commands/shellinit.py#_print_activation_hint (L130-144)`, `src/shell_scripts/commands/shellinit.py#run (L189-213)` |
| `REQ-213` | `src/shell_scripts/commands/shellinit.py#_is_on_path (L117-129)`, `src/shell_scripts/commands/shellinit.py#_print_activation_hint (L130-144)`, `src/shell_scripts/commands/shellinit.py#run (L189-213)` |

### Uncovered SRS Requirements (120)
`CTN-001`, `CTN-002`, `CTN-005`, `CTN-006`, `CTN-007`, `DES-009`, `DES-010`, `DES-015`, `DES-016`, `DES-017`, `DES-021`, `DES-022`, `DES-023`, `DES-024`, `DES-025`, `DES-026`, `DES-027`, `DES-031`, `DES-035`, `DES-040`, `DES-041`, `DES-042`, `DES-043`, `DES-044`, `DES-045`, `DES-046`, `DES-047`, `DES-048`, `DES-049`, `DES-050`, `DES-051`, `DES-052`, `DES-053`, `DES-057`, `DES-058`, `DES-060`, `DES-061`, `DES-062`, `DES-063`, `DES-064`, `DES-065`, `DES-066`, `DES-067`, `DES-068`, `DES-070`, `DES-074`, `DES-075`, `DES-076`, `DES-077`, `DES-081`, `PRJ-005`, `PRJ-006`, `PRJ-007`, `PRJ-008`, `PRJ-009`, `PRJ-010`, `REQ-013`, `REQ-027`, `REQ-028`, `REQ-030`, `REQ-033`, `REQ-034`, `REQ-035`, `REQ-079`, `REQ-080`, `REQ-081`, `REQ-082`, `REQ-134`, `REQ-135`, `REQ-136`, `REQ-137`, `REQ-138`, `REQ-139`, `REQ-140`, `REQ-141`, `REQ-142`, `REQ-143`, `REQ-144`, `REQ-145`, `REQ-146`, `REQ-148`, `REQ-149`, `REQ-150`, `REQ-151`, `REQ-152`, `REQ-153`, `REQ-154`, `REQ-155`, `REQ-198`, `REQ-199`, `REQ-200`, `REQ-201`, `REQ-202`, `REQ-203`, `REQ-204`, `TST-001`, `TST-002`, `TST-004`, `TST-005`, `TST-006`, `TST-007`, `TST-008`, `TST-009`, `TST-011`, `TST-012`, `TST-013`, `TST-014`, `TST-015`, `TST-017`, `TST-018`, `TST-020`, `TST-021`, `TST-022`, `TST-023`, `TST-024`, `TST-025`, `TST-026`, `TST-027`, `TST-028`, `TST-029`

### Orphan `@satisfies` IDs (2)
- `REQ-068`: `src/shell_scripts/core.py#print_help (L140-210)`, `src/shell_scripts/core.py#main (L306-407)`
- `REQ-069`: `src/shell_scripts/core.py#print_help (L140-210)`, `src/shell_scripts/core.py#main (L306-407)`

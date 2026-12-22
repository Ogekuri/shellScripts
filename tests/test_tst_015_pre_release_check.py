"""
@brief Validate release build and pre-release script contracts plus ignore rules.
@details Parses `scripts/pre-release-check.sh` and `scripts/build.sh`, asserts
  repository-root resolution, delegated build invocation into a temporary build
  directory, independence from the `dist/` content, pytest execution with
  `PYTHONPATH=src`, artifact validation, previous-build cleanup, post-build
  repository hygiene, epoch resolution from the tracked `.build-epoch` file,
  cleanup safety and trap registration, repository-integrity verification,
  fail-fast semantics, evidence lines, executable permissions, the
  `cli-usereq` source static-check gate wiring, and the absence of `assert`
  statements in production modules. Validates Bash syntax via `bash -n` and
  probes the real `.gitignore` behavior with `git check-ignore --no-index`.
@satisfies TST-015, DES-021, DES-022, DES-023, DES-024, DES-025, DES-026,
  DES-027, DES-040, DES-041, DES-042, DES-043, DES-044, DES-045, DES-046,
  DES-047, DES-060, DES-061, DES-063, DES-064, DES-065, DES-066, DES-067,
  DES-068, DES-074, DES-075, REQ-079, REQ-080, REQ-081, REQ-082, REQ-134,
  REQ-135, REQ-136, REQ-137, REQ-138, REQ-139, REQ-140, REQ-141, REQ-142,
  REQ-143, REQ-144, REQ-148, REQ-149, REQ-150, REQ-151, REQ-152, REQ-153,
  REQ-154
@return {None} Pytest module scope.
"""

import ast
import pathlib
import subprocess  # nosec B404 # subprocess boundary monkeypatched in tests

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
PRECHECK_PATH = PROJECT_ROOT / "scripts" / "pre-release-check.sh"
BUILD_PATH = PROJECT_ROOT / "scripts" / "build.sh"
EPOCH_PATH = PROJECT_ROOT / ".build-epoch"


def _read(path: pathlib.Path) -> str:
    """
    @brief Load one tracked script file as UTF-8 text.
    @details Reads the script content for token-level structural assertions.
      Time complexity O(n) over file size.
    @param path {pathlib.Path} Script path to read.
    @return {str} Full script content.
    @throws {OSError} When the script file cannot be read.
    """

    return path.read_text(encoding="utf-8")


def test_release_scripts_exist_and_are_executable():
    """
    @brief Validate release script presence and executable permissions.
    @details Asserts both mandatory scripts exist at their required paths,
      contain non-empty content, and carry the executable bit required by the
      documented invocation contract.
    @return {None} Assertions only.
    @satisfies TST-015, DES-021, DES-040, REQ-144
    """

    assert PRECHECK_PATH.is_file()  # nosec B101 # pytest assertion
    assert BUILD_PATH.is_file()  # nosec B101 # pytest assertion
    assert _read(PRECHECK_PATH).strip()  # nosec B101 # pytest assertion
    assert _read(BUILD_PATH).strip()  # nosec B101 # pytest assertion
    assert PRECHECK_PATH.stat().st_mode & 0o111  # nosec B101 # pytest assertion
    assert BUILD_PATH.stat().st_mode & 0o111  # nosec B101 # pytest assertion


def test_release_scripts_pass_bash_syntax_check():
    """
    @brief Validate Bash syntax of both release scripts.
    @details Executes `bash -n` against each script and passes only when the
      parser reports no syntax errors and a zero exit status.
    @return {None} Assertions only.
    @satisfies TST-015, DES-021, DES-040
    """

    for script_path in (PRECHECK_PATH, BUILD_PATH):
        result = subprocess.run(  # nosec B603, B607 # local read-only command launched in test
            ["bash", "-n", str(script_path)],
            check=False,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, result.stderr  # nosec B101 # pytest assertion


def test_pre_release_script_resolves_root_and_delegates_build():
    """
    @brief Validate root resolution and delegated distribution build.
    @details Asserts the pre-release script resolves the Git repository root,
      changes into it, invokes `scripts/build.sh` instead of duplicating build
      tool selection, and runs pytest with the project `src` on `PYTHONPATH`.
    @return {None} Assertions only.
    @satisfies TST-015, DES-022, DES-023, DES-024, REQ-136
    """

    content = _read(PRECHECK_PATH)
    assert "rev-parse --show-toplevel" in content  # nosec B101 # pytest assertion
    assert 'cd -- "${PROJECT_ROOT}"' in content  # nosec B101 # pytest assertion
    assert "bash scripts/build.sh" in content  # nosec B101 # pytest assertion
    assert "PYTHONPATH=" in content  # nosec B101 # pytest assertion
    assert "${PWD}/src" in content  # nosec B101 # pytest assertion
    assert "-m pytest tests/" in content  # nosec B101 # pytest assertion
    assert ".venv/bin/python3" in content  # nosec B101 # pytest assertion
    assert "uv build" not in content  # nosec B101 # pytest assertion
    assert "python3 -m build" not in content  # nosec B101 # pytest assertion


def test_build_script_selects_tool_and_validates_dist():
    """
    @brief Validate build toolchain selection and artifact validation.
    @details Asserts `scripts/build.sh` prefers `uv build`, falls back to the
      Python `build` module, validates sdist and wheel readability with the
      standard library, preserves non-generated `dist` entries, and summarizes
      deliverables in `dist/`.
    @return {None} Assertions only.
    @satisfies TST-015, DES-040, DES-041, DES-046, REQ-134, REQ-135, REQ-141
    """

    content = _read(BUILD_PATH)
    assert "uv build" in content  # nosec B101 # pytest assertion
    assert "-m build" in content  # nosec B101 # pytest assertion
    assert "python3" in content  # nosec B101 # pytest assertion
    assert 'DIST_DIR="dist"' in content  # nosec B101 # pytest assertion
    assert 'if [ -n "${BUILD_DIST_DIR:-}" ]' in content  # nosec B101 # pytest assertion
    assert "--out-dir" in content  # nosec B101 # pytest assertion
    assert "--outdir" in content  # nosec B101 # pytest assertion
    assert "tarfile" in content  # nosec B101 # pytest assertion
    assert "zipfile" in content  # nosec B101 # pytest assertion
    assert "git ls-files --error-unmatch" in content  # nosec B101 # pytest assertion
    assert "Refusing to delete tracked release artifact" not in content  # nosec B101 # pytest assertion
    assert "non-generated" in content or "preserved" in content  # nosec B101 # pytest assertion
    assert "BUILD SUMMARY" in content  # nosec B101 # pytest assertion


def test_build_script_cleans_every_previous_build_and_residue():
    """
    @brief Validate previous-build cleanup and post-build hygiene phases.
    @details Asserts `scripts/build.sh` consolidates the previous-build cleanup
      as its first data-mutating phase, deletes every `dist` archive pattern of
      any version without a tracked-entry filter, executes a post-build
      repository-hygiene phase removing intermediate trees, generated metadata,
      temporary rewrite files, and `src` bytecode caches, and registers that
      hygiene through the EXIT trap.
    @return {None} Assertions only.
    @satisfies TST-015, DES-041, DES-044, DES-060, DES-061, REQ-141, REQ-148
    """

    content = _read(BUILD_PATH)
    assert "clean_previous_builds" in content  # nosec B101 # pytest assertion
    assert "clean_build_residue" in content  # nosec B101 # pytest assertion
    assert "remove_generated_temp_files" in content  # nosec B101 # pytest assertion
    assert "remove_pycache_trees" in content  # nosec B101 # pytest assertion
    assert "Phase 2: Previous build cleanup" in content  # nosec B101 # pytest assertion
    assert "Phase 4: Post-build repository hygiene" in content  # nosec B101 # pytest assertion
    cleanup_loop = content.split("clean_previous_builds() {", 1)[1]
    cleanup_loop = cleanup_loop.split("\n}\n", 1)[0]
    assert '"${DIST_DIR}"/*.tar.gz' in cleanup_loop  # nosec B101 # pytest assertion
    assert '"${DIST_DIR}"/*.whl' in cleanup_loop  # nosec B101 # pytest assertion
    assert '"${DIST_DIR}"/*.zip' in cleanup_loop  # nosec B101 # pytest assertion
    assert '"${DIST_DIR}"/*.egg' in cleanup_loop  # nosec B101 # pytest assertion
    assert "git ls-files" not in cleanup_loop  # nosec B101 # pytest assertion
    assert "clean_build_residue; then" in content  # nosec B101 # pytest assertion
    assert "remove_intermediate_build_trees || return 1" in content.split(  # nosec B101 # pytest assertion
        "clean_build_residue() {", 1)[1]


def test_build_epoch_file_is_tracked_non_negative_integer():
    """
    @brief Validate the version-controlled archive timestamp epoch file.
    @details Asserts `.build-epoch` exists at the repository root, contains
      exactly one non-negative decimal integer line, and is re-included by the
      `.gitignore` inverse rules so it stays version-controlled.
      Time complexity O(1) over file size.
    @return {None} Assertions only.
    @satisfies TST-015, DES-063, DES-064
    """

    assert EPOCH_PATH.is_file()  # nosec B101 # pytest assertion
    epoch_text = _read(EPOCH_PATH)
    assert epoch_text.strip().isdigit(), f"non-decimal build epoch: {epoch_text!r}"  # nosec B101 # pytest assertion
    assert epoch_text == f"{int(epoch_text)}\n"  # nosec B101 # pytest assertion

    epoch_result = _check_ignore(".build-epoch")
    assert epoch_result.returncode == 0, epoch_result.stdout  # nosec B101 # pytest assertion
    assert _matched_rule(epoch_result).startswith("!"), epoch_result.stdout  # nosec B101 # pytest assertion


def test_build_script_resolves_epoch_from_tracked_file():
    """
    @brief Validate epoch resolution rules in the build pipeline.
    @details Asserts `scripts/build.sh` reads `SOURCE_DATE_EPOCH` from the
      tracked `.build-epoch` file when the variable is unset, still honors an
      explicitly supplied value, never derives the epoch from Git commit
      metadata, and prints the resolved value with its source token.
    @return {None} Assertions only.
    @satisfies TST-015, DES-063, REQ-149, REQ-150, REQ-151
    """

    content = _read(BUILD_PATH)
    assert 'EPOCH_FILE=".build-epoch"' in content  # nosec B101 # pytest assertion
    assert 'EPOCH_SOURCE="environment"' in content  # nosec B101 # pytest assertion
    assert 'head -n 1 -- "${EPOCH_FILE}"' in content  # nosec B101 # pytest assertion
    assert 'log_error "Missing build epoch file: ${EPOCH_FILE}"' in content  # nosec B101 # pytest assertion
    assert "SOURCE_DATE_EPOCH: %s (%s)" in content  # nosec B101 # pytest assertion
    assert "git log -1 --format=%ct" not in content  # nosec B101 # pytest assertion
    assert "format=%ct" not in content  # nosec B101 # pytest assertion


def test_pre_release_script_enforces_fail_fast_and_evidence_lines():
    """
    @brief Validate fail-fast semantics and evidence-line format.
    @details Asserts the script prints `PASS:`, `FAIL:`, and `SKIP:` evidence
      lines, aborts with exit code `1` naming the first failed check, and exits
      `0` only through the all-checks-passed summary path.
    @return {None} Assertions only.
    @satisfies TST-015, REQ-079, REQ-080, REQ-142, REQ-143
    """

    content = _read(PRECHECK_PATH)
    assert "PASS: " in content  # nosec B101 # pytest assertion
    assert "FAIL: " in content  # nosec B101 # pytest assertion
    assert "SKIP: " in content  # nosec B101 # pytest assertion
    assert "exit 1" in content  # nosec B101 # pytest assertion
    assert "exit 0" in content  # nosec B101 # pytest assertion
    assert "Pre-release check FAILED at check: " in content  # nosec B101 # pytest assertion
    assert "Pre-release check PASSED" in content  # nosec B101 # pytest assertion
    assert "Mandatory checks passed: " in content  # nosec B101 # pytest assertion
    assert "Non-applicable checks skipped: " in content  # nosec B101 # pytest assertion


def test_pre_release_script_cleans_and_verifies_repository_integrity():
    """
    @brief Validate cleanup traps, safety guard, and integrity verification.
    @details Asserts `cleanup_artifacts` is registered through the `EXIT` trap
      and signal traps, removes `build`, `.pytest_cache`,
      `src/shellscripts.egg-info`, `__pycache__` directories, and the temporary
      build directory, refuses to remove tracked files, and compares
      post-cleanup repository state with the pre-run baseline.
    @return {None} Assertions only.
    @satisfies TST-015, DES-026, DES-027, DES-043, DES-044, DES-045, REQ-081,
      REQ-082, REQ-137, REQ-138, REQ-139, REQ-153
    """

    content = _read(PRECHECK_PATH)
    assert "cleanup_artifacts" in content  # nosec B101 # pytest assertion
    assert "trap on_exit EXIT" in content  # nosec B101 # pytest assertion
    assert "trap 'handle_signal INT 130' INT" in content  # nosec B101 # pytest assertion
    assert "trap 'handle_signal TERM 143' TERM" in content  # nosec B101 # pytest assertion
    assert "MANAGED_PATHS=(build .pytest_cache src/shellscripts.egg-info)" in content  # nosec B101 # pytest assertion
    assert "find src tests -type d -name __pycache__" in content  # nosec B101 # pytest assertion
    assert (  # nosec B101 # pytest assertion
        "clean: build .pytest_cache src/shellscripts.egg-info __pycache__ "
        "temporary-build-dir"
    ) in content
    assert "rm -rf -- \"${TEMP_BUILD_DIR}\"" in content  # nosec B101 # pytest assertion
    assert "git ls-files --" in content  # nosec B101 # pytest assertion
    assert "git status --porcelain=v1 --untracked-files=no" in content  # nosec B101 # pytest assertion
    assert "BASELINE_TRACKED" in content  # nosec B101 # pytest assertion
    assert "BASELINE_UNTRACKED" in content  # nosec B101 # pytest assertion
    assert "assert_safe_cleanup_targets" in content  # nosec B101 # pytest assertion
    assert "create_temp_build_dir" in content  # nosec B101 # pytest assertion
    assert "collect_tracked_nonmanaged" in content  # nosec B101 # pytest assertion


def test_pre_release_script_builds_in_temporary_directory_and_ignores_dist():
    """
    @brief Validate temporary build directory usage and `dist/` independence.
    @details Asserts the pre-release script creates a `mktemp -d` build output
      directory outside the working tree, forwards it to `scripts/build.sh`
      through `BUILD_DIST_DIR`, validates the generated archives inside it,
      removes it on every termination path, and contains no executable
      operation addressing `dist/` entries.
    @return {None} Assertions only.
    @satisfies TST-015, DES-024, DES-025, DES-065, DES-066, DES-067, DES-068,
      REQ-152, REQ-153, REQ-154
    """

    content = _read(PRECHECK_PATH)
    assert "mktemp -d" in content  # nosec B101 # pytest assertion
    assert "TEMP_BUILD_DIR" in content  # nosec B101 # pytest assertion
    assert 'env BUILD_DIST_DIR="${TEMP_BUILD_DIR}" bash scripts/build.sh' in content  # nosec B101 # pytest assertion
    assert '"${TEMP_BUILD_DIR}"/*.tar.gz' in content  # nosec B101 # pytest assertion
    assert '"${TEMP_BUILD_DIR}"/*.whl' in content  # nosec B101 # pytest assertion
    assert '"temporary-build-directory"' in content  # nosec B101 # pytest assertion
    code_lines = [
        line for line in content.splitlines() if not line.lstrip().startswith("#")
    ]
    assert not any('"dist"' in line or "dist/" in line for line in code_lines)  # nosec B101 # pytest assertion


def test_pre_release_script_records_artifact_checks():
    """
    @brief Validate mandatory artifact and test-suite checks.
    @details Asserts the pre-release pipeline validates the unit-test suite,
      verifies sdist and wheel presence and readability, and runs the cleanup
      and repository-integrity checks in the success path.
    @return {None} Assertions only.
    @satisfies TST-015, DES-025, DES-044, REQ-136, REQ-138
    """

    content = _read(PRECHECK_PATH)
    assert 'run_check "unit-tests"' in content  # nosec B101 # pytest assertion
    assert 'run_check "build"' in content  # nosec B101 # pytest assertion
    assert 'run_check "artifacts"' in content  # nosec B101 # pytest assertion
    assert 'run_check "cleanup"' in content  # nosec B101 # pytest assertion
    assert 'run_check "repository-integrity"' in content  # nosec B101 # pytest assertion
    assert '"${TEMP_BUILD_DIR}"/*.tar.gz' in content  # nosec B101 # pytest assertion
    assert '"${TEMP_BUILD_DIR}"/*.whl' in content  # nosec B101 # pytest assertion
    assert '"scripts/pre-release-check.sh" "scripts/build.sh"' in content  # nosec B101 # pytest assertion
    assert '".build-epoch"' in content  # nosec B101 # pytest assertion
    assert "scripts/clean.sh" not in content  # nosec B101 # pytest assertion


def _check_ignore(relative_path: str) -> subprocess.CompletedProcess:
    """
    @brief Probe the real `.gitignore` evaluation for one repository path.
    @details Runs `git check-ignore --no-index` from the repository root without
      creating the probed path. Time complexity O(1) excluding Git startup.
    @param relative_path {str} Repository-relative path to probe.
    @return {subprocess.CompletedProcess} Completed Git invocation.
    """

    return subprocess.run(  # nosec B603, B607 # local read-only command launched in test
        ["git", "check-ignore", "--no-index", "-v", relative_path],
        check=False, cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
    )


def _matched_rule(result: subprocess.CompletedProcess) -> str:
    """
    @brief Extract the last matching `.gitignore` pattern from a probe result.
    @details Parses the `<file>:<line>:<pattern>\t<path>` verbose format and
      returns the pattern token so negated (`!`) and excluding rules can be
      distinguished deterministically. Time complexity O(1).
    @param result {subprocess.CompletedProcess} Completed Git invocation.
    @return {str} Matched pattern token; empty string when no rule matched.
    """

    output = result.stdout.strip()
    if not output or "\t" not in output:
        return ""
    prefix = output.split("\t", 1)[0]
    return prefix.split(":", 2)[2]


def test_gitignore_reincludes_dist_deliverables():
    """
    @brief Validate inverse `.gitignore` behavior for `dist/`.
    @details Asserts `dist/` and every `dist/` file, including generated
      distribution archives, are re-included by the `!dist/**/*` rule and no
      exclusion rule matches them, by inspecting the last matching `.gitignore`
      pattern.
    @return {None} Assertions only.
    @satisfies TST-015, DES-042, REQ-140
    """

    directory_result = _check_ignore("dist/")
    assert directory_result.returncode == 0, directory_result.stdout  # nosec B101 # pytest assertion
    assert _matched_rule(directory_result).startswith("!"), directory_result.stdout  # nosec B101 # pytest assertion

    sdist_result = _check_ignore("dist/shellscripts-0.26.0.tar.gz")
    assert sdist_result.returncode == 0, sdist_result.stdout  # nosec B101 # pytest assertion
    assert _matched_rule(sdist_result).startswith("!"), sdist_result.stdout  # nosec B101 # pytest assertion

    wheel_result = _check_ignore("dist/shellscripts-0.26.0-py3-none-any.whl")
    assert wheel_result.returncode == 0, wheel_result.stdout  # nosec B101 # pytest assertion
    assert _matched_rule(wheel_result).startswith("!"), wheel_result.stdout  # nosec B101 # pytest assertion

    documentation_result = _check_ignore("dist/RELEASE-NOTES.md")
    assert documentation_result.returncode == 0, documentation_result.stdout  # nosec B101 # pytest assertion
    assert _matched_rule(documentation_result).startswith("!"), documentation_result.stdout  # nosec B101 # pytest assertion


def test_gitignore_has_no_dist_targeting_exclusion_rules():
    """
    @brief Validate absence of dist-targeting exclusion rules in `.gitignore`.
    @details Parses every non-comment `.gitignore` rule and asserts that no
      exclusion (non-negated) rule targets a `dist` path, and that the
      `!dist/` and `!dist/**/*` re-include rules are present. Time complexity
      O(n) over rule count.
    @return {None} Assertions only.
    @satisfies TST-015, DES-042, REQ-140
    """

    gitignore_text = (PROJECT_ROOT / ".gitignore").read_text(encoding="utf-8")
    rules = [
        line.strip()
        for line in gitignore_text.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    dist_exclusions = [
        rule
        for rule in rules
        if not rule.startswith("!") and rule.lstrip("/").startswith("dist")
    ]
    assert dist_exclusions == []  # nosec B101 # pytest assertion
    assert "!dist/" in rules  # nosec B101 # pytest assertion
    assert "!dist/**/*" in rules  # nosec B101 # pytest assertion


def test_pre_release_script_runs_cli_usereq_static_check_before_build_checks():
    """
    @brief Validate the mandatory `cli-usereq` source static-check gate wiring.
    @details Asserts the script resolves `cli-usereq` through `PATH`, returns
      `1` before running anything when it is absent, executes
      `cli-usereq static-check --prj-base "${PROJECT_ROOT}" >/dev/null`, and
      registers the check as the mandatory `static-check` step after the
      Python syntax check and before the unit-test and build checks.
    @return {None} Assertions only.
    @satisfies TST-015, DES-022, DES-074, DES-075, REQ-136
    """

    content = _read(PRECHECK_PATH)
    assert "check_static_code() {" in content  # nosec B101 # pytest assertion
    body = content.split("check_static_code() {", 1)[1].split("\n}", 1)[0]
    guard, command = body.split("cli-usereq static-check", 1)
    assert "command -v cli-usereq >/dev/null 2>&1" in guard  # nosec B101 # pytest assertion
    assert "return 1" in guard  # nosec B101 # pytest assertion
    assert ' --prj-base "${PROJECT_ROOT}" >/dev/null' in command  # nosec B101 # pytest assertion
    assert 'run_check "static-check" check_static_code || fail_fast' in content  # nosec B101 # pytest assertion
    static_check = content.index('run_check "static-check"')
    assert content.index('run_check "python-syntax"') < static_check  # nosec B101 # pytest assertion
    assert static_check < content.index('run_check "unit-tests"')  # nosec B101 # pytest assertion
    assert static_check < content.index('run_check "build"')  # nosec B101 # pytest assertion


def test_production_modules_declare_no_assert_statements():
    """
    @brief Validate production modules never rely on `assert` statements.
    @details Walks every `src/shell_scripts/**/*.py` module, parses it with
      `ast`, and passes only when no `ast.Assert` node is declared, so the
      `cli-usereq` static-check gate reports no `B101` finding in production
      code and runtime validation cannot be stripped by `python -O`. Time
      complexity O(n) over parsed module count and size.
    @return {None} Assertions only.
    @satisfies TST-015, DES-074, REQ-080
    """

    package_root = PROJECT_ROOT / "src" / "shell_scripts"
    offenders = sorted(
        str(path.relative_to(PROJECT_ROOT))
        for path in package_root.rglob("*.py")
        if any(
            isinstance(node, ast.Assert)
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
        )
    )
    assert offenders == [], offenders  # nosec B101 # pytest assertion

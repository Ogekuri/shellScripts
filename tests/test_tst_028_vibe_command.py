"""
@brief Validate the `vibe` YOLO launcher registry binding, argv contract,
  inline help, and global-help exposure.
@details HDT Generator-mode suite. Static analysis artifact:
  UUTs: `shell_scripts.commands.vibe.DESCRIPTION` and
  `shell_scripts.commands.vibe.SPEC` (Level 0 constants),
  `shell_scripts.commands._yolo_common.get_yolo_spec` (Level 0 lookup),
  `shell_scripts.commands.vibe.print_help` (Level 0: pure stdout rendering),
  `shell_scripts.commands.vibe.run` (Level 1: thin delegation to
  `run_yolo_cli`, executable resolution, subprocess boundary),
  `shell_scripts.commands.get_command` (Level 0: lazy registry lookup),
  `shell_scripts.core.HELP_SECTION_COMMANDS` (Level 0 constant).
  External dependencies isolated: `subprocess.run`, `require_commands`.
  The launcher performs no Git repository root validation, so no
  project-root boundary exists in this module.
@satisfies TST-028, REQ-211, REQ-086, REQ-092, DES-001, DES-014, DES-030,
DES-031
@return {None} Pytest module scope.
"""

import types

import pytest

import shell_scripts.commands._yolo_common as yolo_common
from shell_scripts import core
from shell_scripts.commands import get_command, vibe

_HELP_LISTING_HEADER = "Registered YOLO CLIs (alphabetical order):"
_VIBE_HELP_ROW = "  vibe      vibe --yolo"


def test_vibe_registry_record_binds_yolo_option():
    """
    @brief Validate the `vibe` registry record fields.
    @details Asserts the record binds command token `vibe` to executable
      `vibe` with executed option `--yolo`, a non-empty behavioral note, no
      documented alternative, and that `vibe.SPEC` is that exact record.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211, DES-030
    """

    spec = yolo_common.get_yolo_spec("vibe")

    assert spec.command == "vibe"  # nosec B101 # pytest assertion
    assert spec.executable == "vibe"  # nosec B101 # pytest assertion
    assert spec.option == "--yolo"  # nosec B101 # pytest assertion
    assert spec.note  # nosec B101 # pytest assertion
    assert spec.alternative == ""  # nosec B101 # pytest assertion
    assert spec.alternative_note == ""  # nosec B101 # pytest assertion
    assert vibe.SPEC is spec  # nosec B101 # pytest assertion
    assert yolo_common.YOLO_CLI_REGISTRY[-1].command == "vibe"  # nosec B101 # pytest assertion


@pytest.mark.parametrize(
    ("args", "expected_tail"),
    [
        ([], ["--yolo"]),
        (["--prompt"], ["--yolo", "--prompt"]),
        (["continue", "--verbose"], ["--yolo", "continue", "--verbose"]),
    ],
)
def test_vibe_run_executes_fixed_yolo_argv_with_passthrough(
    monkeypatch,
    args,
    expected_tail,
):
    """
    @brief Validate the `vibe --yolo` command vector with forwarded args.
    @details Stubs the executable resolver and subprocess boundary, then
      asserts `vibe.run` produces exactly `[resolved_executable, --yolo] + args`
      with default stdio/wait kwargs (inherited stdio, blocking wait) and
      propagates the child return code.
    @param monkeypatch {pytest.MonkeyPatch} Runtime patch helper.
    @param args {list[str]} Forwarded command arguments.
    @param expected_tail {list[str]} Expected fixed and forwarded tail.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211, REQ-064
    """

    observed = {}
    resolved_exec = "/opt/tools/resolved-vibe"

    def _fake_run(command, **kwargs):
        observed["command"] = command
        observed["kwargs"] = kwargs
        return types.SimpleNamespace(returncode=11)

    monkeypatch.setattr(yolo_common, "require_commands", lambda *_cmds: resolved_exec)
    monkeypatch.setattr(yolo_common.subprocess, "run", _fake_run)

    result = vibe.run(args)

    assert result == 11  # nosec B101 # pytest assertion
    assert observed["command"] == [resolved_exec] + expected_tail  # nosec B101 # pytest assertion
    assert observed["kwargs"] == {"check": False}  # nosec B101 # pytest assertion


@pytest.mark.parametrize(("child_code", "expected"), [(0, 0), (3, 3), (130, 130)])
def test_vibe_run_propagates_child_return_code(monkeypatch, child_code, expected):
    """
    @brief Validate child return-code propagation through the thin module.
    @details Stubs the subprocess boundary to return the supplied code and
      asserts `vibe.run` returns it unchanged.
    @param monkeypatch {pytest.MonkeyPatch} Runtime patch helper.
    @param child_code {int} Return code produced by the stubbed child.
    @param expected {int} Expected propagated return code.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211
    """

    monkeypatch.setattr(yolo_common, "require_commands", lambda *_cmds: "/opt/tools/resolved-vibe")
    monkeypatch.setattr(
        yolo_common.subprocess,
        "run",
        lambda *_a, **_k: types.SimpleNamespace(returncode=child_code),
    )

    assert vibe.run([]) == expected  # nosec B101 # pytest assertion


def test_vibe_run_does_not_swallow_executable_validation_failure(monkeypatch):
    """
    @brief Validate that executable validation failures propagate.
    @details Stubs the executable resolver to raise and asserts `vibe.run`
      neither catches the failure nor reaches the subprocess boundary.
    @param monkeypatch {pytest.MonkeyPatch} Runtime patch helper.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211, REQ-056
    """

    def _fail_resolve(_cmd):
        raise FileNotFoundError("Command not executable: vibe")

    called = {}
    monkeypatch.setattr(yolo_common, "require_commands", _fail_resolve)
    monkeypatch.setattr(
        yolo_common.subprocess,
        "run",
        lambda *_a, **_k: called.setdefault("run", True),
    )

    with pytest.raises(FileNotFoundError):
        vibe.run([])

    assert "run" not in called  # nosec B101 # pytest assertion


def test_vibe_launcher_performs_no_project_root_validation():
    """
    @brief Validate absence of Git repository root validation surfaces.
    @details Asserts neither the thin module nor the shared launcher expose
      a project-root boundary, matching the YOLO launcher contract.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211
    """

    assert not hasattr(vibe, "require_project_root")  # nosec B101 # pytest assertion
    assert not hasattr(vibe, "get_project_root")  # nosec B101 # pytest assertion
    assert not hasattr(yolo_common, "require_project_root")  # nosec B101 # pytest assertion
    assert not hasattr(yolo_common, "get_project_root")  # nosec B101 # pytest assertion


def test_vibe_help_documents_executed_option_and_registry(capsys):
    """
    @brief Validate `vibe` inline help content.
    @details Captures `print_help` output and asserts the usage line, the
      executed `vibe --yolo` command, its behavioral note, the registry
      listing header, and the alphabetical `vibe` registry row.
    @param capsys {pytest.CaptureFixture} Stdout capture fixture.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211, REQ-086, REQ-092
    """

    vibe.print_help("0.0.0-test")

    output = capsys.readouterr().out
    assert output.splitlines()[0] == vibe.DESCRIPTION  # nosec B101 # pytest assertion
    assert "Usage: shellscripts vibe [args...] (0.0.0-test)" in output  # nosec B101 # pytest assertion
    assert "Executed command: vibe --yolo [args...]" in output  # nosec B101 # pytest assertion
    assert vibe.SPEC.note in output  # nosec B101 # pytest assertion
    assert _HELP_LISTING_HEADER in output  # nosec B101 # pytest assertion
    assert _VIBE_HELP_ROW in output  # nosec B101 # pytest assertion


def test_vibe_is_registered_in_command_registry():
    """
    @brief Validate lazy registry resolution of the `vibe` command module.
    @details Asserts `get_command("vibe")` returns the thin module exposing a
      non-empty `DESCRIPTION` plus the `print_help` and `run` call patterns.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211, DES-001, DES-008, DES-031
    """

    resolved = get_command("vibe")

    assert resolved is not None  # nosec B101 # pytest assertion
    assert resolved is vibe  # nosec B101 # pytest assertion
    assert resolved.DESCRIPTION == "Launch Mistral Vibe CLI in the project context."  # nosec B101 # pytest assertion
    assert callable(resolved.print_help)  # nosec B101 # pytest assertion
    assert callable(resolved.run)  # nosec B101 # pytest assertion


def test_vibe_is_listed_in_ai_global_help_section():
    """
    @brief Validate `vibe` exposure in the global AI Commands help section.
    @details Asserts the AI Commands section contains `vibe` after `opencode`
      so the section preserves alphabetical command order.
    @return {None} Assertions only.
    @satisfies TST-028, REQ-211, DES-014
    """

    ai_section = next(
        section
        for section_name, section in core.HELP_SECTION_COMMANDS
        if section_name == "AI Commands"
    )

    assert "vibe" in ai_section  # nosec B101 # pytest assertion
    assert ai_section.index("vibe") > ai_section.index("opencode")  # nosec B101 # pytest assertion

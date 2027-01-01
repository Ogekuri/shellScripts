"""@brief Verify the non-login PATH activation of the bundled `.bashrc` and the `shellinit` hint.

@satisfies TST-029, PRJ-012, DES-081, REQ-212, REQ-213
"""

import subprocess  # nosec B404 # local read-only bash launched in tests
from importlib.resources import files
from pathlib import Path

import pytest

from shell_scripts import core
from shell_scripts.commands import shellinit

_INITIAL_PATH = "/usr/local/bin:/usr/bin:/bin"
_ACTIVATION_HINT = "Open a new terminal or run '. ~/.bashrc' to load the installed configuration."


@pytest.fixture()
def home(tmp_path, monkeypatch):
    """@brief Point HOME and PATH at isolated values.

    @satisfies TST-029
    """
    isolated_home = tmp_path / "custom home"
    isolated_home.mkdir()
    monkeypatch.setenv("HOME", str(isolated_home))
    monkeypatch.setenv("PATH", _INITIAL_PATH)
    return isolated_home


def _source_bashrc(home, initial, sources=1):
    """@brief Source the bundled `.bashrc` in a non-interactive bash and return its PATH."""
    bashrc = files("shell_scripts").joinpath("shell_init").joinpath(".bashrc")
    script = '. "$1"; ' * sources + 'printf "%s" "$PATH"'
    result = subprocess.run(  # nosec B603, B607 # local read-only bash launched in test
        ["bash", "-c", script, "bash", str(bashrc)],
        env={"HOME": str(home), "PATH": initial},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr  # nosec B101 # pytest assertion
    return result.stdout


@pytest.mark.parametrize(
    ("search_path", "expected"),
    [
        ("/opt/bin:/home/user/.local/bin", True),
        ("/home/user/.local/bin/", True),
        ("/home/user/.local", False),
        ("/home/user/.local/bin-tools", False),
        ("", False),
        (":", False),
    ],
)
def test_is_on_path_matches_whole_entries_only(search_path, expected):
    """@brief Match normalized directory entries and reject prefixes or empty entries.

    @satisfies TST-029, REQ-213
    """
    assert shellinit._is_on_path(Path("/home/user/.local/bin"), search_path) is expected  # nosec B101 # pytest assertion


def test_bashrc_adds_existing_local_bin_for_non_login_shells(home):
    """@brief A non-interactive shell gains the existing user bin directory.

    @satisfies TST-029, PRJ-012, DES-081
    """
    (home / ".local" / "bin").mkdir(parents=True)

    assert _source_bashrc(home, _INITIAL_PATH) == f"{home}/.local/bin:{_INITIAL_PATH}"  # nosec B101 # pytest assertion


def test_bashrc_keeps_path_when_local_bin_is_missing_or_already_listed(home):
    """@brief The directory guard and the entry deduplication leave PATH unchanged.

    @satisfies TST-029, DES-081
    """
    assert _source_bashrc(home, _INITIAL_PATH) == _INITIAL_PATH  # nosec B101 # pytest assertion

    (home / ".local" / "bin").mkdir(parents=True)
    listed = f"{home}/.local/bin:{_INITIAL_PATH}"
    assert _source_bashrc(home, listed) == listed  # nosec B101 # pytest assertion
    assert _source_bashrc(home, _INITIAL_PATH, sources=2) == listed  # nosec B101 # pytest assertion


def test_bashrc_gives_the_last_added_directory_priority(home):
    """@brief Existing tool directories are prepended in loop order, so the last one wins.

    @satisfies TST-029, DES-081
    """
    for relative in (".local/bin", ".cargo/bin"):
        (home / relative).mkdir(parents=True)

    expected = f"{home}/.local/bin:{home}/.cargo/bin:{_INITIAL_PATH}"
    assert _source_bashrc(home, _INITIAL_PATH) == expected  # nosec B101 # pytest assertion
    assert _source_bashrc(home, _INITIAL_PATH, sources=2) == expected  # nosec B101 # pytest assertion


def test_print_activation_hint_warns_when_local_bin_is_off_path(home, capsys):
    """@brief The hint names the activation command and the warning names the directory.

    @satisfies TST-029, REQ-212, REQ-213
    """
    user_bin = home / ".local" / "bin"
    user_bin.mkdir(parents=True)

    shellinit._print_activation_hint(home)

    captured = capsys.readouterr()
    assert captured.out.splitlines() == [_ACTIVATION_HINT]  # nosec B101 # pytest assertion
    warning = f"[WARN] {user_bin} is not on your PATH; open a new terminal or run '. ~/.bashrc' to add it."
    assert captured.err.strip() == warning  # nosec B101 # pytest assertion


@pytest.mark.parametrize("create_directory", [False, True])
def test_print_activation_hint_is_silent_when_nothing_is_missing(home, capsys, monkeypatch, create_directory):
    """@brief No warning is printed when the directory is absent or already on PATH.

    @satisfies TST-029, REQ-213
    """
    if create_directory:
        (home / ".local" / "bin").mkdir(parents=True)
        monkeypatch.setenv("PATH", f"{home}/.local/bin:{_INITIAL_PATH}")

    shellinit._print_activation_hint(home)

    captured = capsys.readouterr()
    assert captured.out.splitlines() == [_ACTIVATION_HINT]  # nosec B101 # pytest assertion
    assert captured.err == ""  # nosec B101 # pytest assertion


def test_run_prints_hint_and_warning_after_successful_install(home, capsys):
    """@brief The success line is followed by the hint while the warning goes to stderr.

    @satisfies TST-029, REQ-212, REQ-213
    """
    (home / ".local" / "bin").mkdir(parents=True)

    assert shellinit.run([]) == 0  # nosec B101 # pytest assertion

    captured = capsys.readouterr()
    lines = captured.out.splitlines()
    assert all(line.endswith("(installed)") for line in lines[: len(shellinit._DOTFILES)])  # nosec B101 # pytest assertion
    assert lines[len(shellinit._DOTFILES) :] == [  # nosec B101 # pytest assertion
        f"[OK] Installed {len(shellinit._DOTFILES)} shell configuration files in {home}.",
        _ACTIVATION_HINT,
    ]
    assert str(home / ".local" / "bin") in captured.err  # nosec B101 # pytest assertion


def test_cli_prints_activation_hint_after_dispatch(home, capsys, monkeypatch):
    """@brief The CLI dispatch path prints the hint without changing the return code.

    @satisfies TST-029, PRJ-012, PRJ-011
    """
    monkeypatch.setattr(core, "check_for_updates", lambda _version: None)
    monkeypatch.setattr(core, "load_runtime_config", lambda: None)
    monkeypatch.setattr(core.sys, "argv", ["shellscripts", "shellinit"])

    assert core.main() == 0  # nosec B101 # pytest assertion

    captured = capsys.readouterr()
    assert captured.out.splitlines()[-1] == _ACTIVATION_HINT  # nosec B101 # pytest assertion
    assert captured.err == ""  # nosec B101 # pytest assertion


@pytest.mark.parametrize(
    ("arguments", "expected_code"),
    [(["-h"], 0), ([], 1)],
)
def test_run_prints_no_hint_on_help_or_failure(home, capsys, arguments, expected_code):
    """@brief Help and failure paths print neither the hint nor the warning.

    @satisfies TST-029, REQ-212, REQ-207
    """
    (home / ".local" / "bin").mkdir(parents=True)
    (home / ".selected_editor").mkdir()

    assert shellinit.run(arguments) == expected_code  # nosec B101 # pytest assertion

    captured = capsys.readouterr()
    assert _ACTIVATION_HINT not in captured.out  # nosec B101 # pytest assertion
    assert "is not on your PATH" not in captured.err  # nosec B101 # pytest assertion

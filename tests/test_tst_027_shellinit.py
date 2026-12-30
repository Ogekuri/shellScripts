"""@brief Verify shellinit using isolated home directories and packaged resources.

@satisfies TST-027, PRJ-011, DES-078, DES-079, REQ-205, REQ-206, REQ-207, REQ-208
"""

import os
import re
from importlib.resources import files

import pytest

from shell_scripts import core
from shell_scripts.commands import shellinit

_DOTFILES = (
    ".bash_aliases",
    ".bash_info",
    ".bash_logout",
    ".bash_profile",
    ".bashrc",
    ".dir_colors",
    ".ident",
    ".profile",
    ".selected_editor",
)


@pytest.fixture()
def home(tmp_path, monkeypatch):
    """@brief Point HOME at an isolated path containing spaces.

    @satisfies TST-027
    """
    isolated_home = tmp_path / "custom home"
    isolated_home.mkdir()
    monkeypatch.setenv("HOME", str(isolated_home))
    monkeypatch.setenv("USER", "another-user")
    return isolated_home


def test_installs_exact_bundle_and_replaces_link_entries(home, tmp_path, monkeypatch):
    """@brief Install via CLI, replacing regular files and link entries on repeat.

    @satisfies TST-027, PRJ-011, DES-078, REQ-205, REQ-206, REQ-208
    """
    outside = tmp_path / "outside the home"
    outside.write_bytes(b"keep external content")
    outside_directory = tmp_path / "outside directory"
    outside_directory.mkdir()
    (home / ".bash_aliases").symlink_to(outside)
    (home / ".bash_info").symlink_to(outside_directory, target_is_directory=True)
    (home / ".bash_logout").symlink_to(tmp_path / "missing target")
    os.link(outside, home / ".profile")
    (home / ".bashrc").write_bytes(b"replace")
    (home / ".unrelated").write_bytes(b"keep")

    monkeypatch.setattr(core, "check_for_updates", lambda _version: None)
    monkeypatch.setattr(core, "load_runtime_config", lambda: None)
    monkeypatch.setattr(core.sys, "argv", ["shellscripts", "shellinit"])
    assert core.main() == 0  # nosec B101 # pytest assertion
    assert core.main() == 0  # nosec B101 # pytest assertion

    bundle = files("shell_scripts").joinpath("shell_init")
    assert {path.name for path in home.iterdir()} == set(_DOTFILES) | {".unrelated"}  # nosec B101 # pytest assertion
    for name in _DOTFILES:
        target = home / name
        assert target.is_file()  # nosec B101 # pytest assertion
        assert not target.is_symlink()  # nosec B101 # pytest assertion
        assert target.read_bytes() == bundle.joinpath(name).read_bytes()  # nosec B101 # pytest assertion
    assert outside.read_bytes() == b"keep external content"  # nosec B101 # pytest assertion
    assert (home / ".unrelated").read_bytes() == b"keep"  # nosec B101 # pytest assertion
    assert list(outside_directory.iterdir()) == []  # nosec B101 # pytest assertion


@pytest.mark.parametrize(
    ("arguments", "command_help"),
    [
        ([], False),
        (["--help", "shellinit"], True),
        (["shellinit", "-h"], True),
        (["shellinit", "--help"], True),
    ],
)
def test_help_identifies_command_and_overwrites(
    home, capsys, monkeypatch, arguments, command_help
):
    """@brief Show help without writing files.

    @satisfies TST-027, PRJ-011, REQ-208
    """
    monkeypatch.setattr(core, "check_for_updates", lambda _version: None)
    monkeypatch.setattr(core, "load_runtime_config", lambda: None)
    monkeypatch.setattr(core.sys, "argv", ["shellscripts", *arguments])

    assert core.main() == 0  # nosec B101 # pytest assertion

    captured = capsys.readouterr()
    assert "shellinit" in captured.out  # nosec B101 # pytest assertion
    if command_help:
        assert "overwritten" in captured.out  # nosec B101 # pytest assertion
        assert all(name in captured.out for name in _DOTFILES)  # nosec B101 # pytest assertion
    assert list(home.iterdir()) == []  # nosec B101 # pytest assertion


def test_rejects_unexpected_argument(home, capsys):
    """@brief Invalid arguments fail before copying resources.

    @satisfies TST-027, REQ-207
    """
    assert shellinit.run(["unexpected"]) == 1  # nosec B101 # pytest assertion

    assert "accepts no arguments" in capsys.readouterr().err  # nosec B101 # pytest assertion
    assert list(home.iterdir()) == []  # nosec B101 # pytest assertion


def test_missing_resource_keeps_existing_files(home, tmp_path, monkeypatch, capsys):
    """@brief A missing final resource prevents every write to target entries.

    @satisfies TST-027, DES-078, REQ-206, REQ-207
    """
    package = tmp_path / "incomplete package"
    bundle = package / "shell_init"
    bundle.mkdir(parents=True)
    for name in _DOTFILES[:-1]:
        (bundle / name).write_bytes(b"new")
    existing = home / ".bash_aliases"
    existing.write_bytes(b"original")
    monkeypatch.setattr(shellinit, "files", lambda _package: package)

    assert shellinit.run([]) == 1  # nosec B101 # pytest assertion

    assert _DOTFILES[-1] in capsys.readouterr().err  # nosec B101 # pytest assertion
    assert existing.read_bytes() == b"original"  # nosec B101 # pytest assertion
    assert set(home.iterdir()) == {existing}  # nosec B101 # pytest assertion


def test_directory_collision_keeps_existing_files(home, capsys):
    """@brief An existing final directory fails before replacing any dotfiles.

    @satisfies TST-027, REQ-206, REQ-207
    """
    existing = home / ".bash_aliases"
    existing.write_bytes(b"original")
    conflicting_directory = home / ".selected_editor"
    conflicting_directory.mkdir()

    assert shellinit.run([]) == 1  # nosec B101 # pytest assertion

    assert "Destination is a directory" in capsys.readouterr().err  # nosec B101 # pytest assertion
    assert existing.read_bytes() == b"original"  # nosec B101 # pytest assertion
    assert set(home.iterdir()) == {existing, conflicting_directory}  # nosec B101 # pytest assertion


def test_bundle_contains_portable_defaults():
    """@brief Catch hardcoded home paths and common sensitive file content.

    @satisfies TST-027, DES-078, DES-079
    """
    bundle = files("shell_scripts").joinpath("shell_init")
    forbidden = re.compile(
        r"-----BEGIN [^-]*PRIVATE KEY-----|[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}"
        r"|/(?:home|Users)/|/root(?:/|\b)|(?:TOKEN|PASSWORD|SECRET|API_KEY)\s*=",
        re.IGNORECASE,
    )
    assert {path.name for path in bundle.iterdir()} == set(_DOTFILES)  # nosec B101 # pytest assertion
    for name in _DOTFILES:
        contents = bundle.joinpath(name).read_text(encoding="utf-8")
        assert not forbidden.search(contents), name  # nosec B101 # pytest assertion
        if name == ".ident":
            assert all(line.startswith("#") for line in contents.splitlines())  # nosec B101 # pytest assertion


def test_cli_rejects_retired_remote_command(home, capsys, monkeypatch):
    """@brief Route the retired remote command through unknown-command handling.

    @satisfies PRJ-003, PRJ-011, REQ-002
    """
    monkeypatch.setattr(core, "check_for_updates", lambda _version: None)
    monkeypatch.setattr(core, "load_runtime_config", lambda: None)
    monkeypatch.setattr(core.sys, "argv", ["shellscripts", "shellsetup"])

    assert core.main() == 1  # nosec B101 # pytest assertion

    captured = capsys.readouterr()
    assert "Unknown command: shellsetup" in captured.err  # nosec B101 # pytest assertion
    assert "shellsetup" not in captured.out  # nosec B101 # pytest assertion
    assert "shellinit" in captured.out  # nosec B101 # pytest assertion
    assert list(home.iterdir()) == []  # nosec B101 # pytest assertion

"""@brief Verify shellinit using isolated home directories and packaged resources.

@satisfies TST-027, PRJ-011, DES-078, DES-079, DES-080, REQ-205, REQ-206, REQ-207, REQ-208, REQ-209, REQ-210
"""

import json
import os
import re
from importlib.resources import files
from pathlib import Path

import pytest

from shell_scripts import __version__, core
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
        (bundle / name).write_text(f"# shellScripts VERSION: {__version__}\nnew\n")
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


def test_reports_versions_and_preserves_equal_or_newer_dotfiles(home, capsys):
    """@brief Update only old and unversioned entries and report actual versions.

    @satisfies TST-027, REQ-205, REQ-206, REQ-210
    """
    major, minor, _patch = __version__.split(".")
    newer = f"{major}.{10 ** (len(minor) + 1)}.0"
    same_content = f"# shellScripts VERSION: {__version__}\nlocal edit\n"
    newer_content = f"# shellScripts VERSION: {newer}\nlocal edit\n"
    (home / ".bash_aliases").write_text("# shellScripts VERSION: 0.0.0\n")
    (home / ".bash_info").write_text(same_content)
    (home / ".bash_logout").write_text(newer_content)
    (home / ".bash_profile").write_text("# no shellscripts release marker\n")
    missing_target = home / "missing-target"
    (home / ".bashrc").symlink_to(missing_target)

    assert shellinit.run([]) == 0  # nosec B101 # pytest assertion

    bundle = files("shell_scripts").joinpath("shell_init")
    captured = capsys.readouterr().out.splitlines()
    assert captured[: len(_DOTFILES)] == [  # nosec B101 # pytest assertion
        f".bash_aliases: 0.0.0 -> {__version__} (updated)",
        f".bash_info: {__version__} -> {__version__} (skipped)",
        f".bash_logout: {newer} -> {newer} (skipped)",
        f".bash_profile: unknown -> {__version__} (updated)",
        f".bashrc: unknown -> {__version__} (updated)",
        f".dir_colors: missing -> {__version__} (installed)",
        f".ident: missing -> {__version__} (installed)",
        f".profile: missing -> {__version__} (installed)",
        f".selected_editor: missing -> {__version__} (installed)",
    ]
    assert "Installed 7" in captured[len(_DOTFILES)]  # nosec B101 # pytest assertion
    assert captured[len(_DOTFILES) + 1 :] == ["Open a new terminal or run '. ~/.bashrc' to load the installed configuration."]  # nosec B101 # pytest assertion
    assert (home / ".bash_info").read_text() == same_content  # nosec B101 # pytest assertion
    assert (home / ".bash_logout").read_text() == newer_content  # nosec B101 # pytest assertion
    assert not (home / ".bashrc").is_symlink()  # nosec B101 # pytest assertion
    assert not missing_target.exists()  # nosec B101 # pytest assertion
    for filename in set(_DOTFILES) - {".bash_info", ".bash_logout"}:
        assert (home / filename).read_bytes() == bundle.joinpath(filename).read_bytes()  # nosec B101 # pytest assertion

    assert shellinit.run([]) == 0  # nosec B101 # pytest assertion
    second_run = capsys.readouterr().out.splitlines()
    assert all(line.endswith("(skipped)") for line in second_run[: len(_DOTFILES)])  # nosec B101 # pytest assertion
    assert "Installed 0" in second_run[len(_DOTFILES)]  # nosec B101 # pytest assertion
    assert second_run[len(_DOTFILES) + 1 :] == ["Open a new terminal or run '. ~/.bashrc' to load the installed configuration."]  # nosec B101 # pytest assertion


def test_rejects_malformed_local_version_before_installing(home, capsys):
    """@brief An explicit malformed marker aborts before any replacement.

    @satisfies TST-027, REQ-206, REQ-207
    """
    original = home / ".bash_aliases"
    original.write_bytes(b"original")
    invalid = home / ".selected_editor"
    invalid.write_bytes(b"# shellScripts VERSION: 0.28.0-rc.1\n")

    assert shellinit.run([]) == 1  # nosec B101 # pytest assertion

    captured = capsys.readouterr()
    assert "Malformed version marker" in captured.err  # nosec B101 # pytest assertion
    assert invalid.name in captured.err  # nosec B101 # pytest assertion
    assert set(home.iterdir()) == {original, invalid}  # nosec B101 # pytest assertion
    assert original.read_bytes() == b"original"  # nosec B101 # pytest assertion


def test_rejects_unreadable_local_file_before_installing(home, capsys, monkeypatch):
    """@brief Reading a local marker can fail without changing other entries.

    @satisfies TST-027, REQ-206, REQ-207
    """
    unreadable = home / ".selected_editor"
    unreadable.write_bytes(b"unreadable data")
    open_file = os.open

    def deny_read(path, *args, **kwargs):
        if path == unreadable:
            raise PermissionError(f"Permission denied: {path}")
        return open_file(path, *args, **kwargs)

    monkeypatch.setattr(shellinit.os, "open", deny_read)

    assert shellinit.run([]) == 1  # nosec B101 # pytest assertion

    assert unreadable.name in capsys.readouterr().err  # nosec B101 # pytest assertion
    assert set(home.iterdir()) == {unreadable}  # nosec B101 # pytest assertion


def test_rejects_named_pipe_before_installing(home, capsys):
    """@brief Refuse a special destination entry without reading from it.

    @satisfies TST-027, REQ-206, REQ-207
    """
    named_pipe = home / ".selected_editor"
    os.mkfifo(named_pipe)

    assert shellinit.run([]) == 1  # nosec B101 # pytest assertion

    assert "Destination is not a regular file" in capsys.readouterr().err  # nosec B101 # pytest assertion
    assert list(home.iterdir()) == [named_pipe]  # nosec B101 # pytest assertion


def test_checks_bundle_version_before_skipping_local_file(home, tmp_path, monkeypatch, capsys):
    """@brief Reject even an unused bundle resource with the wrong release marker.

    @satisfies TST-027, REQ-206, REQ-207, REQ-209
    """
    package = tmp_path / "mismatched package"
    bundle = package / "shell_init"
    bundle.mkdir(parents=True)
    for name in _DOTFILES[:-1]:
        (bundle / name).write_text(f"# shellScripts VERSION: {__version__}\n")
    (bundle / _DOTFILES[-1]).write_text("# shellScripts VERSION: 0.0.0\n")
    local = home / _DOTFILES[-1]
    untouched = f"# shellScripts VERSION: {__version__}\nkeep local edit\n"
    local.write_text(untouched)
    monkeypatch.setattr(shellinit, "files", lambda _package: package)

    assert shellinit.run([]) == 1  # nosec B101 # pytest assertion

    assert f"Bundled {local.name} must declare version {__version__}" in capsys.readouterr().err  # nosec B101 # pytest assertion
    assert local.read_text() == untouched  # nosec B101 # pytest assertion
    assert list(home.iterdir()) == [local]  # nosec B101 # pytest assertion


def test_reports_completed_entries_when_a_replace_fails(home, monkeypatch, capsys):
    """@brief Report successful replacements only after committing them.

    @satisfies TST-027, REQ-206, REQ-207, REQ-210
    """
    replace_file = Path.replace

    def fail_replacement(path, target):
        if target == home / ".bash_info":
            raise PermissionError("test replacement failure")
        return replace_file(path, target)

    monkeypatch.setattr(Path, "replace", fail_replacement)

    assert shellinit.run([]) == 1  # nosec B101 # pytest assertion

    captured = capsys.readouterr()
    assert captured.out.splitlines() == [f".bash_aliases: missing -> {__version__} (installed)"]  # nosec B101 # pytest assertion
    assert "Could not replace .bash_info" in captured.err  # nosec B101 # pytest assertion
    assert set(home.iterdir()) == {home / ".bash_aliases"}  # nosec B101 # pytest assertion


def test_release_rule_bumps_all_bundled_dotfile_versions():
    """@brief Detect release rules or dotfile markers that cannot bump together.

    @satisfies TST-027, DES-080, REQ-209
    """
    root = Path(__file__).resolve().parents[1]
    configuration = json.loads((root / ".galias.conf").read_text())
    rule, = (rule for rule in configuration["ver_rules"] if "shell_init" in rule["pattern"])
    paths = sorted(root.glob(rule["pattern"]))
    assert [path.name for path in paths] == sorted(_DOTFILES)  # nosec B101 # pytest assertion
    regex = re.compile(rule["regex"])
    for path in paths:
        text = path.read_text(encoding="utf-8")
        match, = regex.finditer(text)
        assert match.start() == 0 and match.groups() == (__version__,)  # nosec B101 # pytest assertion
        start, end = match.span(1)
        updated = text[:start] + "987.654.321" + text[end:]
        assert updated.splitlines()[0] == "# shellScripts VERSION: 987.654.321"  # nosec B101 # pytest assertion
        assert updated.splitlines()[1:] == text.splitlines()[1:]  # nosec B101 # pytest assertion

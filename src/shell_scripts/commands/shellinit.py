"""@brief Install or update the bundled configuration files for the local shell.

@details Compare local and bundled versions before staging updates in the home
directory, then atomically replace selected entries on the same filesystem.
@satisfies PRJ-011, PRJ-012, DES-078, DES-079, DES-080, REQ-205, REQ-206, REQ-209, REQ-210, REQ-212, REQ-213
"""

import os
import re
import stat
from contextlib import ExitStack
from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory

from shell_scripts import __version__
from shell_scripts.utils import print_error, print_success, print_warn
from shell_scripts.version_check import _compare_versions

## @var DESCRIPTION
#  @brief Command description displayed in global CLI help.
#  @satisfies PRJ-011
DESCRIPTION = "Install or update bundled shell dotfiles in your home directory."

## @var _USER_BIN_DIR
#  @brief Home-relative directory receiving the `uv tool install` console scripts.
#  @satisfies PRJ-012, REQ-213
_USER_BIN_DIR = ".local/bin"

## @var _ACTIVATION_HINT
#  @brief English guidance printed after a successful run.
#  @satisfies REQ-212
_ACTIVATION_HINT = "Open a new terminal or run '. ~/.bashrc' to load the installed configuration."

## @var _OFF_PATH_WARNING
#  @brief English warning template naming the user bin directory missing from `PATH`.
#  @satisfies REQ-213
_OFF_PATH_WARNING = "{} is not on your PATH; open a new terminal or run '. ~/.bashrc' to add it."

## @var _DOTFILES
#  @brief Package resource names and their corresponding home directory names.
#  @satisfies DES-079, REQ-205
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

_VERSION_PREFIX = b"# shellScripts VERSION:"
_VERSION_HEADER = re.compile(_VERSION_PREFIX + rb" ([0-9]+\.[0-9]+\.[0-9]+)")
_HEADER_LIMIT = 256


def print_help(version: str) -> None:
    """@brief Display command usage, destination names, and overwrite behavior.

    @param version {str} CLI version displayed in the usage line.
    @return {None} Writes to stdout.
    @satisfies PRJ-011, REQ-208
    """
    print(f"Usage: shellscripts shellinit ({version})")
    print()
    print("Install or update these bundled files in your home directory:")
    print("  " + ", ".join(_DOTFILES))
    print("Missing files are installed. Older and unversioned entries are overwritten.")
    print("Symbolic links are treated as unversioned and replaced with regular files.")
    print("Files at the bundled version or a newer version are kept.")
    print("Each result shows the previous and final version.")
    print("Use -h or --help to display this help.")


def _read_version(header: bytes, origin: str) -> str:
    """@brief Parse a first-line release comment or return the migration label.

    @throws {ValueError} When an explicit version comment is malformed.
    @satisfies DES-080, REQ-205, REQ-207, REQ-209, REQ-210
    """
    if not header.startswith(_VERSION_PREFIX):
        return "unknown"
    match = _VERSION_HEADER.fullmatch(header.removesuffix(b"\n").removesuffix(b"\r"))
    if match is None or len(header) >= _HEADER_LIMIT:
        raise ValueError(f"Malformed version marker in {origin}.")
    return match[1].decode("ascii")


def _local_version(destination: Path) -> str:
    """@brief Inspect a local version without following a symbolic link.

    @satisfies REQ-205, REQ-206, REQ-207, REQ-210
    """
    try:
        mode = destination.lstat().st_mode
    except FileNotFoundError:
        return "missing"
    if stat.S_ISLNK(mode):
        return "unknown"
    if stat.S_ISDIR(mode):
        raise IsADirectoryError(f"Destination is a directory: {destination}")
    if not stat.S_ISREG(mode):
        raise OSError(f"Destination is not a regular file: {destination}")

    # The entry may have changed since lstat. Do not follow replacement links or
    # block opening a FIFO, and check the file type again on the open descriptor.
    descriptor = os.open(destination, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(descriptor, "rb") as current:
        if not stat.S_ISREG(os.fstat(current.fileno()).st_mode):
            raise OSError(f"Destination is not a regular file: {destination}")
        return _read_version(current.readline(_HEADER_LIMIT), str(destination))


def _is_on_path(directory: Path, search_path: str) -> bool:
    """@brief Test whether one directory is listed in a `PATH` search value.

    @details Compares each entry lexically after path normalization; empty entries
    denoting the current directory never match. Time complexity O(n) over n entries.
    @param directory {Path} Directory to look up.
    @param search_path {str} Raw `os.pathsep`-separated search path value.
    @return {bool} True when one entry equals `directory`.
    @satisfies REQ-213
    """
    return any(entry and Path(entry) == directory for entry in search_path.split(os.pathsep))


def _print_activation_hint(home: Path) -> None:
    """@brief Print the activation hint and warn when the user bin directory is off `PATH`.

    @details Reads `PATH` from the process environment; writes the hint to stdout and
    the warning to stderr, and stays silent when the directory is absent or already on `PATH`.
    @param home {Path} Home directory receiving the installed dotfiles.
    @return {None} Writes to stdout and stderr.
    @satisfies PRJ-012, REQ-212, REQ-213
    """
    print(_ACTIVATION_HINT)
    user_bin = home / _USER_BIN_DIR
    if os.path.isdir(user_bin) and not _is_on_path(user_bin, os.environ.get("PATH", "")):
        print_warn(_OFF_PATH_WARNING.format(user_bin))


def _install_dotfiles(home: Path) -> int:
    """@brief Validate the bundle, stage updates, and report completed operations.

    @param home {Path} Home directory containing the destination entries.
    @return {int} Number of destination entries installed.
    @throws {OSError} When files cannot be read or installed.
    @throws {ValueError} When a version marker is invalid or disagrees with the release.
    @satisfies DES-078, DES-080, REQ-205, REQ-206, REQ-207, REQ-209, REQ-210
    """
    bundle = files("shell_scripts").joinpath("shell_init")
    versions: dict[str, str] = {}
    updates: dict[str, bytes] = {}
    for filename in _DOTFILES:
        payload = bundle.joinpath(filename).read_bytes()
        header = payload[:_HEADER_LIMIT].partition(b"\n")[0]
        if _read_version(header, f"bundled {filename}") != __version__:
            raise ValueError(f"Bundled {filename} must declare version {__version__}.")

        previous = _local_version(home / filename)
        versions[filename] = previous
        if previous in ("missing", "unknown") or _compare_versions(previous, __version__):
            updates[filename] = payload

    with ExitStack() as cleanup:
        staging = None
        if updates:
            staging = Path(cleanup.enter_context(TemporaryDirectory(prefix=".shellinit-", dir=home)))
            for filename, payload in updates.items():
                (staging / filename).write_bytes(payload)

        for filename, previous in versions.items():
            if staging is not None and filename in updates:
                try:
                    (staging / filename).replace(home / filename)
                except OSError as error:
                    raise OSError(f"Could not replace {filename}: {error}") from error
                outcome = "installed" if previous == "missing" else "updated"
                print(f"{filename}: {previous} -> {__version__} ({outcome})")
            else:
                print(f"{filename}: {previous} -> {previous} (skipped)")

    return len(updates)


def run(args: list[str]) -> int:
    """@brief Install selected dotfiles on an argumentless invocation or show help.

    @param args {list[str]} Optional command help flag.
    @return {int} Zero for successful installation or help, one for an error.
    @satisfies PRJ-011, REQ-205, REQ-207, REQ-208, REQ-210, REQ-212, REQ-213
    """
    if args in (["-h"], ["--help"]):
        print_help(__version__)
        return 0
    if args:
        print_error("shellinit accepts no arguments.")
        print_help(__version__)
        return 1

    try:
        home = Path.home()
        installed_count = _install_dotfiles(home)
    except (OSError, RuntimeError, ValueError) as error:
        print_error(f"Could not initialize shell configuration: {error}")
        return 1

    print_success(f"Installed {installed_count} shell configuration files in {home}.")
    _print_activation_hint(home)
    return 0

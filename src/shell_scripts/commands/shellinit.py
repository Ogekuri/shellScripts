"""@brief Install the bundled configuration files for the local shell.

@details Stage the complete bundle in a temporary directory in the current
home, then replace each destination with a regular file on the same filesystem.
@satisfies PRJ-011, DES-078, DES-079, REQ-205, REQ-206
"""

from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory

from shell_scripts import __version__
from shell_scripts.utils import print_error, print_success

## @var DESCRIPTION
#  @brief Command description displayed in global CLI help.
#  @satisfies PRJ-011
DESCRIPTION = "Install bundled shell dotfiles in your home directory."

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


def print_help(version: str) -> None:
    """@brief Display command usage, destination names, and overwrite behavior.

    @param version {str} CLI version displayed in the usage line.
    @return {None} Writes to stdout.
    @satisfies PRJ-011, REQ-208
    """
    print(f"Usage: shellscripts shellinit ({version})")
    print()
    print("Install these bundled files in your home directory:")
    print("  " + ", ".join(_DOTFILES))
    print("Existing entries with those names are overwritten, including symbolic links.")
    print("Use -h or --help to display this help.")


def _install_dotfiles(home: Path) -> None:
    """@brief Stage the complete bundle before replacing any home entries.

    @param home {Path} Home directory containing the destination entries.
    @throws {OSError} When resources cannot be read or entries cannot be replaced.
    @satisfies DES-078, REQ-205, REQ-206
    """
    bundle = files("shell_scripts").joinpath("shell_init")
    with TemporaryDirectory(prefix=".shellinit-", dir=home) as staging_path:
        staging = Path(staging_path)
        for filename in _DOTFILES:
            destination = home / filename
            if not destination.is_symlink() and destination.is_dir():
                raise IsADirectoryError(f"Destination is a directory: {destination}")
            (staging / filename).write_bytes(bundle.joinpath(filename).read_bytes())

        for filename in _DOTFILES:
            (staging / filename).replace(home / filename)


def run(args: list[str]) -> int:
    """@brief Install the bundle on an argumentless invocation or show help.

    @param args {list[str]} Optional command help flag.
    @return {int} Zero for successful installation or help, one for an error.
    @satisfies PRJ-011, REQ-205, REQ-207, REQ-208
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
        _install_dotfiles(home)
    except (OSError, RuntimeError) as error:
        print_error(f"Could not initialize shell configuration: {error}")
        return 1

    print_success(f"Installed {len(_DOTFILES)} shell configuration files in {home}.")
    return 0

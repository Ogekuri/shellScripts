"""@brief Copy local shell dotfiles to a remote host via scp.

@details Transfers the declared shell dotfiles from the local home directory
to one remote destination, overwriting any existing remote file. Local
symlinks are dereferenced before transfer so the remote destination always
receives regular file content, never links. Prints one evidence line per
dotfile containing the filename, the transfer outcome token, and the declared
English function description.
@satisfies PRJ-010, DES-077, REQ-198, REQ-200, REQ-201, REQ-202, REQ-203
"""

import os
import re
import subprocess  # nosec B404 # intentional subprocess delegation
from dataclasses import dataclass
from pathlib import Path

from shell_scripts.utils import (
    BRIGHT_GREEN,
    BRIGHT_RED,
    c,
    print_error,
    print_info,
    require_commands,
)

## @var PROGRAM
#  @brief CLI program identifier used in usage text.
#  @satisfies DES-008
PROGRAM = "shellscripts"
## @var DESCRIPTION
#  @brief Command description exposed in global help index.
#  @satisfies PRJ-002, DES-008, PRJ-010
DESCRIPTION = "Copy local shell dotfiles to a remote host via scp."


@dataclass(frozen=True)
class DotfileSpec:
    """@brief Declarative definition of one dotfile transferred by `shellsetup`.

    @details Immutable registry record binding the home-relative dotfile name
    to its English function description; the record drives both the transfer
    pipeline order and the evidence output rendering.
    @satisfies DES-077
    """

    filename: str
    description: str


## @var DOTFILES
#  @brief Ordered registry of dotfiles transferred by `shellsetup`.
#  @details Single source of truth for the transfer pipeline and the evidence
#  output; every entry pairs the home-relative dotfile name with its English
#  function description.
#  @satisfies DES-077, REQ-201, REQ-202
DOTFILES: tuple[DotfileSpec, ...] = (
    DotfileSpec(".bash_aliases", "User-defined Bash aliases and command shortcuts."),
    DotfileSpec(".bash_info", "Custom Bash environment information sourced by .bashrc."),
    DotfileSpec(".bash_logout", "Cleanup commands executed by Bash on login-shell exit."),
    DotfileSpec(".bash_profile", "Bash login-shell startup configuration."),
    DotfileSpec(".bashrc", "Bash interactive shell startup configuration."),
    DotfileSpec(".dir_colors", "ls color palette consumed by dircolors."),
    DotfileSpec(".ident", "Personal identification data (name and e-mail address)."),
    DotfileSpec(".profile", "Generic login-shell environment initialization."),
    DotfileSpec(".selected_editor", "Default editor selection for sensible-editor."),
)

## @var DESTINATION_PATTERN
#  @brief Anchored remote-destination validation regex.
#  @details Accepts `[username@]hostname` and `[username@]ip-address` forms;
#  rejects colons, slashes, whitespace, and any remote path component so the
#  scp target is always exactly `<destination>:<filename>`.
#  @satisfies REQ-198
DESTINATION_PATTERN = re.compile(
    r"^(?:[A-Za-z0-9._-]+@)?(?:\d{1,3}(?:\.\d{1,3}){3}"
    r"|[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)*)$"
)

## @var NAME_COLUMN_WIDTH
#  @brief Fixed filename column width for evidence-line alignment.
#  @details Covers the longest declared dotfile name (`.selected_editor`).
#  @satisfies REQ-202
NAME_COLUMN_WIDTH = 18

## @var OUTCOME_COPIED
#  @brief Outcome token printed after a successful scp transfer.
#  @satisfies REQ-202
OUTCOME_COPIED = "OK"

## @var OUTCOME_FAILED
#  @brief Outcome token printed after a failed scp transfer.
#  @satisfies REQ-202
OUTCOME_FAILED = "FAILED"

## @var OUTCOME_MISSING
#  @brief Outcome token printed when a declared dotfile is absent locally.
#  @satisfies REQ-202
OUTCOME_MISSING = "MISSING"


def _print_result(spec: DotfileSpec, outcome: str) -> None:
    """@brief Print one aligned per-dotfile evidence line.

    @details Renders the dotfile name left-justified to `NAME_COLUMN_WIDTH`,
    the color-coded outcome token padded to a fixed column, and the declared
    English function description. Time complexity O(1).
    @param spec {DotfileSpec} Processed dotfile record.
    @param outcome {str} Outcome token (`OK`, `FAILED`, or `MISSING`).
    @return {None} Writes to stdout.
    @satisfies REQ-202
    """
    color = BRIGHT_GREEN if outcome == OUTCOME_COPIED else BRIGHT_RED
    status = c(outcome.ljust(7), color)
    print(f"{spec.filename:<{NAME_COLUMN_WIDTH}} {status}  {spec.description}")


def _transfer_dotfile(destination: str, spec: DotfileSpec, source: Path) -> bool:
    """@brief Transfer one dotfile to the remote destination via scp.

    @details Builds the argv vector `[scp, <source>, <destination>:<filename>]`
    using the symlink-dereferenced source path, executes it through blocking
    `subprocess.run` with inherited stdin and captured stdout/stderr so the
    per-file evidence output stays readable, and surfaces captured stderr as
    one error line on failure. Time complexity O(1) plus transfer latency.
    @param destination {str} Validated remote destination token.
    @param spec {DotfileSpec} Dotfile record being transferred.
    @param source {Path} Real local path with symlinks resolved.
    @return {bool} `True` when scp exits with code 0; `False` otherwise.
    @satisfies REQ-200, REQ-201, REQ-203
    """
    result = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
        ["scp", str(source), f"{destination}:{spec.filename}"],
        stdin=None,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode == 0:
        return True
    stderr_text = result.stderr.strip()
    if stderr_text:
        print_error(stderr_text.splitlines()[-1])
    return False


def print_help(version):
    """@brief Print command usage for `shellsetup`.

    @details Emits deterministic help text describing the accepted destination
    forms, the overwrite and symlink-dereference semantics, and the declared
    dotfile set with function descriptions.
    @param version {str} CLI version string for usage suffix.
    @return {None} Writes help text to stdout.
    @satisfies PRJ-002, DES-008, REQ-198, REQ-204
    """

    print(f"Usage: {PROGRAM} shellsetup <destination> ({version})")
    print()
    print("shellsetup options:")
    print("  <destination>  - Remote target: <username>@<hostname>, <hostname>,")
    print("                   <username>@<ip address>, or <ip address> (required).")
    print("  --help         - Show this help message.")
    print()
    print("Copies each declared dotfile from the home directory to the remote")
    print("home, overwriting existing files. Local symlinks are dereferenced:")
    print("the remote receives regular file content, never links.")
    print()
    print("Transferred files:")
    for spec in DOTFILES:
        print(f"  {spec.filename:<{NAME_COLUMN_WIDTH}}  {spec.description}")


def run(args):
    """@brief Execute the remote shell dotfile deployment pipeline.

    @details Validates the single destination argument against
    `DESTINATION_PATTERN`, validates the `scp` executable, then transfers
    every declared dotfile in registry order, resolving each local path
    through `os.path.realpath` so symlinks are dereferenced before transfer.
    Prints one evidence line per dotfile and returns `0` only when every
    declared dotfile transfer succeeds.
    @param args {list[str]} Expected single destination token, or `-h`/`--help`.
    @return {int} `0` for help or full success; `1` on missing or invalid
    destination, locally missing dotfile, or failed transfer.
    @throws {SystemExit} Terminates via `require_commands` when `scp` is not executable.
    @satisfies REQ-198, REQ-199, REQ-200, REQ-201, REQ-203, REQ-204, REQ-055, REQ-056
    """
    if len(args) == 1 and args[0] in ("-h", "--help"):
        print_help("")
        return 0

    if len(args) != 1 or not DESTINATION_PATTERN.match(args[0]):
        print_error(
            "Invalid destination: expected <username>@<hostname>, <hostname>,"
            " <username>@<ip address>, or <ip address>."
        )
        print_help("")
        return 1

    require_commands("scp")

    destination = args[0]
    home = Path.home()
    print_info(f"Copying shell dotfiles to {destination} ...")
    failure = False
    for spec in DOTFILES:
        source = Path(os.path.realpath(home / spec.filename))
        if not source.is_file():
            _print_result(spec, OUTCOME_MISSING)
            failure = True
            continue
        if _transfer_dotfile(destination, spec, source):
            _print_result(spec, OUTCOME_COPIED)
        else:
            _print_result(spec, OUTCOME_FAILED)
            failure = True
    return 1 if failure else 0

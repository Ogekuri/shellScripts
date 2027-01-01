"""@brief Mistral Vibe CLI launcher in YOLO mode via the shared registry launcher.

@details Thin YOLO command module binding the `vibe` registry record and
delegating executable validation, inline help rendering, and blocking
subprocess invocation to `_yolo_common`. Performs no Git repository root
validation and no process-environment mutation.
@satisfies REQ-211, DES-030, DES-031, DES-008
"""

from shell_scripts.commands._yolo_common import (
    get_yolo_spec,
    print_yolo_help,
    run_yolo_cli,
)

## @var DESCRIPTION
#  @brief One-line command description for dispatcher help surfaces.
#  @details Exposed by command registry introspection (`get_all_commands`).
DESCRIPTION = "Launch Mistral Vibe CLI in the project context."
## @var SPEC
#  @brief Declarative YOLO CLI record bound to the `vibe` command token.
#  @satisfies DES-030, REQ-211
SPEC = get_yolo_spec("vibe")


def print_help(version: str) -> None:
    """@brief Print command-specific help for `vibe`.

    @details Delegates to the shared YOLO help renderer, which emits the
    executed option documentation and the alphabetical YOLO CLI registry.
    Time complexity O(n) over registered YOLO CLI record count.
    @param version {str} CLI version string propagated by dispatcher.
    @return {None} Writes help text to stdout.
    @satisfies DES-008, REQ-086, REQ-092
    """
    print_yolo_help(SPEC.command, version, DESCRIPTION)


def run(args: list[str]) -> int:
    """@brief Launch Mistral Vibe CLI in YOLO mode after executable validation.

    @details Delegates to the shared YOLO runner executing `vibe --yolo` plus
    pass-through args through blocking subprocess run with inherited stdio
    and no Git repository root validation. Time complexity O(n) over forwarded
    argument count.
    @param args {list[str]} Additional CLI args forwarded to Mistral Vibe.
    @return {int} Child process return code.
    @satisfies REQ-211, REQ-055, REQ-056, REQ-064
    """
    return run_yolo_cli(SPEC.command, args)

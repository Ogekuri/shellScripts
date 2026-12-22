"""HDT unit tests for the program-wide ASCII table style contracts.

Static Analysis (HDT Generator mode; new coverage for new style contracts):
- UUT list:
  - `config_cli._render_box_table` (Level 0; pure renderer returning the
    rendered table line list, no I/O).
  - `config_cli.do_print` (Level 1; bootstraps the configuration file, loads
    the effective configuration, and renders collection box tables through
    `_render_box_table`).
- Call graph (approximate):
  `do_print -> _ensure_bootstrap -> _atomic_write_text -> get_config_path`;
  `do_print -> load_runtime_config -> get_config_path`;
  `do_print -> _render_print_children -> _render_box_table`.
- External dependencies to isolate:
  - Filesystem: HOME is redirected to `tmp_path` via monkeypatch so the
    bootstrapped configuration file lives inside the test-owned tree.
  - Terminal: output is captured with `capsys`; pytest stdout is not a TTY,
    so emitted lines carry no ANSI escapes.
- Determinism: the renderer is pure; the composed test relies only on the
  hardcoded `DEFAULT_RUNTIME_CONFIG` payload, which ships non-empty map and
  primitive-array collections that render box tables.
- Scope note: tree connectors (`├──`, `└──`, `│`) used by `--print` belong to
  the tree rendering contract, not to tables; they are excluded from the
  integration square-corner absence check.

Test Matrix:
| UUT               | Level | Scenario                  | Assert (expected)                                   |
|-------------------|-------|---------------------------|-----------------------------------------------------|
| _render_box_table | 0     | happy: two columns        | rounded corners, double-line separator, no square   |
| _render_box_table | 0     | boundary: three columns   | one junction per internal column per frame line     |
| _render_box_table | 0     | boundary: empty body      | frame and separator stay rounded and double-line    |
| do_print          | 1     | happy: default config     | rounded corners plus separator glyphs, no square    |

@satisfies DES-071, DES-072, DES-073, TST-026
"""

from __future__ import annotations

import pytest

from shell_scripts import config_cli

_ROUNDED_CORNERS = ("╭", "╮", "╰", "╯")
_DOUBLE_SEPARATOR_GLYPHS = ("╞", "╡", "╪", "═")
_FORBIDDEN_RENDERER_GLYPHS = ("┌", "┐", "└", "┘", "├", "┼", "┤")
_FORBIDDEN_PRINT_GLYPHS = ("┌", "┐", "┘")


def _render_sample_table() -> list[str]:
    """@brief Render the fixed two-column sample table.

    @details Calls `config_cli._render_box_table` with one header row and two
    body rows; pure Level 0 invocation without I/O.
    @return {list[str]} Rendered table lines.
    """

    return config_cli._render_box_table(
        ["Sel", "Value"], [["[*]", "dark"], ["[ ]", "light"]], ""
    )


def test_render_box_table_rounded_corner_glyphs() -> None:
    """@brief Verify rounded corner placement on the Level 0 renderer.

    expected_output: top-left `╭`, top-right `╮`, bottom-left `╰`,
      bottom-right `╯`; no square corner or junction glyph anywhere.
    @return {None} Asserts behavioral outcome only.
    @satisfies DES-071
    """

    lines = _render_sample_table()

    assert lines[0][0] == "╭"  # nosec B101 # pytest assertion
    assert lines[0][-1] == "╮"  # nosec B101 # pytest assertion
    assert lines[-1][0] == "╰"  # nosec B101 # pytest assertion
    assert lines[-1][-1] == "╯"  # nosec B101 # pytest assertion
    rendered = "\n".join(lines)
    assert all(corner in rendered for corner in _ROUNDED_CORNERS)  # nosec B101 # pytest assertion
    assert not any(glyph in rendered for glyph in _FORBIDDEN_RENDERER_GLYPHS)  # nosec B101 # pytest assertion


def test_render_box_table_double_line_header_separator() -> None:
    """@brief Verify the double-line header/body separator row.

    expected_output: third line starts `╞`, ends `╡`, crosses columns with
      `╪`, fills runs with `═`, and contains no single-line frame glyphs.
    @return {None} Asserts behavioral outcome only.
    @satisfies DES-073
    """

    lines = _render_sample_table()
    separator = lines[2]

    assert separator[0] == "╞"  # nosec B101 # pytest assertion
    assert separator[-1] == "╡"  # nosec B101 # pytest assertion
    assert separator.count("╪") == 1  # nosec B101 # pytest assertion
    assert "═" in separator  # nosec B101 # pytest assertion
    assert not any(glyph in separator for glyph in ("─", "├", "┼", "┤"))  # nosec B101 # pytest assertion


def test_render_box_table_single_line_frame_glyphs() -> None:
    """@brief Verify single-line frame glyphs outside the header separator.

    expected_output: top and bottom runs use `─` with `┬`/`┴` junctions and
      body rows are framed by `│`.
    @return {None} Asserts behavioral outcome only.
    @satisfies DES-072
    """

    lines = _render_sample_table()
    top, bottom = lines[0], lines[-1]

    assert "┬" in top  # nosec B101 # pytest assertion
    assert "┴" in bottom  # nosec B101 # pytest assertion
    assert top.count("─") > 0  # nosec B101 # pytest assertion
    assert bottom.count("─") > 0  # nosec B101 # pytest assertion
    for row in lines[3:-1]:
        assert row[0] == "│"  # nosec B101 # pytest assertion
        assert row[-1] == "│"  # nosec B101 # pytest assertion


def test_render_box_table_one_junction_per_internal_column() -> None:
    """@brief Verify junction counts on a three-column table.

    expected_output: exactly two `┬` on top, two `╪` on the separator, and
      two `┴` on the bottom.
    @return {None} Asserts behavioral outcome only.
    @satisfies DES-071, DES-072, DES-073
    """

    lines = config_cli._render_box_table(["A", "B", "C"], [["1", "2", "3"]], "")

    assert lines[0].count("┬") == 2  # nosec B101 # pytest assertion
    assert lines[2].count("╪") == 2  # nosec B101 # pytest assertion
    assert lines[-1].count("┴") == 2  # nosec B101 # pytest assertion


def test_render_box_table_empty_body_keeps_style() -> None:
    """@brief Verify style persistence for a header-only table.

    expected_output: rounded frame and double-line separator glyphs unchanged
      with zero body rows.
    @return {None} Asserts behavioral outcome only.
    @satisfies DES-071, DES-072, DES-073
    """

    lines = config_cli._render_box_table(["Key"], [], "")

    assert lines[0][0] == "╭"  # nosec B101 # pytest assertion
    assert lines[0][-1] == "╮"  # nosec B101 # pytest assertion
    assert lines[2][0] == "╞"  # nosec B101 # pytest assertion
    assert lines[2][-1] == "╡"  # nosec B101 # pytest assertion
    assert lines[-1][0] == "╰"  # nosec B101 # pytest assertion
    assert lines[-1][-1] == "╯"  # nosec B101 # pytest assertion


def test_do_print_tables_use_rounded_double_line_style(
    monkeypatch: pytest.MonkeyPatch, tmp_path, capsys
) -> None:
    """@brief Verify `--print` collection tables on the default configuration.

    @details Redirects HOME into the test tree, invokes `do_print` on the
    bootstrapped default configuration whose map and primitive-array leaves
    render box tables, and asserts the glyph sets on the captured output.
    Tree connectors (`├──`, `└──`) are legitimate non-table glyphs and are
    excluded from the square-corner absence check.
    expected_output: return code `0`; rounded corners and separator glyphs
      present; no square table corner glyph present.
    @param monkeypatch {pytest.MonkeyPatch} Fixture performing the patch.
    @param tmp_path {pathlib.Path} Test-owned temporary directory.
    @param capsys {pytest.CaptureFixture} Output capture fixture.
    @return {None} Asserts behavioral outcome only.
    @satisfies DES-071, DES-072, DES-073, TST-026
    """

    monkeypatch.setenv("HOME", str(tmp_path))

    return_code = config_cli.do_print()
    captured = capsys.readouterr().out

    assert return_code == 0  # nosec B101 # pytest assertion
    assert all(glyph in captured for glyph in _ROUNDED_CORNERS)  # nosec B101 # pytest assertion
    assert all(glyph in captured for glyph in _DOUBLE_SEPARATOR_GLYPHS)  # nosec B101 # pytest assertion
    assert not any(glyph in captured for glyph in _FORBIDDEN_PRINT_GLYPHS)  # nosec B101 # pytest assertion

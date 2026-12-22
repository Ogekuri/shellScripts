import errno
import os
import re
import shutil
import subprocess  # nosec B404 # intentional subprocess delegation
import tempfile

from shell_scripts.utils import print_error, require_commands

PROGRAM = "shellscripts"
DESCRIPTION = "Split PDF into chapters by TOC level-1 entries."


def print_help(version):
    print(f"Usage: {PROGRAM} pdf-split-by-toc <document.pdf> ({version})")
    print()
    print("pdf-split-by-toc options:")
    print("  <document.pdf>  - Input PDF file (required).")
    print("  --help          - Show this help message.")


def _parse_level1_toc(dump_content):
    entries = []
    level = title = page = ""
    for line in dump_content.splitlines():
        if line == "BookmarkBegin":
            if level == "1" and page:
                entries.append((int(page), title))
            level = title = page = ""
        elif line.startswith("BookmarkTitle: "):
            title = line[15:]
        elif line.startswith("BookmarkLevel: "):
            level = line.split()[1]
        elif line.startswith("BookmarkPageNumber: "):
            page = line.split()[1]
    if level == "1" and page:
        entries.append((int(page), title))
    return entries


def _extract_toc_for_range(dump_content, start, end):
    lines = []
    level = title = page = ""
    for line in dump_content.splitlines():
        if line == "BookmarkBegin":
            if level and page:
                p = int(page)
                if start <= p <= end:
                    lines.append("BookmarkBegin")
                    if title:
                        lines.append(f"BookmarkTitle: {title}")
                    if level:
                        lines.append(f"BookmarkLevel: {level}")
                    lines.append(f"BookmarkPageNumber: {p - start + 1}")
            level = title = page = ""
        elif line.startswith("BookmarkTitle: "):
            title = line[15:]
        elif line.startswith("BookmarkLevel: "):
            level = line.split()[1]
        elif line.startswith("BookmarkPageNumber: "):
            page = line.split()[1]
    if level and page:
        p = int(page)
        if start <= p <= end:
            lines.append("BookmarkBegin")
            if title:
                lines.append(f"BookmarkTitle: {title}")
            if level:
                lines.append(f"BookmarkLevel: {level}")
            lines.append(f"BookmarkPageNumber: {p - start + 1}")
    return "\n".join(lines)


def _sanitize_title(title):
    safe = re.sub(r"[^A-Za-z0-9]", "-", title)
    safe = re.sub(r"-+", "-", safe)
    return safe.strip("-")


def _promote_temp_output(temp_output, output_file):
    """
    @brief Promote one pdftk-produced temporary artifact onto the final output path.
    @details Attempts same-device atomic replacement via `os.replace`. On
      `OSError` with `errno.EXDEV` (temporary directory and output directory
      located on different filesystems), falls back to `shutil.move`, which
      copies the artifact content and removes the temporary source. All other
      `OSError` values propagate unchanged to preserve pre-existing failure
      semantics. Time complexity O(1) for same-device renames, O(n) over file
      size for the cross-device copy fallback.
    @param temp_output {str} Temporary artifact path produced by the external tool chain.
    @param output_file {str} Final chunk path that must receive the artifact content.
    @return {None} Applies destination filesystem mutation.
    @throws {OSError} Propagated for non-EXDEV replacement failures.
    @satisfies REQ-031, REQ-032
    """
    try:
        os.replace(temp_output, output_file)
    except OSError as error:
        if error.errno != errno.EXDEV:
            raise
        shutil.move(temp_output, output_file)


def _apply_toc_to_file(output_file, toc_content):
    """
    @brief Reapply rebased TOC data to one generated chunk file.
    @details Writes `toc_content` into a temporary `.info` payload, strips
      object streams from `output_file` via `qpdf`, rebuilds the chunk with
      TOC metadata via `pdftk update_info`, and promotes the artifact onto
      `output_file` through `_promote_temp_output` so a temporary directory
      on a different filesystem cannot crash chunk generation. Emits a
      warning and keeps the original chunk when the tool chain fails.
      Time complexity O(m) over TOC content size plus external process
      latency.
    @param output_file {str} Generated chunk path receiving the TOC metadata.
    @param toc_content {str} Rebased pdftk dump-data bookmark payload.
    @return {None} Mutates `output_file` content on success.
    @throws {OSError} Propagated when temporary payload creation, unlink, or
      non-EXDEV promotion fails.
    @satisfies REQ-031
    """
    if not toc_content.strip():
        return
    with tempfile.NamedTemporaryFile(mode="w", suffix=".info", delete=False) as f:
        f.write(toc_content)
        info_file = f.name
    try:
        stripped = tempfile.mktemp(suffix=".pdf")  # nosec B306 # path is filled by a trusted local tool
        with_toc = tempfile.mktemp(suffix=".pdf")  # nosec B306 # path is filled by a trusted local tool
        r1 = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
            ["qpdf", "--empty", "--pages", output_file, "1-z", "--", stripped],
            check=False,
            capture_output=True,
        )
        if r1.returncode == 0:
            r2 = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
                ["pdftk", stripped, "update_info", info_file, "output", with_toc],
                check=False,
                capture_output=True,
            )
            if r2.returncode == 0:
                _promote_temp_output(with_toc, output_file)
            else:
                if os.path.exists(with_toc):
                    os.unlink(with_toc)
                print(f"   [!] Warning: unable to update TOC for '{output_file}'.")
        if os.path.exists(stripped):
            os.unlink(stripped)
    finally:
        os.unlink(info_file)


def run(args):
    if not args or args[0].startswith("-"):
        print_error("Input PDF file required.")
        print_help("")
        return 1

    require_commands("pdftk", "qpdf")

    input_file = args[0]
    if not os.path.isfile(input_file):
        print_error(f"File not found: {input_file}")
        return 1

    basename = os.path.splitext(os.path.basename(input_file))[0]

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_pdf = os.path.join(tmp_dir, "prepared.pdf")
        data_file = os.path.join(tmp_dir, "data.txt")

        print("Preparing document (disabling Object Streams for TOC reading)...")
        r = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
            ["qpdf", "--object-streams=disable", input_file, tmp_pdf],
            check=False,
            capture_output=True,
        )
        if r.returncode != 0:
            print_error("Error during initial processing with qpdf.")
            return 1

        print("Extracting TOC data...")
        subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
            ["pdftk", tmp_pdf, "dump_data", "output", data_file],
            check=False,
            capture_output=True,
        )

        with open(data_file) as f:
            dump_content = f.read()

        if "BookmarkBegin" not in dump_content:
            print_error("No TOC found even after decompression.")
            print("The PDF may use 'Named Destinations' instead of explicit page numbers.")
            return 1

        total_pages = None
        for line in dump_content.splitlines():
            if line.startswith("NumberOfPages:"):
                total_pages = int(line.split()[1])
                break

        if total_pages is None:
            print_error("Cannot read total pages.")
            return 1

        print(f"Document has {total_pages} total pages.")

        toc_entries = _parse_level1_toc(dump_content)
        if not toc_entries:
            print_error("TOC found, but no valid level-1 entries with explicit pages.")
            return 1

        num_sections = len(toc_entries)
        print(f"Found {num_sections} level-1 chapters. Starting split...")

        for i, (start_page, title) in enumerate(toc_entries):
            if i + 1 < num_sections:
                next_page = toc_entries[i + 1][0]
                end_page = max(next_page - 1, start_page)
            else:
                end_page = total_pages

            safe_title = _sanitize_title(title)
            index_padded = f"{i + 1:02d}"
            output_name = f"{basename}_{index_padded}_{safe_title}.pdf"

            print(f"-> Creating: {output_name} (Pages {start_page} - {end_page})")

            r = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
                ["qpdf", input_file, "--pages", input_file,
                 f"{start_page}-{end_page}", "--", output_name], check=False,
            )
            if r.returncode != 0:
                print(f"   [!] Error extracting section '{title}'")
                continue

            toc_content = _extract_toc_for_range(dump_content, start_page, end_page)
            _apply_toc_to_file(output_name, toc_content)

    print("---")
    print("Split completed successfully!")
    return 0

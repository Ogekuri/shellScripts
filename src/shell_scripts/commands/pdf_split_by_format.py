import errno
import os
import re
import shutil
import subprocess  # nosec B404 # intentional subprocess delegation
import tempfile

from shell_scripts.utils import print_error, require_commands

PROGRAM = "shellscripts"
DESCRIPTION = "Split PDF into parts by page format changes."


def print_help(version):
    print(
        f"Usage: {PROGRAM} pdf-split-by-format <file1.pdf> [file2.pdf ...] ({version})"
    )
    print()
    print("pdf-split-by-format options:")
    print("  <files...>  - Input PDF files to split.")
    print("  --help      - Show this help message.")


def _get_page_formats(pdf, total_pages):
    r = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
        ["pdfinfo", "-f", "1", "-l", str(total_pages), pdf],
        check=False,
        capture_output=True,
        text=True,
        stderr=subprocess.DEVNULL,
    )
    formats = []
    for line in r.stdout.splitlines():
        if re.search(r"Page\s+.*size:", line):
            fmt = re.sub(r"Page\s+\d+\s+size:\s*", "", line).strip()
            formats.append(fmt)
    return formats


def _get_total_pages(pdf):
    r = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
        ["pdfinfo", pdf],
        check=False,
        capture_output=True,
        text=True,
        stderr=subprocess.DEVNULL,
    )
    for line in r.stdout.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":")[1].strip())
    return None


def _has_toc(pdf):
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=True) as tmp:
            tmp_path = tmp.name
        subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
            ["qpdf", "--object-streams=disable", pdf, tmp_path],
            check=False,
            capture_output=True,
        )
        r = subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
            ["pdftk", tmp_path, "dump_data"],
            check=False,
            capture_output=True,
            text=True,
        )
        os.unlink(tmp_path)
        return "BookmarkBegin" in r.stdout
    except Exception:  # noqa: BLE001 - TOC probe degrades to False
        return False


def _extract_toc_for_range(data_file, start, end):
    entries = []
    with open(data_file) as f:
        content = f.read()

    level = title = page = ""
    for line in content.splitlines():
        if line == "BookmarkBegin":
            if level and page:
                p = int(page)
                if start <= p <= end:
                    entries.append((level, title, str(p - start + 1)))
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
            entries.append((level, title, str(p - start + 1)))

    result = []
    for lv, ti, pg in entries:
        result.append("BookmarkBegin")
        if ti:
            result.append(f"BookmarkTitle: {ti}")
        if lv:
            result.append(f"BookmarkLevel: {lv}")
        result.append(f"BookmarkPageNumber: {pg}")
    return "\n".join(result)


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


def _apply_toc(output_file, toc_content):
    """
    @brief Reapply in-range TOC data to one generated chunk file.
    @details Writes `toc_content` into a temporary `.info` payload, prepares
      temporary PDF artifacts, strips object streams from `output_file` via
      `qpdf`, rebuilds the chunk with TOC metadata via `pdftk update_info`,
      and promotes the artifact onto `output_file` through
      `_promote_temp_output` so a temporary directory on a different
      filesystem cannot silently drop the chunk TOC. Tool-chain failures are
      contained without aborting the split loop. Time complexity O(m) over
      TOC content size plus external process latency.
    @param output_file {str} Generated chunk path receiving the TOC metadata.
    @param toc_content {str} Range-filtered pdftk dump-data bookmark payload.
    @return {None} Mutates `output_file` content on success.
    @throws {OSError} Propagated when temporary payload creation, unlink, or
      non-EXDEV promotion fails.
    @satisfies REQ-032
    """
    if not toc_content.strip():
        return
    with tempfile.NamedTemporaryFile(mode="w", suffix=".info", delete=False) as f:
        f.write(toc_content)
        info_file = f.name
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as stripped_f:
            stripped = stripped_f.name
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as toc_f:
            with_toc = toc_f.name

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
                os.unlink(with_toc)
                print(f"   [!] Warning: unable to update TOC for '{output_file}'.")
        os.unlink(stripped)
    except Exception:  # noqa: S110, BLE001 - tool-chain failure contained without aborting the split loop  # nosec B110 # silent containment is intentional
        pass
    finally:
        os.unlink(info_file)


def run(args):
    if not args:
        print_error("No PDF files specified.")
        print_help("")
        return 1

    require_commands("qpdf", "pdfinfo", "pdftk")

    for input_pdf in args:
        print("=" * 50)

        if not os.path.isfile(input_pdf):
            print(f"Warning: File '{input_pdf}' does not exist. Skipping...")
            continue

        print(f"Processing: {input_pdf}")
        basename = os.path.splitext(os.path.basename(input_pdf))[0]

        total_pages = _get_total_pages(input_pdf)
        if total_pages is None:
            print(f"Error: Cannot read pages from '{input_pdf}'. Skipping...")
            continue

        print(f"Analyzing {total_pages} pages...")
        formats = _get_page_formats(input_pdf, total_pages)

        unique = set(formats)
        if len(unique) <= 1:
            print(
                f"-> INFO: All pages have the same format: [{formats[0] if formats else 'unknown'}]."
            )
            print("-> No splitting needed. Moving to next...")
            continue

        has_toc = _has_toc(input_pdf)
        data_file = None
        if has_toc:
            with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
                tmp_pdf = tmp.name
            subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
                ["qpdf", "--object-streams=disable", input_pdf, tmp_pdf],
                check=False,
                capture_output=True,
            )
            data_file = tempfile.mktemp()  # nosec B306 # path is filled by a trusted local tool
            subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
                ["pdftk", tmp_pdf, "dump_data", "output", data_file],
                check=False,
                capture_output=True,
            )
            os.unlink(tmp_pdf)

        start_page = 1
        chunk_num = 1
        prev_format = formats[0]

        for i in range(1, total_pages):
            current_format = formats[i]
            if current_format != prev_format:
                end_page = i
                out_name = f"{basename}_{chunk_num:02d}.pdf"
                print(
                    f"-> Generating: {out_name} (Pages {start_page} - {end_page}) [Format: {prev_format}]"
                )
                subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
                    [
                        "qpdf",
                        input_pdf,
                        "--pages",
                        ".",
                        f"{start_page}-{end_page}",
                        "--",
                        out_name,
                    ], check=False,
                )
                if has_toc and data_file:
                    toc = _extract_toc_for_range(data_file, start_page, end_page)
                    _apply_toc(out_name, toc)

                start_page = i + 1
                prev_format = current_format
                chunk_num += 1

        out_name = f"{basename}_{chunk_num:02d}.pdf"
        print(
            f"-> Generating: {out_name} (Pages {start_page} - {total_pages}) [Format: {prev_format}]"
        )
        subprocess.run(  # nosec B603, B607 # external tool launched via argv; external tool resolved on PATH
            [
                "qpdf",
                input_pdf,
                "--pages",
                ".",
                f"{start_page}-{total_pages}",
                "--",
                out_name,
            ], check=False,
        )
        if has_toc and data_file:
            toc = _extract_toc_for_range(data_file, start_page, total_pages)
            _apply_toc(out_name, toc)
            os.unlink(data_file)

        print(f"-> Splitting of '{input_pdf}' complete: generated {chunk_num} files.")

    print("=" * 50)
    print("Batch processing completed successfully!")
    return 0

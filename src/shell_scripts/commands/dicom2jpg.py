"""@brief PixelMed DICOM-to-JPEG converter launcher.

@details Resolves Java runtime and classpath prerequisites and validates Java
executable availability before subprocess invocation.
@satisfies REQ-026, REQ-055, REQ-056
"""

import os
import shutil
import subprocess  # nosec B404 # intentional subprocess delegation

from shell_scripts.utils import print_error, require_commands

PROGRAM = "shellscripts"
DESCRIPTION = "Convert DICOM images to JPEG using PixelMed."

JAVA_WRAPPERS = "/usr/lib/java-wrappers/java-wrappers.sh"


def print_help(version):
    print(f"Usage: {PROGRAM} dicom2jpg <input.dcm> <output.jpg> ({version})")
    print()
    print("dicom2jpg options:")
    print("  <input.dcm>   - Input DICOM file (required).")
    print("  <output.jpg>  - Output JPEG file (required).")
    print("  --help        - Show this help message.")


def _find_java():
    for java in ("java", "/usr/bin/java"):
        if shutil.which(java):
            return java
    return None


def _find_jars(*jar_names):
    jar_dirs = ["/usr/share/java", "/usr/local/share/java"]
    found = []
    for name in jar_names:
        for d in jar_dirs:
            jar_path = os.path.join(d, f"{name}.jar")
            if os.path.exists(jar_path):
                found.append(jar_path)
                break
    return found


def run(args):
    """@brief Run PixelMed converter after executable validation.

    @details Validates Java runtime availability and command executability for
    the selected Java binary before invoking conversion class.
    @param args {list[str]} Expected `[input_dicom, output_jpeg]` arguments.
    @return {int} Subprocess return code.
    @satisfies REQ-026, REQ-055, REQ-056
    """

    if len(args) < 2:
        print_error("Usage: dicom2jpg <input.dcm> <output.jpg>")
        return 1

    input_file = args[0]
    output_file = args[1]

    if not os.path.exists(JAVA_WRAPPERS):
        print_error("java-wrappers not found. Install the 'java-wrappers' package.")
        return 1

    java = _find_java()
    if not java:
        print_error("Java runtime not found.")
        return 1

    jars = _find_jars(
        "pixelmed",
        "hsqldb",
        "vecmath",
        "jmdns",
        "commons-codec",
        "jai_imageio",
        "clibwrapper_jiio",
    )
    classpath = ":".join(jars) if jars else ""

    cmd = [
        java,
        "-Djava.awt.headless=true",
        "-cp",
        classpath,
        "com.pixelmed.display.ConsumerFormatImageMaker",
        input_file,
        output_file,
    ]

    require_commands(cmd[0])
    result = subprocess.run(cmd, check=False)  # nosec B603 # external tool launched via argv
    return result.returncode

# \utils\shell.py

import sys
import subprocess

from utils.log import journal


PLATFORM = sys.platform

SUPPORTED_PLATFORMS = {
    "win32",
    "linux",
    "darwin",
    "freebsd",
    "openbsd",
    "netbsd",
}


def check_platform():
    if PLATFORM not in SUPPORTED_PLATFORMS:
        raise RuntimeError(
            f"Unsupported platform: {PLATFORM}"
        )

    journal("info", f"OS Type: {PLATFORM}")


def run(command, cwd=None, timeout=None, env=None):
    return subprocess.run(
        command,
        cwd=cwd,
        timeout=timeout,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        shell=False
    )

"""Write compile_commands.json so nvim's clangd understands a project.

Usage: python3 scripts/lsp.py projects/01-blink

arduino-cli knows how the ESP32 compiler is called. clangd needs the same
information, but without the options only that compiler understands.
"""

import json
import re
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEEP = ("-D", "-I", "-std=", "-iprefix", "-iwithprefix", "-isystem", "-include", "-fno-rtti", "-fno-exceptions")
TAKES_VALUE = {"-D", "-I", "-iprefix", "-iwithprefix", "-iwithprefixbefore", "-isystem", "-include"}


def expand(args):
    """Replace each @file with the options stored in that file."""
    for arg in args:
        if arg.startswith("@"):
            yield from expand(shlex.split(Path(arg[1:]).read_text()))
        else:
            yield arg


def keep_known(args):
    args = iter(args)
    for arg in args:
        if arg.startswith(KEEP):
            yield arg
            if arg in TAKES_VALUE:
                yield next(args)


def system_includes(compiler):
    out = subprocess.run([compiler, "-E", "-v", "-x", "c++", "/dev/null"], capture_output=True, text=True, check=True).stderr
    block = re.search(r"#include <\.\.\.> search starts here:\n(.*?)End of search list", out, re.S)
    return [str(Path(line.strip()).resolve()) for line in block[1].splitlines()]


def main():
    project = Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory() as build:
        cmd = ["arduino-cli", "compile", "--only-compilation-database", "--build-path", build]
        if (ROOT / "libraries").is_dir():
            cmd += ["--libraries", str(ROOT / "libraries")]
        result = subprocess.run([*cmd, str(project)], capture_output=True, text=True)
        if result.returncode:
            sys.exit(result.stdout + result.stderr)
        entries = json.loads((Path(build) / "compile_commands.json").read_text())
        args = next(e["arguments"] for e in entries if e["file"].endswith(".ino.cpp"))
        flags = list(keep_known(expand(args)))

    base = ["clang++", "-x", "c++", "--target=xtensa-esp32s3-elf", "-nostdinc", "-nostdinc++", *flags]
    for path in system_includes(args[0]):
        base += ["-isystem", path]
    base += ["-include", "Arduino.h"]

    sources = [p for ext in ("*.ino", "*.cpp", "*.h") for p in sorted(project.rglob(ext))]
    database = [{"directory": str(project), "file": str(p), "arguments": [*base, str(p)]} for p in sources]
    (project / "compile_commands.json").write_text(json.dumps(database, indent=1))
    print(f"nvim is ready for {project.name}")


main()

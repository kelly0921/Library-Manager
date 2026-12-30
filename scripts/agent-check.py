#!/usr/bin/env python3
"""Compile and smoke-test in a disposable copy; never rewrite the tracked catalog."""
from pathlib import Path
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
java = shutil.which("java")
javac = shutil.which("javac")
if not java:
    raise SystemExit("A JDK with java and its compiler is required.")
compiler = [javac] if javac else [java, "-m", "jdk.compiler/com.sun.tools.javac.Main"]
sources = sorted(root.glob("*.java"))
if not sources:
    raise SystemExit("No Java sources found.")
original = (root / "titles.txt").read_bytes()
subprocess.run([java, "-version"], check=True)
with tempfile.TemporaryDirectory(prefix="library-manager-check-") as directory:
    work = Path(directory)
    classes = work / "classes"
    classes.mkdir()
    subprocess.run(compiler + ["-d", str(classes)] + [str(p) for p in sources], check=True)
    (work / "titles.txt").write_bytes(original)
    result = subprocess.run(
        [java, "-cp", str(classes), "Project1.LibraryManager"],
        cwd=work, input="1\n9\n", text=True, capture_output=True, timeout=20, check=True,
    )
    first_title = original.decode().splitlines()[1]
    if first_title not in result.stdout or "Thank you for using my program. Bye!" not in result.stdout:
        raise SystemExit("Catalog view/exit smoke check failed: " + result.stdout[-1500:])
if (root / "titles.txt").read_bytes() != original:
    raise SystemExit("Tracked catalog changed unexpectedly.")
print(f"PASS: compiled {len(sources)} sources; catalog view/exit; original catalog unchanged.")

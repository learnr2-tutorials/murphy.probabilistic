#!/usr/bin/env python3
"""Run every {python} chunk of a tutorial and print what each one shows.

This is how an author reads the real output of the answer chunks without a
full render: the setup-py chunk and every answer chunk run in order, in one
namespace, in a temporary copy of the tutorial's folder (with any data file
the setup chunk copies from another tutorial). Each chunk's printed output and
the value of its last expression are printed under the chunk's label, and each
figure is saved as <label>.png in the output directory, so that alt text and
knowledge drops can be checked against the picture.

Usage:
  python tools/run_chunks.py inst/tutorials/<slug> [output-dir]

It exits non-zero if a chunk fails or the whole run takes more than 25 s.
"""
import ast
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
import time

import warnings
import matplotlib

matplotlib.use("Agg")
warnings.filterwarnings("ignore", message=".*non-interactive.*")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

pd.set_option("display.width", 100)

tut_dir = os.path.abspath(sys.argv[1])
slug = os.path.basename(tut_dir.rstrip("/"))
out_dir = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(
    tempfile.gettempdir(), f"run_chunks_{slug}")
os.makedirs(out_dir, exist_ok=True)
text = open(os.path.join(tut_dir, f"{slug}.qmd"), encoding="utf-8").read()
chunks = re.findall(r"^```\{python\}\n(.*?)^```\s*$", text, flags=re.M | re.S)

# Data files that the setup chunk copies in from another tutorial.
shared = re.findall(
    r'system\.file\(\s*"tutorials",\s*"([^"]+)",\s*"data",\s*"([^"]+)"', text)
tutorials_root = os.path.dirname(tut_dir)

work = tempfile.mkdtemp()
if os.path.isdir(os.path.join(tut_dir, "data")):
    shutil.copytree(os.path.join(tut_dir, "data"), os.path.join(work, "data"))
os.makedirs(os.path.join(work, "data"), exist_ok=True)
for home, name in shared:
    shutil.copy2(os.path.join(tutorials_root, home, "data", name),
                 os.path.join(work, "data", name))
os.chdir(work)

ns = {}
failed = False
t0 = time.time()
for chunk in chunks:
    label_m = re.search(r"^#\|\s*label:\s*(\S+)", chunk, flags=re.M)
    label = label_m.group(1) if label_m else "unlabeled"
    code = "\n".join(l for l in chunk.splitlines() if not l.startswith("#|"))
    tree = ast.parse(code)
    last = None
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        last = ast.Expression(tree.body.pop().value)
    buf = io.StringIO()
    t1 = time.time()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(tree, label, "exec"), ns)
            value = eval(compile(last, label, "eval"), ns) if last else None
    except Exception as e:  # report and go on
        failed = True
        print(f"===== {label}: ERROR {type(e).__name__}: {e}")
        plt.close("all")
        continue
    print(f"===== {label} ({time.time() - t1:.2f}s)")
    if buf.getvalue():
        print(buf.getvalue().rstrip())
    if value is not None and not hasattr(value, "savefig"):
        print(value)
    for num in plt.get_fignums():
        plt.figure(num).savefig(os.path.join(out_dir, f"{label}.png"), dpi=80)
        print(f"[figure saved: {out_dir}/{label}.png]")
    plt.close("all")

total = time.time() - t0
print(f"\nTotal {total:.1f}s for {len(chunks)} chunks")
shutil.rmtree(work)
if failed or total > 25:
    sys.exit(1)

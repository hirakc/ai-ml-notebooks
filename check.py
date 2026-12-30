"""Runs every notebook from top to bottom. Fails if any cell raises an error."""
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

failed = []
for path in sorted(Path(__file__).parent.glob("notebooks/*.ipynb")):
    start = time.time()
    try:
        NotebookClient(nbformat.read(path, as_version=4), timeout=300).execute()
        print("ok    ", path.name, f"{time.time() - start:.0f}s", flush=True)
    except Exception as error:  # report every broken notebook, not only the first
        failed.append(path.name)
        print("FAILED", path.name, error, sep="\n")

sys.exit(1 if failed else 0)

"""Runs every notebook from top to bottom. Fails if any cell raises an error."""
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient


class Runner(NotebookClient):
    def handle_comm_msg(self, outs, msg, cell_index):
        """Ignore slider messages. Answering them can stall a run until it times
        out, and it hides the output, errors included, that a slider draws."""


def slider_errors(notebook):
    """An error inside a slider's function is printed, not raised."""
    return [out.evalue for cell in notebook.cells for out in cell.get("outputs", []) if out.output_type == "error"]


failed = []
for path in sorted(Path(__file__).parent.glob("notebooks/*.ipynb")):
    start = time.time()
    try:
        notebook = nbformat.read(path, as_version=4)
        Runner(notebook, timeout=300).execute()
        if errors := slider_errors(notebook):
            raise RuntimeError(f"error inside a slider: {errors}")
        print("ok    ", path.name, f"{time.time() - start:.0f}s", flush=True)
    except Exception as error:  # report every broken notebook, not only the first
        failed.append(path.name)
        print("FAILED", path.name, error, sep="\n", flush=True)

sys.exit(1 if failed else 0)

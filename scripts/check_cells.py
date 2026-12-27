"""Socket-free fallback: execute each notebook's Python cells in a fresh process.

This is a code-cell execution check, not a substitute for a full Jupyter protocol test.
"""
from pathlib import Path
import argparse
import contextlib
import io
import subprocess
import sys
import os
import base64
import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ("adult_income_eda.ipynb", "visualization_plots.ipynb")

def run_one(name, save_outputs):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import IPython.display as ipdisplay
    path = ROOT / "notebooks" / name
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    namespace = {"__name__": "__main__"}
    os.chdir(path.parent)
    execution = 0
    for i, cell in enumerate(notebook.cells):
        if cell.cell_type != "code":
            continue
        execution += 1
        output = []
        stdout, stderr = io.StringIO(), io.StringIO()
        def capture_figures(*args, **kwargs):
            for num in list(plt.get_fignums()):
                fig = plt.figure(num)
                buf = io.BytesIO()
                fig.savefig(buf, format="png", dpi=110, bbox_inches="tight")
                output.append(nbformat.v4.new_output("display_data", data={
                    "image/png": base64.b64encode(buf.getvalue()).decode("ascii"),
                    "text/plain": str(fig)}, metadata={}))
                plt.close(fig)
        def capture_display(*objects, **kwargs):
            for obj in objects:
                data = {"text/plain": str(obj)}
                if hasattr(obj, "_repr_html_"):
                    html = obj._repr_html_()
                    if html is not None:
                        data["text/html"] = html
                output.append(nbformat.v4.new_output("display_data", data=data, metadata={}))
        plt.show = capture_figures
        ipdisplay.display = capture_display
        try:
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                exec(compile(cell.source, f"{name}:cell-{i+1}", "exec"), namespace)
                capture_figures()
        except Exception:
            print(f"FAIL: {name}, cell {i+1}", file=sys.stderr, flush=True)
            raise
        if stdout.getvalue():
            output.insert(0, nbformat.v4.new_output("stream", name="stdout", text=stdout.getvalue()))
        if stderr.getvalue():
            output.append(nbformat.v4.new_output("stream", name="stderr", text=stderr.getvalue()))
        if save_outputs:
            cell.execution_count = execution
            cell.outputs = output
    if save_outputs:
        nbformat.validate(notebook)
        nbformat.write(notebook, path)
    print(f"PASS: {name} ({execution} code cells)", flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save-outputs", action="store_true")
    parser.add_argument("--notebook", choices=NOTEBOOKS)
    args = parser.parse_args()
    if args.notebook:
        run_one(args.notebook, args.save_outputs)
    else:
        for name in NOTEBOOKS:
            cmd = [sys.executable, str(Path(__file__).resolve()), "--notebook", name]
            if args.save_outputs:
                cmd.append("--save-outputs")
            subprocess.run(cmd, check=True)

if __name__ == "__main__":
    main()

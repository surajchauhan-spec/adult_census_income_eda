"""Run both notebooks in fresh kernels, in dependency order."""
from pathlib import Path
import argparse
import nbformat
from nbclient import NotebookClient
from traitlets.config import Config

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ("adult_income_eda.ipynb", "visualization_plots.ipynb")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save-outputs", action="store_true", help="Save freshly executed notebooks.")
    parser.add_argument("--ipc", action="store_true", help="Use local IPC sockets on supported systems.")
    args = parser.parse_args()
    config = Config({"KernelManager": {"transport": "ipc"}}) if args.ipc else Config()
    for name in NOTEBOOKS:
        path = ROOT / "notebooks" / name
        print(f"Executing {name}", flush=True)
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        client = NotebookClient(nb, timeout=180, kernel_name="python3", config=config,
                                resources={"metadata": {"path": str(path.parent)}})
        client.execute()
        if args.save_outputs:
            nbformat.write(nb, path)
        print(f"PASS: {name}", flush=True)

if __name__ == "__main__":
    main()

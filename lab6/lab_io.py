"""Command-line and output conventions shared by the three lab tasks."""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt

LAB = Path(__file__).resolve().parent


def options():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--image", type=int, choices=range(1, 6), default=1)
    group.add_argument("--all", action="store_true", help="Process all five images")
    parser.add_argument("--show", action="store_true", help="Open each saved figure")
    args = parser.parse_args()
    if not args.show:
        plt.switch_backend("Agg")
    return range(1, 6) if args.all else [args.image], args.show


def save_figure(fig, task, number, show):
    folder = LAB / "output" / f"task{task}"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"image{number}_task{task}.png"
    fig.savefig(path, dpi=120)
    print(path)
    if show:
        plt.show(block=True)
    plt.close(fig)

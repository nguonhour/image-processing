"""Run from any directory with Python, NumPy and opencv-python installed."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import cv2
import numpy as np


def restore_chip(gray):
    # The transmission errors occupy the two endpoints of the histogram.
    damaged = (gray == 0) | (gray == 255)
    clean = gray.copy()
    clean[damaged] = cv2.medianBlur(gray, 3)[damaged]
    # A larger median resolves clusters where the small window was overwhelmed.
    remaining = (clean == 0) | (clean == 255)
    clean[remaining] = cv2.medianBlur(gray, 7)[remaining]
    # Compress the package tones below the detector threshold and lift the ink.
    return np.interp(clean, [0, 120, 200, 255], [0, 90, 240, 255]).astype(np.uint8)


def restore_bricks(gray):
    smooth = cv2.GaussianBlur(gray, (3, 3), 0.8)
    # Reinforce narrow mortar ridges relative to their broader surroundings.
    broad = cv2.GaussianBlur(smooth, (0, 0), 3)
    sharp = cv2.addWeighted(smooth, 2, broad, -1, 0)
    return np.interp(sharp, [110, 150], [45, 235]).astype(np.uint8)


def restore_grid(gray):
    # Grid = 20, ring = 220, illuminated background = 236 to 255.
    stretched = np.interp(gray, [20, 220, 236, 255], [15, 75, 235, 250])
    lowpass = cv2.GaussianBlur(stretched, (0, 0), 1)
    return np.clip(stretched + 0.8 * (stretched - lowpass), 0, 255).astype(np.uint8)


def main():
    root = Path(__file__).resolve().parent
    output = root / "output"
    output.mkdir(exist_ok=True)
    tasks = [(restore_chip, "text_detector.py"),
             (restore_bricks, "brick_detector.py"),
             (restore_grid, "feature_extractor.py")]
    # The brick detector also writes edges.png into its working directory.
    with TemporaryDirectory() as work:
        for index, (restore, detector) in enumerate(tasks, start=1):
            original = root / f"image{index}.png"
            gray = cv2.imread(str(original), cv2.IMREAD_GRAYSCALE)
            if gray is None:
                raise FileNotFoundError(original)
            restored = output / f"image{index}_restored.png"
            if not cv2.imwrite(str(restored), restore(gray)):
                raise OSError(f"Could not write {restored}")
            for label, source in [("before", original), ("after", restored)]:
                overlay = output / f"image{index}_{label}.png"
                subprocess.run([sys.executable, root / detector, source, overlay],
                               cwd=work, check=True)


if __name__ == "__main__":
    main()

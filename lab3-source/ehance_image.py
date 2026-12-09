"""Manual gamma correction: run this script, then detect the saved images.

For gamma < 1, dark pixels become brighter. No automatic normalization or
built-in histogram equalization is used. Original images are preserved.
"""

from pathlib import Path
import cv2
import numpy as np


def gamma_correction(image, gamma):
    if gamma <= 0:
        raise ValueError("Gamma must be positive")
    # Floating point arithmetic avoids overflow of 8-bit pixel values.
    pixels = image.astype(np.float64) / 255.0
    enhanced = 255.0 * pixels ** gamma
    return np.rint(enhanced).astype(np.uint8)


def main():
    folder = Path(__file__).resolve().parent
    output = folder / "enhanced_images"
    output.mkdir(exist_ok=True)
    for name in ("test1", "test2", "test3"):
        original = cv2.imread(str(folder / f"{name}.jpg"))
        if original is None:
            raise FileNotFoundError(f"Cannot read {name}.jpg")
        for gamma in (0.3, 0.5, 0.7):
            enhanced = gamma_correction(original, gamma)
            destination = output / f"{name}_gamma_{gamma:.1f}.png"
            if not cv2.imwrite(str(destination), enhanced):
                raise OSError(f"Cannot save {destination}")
            print(f"Saved {destination.name}")


if __name__ == "__main__":
    main()

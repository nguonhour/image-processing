from pathlib import Path

import numpy as np
from PIL import Image

from filters import IMAGE_DIR, OUTPUT_DIR, gaussian_blur, save_array


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    for filename in ("image1.png", "image2.png"):
        image = np.asarray(Image.open(IMAGE_DIR / filename).convert("RGB"))
        image_float = image.astype(np.float32)
        enhanced = image_float + 0.35 * (image_float - gaussian_blur(image))
        save_array(enhanced, OUTPUT_DIR / f"{Path(filename).stem}_enhanced.png")
    print("Task 1 complete.")


if __name__ == "__main__":
    main()

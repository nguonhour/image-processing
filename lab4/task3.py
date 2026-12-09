import numpy as np
from PIL import Image

from filters import IMAGE_DIR, OUTPUT_DIR, gaussian_blur, save_array


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    image = np.asarray(Image.open(IMAGE_DIR / "bone_scan.png").convert("L"), dtype=np.float32)
    sharpened = image + 1.4 * (image - gaussian_blur(image))
    save_array(sharpened, OUTPUT_DIR / "bone_scan_sharpened.png")
    print("Task 3 complete.")


if __name__ == "__main__":
    main()

from PIL import Image, ImageFilter

from filters import IMAGE_DIR, OUTPUT_DIR


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    image = Image.open(IMAGE_DIR / "noise.jpg").convert("L")
    image.filter(ImageFilter.MedianFilter(size=5)).save(OUTPUT_DIR / "noise_reduced.png")
    print("Task 4 complete.")


if __name__ == "__main__":
    main()

import numpy as np
from PIL import Image

from filters import IMAGE_DIR, OUTPUT_DIR, convolve2d, gaussian_blur, grayscale, normalize


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    image = np.asarray(Image.open(IMAGE_DIR / "traffic_capture.jpg").convert("RGB"))
    gray = grayscale(image)
    smooth = gaussian_blur(gray)
    sobel_x = convolve2d(smooth, np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]))
    sobel_y = convolve2d(smooth, np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]]))
    edges = normalize(np.hypot(sobel_x, sobel_y))
    threshold = np.percentile(edges, 90)
    highlighted = np.where(edges >= threshold, 255, 0).astype(np.uint8)
    Image.fromarray(image).save(OUTPUT_DIR / "traffic_original.png")
    Image.fromarray(normalize(gray)).save(OUTPUT_DIR / "traffic_grayscale.png")
    Image.fromarray(normalize(smooth)).save(OUTPUT_DIR / "traffic_gaussian.png")
    Image.fromarray(edges).save(OUTPUT_DIR / "traffic_edges.png")
    Image.fromarray(highlighted).save(OUTPUT_DIR / "traffic_edges_highlighted.png")
    print("Task 2 complete.")


if __name__ == "__main__":
    main()

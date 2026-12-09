"""Create a simple Lab 4 PDF report."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image


ROOT = Path(__file__).resolve().parent
IMAGE_DIR = ROOT / "image"
OUTPUT_DIR = ROOT / "output"
REPORT_PATH = ROOT / "Lab4_Report.pdf"


def image_path(filename: str) -> Path:
    output_path = OUTPUT_DIR / filename
    return output_path if output_path.exists() else IMAGE_DIR / filename


def add_page(pdf: PdfPages, title: str, images: list[str], explanation: str) -> None:
    figure, axes = plt.subplots(1, len(images), figsize=(11, 6))
    if len(images) == 1:
        axes = [axes]
    for axis, filename in zip(axes, images):
        axis.imshow(Image.open(image_path(filename)), cmap="gray")
        axis.set_title(filename.replace("_", " ").replace(".png", "").title())
        axis.axis("off")
    figure.suptitle(title, fontsize=18, weight="bold")
    figure.text(0.05, 0.04, explanation, fontsize=10, wrap=True)
    pdf.savefig(figure, bbox_inches="tight")
    plt.close(figure)


def main() -> None:
    with PdfPages(REPORT_PATH) as pdf:
        cover = plt.figure(figsize=(8.5, 11))
        cover.add_subplot(111).axis("off")
        cover.text(0.5, 0.78, "Image Processing", ha="center", fontsize=24, weight="bold")
        cover.text(0.5, 0.70, "Lab 4 - Spatial Filtering", ha="center", fontsize=20)
        cover.text(
            0.5,
            0.52,
            "Student Name: Heng Nguonhour\n"
            "Student ID: e20221565\n"
            "Course: Image Processing\n"
            "Submission Date: 19 November 2026",
            ha="center",
            va="center",
            fontsize=14,
            linespacing=2,
        )
        pdf.savefig(cover, bbox_inches="tight")
        plt.close(cover)

        add_page(
            pdf,
            "Task 1 - Image Enhancement",
            ["image1.png", "image1_enhanced.png", "image2.png", "image2_enhanced.png"],
            "Unsharp masking uses a Gaussian blur to find image details and adds those details "
            "back to the original. This makes edges and texture clearer.",
        )
        add_page(
            pdf,
            "Task 2 - Traffic Edge Detection",
            ["traffic_original.png", "traffic_grayscale.png", "traffic_gaussian.png", "traffic_edges.png"],
            "The image is converted to grayscale, smoothed with a Gaussian filter, and processed "
            "with Sobel X and Sobel Y kernels. Their combined gradient shows strong boundaries.",
        )
        add_page(
            pdf,
            "Task 3 - X-Ray Enhancement",
            ["bone_scan.png", "bone_scan_sharpened.png"],
            "Unsharp masking with strength 1.4 increases bone detail and boundary contrast. "
            "Enhancement supports visual inspection but does not confirm a medical diagnosis.",
        )
        add_page(
            pdf,
            "Task 4 - Noise Reduction",
            ["noise.jpg", "noise_reduced.png"],
            "A 5x5 median filter removes isolated bright and dark pixels while preserving important "
            "edges better than a simple averaging filter.",
        )
    print(f"Report created: {REPORT_PATH}")


if __name__ == "__main__":
    main()

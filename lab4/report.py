from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image


ROOT = Path(__file__).parent
IMAGE_DIR = ROOT / "image"
OUTPUT_DIR = ROOT / "output"


def add_text_page(pdf: PdfPages, title: str, text: str) -> None:
    figure = plt.figure(figsize=(8.5, 11))
    figure.text(0.08, 0.92, title, fontsize=22, weight="bold", va="top")
    figure.text(0.08, 0.84, text, fontsize=12, va="top", linespacing=1.6, wrap=True)
    pdf.savefig(figure, bbox_inches="tight")
    plt.close(figure)


def add_image_page(
    pdf: PdfPages,
    title: str,
    filenames: list[str],
    explanation: str,
    columns: int = 2,
) -> None:
    rows = (len(filenames) + columns - 1) // columns
    figure, axes = plt.subplots(rows, columns, figsize=(11, 7 * rows))
    axes = list(axes.flat) if hasattr(axes, "flat") else [axes]
    for axis, filename in zip(axes, filenames):
        image_path = OUTPUT_DIR / filename
        if not image_path.exists():
            image_path = IMAGE_DIR / filename
        axis.imshow(Image.open(image_path), cmap="gray")
        axis.set_title(filename.replace("_", " ").replace(".png", "").title())
        axis.axis("off")
    for axis in axes[len(filenames):]:
        axis.axis("off")
    figure.suptitle(title, fontsize=18, weight="bold")
    figure.text(0.05, 0.02, explanation, wrap=True, fontsize=10)
    pdf.savefig(figure, bbox_inches="tight")
    plt.close(figure)


def main() -> None:
    with PdfPages(ROOT / "lab4_report.pdf") as pdf:
        add_text_page(
            pdf,
            "Image Processing\nLab 4 - Spatial Filtering",
            "Student Name: Heng Nguonhour\n"
            "Student ID: e20221565\n"
            "Course: Image Processing\n"
            "Submission Date: 19 November 2026\n\n"
            "Institution: Not provided\n"
            "Instructor: Not provided",
        )
        add_text_page(
            pdf,
            "Table of Contents",
            "1. Introduction and Objectives\n"
            "2. Methodology and Convolution Implementation\n"
            "3. Task 1 - Image Enhancement\n"
            "4. Task 2 - Traffic Camera Edge Extraction\n"
            "5. Task 3 - X-Ray Enhancement\n"
            "6. Task 4 - Noise Reduction\n"
            "7. Overall Discussion\n"
            "8. Conclusion\n"
            "9. References",
        )
        add_text_page(
            pdf,
            "1. Introduction and Objectives",
            "Spatial filtering processes an image using a small neighborhood around each pixel. "
            "The objective of this lab is to implement 2-D convolution manually and apply spatial "
            "filters to enhancement, edge detection, sharpening, and noise-reduction problems.\n\n"
            "The experiments use replicate padding to avoid introducing strong artificial black "
            "borders. The results are evaluated visually by comparing the original and processed "
            "images, focusing on detail visibility, edge clarity, and remaining noise.",
        )
        add_text_page(
            pdf,
            "2. Methodology and Convolution Implementation",
            "The convolve2d() function validates the kernel, pads the image, flips the kernel, "
            "slides it across every pixel, multiplies corresponding values, and sums the products. "
            "It supports both grayscale and RGB arrays and uses either zero or replicate padding.\n\n"
            "The 5x5 Gaussian kernel is normalized so that its coefficients sum to one. Gaussian "
            "filtering smooths small variations. Sobel kernels estimate horizontal and vertical "
            "intensity changes. Unsharp masking computes image - blurred image and adds a scaled "
            "detail layer back to the original. Median filtering replaces each pixel with the "
            "median of its neighborhood.",
        )
        add_image_page(
            pdf,
            "3. Task 1 - Image Enhancement",
            ["image1.png", "image1_enhanced.png", "image2.png", "image2_enhanced.png"],
            "The enhanced images use unsharp masking with a strength of 0.35. The original image "
            "is compared directly with its processed result. The method increases local edges and "
            "texture while avoiding a large change to the overall brightness.",
        )
        add_image_page(
            pdf,
            "4. Task 2 - Traffic Camera Pipeline",
            ["traffic_original.png", "traffic_grayscale.png", "traffic_gaussian.png", "traffic_edges.png"],
            "The original image is converted to grayscale, smoothed with a 5x5 Gaussian filter, "
            "and processed with horizontal and vertical Sobel kernels. The gradient magnitude is "
            "normalized for display. This emphasizes vehicle, plate, and character boundaries, "
            "although other high-contrast scene edges are also present.",
        )
        add_image_page(
            pdf,
            "4. Task 2 - Highlighted Edge Result",
            ["traffic_edges.png", "traffic_edges_highlighted.png"],
            "The highlighted result keeps the strongest 10 percent of normalized gradient values. "
            "This improves visual contrast for prominent boundaries, but it is not a complete "
            "license-plate detector because no plate location or bounding-box classifier was used.",
        )
        add_image_page(
            pdf,
            "5. Task 3 - X-Ray Enhancement",
            ["bone_scan.png", "bone_scan_sharpened.png"],
            "Unsharp masking uses a Gaussian blur and a sharpening strength of 1.4. Bone boundaries "
            "and fine detail become more visible in the processed image. Sharpening can also amplify "
            "noise, so the result should support visual inspection but must not be used by itself "
            "to confirm a medical diagnosis.",
        )
        add_image_page(
            pdf,
            "6. Task 4 - Noise Reduction",
            ["noise.jpg", "noise_reduced.png"],
            "A 5x5 median filter was selected because it is effective for isolated bright and dark "
            "pixels and generally preserves edges better than an averaging filter. A 5x5 window "
            "removes more noise than 3x3, but may remove very small details and some noise can remain.",
        )
        add_text_page(
            pdf,
            "7. Overall Discussion",
            "The experiments show that filter selection depends on the image problem. Gaussian "
            "filtering is useful before edge detection because it reduces small fluctuations. "
            "Sobel filtering exposes intensity transitions, while unsharp masking improves local "
            "detail by adding a high-frequency component. Median filtering is more suitable for "
            "isolated impulse noise than a simple mean filter.\n\n"
            "The comparison pages make the visual changes easier to evaluate. The traffic result "
            "still contains many scene edges, so a production license-plate system would require "
            "additional region detection and character recognition stages.",
        )
        add_text_page(
            pdf,
            "8. Conclusion",
            "A manual 2-D convolution function was implemented successfully with boundary handling. "
            "The same spatial-filtering principles were applied to image enhancement, traffic edge "
            "extraction, X-ray sharpening, and noise reduction. The processed results improve the "
            "target visual properties, but each method has limitations: edge maps include unrelated "
            "objects, sharpening may amplify noise, and median filtering may leave or remove some "
            "details. Therefore, visual comparison is important when selecting filter parameters.",
        )
        add_text_page(
            pdf,
            "9. References",
            "1. Rafael C. Gonzalez and Richard E. Woods, Digital Image Processing, spatial filtering "
            "and image enhancement concepts.\n\n"
            "2. Python Pillow Documentation, Image and ImageFilter modules.\n\n"
            "3. NumPy Documentation, array operations, padding, and numerical computation.\n\n"
            "4. Matplotlib Documentation, figure creation and PDF output.",
        )
    print("Report created.")


if __name__ == "__main__":
    main()

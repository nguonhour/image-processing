"""Task 1. Compare the grayscale input and its centered log magnitude spectrum."""
import matplotlib.pyplot as plt

from lab6.Frequency_domain_Lab import compute_dft, get_magnitude_spectrum
from lab6.lab_io import LAB, options, save_figure


def run(number, show):
    image, spectrum = compute_dft(str(LAB / f"image{number}.png"))
    magnitude = get_magnitude_spectrum(spectrum)
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
    axes[0].imshow(image, cmap="gray")
    axes[0].set_title(f"Original image {number}")
    axes[1].imshow(magnitude, cmap="gray")
    axes[1].set_title("Centered log magnitude spectrum")
    save_figure(fig, 1, number, show)


if __name__ == "__main__":
    numbers, show = options()
    for number in numbers:
        run(number, show)

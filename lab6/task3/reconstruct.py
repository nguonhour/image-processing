"""Task 3. Apply the mask, reconstruct the image, and save the five-panel pipeline."""
import matplotlib.pyplot as plt

from lab6.Frequency_domain_Lab import (
    apply_mask, compute_dft, compute_idft, display_processing, get_magnitude_spectrum,
)
from lab6.lab_io import LAB, options, save_figure
from lab6.task2.filter_masks import design_mask


def run(number, show):
    image, spectrum = compute_dft(str(LAB / f"image{number}.png"))
    magnitude = get_magnitude_spectrum(spectrum)
    mask = design_mask(number, image.shape)
    filtered = apply_mask(spectrum, mask)
    reconstructed = compute_idft(filtered)
    # The supplied display_processing calls show(). Keep the figure open to save it.
    with plt.ion():
        display_processing(image, magnitude, mask, filtered, reconstructed)
        fig = plt.gcf()
    save_figure(fig, 3, number, show)


if __name__ == "__main__":
    numbers, show = options()
    for number in numbers:
        run(number, show)

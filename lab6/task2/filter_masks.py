"""Task 2. Design a reject mask for each measured interference pattern."""
import cv2
import matplotlib.pyplot as plt
import numpy as np

from lab6.Frequency_domain_Lab import create_notch_mask
from lab6.lab_io import LAB, options, save_figure


def design_mask(number, shape, scale=1.0):
    """Scale controls notch width. Offsets are relative to the shifted DC bin."""
    height, width = shape
    v, u = np.ogrid[:height, :width]
    v, u = v - height // 2, u - width // 2
    if number == 1:
        return create_notch_mask(shape, [(33, 26)], radius=round(18 * scale))
    if number == 2:
        # Elliptical Gaussian notches along the vertical axis.
        mask = np.ones(shape, np.float32)
        for peak in (71, 141):
            for sign in (-1, 1):
                distance = (u / 14) ** 2 + ((v - sign * peak) / 5) ** 2
                mask *= 1 - np.exp(-distance / (2 * scale**2))
    elif number == 3:
        # Alternate rows of halftone peaks are shifted by half a lattice cell.
        mask = np.ones(shape, np.float32)
        for row in range(-8, 9):
            shift = 0.5 * (row % 2)
            col = np.rint(u / 116 - shift)
            du = u - (col + shift) * 116
            dv = v - row * 35.8
            reject = np.exp(-((du / 13)**2 + (dv / 8)**2) / (2 * scale**2))
            if row == 0:
                reject[:, col[0] == 0] = 0
            mask *= 1 - reject
    elif number == 4:
        # Vertical spatial bands concentrate along the horizontal spectrum axis.
        protect_center = 1 - np.exp(-0.5 * (u / 9)**2)
        mask = 1 - np.exp(-0.5 * (v / (2 * scale))**2) * protect_center
    elif number == 5:
        # Cycles/pixel keeps the radial frequency correct for rectangular images.
        radius = np.hypot(u / width, v / height)
        mask = 1 - np.exp(-0.5 * ((radius - 0.0232) / (0.006 * scale))**4)
    else:
        raise ValueError("Expected image number 1 through 5")
    mask[height // 2, width // 2] = 1
    return mask.astype(np.float32)


def run(number, show):
    image = cv2.imread(str(LAB / f"image{number}.png"), cv2.IMREAD_GRAYSCALE)
    mask = design_mask(number, image.shape)
    cy, cx = (n // 2 for n in image.shape)
    fig, axes = plt.subplots(1, 2, figsize=(10, 5), layout="constrained")
    axes[0].imshow(mask, cmap="gray", vmin=0, vmax=1)
    axes[0].set_title(f"Image {number} • full mask")
    axes[1].imshow(mask[cy-160:cy+161, cx-160:cx+161], cmap="gray",
                   vmin=0, vmax=1, extent=(-160.5, 160.5, 160.5, -160.5))
    axes[1].set_title("Center detail • frequency offsets")
    save_figure(fig, 2, number, show)


if __name__ == "__main__":
    numbers, show = options()
    for number in numbers:
        run(number, show)

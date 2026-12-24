from pathlib import Path

from matplotlib import pyplot as plt
from lab6.Frequency_domain_Lab import apply_mask, compute_dft, create_notch_mask, get_magnitude_spectrum

image_path = Path(__file__).resolve().parents[1] / "image1.png"
img, freq_spec = compute_dft(str(image_path))

# The two noise peaks are opposite each other, 33 columns and 26 rows from the center.
mask = create_notch_mask(img.shape, [(33, 26)], radius=9)
filtered = apply_mask(freq_spec, mask)

fig, axes = plt.subplots(1, 3, figsize=(14, 5))
axes[0].imshow(get_magnitude_spectrum(freq_spec), cmap="gray")
axes[0].set_title("Spectrum before masking")
axes[1].imshow(mask, cmap="gray")
axes[1].set_title("Notch mask")
axes[2].imshow(get_magnitude_spectrum(filtered), cmap="gray")
axes[2].set_title("Spectrum after masking")

plt.tight_layout()
plt.show()

# .venv/bin/python -m lab6.task1.apply_mask_andAfter

from pathlib import Path

from matplotlib import pyplot as plt
from lab6.Frequency_domain_Lab import apply_mask, compute_dft, compute_idft, create_notch_mask

image_path = Path(__file__).resolve().parents[1] / "image1.png"
img, freq_spec = compute_dft(str(image_path))
mask = create_notch_mask(img.shape, [(33, 26)], radius=18)
filtered = apply_mask(freq_spec, mask)

# Convert the filtered spectrum back into an image.
reconstructed = compute_idft(filtered)

fig, axes = plt.subplots(1, 2, figsize=(11, 5))
axes[0].imshow(img, cmap="gray")
axes[0].set_title("Original image")
axes[1].imshow(reconstructed, cmap="gray")
axes[1].set_title("Reconstructed image")

plt.tight_layout()
plt.show()

# .venv/bin/python -m lab6.task1.Reconstructed

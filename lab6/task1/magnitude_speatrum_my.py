from matplotlib import pyplot as plt
from lab6.Frequency_domain_Lab import compute_dft, get_magnitude_spectrum
from pathlib import Path

image_path = Path(__file__).resolve().parents[1] / "image1.png"
img, freq_spec = compute_dft(str(image_path))
magnitude = get_magnitude_spectrum(freq_spec)

fig, axes = plt.subplots(1, 2, figsize=(11, 5))

axes[0].imshow(img, cmap="gray")
axes[0].set_title("Original image")

axes[1].imshow(magnitude, cmap="gray")
axes[1].set_title("Log magnitude spectrum")

plt.tight_layout()
plt.show()

# .venv/bin/python -m lab6.task1.magnitude_speatrum_my

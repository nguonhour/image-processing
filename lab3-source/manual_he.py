
from pathlib import Path
import cv2
import numpy as np
import matplotlib
matplotlib.use("Agg")  # Save plots without opening a GUI window.
import matplotlib.pyplot as plt


# ======================================
# 1. MANUAL HISTOGRAM EQUALIZATION
# ======================================

def manual_histogram_equalization(gray):

    height, width = gray.shape

    total_pixels = height * width

    L = 256

    # Step 1: Calculate histogram manually
    histogram = [0] * L

    for y in range(height):
        for x in range(width):

            intensity = int(gray[y, x])

            histogram[intensity] += 1

    # Step 2: Calculate CDF manually
    cdf = [0] * L

    cumulative = 0

    for i in range(L):

        cumulative += histogram[i]

        cdf[i] = cumulative

    # Step 3: Find minimum non-zero CDF
    cdf_min = 0

    for i in range(L):

        if histogram[i] > 0:

            cdf_min = cdf[i]

            break

    # Step 4: Create intensity mapping
    mapping = [0] * L

    denominator = total_pixels - cdf_min

    if denominator == 0:
        return gray.copy()

    for i in range(L):

        new_value = (
            (cdf[i] - cdf_min) / denominator
        ) * (L - 1)

        new_value = round(new_value)

        # Keep values within [0, 255]
        new_value = max(0, min(255, new_value))

        mapping[i] = new_value

    # Step 5: Apply mapping to original image
    equalized = np.zeros_like(gray)

    for y in range(height):
        for x in range(width):

            old_value = int(gray[y, x])

            equalized[y, x] = mapping[old_value]

    return equalized


# ======================================
# 2. LOAD ORIGINAL IMAGE
# ======================================

work_dir = Path(__file__).resolve().parent
image = cv2.imread(str(work_dir / "low_contrast.png"))

if image is None:
    raise SystemExit("Error: Cannot load low_contrast.png beside this script!")

# Convert color image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


# ======================================
# 3. APPLY HISTOGRAM EQUALIZATION
# ======================================

equalized = manual_histogram_equalization(gray)


# ======================================
# 4. SAVE IMAGES
# ======================================

if not cv2.imwrite(str(work_dir / "original_gray.png"), gray):
    raise OSError("Could not save original_gray.png")

if not cv2.imwrite(str(work_dir / "equalized.png"), equalized):
    raise OSError("Could not save equalized.png")


# ======================================
# 5. CALCULATE HISTOGRAMS FOR PLOTTING
# ======================================

original_hist = [0] * 256
equalized_hist = [0] * 256

height, width = gray.shape

for y in range(height):
    for x in range(width):

        original_hist[int(gray[y, x])] += 1

        equalized_hist[int(equalized[y, x])] += 1


# ======================================
# 6. DISPLAY RESULTS
# ======================================

plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(gray, cmap="gray", vmin=0, vmax=255)
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(equalized, cmap="gray", vmin=0, vmax=255)
plt.title("Equalized Image")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.plot(original_hist)
plt.title("Original Histogram")
plt.xlabel("Intensity")
plt.ylabel("Frequency")
plt.xlim(0, 255)
plt.ylim(0, max(max(original_hist), max(equalized_hist)) * 1.05)

plt.subplot(2, 2, 4)
plt.plot(equalized_hist)
plt.title("Equalized Histogram")
plt.xlabel("Intensity")
plt.ylabel("Frequency")
plt.xlim(0, 255)
plt.ylim(0, max(max(original_hist), max(equalized_hist)) * 1.05)

plt.tight_layout()

plt.savefig(work_dir / "histogram_comparison.png", dpi=150)

plt.close()

print("Histogram Equalization completed!")
print(f"Results saved in: {work_dir}")
print(f"Original intensity range: {gray.min()} to {gray.max()}")
print(f"Equalized intensity range: {equalized.min()} to {equalized.max()}")

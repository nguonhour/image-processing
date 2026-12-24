from pathlib import Path
import cv2 as cv
import numpy as np

folder = Path(__file__).resolve().parent
gray = cv.imread(str(folder.parent / "images/image3 (1).png"), 0)
_, ridges = cv.threshold(gray, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)

# Area opening keeps long, thin components even when they bend.
_, labels, stats, _ = cv.connectedComponentsWithStats(ridges, connectivity=8)
keep = stats[:, cv.CC_STAT_AREA] >= 60
keep[0] = False
clean = (keep[labels] * 255).astype("uint8")

# Fill small enclosed valleys. Keep all valleys that reach an image edge.
_, holes, stats, _ = cv.connectedComponentsWithStats(255-clean, connectivity=4)
fill = stats[:, cv.CC_STAT_AREA] <= 25
border = np.concatenate((holes[0], holes[-1], holes[:, 0], holes[:, -1]))
fill[border] = False
fill[0] = False
clean[fill[holes]] = 255
cv.imwrite(str(folder / "cleaned.png"), clean)

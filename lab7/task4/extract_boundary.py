from pathlib import Path
import cv2 as cv
import numpy as np

folder = Path(__file__).resolve().parent
# Custom inspection mask of a mounting plate with three drilled holes.
plate = np.zeros((270, 440), np.uint8)
corners = np.array([(46, 70), (315, 35), (396, 114),
                    (355, 209), (78, 234)], np.int32)
cv.fillPoly(plate, [corners], 255)
for center, radius in [((108, 110), 16), ((315, 102), 22), ((248, 174), 15)]:
    cv.circle(plate, center, radius, 0, -1)
cv.imwrite(str(folder / "plate.png"), plate)

square = cv.getStructuringElement(cv.MORPH_RECT, (3, 3))
interior = cv.erode(plate, square)
boundary = cv.subtract(plate, interior)
cv.imwrite(str(folder / "boundary.png"), boundary)

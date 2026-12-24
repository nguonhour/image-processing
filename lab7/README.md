# Lab 7 · Morphological image processing

[Open the combined report with the five worked examples, input and result images, and complete Python listings](output/pdf/morphological_image_processing.pdf).

## Run the lab

From the repository root, use the Python environment with OpenCV and NumPy installed. Each script locates its input relative to its own file and writes PNGs beside the code.

```sh
.venv/bin/python lab7/task1/repair_text.py
.venv/bin/python lab7/task1/compare_h.py
.venv/bin/python lab7/task2/separate_tools.py
.venv/bin/python lab7/task3/clean_fingerprint.py
.venv/bin/python lab7/task4/extract_boundary.py
.venv/bin/python lab7/task5/extract_grid.py
```

## Compare the results

Each sheet shows the complete input and output at the same scale. The amber rectangle marks the detail enlarged below. Open a sheet at full size to inspect the pixels.

[Text](output/task1/comparison.png) · [Tools](output/task2/comparison.png) · [Fingerprint](output/task3/comparison.png) · [Plate boundary](output/task4/comparison.png) · [Form grid](output/task5/comparison.png)

Run `.venv/bin/python lab7/make_comparisons.py` after the task scripts to rebuild the sheets and copy each task’s PNGs to `output/task1/` through `output/task5/` (requires Pillow).

## Pencil-and-paper rules

Use 1 for white foreground and 0 for black background. Put the center of the structuring element (SE) over one output position. For erosion, write 1 if every active SE position covers a 1. For dilation with the symmetric SEs here, write 1 if any active position covers a 1. Repeat at every position using the original grid for the entire pass. Opening means erode then dilate. Closing means dilate then erode. The small examples below use an infinite zero background and display the indicated window after each pass. OpenCV stores the same binary values as 255 and 0.

Lesson reference: Nou Sotheany, [5. Morphological Image Processing1.pdf](<../5. Morphological Image Processing1.pdf>), pp. 6–10 (SE design), 12–30 (erosion and dilation), and 33–36 (opening and closing). The Lab 6 report supplied the comparison format.

## Task 1 · Repair broken characters

**Goal.** Reconnect interrupted strokes in the white text. A scratch can cut a black gap through a letter and leave a thin white streak in the background.

**Method and choice.** Otsu thresholding converts the scan to a white-ink mask. A 9 x 9 median filter reduces scratch noise, then a 5 x 5 elliptical opening trims fine bright marks. A narrow 3 x 9 elliptical closing bridges short cuts while limiting sideways growth. Removing isolated white components below 240 pixels clears leftover flecks. The shorter closing preserves the i dot and the open side of the e in the enlarged crop; a 5 x 19 closing had sealed them.

**By hand.** Read this column from top to bottom as one broken upright stroke. Use a centered vertical SE three pixels long. At the gap, dilation sees a white neighbor and writes 1. During erosion the gap now has three white pixels under the SE, so its repaired center survives.

```text
Input column     00111011000
After dilation   01111111100
After erosion    00111111000
```

**Result.** The restored crop shows a continuous stroke across several thin cuts in the word fragment "fine". For the h in "the applicable", align the intact h from "than" to the surviving strokes by normalized template correlation. Combine its foreground with the damaged h using a pixelwise OR. This same-scan estimate reconnects both legs into one component. The full image now has 200 white components, down from 1,835. OCR accuracy was not measured.

### Close-up experiment on the lowercase h

[Actual scan and five processing stages](task1/h_comparison.png) · [Selected closing](task1/h_closed.png) · [Experiment code](task1/compare_h.py)

The **h** in “the applicable” is white foreground. Threshold the scan at 127 without inversion. Apply each operation to the full binary image, then display identical crops. Sizes below are OpenCV width × height. Dilation extends white pixels into a crack. Erosion with the same SE retracts the outer growth, leaving sufficiently short cracks filled.

At scan column 1370, the left stem has black runs of 20 pixels (rows 720–739) and 7 pixels (772–778). A centered vertical line of height k can bridge a bounded vertical gap shorter than k. At that column, both 1 × 5 and 5 × 5 leave both gaps open, 1 × 11 fills the 7-pixel gap, and 1 × 21 fills both. The 1 × 21 line is the smallest tested choice that rejoins both cuts at this location. White scratch fragments can also join the letter, and the badly damaged right leg still has missing ink. This local experiment uses the raw thresholded scan; the full-page output adds a separate same-scan reference repair to this h.

## Task 2 · Separate and reconnect objects

**Goal.** Remove the center outline and recover two separate tools, the wrench and the block-damaged hammer.

**Method and choice.** Threshold with Otsu and inspect the full-resolution mask. Near columns 1110 and 1520, short horizontal contacts join the center to the tools. Apply a 1 x 77 vertical opening and copy its result into a nine-column strip at each contact, restricted to the contact rows. A 77-pixel line cannot fit vertically inside the thin bridges. Local processing preserves equally thin parts elsewhere. Select the wrench and center by a foreground seed in each. Close the remaining hammer with a 181 x 181 ellipse that spans its block-shaped gaps, then close the straight handle from column 1980 onward with a 301 x 1 line. This spans edge notches along the shaft. Keep the largest hammer component.

**By hand.** Model one bridge with a 3-pixel vertical SE. Erosion removes the middle connector because the pixels above and below it are black. Dilation restores the two columns. For the hammer, use horizontal closing on a model handle: 001101100 becomes 011111110 after dilation and 001111100 after erosion.

```text
Input     Erode     Dilate
01010     00000     01010
01110     01010     01010
01010     00000     01010
```

**Result.** The color map contains two disconnected foreground components. Each individual mask contains one component. The right handle is continuous, with smoother upper and lower edges where blocks were missing. The repair estimates those edges. The strip and seed coordinates are specific to this scan.

## Task 3 · Clean a fingerprint

**Goal.** Remove isolated white specks and fill small black holes while keeping curved ridges and the valleys between them.

**Method and choice.** Threshold with Otsu. Apply an area opening: label white regions with 8-connectivity and discard those smaller than 60 pixels. Diagonally touching ridge pixels stay together. Then label black regions with 4-connectivity and fill enclosed ones of at most 25 pixels. Keep any valley reaching the frame. Filtering by area preserves the contour of every retained white region during the opening, including narrow, curved ridges.

**By hand.** For this small grid, discard foreground components smaller than two cells and fill enclosed one-cell holes. The isolated 1 on the right disappears first. The central 0 then turns white; the surrounding background still reaches the frame.

```text
Input       Area open   Fill holes
0000000     0000000     0000000
0111001     0111000     0111000
0101000     0101000     0111000
0111000     0111000     0111000
0000000     0000000     0000000
```

**Result.** The filter removed 5,088 foreground pixels and filled 797 hole pixels. The number of white components fell from 410 to 30. An isolated true ridge fragment smaller than 60 pixels would also be removed, and a speck attached to a long ridge can survive.

## Task 4 · Extract a plate boundary

**Goal.** Trace the perimeter and the three hole rims of a custom binary mounting plate. These contours identify the edges an inspector would measure to check the plate outline and hole positions.

**Method and choice.** Draw a polygonal plate and three circular holes. Erode the mask with a centered 3 x 3 square. Subtract the eroded interior from the original mask. A white pixel survives the subtraction exactly when its neighborhood touches black. This gives an inner boundary around both the outside edge and the holes.

**By hand.** In this miniature solid plate, the 3 x 3 square fits only at the center. Subtract that surviving center pixel. For example, the top-middle plate pixel gives 1 - 0 = 1, while the center gives 1 - 1 = 0.

```text
Plate     Eroded    Boundary
00000     00000     00000
01110     00000     01110
01110     00100     01010
01110     00000     01110
00000     00000     00000
```

**Result.** The output traces one outer contour and three inner rims. The filled interior disappears, so the boundary image can be overlaid on an inspection drawing.

## Task 5 · Recover a form grid

**Goal.** Extract the long cell dividers from a custom binary inventory form. A document reader can use the grid to locate the cell for each quantity or unit.

**Method and choice.** Open the form once with a 55 x 1 horizontal line and once with a 1 x 55 vertical line. A long straight divider accommodates its matching SE. Short letter strokes disappear during erosion; dilation restores surviving divider lengths. Take the pixelwise OR to collect both directions. The length 55 exceeds individual straight text runs and fits within the form rules.

**By hand.** Use a 3-cell line to model one row. The first run is a rule and the second is a short mark. Only the long run contains the entire SE. Repeat down columns for the vertical pass, then combine the two outputs.

```text
Input row        01111100110
After erosion    00111000000
After dilation   01111100000
```

**Result.** Four vertical rules and five horizontal rules delimit twelve cells. The text disappears from the grid mask. A tilted or broken rule with no sufficiently long straight run could be missed.

# Frequency-domain filtering lab

## Method

I converted each grayscale input to its centered 2D DFT with `compute_dft()` and viewed the log magnitude with `get_magnitude_spectrum()`. The brightness in this plot represents log(1 + |F|), rescaled for display. A strong repeating pattern can appear as opposite peaks, a line, or a ring. For each image I compared the spectrum with the pattern visible on the subject before choosing a mask.

The filtered spectrum is **G(u,v) = H(u,v) F(u,v)**. The mask H ranges from 0 (reject) to 1 (pass). Offsets (u,v) count frequency bins rightward and downward from the center. Each mask treats opposite frequencies equally and keeps the center, which carries mean brightness. I used `apply_mask()`, `compute_idft()`, and `display_processing()` to reconstruct each image and compare all five processing stages.

## Results

| Input | Evidence in the spectrum | Mask and chosen settings | Observed result and trade-off |
|---|---|---|---|
| 1. Bicycle | Diagonal stripes cross the wall and both wheels. A bright pair lies at offsets ±(33,26), along the direction across the stripes. | Paired circular notches, radius 18 bins. Tested radii 4, 9 and 18. | Radius 4 left visible diagonal texture on the wall. Radius 18 suppressed more of it while the frame and wheels remained recognizable. It also removes more nearby texture frequencies. |
| 2. Horizontal stripes on a portrait | Horizontal rows repeat as brightness changes vertically. Peaks appear on the vertical frequency axis near v = ±71 and ±141. | Four tapered elliptical notches centered on those peaks. Final horizontal and vertical Gaussian widths were 14 and 5 bins. | The horizontal lines across the forehead faded, and the eyes and hairline remained visible. Doubling the widths removed little additional spectral energy. |
| 3. Dotted portrait | A repeating screen of dots produces a lattice. Peaks near (116,0), (±57,36) and (0,71) show how successive rows alternate. | A grid of Gaussian notches, spaced 116 bins across and 35.8 bins between rows. Alternate rows shift 58 bins. The central notch is omitted. Widths were 13 bins across and 8 vertically. | The dot pattern weakened on the face, while the eyes and eyebrows retained detail. Residual texture remains near the borders. Doubling the widths softened facial detail. |
| 4. Forest | Vertical bands extend through the forest. A bright horizontal streak spans the spectrum, consistent with intensity changing across columns. Real vertical trunks contribute on the same axis. | A tapered horizontal reject strip with vertical Gaussian width 2 bins. Rejection decreases near the center over a horizontal width of 9 bins. | The strongest narrow vertical bands weakened. Broad pale columns remain. Increasing rejection also affects the contrast of genuine trunks, which limits how cleanly the two can be separated. |
| 5. Concentric rings on a portrait | The circular ripples generate a bright annulus. Its horizontal and vertical radii in DFT bins differ because the image is rectangular. | Smooth annular band-stop centered at 0.0232 cycles/pixel with width parameter 0.006. Radius is computed as sqrt((u/width)² + (v/height)²). | The face became visible and the rings weakened substantially. The narrow setting left conspicuous rings across the face. Residual central and border patterns remain with the selected width. |

### Five-panel figures

Each figure shows the input, original spectrum, mask, filtered spectrum and reconstruction. Task 2 includes an enlarged view of the center of each mask.

- [Bicycle](task3/image1_task3.png)
- [Horizontal-striped portrait](task3/image2_task3.png)
- [Dotted portrait](task3/image3_task3.png)
- [Forest](task3/image4_task3.png)
- [Concentric-ring portrait](task3/image5_task3.png)

## Width comparison

For each input I varied the mask width while keeping its location fixed. The table reports the percentage of the original non-DC spectral energy removed, computed before display normalization as 100 × Σ(|F|² − |G|²) / Σ|F|², excluding the center from both sums. This measures how much image variation was suppressed. It includes interference and genuine structure. Without a clean reference, the visual checks above are necessary to interpret it.

| Image | Three tested widths, narrow to wide | Energy removed in the same order | Selected |
|---|---|---|---|
| 1 | Radii 4, 9, 18 bins | 28.6%, 31.7%, 33.7% | 18 |
| 2 | Width pairs (7,2.5), (14,5), (28,10) bins | 20.4%, 20.9%, 21.3% | (14,5) |
| 3 | Width pairs (6.5,4), (13,8), (26,16) bins | 29.5%, 32.6%, 36.9% | (13,8) |
| 4 | Strip widths 1, 2, 4 bins | 29.5%, 31.8%, 34.0% | 2 |
| 5 | Widths 0.0015, 0.003, 0.006 cycles/pixel | 21.9%, 25.7%, 26.5% | 0.006 |

The supplied inverse transform rescales each reconstructed image for display. Apparent differences in overall brightness should therefore be interpreted cautiously.

## Run the tasks independently

From the project root, each command below writes one PNG for image 1. Change the number to select another image, replace `--image 1` with `--all` for the full set, or add `--show` to display the saved figure.

```sh
.venv/bin/python -m lab6.task1.magnitude_spectrum --image 1
.venv/bin/python -m lab6.task2.filter_masks --image 1
.venv/bin/python -m lab6.task3.reconstruct --image 1
```

Task 3 imports the mask design directly and starts with the original PNG. It can run independently of the saved figures from Tasks 1 and 2.

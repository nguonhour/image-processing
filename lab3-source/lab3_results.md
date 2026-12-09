# Lab 3 results

Enhancement: output = round(255 * (input / 255) ** gamma).
Gamma below 1 brightens dark pixels. All original files and detector settings were preserved.

| Image | People detected | Confidence scores |
|---|---:|---|
| test1.jpg | 3 | 0.980, 0.609, 0.869 |
| test2.jpg | 1 | 0.966 |
| test3.jpg | 1 | 0.618 |
| enhanced_images/test1_gamma_0.3.png | 3 | 0.654, 0.988, 0.849 |
| enhanced_images/test1_gamma_0.5.png | 4 | 0.987, 0.880, 0.766, 0.649 |
| enhanced_images/test1_gamma_0.7.png | 4 | 0.984, 0.785, 0.698, 0.924 |
| enhanced_images/test2_gamma_0.3.png | 4 | 0.985, 0.998, 1.000, 0.899 |
| enhanced_images/test2_gamma_0.5.png | 5 | 0.987, 0.971, 0.998, 0.651, 0.850 |
| enhanced_images/test2_gamma_0.7.png | 4 | 0.988, 0.822, 0.952, 0.611 |
| enhanced_images/test3_gamma_0.3.png | 1 | 0.843 |
| enhanced_images/test3_gamma_0.5.png | 2 | 0.600, 0.881 |
| enhanced_images/test3_gamma_0.7.png | 1 | 0.854 |

Gamma 0.5 gave the highest detection count (including ties) on each image.
Visual inspection shows additional boxes over visible people, including the left silhouette in test1 and central silhouette in test3. Some people in the group photograph remain missed. These are detection counts, not a formal accuracy measurement against annotated ground truth.

Part 1 uses manual CDF-min histogram equalization. Both input and output span 0–255, but their brightness distributions differ. The original has many dark and middle-gray pixels; equalization increases visible contrast in the clouds and walkway. The output histogram need not be flat.

Reproduce from lab3-source with the virtual environment active:
```bash
python manual_he.py
python ehance_image.py
python Person_Detection.py test1.jpg
python Person_Detection.py enhanced_images/test1_gamma_0.5.png
```
Repeat the detector commands for test2 and test3. Use OpenCV 4; OpenCV 5 removed the required Darknet importer.

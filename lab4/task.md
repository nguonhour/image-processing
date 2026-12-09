Lab 4: Spatial Filtering
 
Task 1: Create the Functions
Write a Python function convolve2d(image, kernel, padding_type). Do not use pre-built filtering functions like cv2.filter2D or scipy.signal.convolve2d.
Implement logic to handle image boundaries using at least one padding strategy (Zero or Replicate padding).
Test to enhance image1.png and image2.png
Task 2: Traffic Camera Pipeline (Automated License Plate Edge Extraction)
Load traffic_capture.jpg.
Use the function created in Task 1 to apply for edge detection. You can apply any technique you have learnt to generate a good license plate edge. The better edge we have the better accuracy we might get for license plate detection.
Give reasons why you think your result is good enough.
Task 3: Medical Diagnostics (X-Ray Enhancement)
The image bone_scan.png is slightly blurry, making it difficult for the doctor to confidently diagnose issues such as a hairline fracture. You must enhance the bone details to be sharper.

You have to give reasons why you think your result is good enough.

Task 4: The Noise Reduction
The image noise.jpg is degraded by noise.

Apply techniques you have learnt to remove the noise
Give explanation of the reason you use those technique/method.
Submission
Source Code: Submit your Python code.
Lab Report (PDF): Submit a report containing your final output images for Tasks 2, 3, and 4, alongside your required explanations for the each task.
bone_scan.png bone_scan.png18 November 2026, 11:18 PM
image1.png image1.png18 November 2026, 9:58 PM
image2.png image2.png18 November 2026, 9:58 PM
noise.jpg noise.jpg18 November 2026, 11:18 PM
traffic_capture.jpg traffic_capture.jpg18 November 2026, 11:18 PM

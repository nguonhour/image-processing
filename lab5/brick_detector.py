import cv2
import numpy as np
import sys

def detect_brick_joints(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image at {image_path}")
        return
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 25, 75)
    cv2.imwrite("edges.png", edges)  
    
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, threshold=40, minLineLength=25, maxLineGap=15)
    
    count = 0
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 2)
            count += 1
            
    print(f"Detected {count} structural line segments in {image_path}")
    
    output_path = "mortar_detection.png"
    if len(sys.argv) > 2:
        output_path = sys.argv[2]
        
    cv2.imwrite(output_path, img)
    print(f"Result saved to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python mortar_detector.py <image_path> [output_path]")
    else:
        detect_brick_joints(sys.argv[1])

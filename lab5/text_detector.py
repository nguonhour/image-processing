import cv2
import numpy as np
import sys

def detect_text_regions(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image at {image_path}")
        return
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    _, thresh = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY)
    
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    MAX_AREA_THRESHOLD = 500

    count = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < MAX_AREA_THRESHOLD:
           
            x, y, w, h = cv2.boundingRect(cnt)
            
            if w > 2 and h > 2:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 1)
                count += 1
            
    print(f"Detected {count} potential regions in {image_path}")
    
    output_path = "detection_result.png"
    if len(sys.argv) > 2:
        output_path = sys.argv[2]
        
    cv2.imwrite(output_path, img)
    print(f"Result saved to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python text_detector.py <image_path> [output_path]")
    else:
        detect_text_regions(sys.argv[1])

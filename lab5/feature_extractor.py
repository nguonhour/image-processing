import cv2
import numpy as np
import sys

def extract_features(image_path):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image at {image_path}")
        return
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 150, 250)
    
    contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

    
    count = 0
    for cnt in contours:
        cv2.drawContours(img, [cnt], -1, (255, 0, 0), 2)
        count += 1
            
    print(f"Extracted {count} unique features in {image_path}")
    
    output_path = "feature_extraction.png"
    if len(sys.argv) > 2:
        output_path = sys.argv[2]
        
    cv2.imwrite(output_path, img)
    print(f"Result saved to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python feature_extractor.py <image_path> [output_path]")
    else:
        extract_features(sys.argv[1])

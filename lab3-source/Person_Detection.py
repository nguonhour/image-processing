import cv2
import numpy as np
import os
import sys

# Get the full path of the current script
file_path = __file__

# Get just the filename (e.g., "detect.py")
file_name = os.path.basename(file_path)



# ______YOLO Model configuration files and weights ______
CONFIG_FILE = 'yolov3.cfg'
WEIGHTS_FILE = 'yolov3.weights'
NAMES_FILE = 'coco.names'
TARGET_CLASS_ID = 0  # class 'Person' COCO format


net = cv2.dnn.readNet(WEIGHTS_FILE, CONFIG_FILE) # Loads a YOLOv3 pre‑trained model into OpenCV’s DNN module
net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV) # Use OpenCV built‑in math computation (convolutions, pooling, fully connected layers) of deep learning layers
net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU) # Use CPU for computations

layer_names = net.getLayerNames()
output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()] # Get the names of the output layers (that are not connected to any other layer)
# When run the inference if we don’t specify output_layers, we will get outputs from all layers (huge, unnecessary data).
# Thus, specifying only the unconnected output layers we will get just the detection results (bounding boxes, confidences, class IDs).


def detect_people_yolo(image_path, net, output_layers, target_class_id):

    img = cv2.imread(image_path)
    if img is None:
        return None, 0, 0.0 # Return zero detections, zero bounding boxes, 
    
    height, width, _ = img.shape
    

    blob = cv2.dnn.blobFromImage(img, 1/255.0, (416, 416), swapRB=True, crop=False)
    # Preprocess the image into the format the neural network expects Normalize pixel values to [0,1], resize to 416x416, convert BGR to RGB
    # 1/255.0: scale pixel values by 255 so they’re normalized to [0,1]
    # (416, 416): Resizes the image to 416×416 pixels (the target size of YOLO’s standard input size)
    # swapRB=True: OpenCV loads images in BGR format by default, while the model expects RGB format
    # crop=False: Resize without cropping
    # blob: a 4D tensor with shape (1, 3, 416, 416) → (batch size (images in the batch), channels(RGB), height, width).

    net.setInput(blob) # Loads the preprocessed image into the neural network object (net).
    outs = net.forward(output_layers) # Runs the image through the forward neural network to compute the outputs of the specified output layers.
    # outs: a list of NumPy arrays containing detection results:
        # Bounding box coordinates (relative to 416×416 input).
        # Confidence scores.
        # Class probabilities.
    
    boxes = []
    confidences = []
    
    for out in outs:
        for detection in out:
            scores = detection[5:]
            # The first 5 elements are box coordinates and objectness score; the rest are class scores [center_x, center_y, width, height, objectness_score, class1_score, class2_score, ...]
            class_id = np.argmax(scores) # Get the index of the class with the highest score
            confidence = scores[class_id] # Get the confidence score for that class
            
            if class_id == target_class_id and confidence > 0.5:
                # normalize box coordinates back to original image size
                center_x, center_y = int(detection[0] * width), int(detection[1] * height)
                w, h = int(detection[2] * width), int(detection[3] * height)
                x, y = int(center_x - w / 2), int(center_y - h / 2)
                
                boxes.append([x, y, w, h])
                confidences.append(float(confidence))

    # Apply Non-Max Suppression (NMS) to eliminate redundant, overlapping boxes
    indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
    # boxes: list of bounding boxes predicted by the network. Each box is usually [x, y, width, height]
    # confidences: list of confidence scores for each box (how sure the model is about the detection)
    # 0.5 (confidence score threshold): minimum confidence required to keep a box.
    # If confidence < 0.5, the box is discarded before NMS.
    # 0.4 (NMS threshold / IoU threshold): overlap threshold for suppression.
    # If two boxes overlap more than 40% (IoU > 0.4), the one with lower confidence is suppressed.
    
    
    final_count = 0
    final_scores = [] 

    for i in range(len(boxes)):
        if i in indexes:
            x, y, w, h = boxes[i]
            # Draw a bounding box (rectangle)
            cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)

            # Put the class name and confidence score on the each box
            class_name = "Person"
            score_text = f"{class_name}: {confidences[i]:.2f}"
            cv2.putText(img, score_text, (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
            
            final_count += 1
            final_scores.append(confidences[i]) 

        
    return img, final_count



def main():

    if len(sys.argv) < 2:
        print(f"Please parse the images as argument: python {file_name} <image_file_or_folder>")
        sys.exit(1)
    
    path = sys.argv[1]

    if os.path.isfile(path):
        
        result_img, count = detect_people_yolo(path, net, output_layers, TARGET_CLASS_ID)
    
        if result_img is not None:
            folder = 'detection_results'
            os.makedirs(folder, exist_ok=True)
            output_filename = f'detected_YOLO_{os.path.basename(path)}'
            cv2.imwrite(folder+'/'+output_filename, result_img)
        
            
            print(f"\nImage: **{path}**")
            print(f"  Detected people: **{count}**")

    elif os.path.isdir(path):
        os.chdir(path)
        path = os.getcwd()
        for file in os.listdir(path):
            if not os.path.exists(file):
                print(f"Warning: Image file '{file}' not found.")
                continue
            result_img, count = detect_people_yolo(file, net, output_layers, TARGET_CLASS_ID)
            
            if result_img is not None:
                folder = 'detection_results'
                os.chdir('..')
                os.makedirs(folder, exist_ok=True)
                output_filename = f'detected_YOLO_{file}'
                cv2.imwrite(folder+'/'+output_filename, result_img)
            
                
                print(f"\nImage: **{file}**")
                print(f"  Detected people: **{count}**")
            os.chdir(path)
    else:
        print("Invalid path: must be an image file or folder")

if __name__ == "__main__":
    main()
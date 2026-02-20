import cv2
import os 

label = input("What item are you collecting data for? (color_type: e.g., black_hoodie)")
path = f"data/{label}"

if not os.path.exists(path):
    os.makedirs(path)

cam = cv2.VideoCapture(0)
print("Camera is on! Press 's' to save or 'q' to quit. ")
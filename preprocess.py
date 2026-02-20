import cv2
import os
from tqdm import tqdm 

RAW_DATA_DIR = 'data'
PROCESSED_DATA_DIR = 'processed_data'
IMG_SIZE = 224

if not os.path.exists(PROCESSED_DATA_DIR):
    os.makedirs(PROCESSED_DATA_DIR)

for item in os.listdir(RAW_DATA_DIR):
    item_path = os.path.join(RAW_DATA_DIR, item)
    if not os.path.isdir(item_path):
        continue

    save_path = os.path.join(PROCESSED_DATA_DIR, item)
    if not os.path.exists(save_path):
        os.makedirs(save_path)

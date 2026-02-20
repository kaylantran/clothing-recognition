import cv2
import os
from tqdm import tqdm 

RAW_DATA_DIR = 'data'
PROCESSED_DATA_DIR = 'processed_data'
IMG_SIZE = 224

if not os.path.exists(PROCESSED_DATA_DIR):
    os.makedirs(PROCESSED_DATA_DIR)
    
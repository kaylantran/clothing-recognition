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

    print(f"Processing: {item}")
    for img_name in tqdm(os.listdir(item_path)):
        try: 
            img_path = os.path.join(item_path, img_name)
            img = cv2.imread(img_path)

            resized_img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

            cv2.imwrite(os.path.join(save_path, img_name), resized_img)
        except Exception as e:
            print(f"Error processing {img_name}: {e}")

print("Data preprocessing complete!")


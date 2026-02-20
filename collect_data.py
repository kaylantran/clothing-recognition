import cv2
import os 

label = input("What item are you collecting data for? (color_type: e.g., black_hoodie): ")
path = f"data/{label}"

if not os.path.exists(path):
    os.makedirs(path)

cam = cv2.VideoCapture(0)
print("Camera is on! Press 's' to save or 'q' to quit. ")

count = 0

while True:
    ret, frame = cam.read()

    cv2.imshow("Collector", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        filename = f"{path}/{label}_{count}.jpg"
        cv2.imwrite(filename, frame)
        print(f"Saved: {filename}")
        count+=1
    elif key == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
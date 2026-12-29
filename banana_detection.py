from ultralytics import YOLO
import cv2 

model = YOLO("yolo11n.pt")
camera = cv2.VideoCapture(0)

while camera.isOpened():
    success, frame = camera.read()
    if not success:
        break

    result = model(frame, classes=[46], verbose=False)[0]  # 46 = banana

    for box in result.boxes.xyxy:
        coordinates = tuple(box.int().tolist())
        print("Banana Coordinates:", coordinates)

    cv2.imshow("Banana Detection", result.plot())

    # press q in the video window to stop
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

import cv2
import numpy as np

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Webcam not detected.")
    exit()

current_effect = "none"

def apply_effect(frame, effect):
    if effect == "red":
        red = frame.copy()
        red[:, :, 0] = 0
        red[:, :, 1] = 0
        return red

    if effect == "green":
        green = frame.copy()
        green[:, :, 0] = 0
        green[:, :, 2] = 0
        return green

    if effect == "blue":
        blue = frame.copy()
        blue[:, :, 1] = 0
        blue[:, :, 2] = 0
        return blue

    if effect == "sobel":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
        sobel = cv2.convertScaleAbs(sobelx + sobely)
        return sobel

    if effect == "canny":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        canny = cv2.Canny(gray, 100, 200)
        return canny

    return frame

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Cannot read frame.")
        break

    frame = cv2.flip(frame, 1)
    processed = apply_effect(frame, current_effect)

    cv2.putText(processed, f"Effect: {current_effect}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Color and Edge Filters", processed)

    key = cv2.waitKey(1)

    if key == ord('r'):
        current_effect = "red"
    elif key == ord('g'):
        current_effect = "green"
    elif key == ord('b'):
        current_effect = "blue"
    elif key == ord('s'):
        current_effect = "sobel"
    elif key == ord('c'):
        current_effect = "canny"
    elif key == ord('q'):
        break
    elif key != -1:
        print("Invalid key pressed. Use R, G, B, S, C, or Q.")

cap.release()
cv2.destroyAllWindows()
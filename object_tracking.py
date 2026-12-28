# webcam
# hsv = filter out colours: green
# countours in order to draw bounding boxes

import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower = np.array([35, 50, 50])
    higher = np.array([85, 255, 255])

    # mask : green objects
    mask = cv2.inRange(hsv, lower, higher)

    # drawing rectangales
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cn in contours:
        if cv2.contourArea(cn) > 500:
            x, y, w, h = cv2.boundingRect(cn)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow("Tracking", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

import cv2
import mediapipe as mp
import numpy as np
import time

# New MediaPipe Tasks API imports
from mediapipe.tasks.python import vision
from mediapipe.tasks.python import BaseOptions
from mediapipe.tasks.python.vision import HandLandmarker
from mediapipe.tasks.python.vision import HandLandmarkerOptions
from mediapipe.tasks.python.vision import RunningMode

# Load hand landmark model
model_path = "hand_landmarker.task"

# Hand landmarker setup
options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=RunningMode.VIDEO,
    num_hands=1,
)

landmarker = HandLandmarker.create_from_options(options)

# Webcam capture
cap = cv2.VideoCapture(0)

# Drawing variables
canvas = None
draw_color = (0, 0, 0)
brush_thickness = 7
xp, yp = 0, 0

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    timestamp = int(time.time() * 1000)

    result = landmarker.detect_for_video(mp_image, timestamp)

    if result.hand_landmarks:

        for hand_landmarks in result.hand_landmarks:

            h, w, _ = frame.shape

            lm_list = []

            for lm in hand_landmarks:

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                lm_list.append((cx, cy))

                cv2.circle(frame, (cx, cy), 5, (255, 0, 255), -1)

            # Draw connections manually
            connections = [
                (0,1),(1,2),(2,3),(3,4),
                (0,5),(5,6),(6,7),(7,8),
                (5,9),(9,10),(10,11),(11,12),
                (9,13),(13,14),(14,15),(15,16),
                (13,17),(17,18),(18,19),(19,20),
                (0,17)
            ]

            for c in connections:
                cv2.line(frame, lm_list[c[0]], lm_list[c[1]], (0,255,0), 2)

            index_finger = lm_list[8]
            middle_finger = lm_list[12]
            thumb_tip = lm_list[4]
            pinky_tip = lm_list[20]

            # Distances
            dist_index_middle = np.linalg.norm(
                np.array(index_finger) - np.array(middle_finger)
            )

            dist_thumb_index = np.linalg.norm(
                np.array(index_finger) - np.array(thumb_tip)
            )

            dist_thumb_pinky = np.linalg.norm(
                np.array(thumb_tip) - np.array(pinky_tip)
            )

            # Clear canvas
            if dist_thumb_index < 40:
                canvas = np.zeros_like(frame)

            # Change colors
            if dist_thumb_pinky < 40:

                if draw_color == (0, 0, 0):
                    draw_color = (0, 255, 0)

                elif draw_color == (0, 255, 0):
                    draw_color = (0, 0, 255)

                else:
                    draw_color = (0, 0, 0)

            # Drawing mode
            if dist_index_middle > 60:

                cx, cy = index_finger

                if xp == 0 and yp == 0:
                    xp, yp = cx, cy

                cv2.line(
                    canvas,
                    (xp, yp),
                    (cx, cy),
                    draw_color,
                    brush_thickness
                )

                xp, yp = cx, cy

            else:
                xp, yp = 0, 0

    # Merge canvas
    gray_canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)

    _, inv_mask = cv2.threshold(
        gray_canvas,
        50,
        255,
        cv2.THRESH_BINARY_INV
    )

    inv_mask = cv2.cvtColor(inv_mask, cv2.COLOR_GRAY2BGR)

    frame = cv2.bitwise_and(frame, inv_mask)
    frame = cv2.bitwise_or(frame, canvas)

    # Color text
    color_text = "black"

    if draw_color == (0, 255, 0):
        color_text = "green"

    elif draw_color == (0, 0, 255):
        color_text = "red"

    cv2.putText(
        frame,
        f"Color: {color_text}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (80, 80, 80),
        2
    )

    cv2.putText(
        frame,
        "Thumb+Index: Clear",
        (10, frame.shape[0] - 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 0),
        2
    )

    cv2.putText(
        frame,
        "Thumb+Pinky: Change Color",
        (10, frame.shape[0] - 15),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 0, 0),
        2
    )

    cv2.imshow("Gesture Drawing", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
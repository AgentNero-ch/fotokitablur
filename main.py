import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from mediapipe.tasks.python.vision import HandLandmarkerOptions, RunningMode
from mediapipe import Image

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.3,
    min_hand_presence_confidence=0.3,
    min_tracking_confidence=0.3,
)
detector = vision.HandLandmarker.create_from_options(options)

cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    timestamp = int(cap.get(cv2.CAP_PROP_POS_MSEC))
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    result = detector.detect_for_video(mp_image, timestamp)

    finger_count = 0

    if result.hand_landmarks:
        for hand in result.hand_landmarks:
            # Thumb: tip vs IP
            if hand[4].x < hand[3].x:
                finger_count += 1
            # Index
            if hand[8].y < hand[6].y:
                finger_count += 1
            # Middle
            if hand[12].y < hand[10].y:
                finger_count += 1
            # Ring
            if hand[16].y < hand[14].y:
                finger_count += 1
            # Pinky
            if hand[20].y < hand[18].y:
                finger_count += 1

    if finger_count == 2:
        frame = cv2.GaussianBlur(frame, (45, 45), 10)

    cv2.imshow("Foto gue blur", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

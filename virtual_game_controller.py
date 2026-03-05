import cv2
import mediapipe as mp
import pyautogui
import time
from collections import deque
import pyvirtualcam
from pyvirtualcam import PixelFormat

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Webcam setup
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Gesture buffer for smoothing
gesture_buffer = deque(maxlen=5)
last_triggered = None
last_trigger_time = time.time()
cooldown = 0.2  # seconds

def distance(a, b):
    return ((a.x - b.x)**2 + (a.y - b.y)**2)**0.5

def detect_gesture(landmarks):
    wrist = landmarks[0]
    tips = [landmarks[i] for i in [4, 8, 12, 16, 20]]  # thumb, index, middle, ring, pinky
    extended = [distance(tip, wrist) > 0.22 for tip in tips]
    count = sum(extended)

    if count == 0:
        return None
    if extended[1] and not any(extended[i] for i in [0,2,3,4]):
        return 'a'
    if extended[1] and extended[2] and not any(extended[i] for i in [0,3,4]):
        return 'd'
    if all(extended):
        return 'w'
    if count == 3:
        return 'space'
    elif count == 4:
        return 's'
    return None

# Start virtual camera
with pyvirtualcam.Camera(width=640, height=480, fps=30, fmt=PixelFormat.BGR) as cam:
    print(f'🎥 Virtual camera started: {cam.device}')

    while True:
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        current_gesture = None

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                current_gesture = detect_gesture(hand_landmarks.landmark)

        gesture_buffer.append(current_gesture)

        if current_gesture and gesture_buffer.count(current_gesture) >= 3:
            if current_gesture != last_triggered or time.time() - last_trigger_time > cooldown:
                pyautogui.press(current_gesture)
                print(f"Pressed: {current_gesture}")
                last_triggered = current_gesture
                last_trigger_time = time.time()

            cv2.putText(img, f"Gesture: {current_gesture}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # Send frame to virtual camera
        cam.send(img)
        cam.sleep_until_next_frame()

        # Optional preview window
        cv2.imshow("Gesture Controller", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
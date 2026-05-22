import cv2
import mediapipe as mp
import threading
from playsound import playsound

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# ================== SOUND ==================
def play_sound(file):
    threading.Thread(target=playsound, args=(file,)).start()

# ================== HITUNG JARI ==================
def count_fingers(hand_landmarks):
    fingers = []

    # Ibu jari
    if hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # 4 jari lainnya
    tips = [8, 12, 16, 20]
    for tip in tips:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers.count(1)

# ================== LOOP ==================
while True:
    success, frame = cap.read()
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

            total = count_fingers(handLms)

            cv2.putText(frame, f'Jari: {total}', (10, 70),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            # ================== GESTURE ==================
            if total == 1:
                play_sound("suara1.mp3")
            elif total == 2:
                play_sound("suara2.mp3")
            elif total == 3:
                play_sound("suara3.mp3")
            elif total == 5:
                play_sound("suara_master.mp3")

    cv2.imshow("Kicau Mania Gesture", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
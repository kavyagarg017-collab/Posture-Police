import cv2
import time
import pygame

pygame.mixer.init()
pygame.mixer.music.load('alert.mp3.wav')

cap = cv2.VideoCapture(0)
alert_time = 00

print("Posture Police is ON!")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w = frame.shape[:2]

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    good_posture = False

    for (x, y, fw, fh) in faces:
        cv2.rectangle(frame, (x, y), (x+fw, y+fh), (255, 255, 0), 2)
        face_center_y = y + fh // 2
        if face_center_y < h // 2:
            good_posture = True

    if len(faces) == 0:
        cv2.putText(frame, "No face detected!", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 0), 3)
    elif good_posture:
        pygame.mixer.music.stop()
        cv2.putText(frame, "Good Posture! :)", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
    else:
        cv2.putText(frame, "SIT STRAIGHT! :(", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
        if time.time() - alert_time > 5:
            pygame.mixer.music.play()
            alert_time = time.time()

    cv2.imshow("Posture Police", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
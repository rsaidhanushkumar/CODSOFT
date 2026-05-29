import cv2
import os

TRAINER_FILE = "trainer.yml"
LABELS_FILE = "labels.txt"

if not os.path.exists(TRAINER_FILE):
    print("trainer.yml not found. First run: python train.py")
    exit()

if not os.path.exists(LABELS_FILE):
    print("labels.txt not found. First run: python train.py")
    exit()

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(TRAINER_FILE)

labels = {}

with open(LABELS_FILE, "r") as file:
    for line in file:
        label, name = line.strip().split(",")
        labels[int(label)] = name

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera not opening.")
    exit()

print("Press Q to exit.")

while True:
    ret, frame = camera.read()

    if not ret:
        print("Failed to read camera.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))

        label, confidence = recognizer.predict(face)

        if confidence < 75:
            name = labels.get(label, "Unknown")
        else:
            name = "Unknown"

        text = f"{name} ({round(confidence, 2)})"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        cv2.putText(
            frame,
            text,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Face Detection and Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
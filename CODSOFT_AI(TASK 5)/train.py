import cv2
import os
import numpy as np

DATASET_PATH = "dataset"
TRAINER_FILE = "trainer.yml"
LABELS_FILE = "labels.txt"

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

faces = []
labels = []
label_names = {}
label_id = 0

for person_name in os.listdir(DATASET_PATH):
    person_path = os.path.join(DATASET_PATH, person_name)

    if not os.path.isdir(person_path):
        continue

    print(f"Training: {person_name}")
    label_names[label_id] = person_name

    for image_name in os.listdir(person_path):
        image_path = os.path.join(person_path, image_name)

        image = cv2.imread(image_path)
        if image is None:
            print(f"Skipped: {image_path}")
            continue

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        detected_faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5
        )

        for (x, y, w, h) in detected_faces:
            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, (200, 200))

            faces.append(face)
            labels.append(label_id)

    label_id += 1

if len(faces) == 0:
    print("No faces found. Add clear face images in dataset folders.")
    exit()

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(labels))
recognizer.save(TRAINER_FILE)

with open(LABELS_FILE, "w") as file:
    for label, name in label_names.items():
        file.write(f"{label},{name}\n")

print("Training completed successfully.")
print("trainer.yml and labels.txt created.")
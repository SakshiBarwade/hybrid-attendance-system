import face_recognition
import os
import pickle

dataset_path = "data/faces"

encodings = {}
for file in os.listdir(dataset_path):
    if file.endswith(".jpg"):
        path = os.path.join(dataset_path, file)
        image = face_recognition.load_image_file(path)

        face_enc = face_recognition.face_encodings(image)

        if face_enc:
            student_id = file.split(".")[0]
            encodings[student_id] = face_enc[0]

# save encodings
with open("backend/encodings.pkl", "wb") as f:
    pickle.dump(encodings, f)

print("Encodings saved")
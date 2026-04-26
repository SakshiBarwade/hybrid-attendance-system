from flask import Flask, jsonify
import cv2
import psycopg2
import time

print("FINAL SYSTEM RUNNING")

app = Flask(__name__)

# 🔗 DATABASE CONNECTION
conn = psycopg2.connect(
    "postgresql://neondb_owner:npg_74TrauymhMcg@ep-wild-star-am4ibkrs-pooler.c-5.us-east-1.aws.neon.tech/neondb?sslmode=require"
)
cursor = conn.cursor()

@app.route('/')
def home():
    return "Server is running"

@app.route('/verify')
def verify():
    student_id = "101"

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        return jsonify({"status": "CAMERA_ERROR"})

    time.sleep(2)  # allow camera to start

    ret, frame = cap.read()
    cap.release()

    if not ret or frame is None:
        return jsonify({"status": "CAPTURE_FAILED"})

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) > 0:
        status = "PRESENT"
    else:
        status = "ABSENT"

    # 💾 SAVE TO DATABASE
    cursor.execute(
        "INSERT INTO attendance (student_id, status) VALUES (%s, %s)",
        (student_id, status)
    )
    conn.commit()

    return jsonify({"status": status})

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=5000, debug=True)
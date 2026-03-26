import cv2
import face_recognition
import pickle
import serial
import time

# Serial port (change as per your PC)
arduino = serial.Serial('COM9', 9600, timeout=1)
time.sleep(2)

# Load known faces
data = pickle.loads(open("encodings.pickle", "rb").read())

# ESP32 live stream
#url = "http://192.168.137.14/stream"
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    boxes = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, boxes)

    match_found = False

    for encoding in encodings:
        matches = face_recognition.compare_faces(data["encodings"], encoding)

        if True in matches:
            match_found = True
            break

    # Send command to Arduino
    if match_found:
        print("MATCH → Sending ON")
        arduino.write(b'1')
    else:
        arduino.write(b'0')

    cv2.imshow("Face Control", frame)
    if cv2.waitKey(1) == ord('q'):
        break


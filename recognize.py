import cv2
import face_recognition
import os
import time
import serial
import tkinter as tk
from tkinter import Label, messagebox
from PIL import Image, ImageTk

# Setup Serial
try:
    arduino = serial.Serial('COM3', 9600, timeout=1)
    time.sleep(2)  # wait for connection to establish
except:
    arduino = None
    print("⚠️ Could not connect to Arduino on COM3")

# Load known faces
known_face_encodings = []
known_face_names = []
database_path = "database"

for file in os.listdir(database_path):
    image_path = os.path.join(database_path, file)
    image = face_recognition.load_image_file(image_path)
    encoding = face_recognition.face_encodings(image)
    if encoding:
        known_face_encodings.append(encoding[0])
        parts = os.path.splitext(file)[0].split("_", 1)
        name = parts[1] if len(parts) > 1 else "Unknown"
        known_face_names.append(name)

# Initialize camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    messagebox.showerror("Error", "Camera access failed.")
    exit()

# UI Setup
root = tk.Tk()
root.title("Smart Face Recognition")
root.geometry("900x600")
root.configure(bg="#1E1E2E")

Label(root, text="Smart Face Lock", font=("Arial", 20, "bold"), fg="#FFD700", bg="#1E1E2E").pack(pady=10)
video_label = Label(root, bg="#1E1E2E")
video_label.pack()
status_label = Label(root, text="Status: Waiting...", font=("Arial", 14), fg="white", bg="#1E1E2E")
status_label.pack(pady=10)

# State
last_status = None
last_name = ""
last_log_time = time.time()

def send_to_arduino(command):
    if arduino and arduino.is_open:
        arduino.write(command.encode())
        print("Sent to Arduino:", command)

def recognize_faces():
    global last_status, last_name, last_log_time

    ret, frame = cap.read()
    if not ret:
        messagebox.showerror("Error", "Camera frame error.")
        root.quit()

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    current_status = "LOCK"
    current_name = "No Face"

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding)
        name = "Unauthorized"

        if True in matches:
            index = matches.index(True)
            name = known_face_names[index]
            current_status = "UNLOCK"
            current_name = name
        else:
            current_status = "LOCK"
            current_name = "Unauthorized"

    # Send to Arduino if status changed
    if current_status != last_status:
        send_to_arduino(current_status)
        last_status = current_status

    if current_status == "UNLOCK":
        if current_name != last_name or time.time() - last_log_time >= 5:
            print(f"✅ {current_name} granted access at {time.strftime('%H:%M:%S')}")
            last_name = current_name
            last_log_time = time.time()
    elif current_status == "LOCK" and current_name == "Unauthorized":
        print(f"❌ Unauthorized access at {time.strftime('%H:%M:%S')}")

    # Draw rectangles
    for (top, right, bottom, left) in face_locations:
        color = (0, 255, 0) if current_status == "UNLOCK" else (0, 0, 255)
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv2.putText(frame, current_name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    # UI update
    img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).resize((640, 480))
    img = ImageTk.PhotoImage(img)
    video_label.config(image=img)
    video_label.image = img
    status_label.config(text=f"Status: {current_name}", fg="#32CD32" if current_status == "UNLOCK" else "#FF4500")

    root.after(50, recognize_faces)

def on_exit():
    if arduino and arduino.is_open:
        arduino.write(b'LOCK')
        arduino.close()
    cap.release()
    root.quit()

tk.Button(root, text="Exit", font=("Arial", 12, "bold"), fg="black", bg="#E63946", command=on_exit).pack(pady=10)
recognize_faces()
root.mainloop()

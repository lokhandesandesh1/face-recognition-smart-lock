import cv2
import sys
try:
    import tkinter as tk
    from tkinter import Label, Entry, Button, messagebox
    from PIL import Image, ImageTk
    import os
except ModuleNotFoundError as e:
    print("Error: Required module is missing.", e)
    sys.exit(1)

# Ensure database directory exists
if not os.path.exists("database"):
    os.makedirs("database")

# Set up the main application window
root = tk.Tk()
root.title("Face Capture System")
root.geometry("800x600")
root.configure(bg="#2A2D3E")  # Dark-themed background

# Global variables
cap = cv2.VideoCapture(0)
photo_label = None
name_var = tk.StringVar()
id_var = tk.StringVar()
image_preview = None

if not cap.isOpened():
    messagebox.showerror("Error", "Could not access the camera.")
    sys.exit(1)

def capture_face():
    global image_preview
    ret, frame = cap.read()
    if ret:
        if not name_var.get() or not id_var.get():
            messagebox.showerror("Error", "Name and Unique ID cannot be empty.")
            return
        face_filename = f"database/{id_var.get()}_{name_var.get()}.jpg"
        cv2.imwrite(face_filename, frame)
        
        # Convert to Tkinter-compatible format
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        img = img.resize((200, 200))  # Resize for preview
        image_preview = ImageTk.PhotoImage(img)
        
        # Update preview label
        preview_label.config(image=image_preview)
        messagebox.showinfo("Success", f"Face saved as {face_filename}")
    else:
        messagebox.showerror("Error", "Failed to capture image")

def exit_app():
    cap.release()
    root.destroy()

# UI Components
Label(root, text="Face Capture System", font=("Arial", 20, "bold"), fg="#FCA311", bg="#2A2D3E").pack(pady=10)
Label(root, text="Enter Name:", font=("Arial", 12), fg="white", bg="#2A2D3E").pack()
Entry(root, textvariable=name_var, font=("Arial", 12)).pack(pady=5)
Label(root, text="Enter Unique ID:", font=("Arial", 12), fg="white", bg="#2A2D3E").pack()
Entry(root, textvariable=id_var, font=("Arial", 12)).pack(pady=5)

capture_btn = Button(root, text="Capture Face", font=("Arial", 12, "bold"), fg="black", bg="#4CAF50", command=capture_face)
capture_btn.pack(pady=10)

preview_label = Label(root, bg="#2A2D3E")
preview_label.pack(pady=10)

exit_btn = Button(root, text="Exit", font=("Arial", 12, "bold"), fg="black", bg="#E63946", command=exit_app)
exit_btn.pack(pady=10)

root.mainloop()

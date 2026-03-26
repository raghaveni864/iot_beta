import cv2
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import threading
import os

def capture_image():
    def save_image(frame):
        file_path = filedialog.asksaveasfilename(defaultextension=".jpg",
                                                  filetypes=[("JPEG files", "*.jpg"), ("All files", "*.*")],
                                                  initialdir=os.path.join(os.getcwd(), "known_faces"))
        if file_path:
            cv2.imwrite(file_path, frame)
            print(f"Image saved to {file_path}")
        btn_capture.configure(bg="green")

    ret, frame = cap.read()
    if ret:
        btn_capture.configure(bg="yellow")
        threading.Thread(target=save_image, args=(frame,)).start()

def update_frame():
    ret, frame = cap.read()
    if ret:
        # Convert the frame to a format suitable for Tkinter
        cv2image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
        img = Image.fromarray(cv2image)
        imgtk = ImageTk.PhotoImage(image=img)
        lbl_video.imgtk = imgtk
        lbl_video.configure(image=imgtk)
    lbl_video.after(10, update_frame)

def close_application():
    cap.release()
    cv2.destroyAllWindows()
    root.destroy()

root = tk.Tk()
root.title("Webcam Capture")

lbl_video = tk.Label(root)
lbl_video.pack()

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_capture = tk.Button(frame_buttons, text="Capture", command=capture_image, width=15, height=2)
btn_capture.pack(side=tk.LEFT, padx=10)

btn_exit = tk.Button(frame_buttons, text="Exit", command=close_application, width=15, height=2)
btn_exit.pack(side=tk.LEFT, padx=10)

cap = cv2.VideoCapture(0)

update_frame()
root.mainloop()

cap.release()
cv2.destroyAllWindows()

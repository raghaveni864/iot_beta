import cv2
import os
import time
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from threading import Thread

# Global variables
cap = None
secondary_directory = ""
videoFlag = False
root = None
camera_label = None

# ESP32 live stream
url = "http://192.168.137.162/stream"

def start_camera():
    global cap
    if secondary_directory == "":
        showValue.set("Create a folder first!")
        return

    # Start camera capture
    #cap = cv2.VideoCapture(0)
    # Start camera capture from ESP32-CAM
    cap = cv2.VideoCapture(url)
    if not cap.isOpened():
        print("[ERROR] Cannot access camera")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    # Start the frame grabbing in a separate thread
    video_thread = Thread(target=grab_frames)
    video_thread.daemon = True
    video_thread.start()

def grab_frames():
    global cap
    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to grab frame")
            continue

        # Convert the frame to RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        img_tk = ImageTk.PhotoImage(image=img)

        # Update the camera feed label using after() to avoid overloading the GUI
        camera_label.after(0, update_frame, img_tk)

def update_frame(img_tk):
    camera_label.img_tk = img_tk
    camera_label.config(image=img_tk)

def create_folder(*args):
    global secondary_directory
    value = enterString.get()
    if value == "":
        showValue.set("No Folder Created Try Again!!!")
    else:
        showValue.set(f"{value} Folder Created")
        secondary_directory = os.path.join(os.getcwd(), 'dataset', value)
        if not os.path.exists(secondary_directory):
            os.makedirs(secondary_directory)

def capture_image():
    global cap
    if cap is not None:
        ret, frame = cap.read()
        if ret:
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            image_path = os.path.join(secondary_directory, f"{timestamp}.jpg")
            cv2.imwrite(image_path, frame)
            print(f"[INFO] Image saved to {image_path}")
        else:
            print("[ERROR] Failed to capture image")

def exit_program():
    global cap
    if cap is not None:
        cap.release()
    cv2.destroyAllWindows()
    #root.quit()
    root.destroy()

def reset_program():
    global cap, secondary_directory
    if cap is not None:
        cap.release()
    cv2.destroyAllWindows()
    secondary_directory = ""
    showValue.set("")
    enterString.set("")
    root.quit()
    main()

def main():
    global root, camera_label, enterString, showValue

    root = Tk()
    root.title("Database Creation")

    mainframe = ttk.Frame(root, padding="3 3 12 12")
    mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)

    enterString = StringVar()
    showValue = StringVar()

    folder_entry = ttk.Entry(mainframe, width=7, textvariable=enterString)
    folder_entry.grid(column=2, row=2, sticky=(W, E))

    ttk.Label(mainframe, textvariable=showValue).grid(column=2, row=4, sticky=(W, E))
    ttk.Button(mainframe, text="Create Folder", command=create_folder).grid(column=3, row=2, sticky=W)

    camera_label = Label(mainframe)
    camera_label.grid(column=2, row=5, sticky=S)

    ttk.Button(mainframe, text="Start Capture", command=start_camera).grid(column=2, row=6, sticky=S)
    ttk.Button(mainframe, text="Capture", command=capture_image).grid(column=2, row=7, sticky=S)
    ttk.Button(mainframe, text="Reset", command=reset_program).grid(column=2, row=8, sticky=S)
    ttk.Button(mainframe, text="Exit", command=exit_program).grid(column=2, row=9, sticky=S)

    for child in mainframe.winfo_children():
        child.grid_configure(padx=5, pady=5)

    folder_entry.focus()
    root.mainloop()

if __name__ == "__main__":
    main()

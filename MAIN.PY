import PIL.Image
import cv2
import numpy as np
import customtkinter as ctk 
import PIL

#loading the haar cascade detection 
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# Function to detect eye color
def detect_eye_color(eye):
    # Convert the eye region to HSV color space
    hsv_eye = cv2.cvtColor(eye, cv2.COLOR_BGR2HSV)
    # Define color ranges for different eye colors
    brown_lower = np.array([23, 16, 69])
    brown_upper = np.array([50, 48, 178])
    blue_lower = np.array([90, 50, 50])
    blue_upper = np.array([130, 255, 255])
    black_lower = np.array([10, 15, 20])
    black_upper = np.array([65, 188, 190])
    
    # Check for brown eyes
    brown_mask = cv2.inRange(hsv_eye, brown_lower, brown_upper)
    if cv2.countNonZero(brown_mask) > 0:
        return "Brown"
    
    # Check for blue eyes
    blue_mask = cv2.inRange(hsv_eye, blue_lower, blue_upper)
    if cv2.countNonZero(blue_mask) > 0:
        return "Blue"
    
    # Check for green eyes
    black_mask = cv2.inRange(hsv_eye, black_lower, black_upper)
    if cv2.countNonZero(black_mask) > 0:
        return "Black"
    
    return "Unknown"

# Capture video from the webcam
def open_camera():
    cap = cv2.VideoCapture(0)   

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        eyes = eye_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in eyes:
            eye = frame[y:y+h, x:x+w]
            eye_color = detect_eye_color(eye)
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            cv2.putText(frame, eye_color, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

        cv2.imshow('Eye Color Detection', frame)

        if cv2.waitKey(1)==ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
        
#creating the main gui
recogniser = ctk.CTk()
ctk.set_appearance_mode("dark")
def bg_resizer(e):
    if e.widget is recogniser:
        i = ctk.CTkImage(backim,size=(e.width,e.height))
        bg_label.configure(text="", backim=i)
backim = PIL.Image.open("bgim.jpg")
backgroung_image = ctk.CTkImage(backim, size=(512,512))
bg_label = ctk.CTkLabel(recogniser, text ="", image = backgroung_image )
bg_label.place(x=0,y=0)
def Button_call():
    open_camera()

recogniser.title("AI_VISION")
# my_font= ctk.CTkFont(recogniser,font=ctk.CTkFont(family="Arial",size=20))

button = ctk.CTkButton( recogniser,
                       text=("Start"),
                       width = 80,
                        height=40,
                        # font= ("arial",20)
                        corner_radius=3,
                        fg_color=("Red","OrangeRed"),
                        command=Button_call,
                        anchor="center",
                        hover_color="Orange"
                        )

button.grid(row=0,
            column=0,
            padx=100,
            pady=240,
            sticky = "ew"
        
            )

recogniser.grid_columnconfigure(0,weight=1)
recogniser.geometry("512x510")
recogniser.mainloop()
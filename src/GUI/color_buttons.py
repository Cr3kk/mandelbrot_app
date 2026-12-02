from tkinter import *

def color_choice_frame(root, command):
    default = StringVar(value="1") 
    frame = Frame(root, width=500, height=50)
    
    Radiobutton(frame, text="Black and White", value="1", variable=default, command=command).place(x=0, y=0, anchor="nw")
    Radiobutton(frame, text="Red, Green, Blue", value="2", variable=default, command=command).place(x=0, y=20, anchor="nw")
    Radiobutton(frame, text="Yellow, Magenta, Cyan", value="3", variable=default, command=command).place(x=140, y=0, anchor="nw")
    Radiobutton(frame, text="RGB but LSD", value="4", variable=default, command=command).place(x=140, y=20, anchor="nw")
    
    return frame, default

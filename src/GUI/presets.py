from tkinter import *

def preset_listbox(root):
    presets = Listbox(root, width=12, height=4)
    for preset in ["Full Set", "Spiral", "Mini mandelbrot", "Endless pattern"]:
        presets.insert(END, preset)
    return presets
    
from tkinter import *

# combines each entry field into a single widget
def info_entry(root):
    frame = Frame(root, width=200, height=120)
    frame.propagate(False)
    x = x_entry(frame)
    y = y_entry(frame)
    scale = scale_entry(frame)
    iter = iterations_entry(frame)
    x.insert(0, "0") # sets a default value
    y.insert(0, "0") # same
    scale.insert(0, "0.008") # same
    iter.insert(0, "100") # same
    x.place(relx=0.0, rely=0.0)
    y.place(relx=0.0, rely=0.0, y=30)
    scale.place(relx=0.0, rely=0.0, y=60)
    iter.place(relx=0.0, rely=0.0, y=90)
    
    # creates a get function to combine the values from the entry fields into a single dict
    def get_values():
        try:
            return float(x.get()), float(y.get()), float(scale.get()), int(iter.get()),
        except ValueError:
            print("Please input a valid real number.")
            return None
        
    def set_values(new_x, new_y, new_scale, new_iter):
        x.delete(0, END)
        x.insert(0, str(new_x))
        y.delete(0, END)
        y.insert(0, str(new_y))
        scale.delete(0, END)
        scale.insert(0, str(new_scale))
        iter.delete(0, END)
        iter.insert(0, str(new_iter))
                
                
    
    return frame, get_values, set_values

# creates each entry field 
# OPTIMIZE: possible in a single function i think
def x_entry(root):
    return Entry(root, width=20)

def y_entry(root):
    return Entry(root, width=20)

def iterations_entry(root):
    return Entry(root, width=20)

def scale_entry(root):
    return Entry(root, width=20)
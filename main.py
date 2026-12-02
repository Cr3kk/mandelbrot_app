from tkinter import *
from src.GUI import *
from src.Math import *

# set global variables
width = 540
height = 720

# create and set screen and root variable
root = Tk()
root.title("Mandolbrot app")
root.geometry(f"{width}x{height}")

def main():
    def run_command():
        nonlocal x, y, scale, max_iter, choice
        x, y, scale, max_iter = get_values()
        seleceted = choice.get()

        mandolbrot_set = calculate_mandolbrot_set(x, y, scale, max_iter)
        if seleceted == "1":
            img.configure(data=count_to_bw(mandolbrot_set, max_iter), format="PPM") 
        elif seleceted == "2":
            img.configure(data=count_to_rgb(mandolbrot_set, max_iter), format="PPM") 
        elif seleceted == "3":
            img.configure(data=count_to_ycm(mandolbrot_set, max_iter), format="PPM") 
        elif seleceted == "4":
            img.configure(data=count_to_lsd(mandolbrot_set, max_iter), format="PPM") 
        else:
            print("how")
            
        
    # TODO implement the switching between coloring modes
        
    # during zooming in i learned that while the set may be a fractual, therefore having infinite detail, either floating point inprecision or some limitation, 
    # at a scale of around 5*10^-18 this stuff starts looking like a 8bit glitch or smth, with stretched pixels
    def click_to_zoom_in(event):
        nonlocal x, y, scale, max_iter
         
        x = ((event.x - 250) * scale) + x
        y = ((250 - event.y) * scale) + y
        
        scale = scale / 2
        
        set_values(x, y, scale, max_iter)
        
        run_command()
        
    def click_to_zoom_out(event):
            nonlocal x, y, scale, max_iter
             
            x = ((event.x - 250) * scale) + x
            y = ((250 - event.y) * scale) + y
            
            scale = scale * 2
            
            set_values(x, y, scale, max_iter)
            
            run_command()
            
    def preset_changed(event):
        selection = event.widget.curselection()
        if selection[0] == 0:
            set_values(0, 0, 0.008, 100)
        elif selection[0] == 1:
            set_values(-0.2135, 0.6862, 9.7656e-06, 100)
        elif selection[0] == 2:
            set_values(-1.7613, 0.0, 9.3125e-05, 100)
        elif selection[0] == 3:
            set_values(-0.7498803, -0.04258158, 2.27355957e-08, 100)
        else:
            pass
        run_command()
        
    x, y, scale, max_iter = 0, 0, 0.008, 400
    
    # create assignment and place the label text in the window
    labels = info_label(root)
    labels.place(x=10, y=10, anchor="nw")
    
    # create input assignment and a function to retrieve the values from the entry boxes, and place the entry boxes in the window
    entry_fields, get_values, set_values = info_entry(root)
    entry_fields.place(x=130, y=10, anchor="nw")

    # draws the canvas on which the mandelbrot funciton is being drawn
    canvas = Canvas(root, height=500, width=500)    
    canvas.place(x=15, y=200, anchor="nw")

    # creates an image to put onto the canvas at runtime, used at every button press and at runtime once
    img = PhotoImage(width=500, height=500)
    canvas.create_image(0, 0, image=img, anchor="nw")
    canvas.image = img 
    canvas.bind("<Button-1>", click_to_zoom_in)
    canvas.bind("<Button-2>", click_to_zoom_out)
        
    # TODO: comment
    presets_title = presets_label(root)
    presets_title.place(x=370, y=15,anchor="nw")
    presets_widget = preset_listbox(root)
    presets_widget.bind("<<ListboxSelect>>", preset_changed)
    presets_widget.place(x=345, y=40,anchor="nw")
    
    colors_widget, choice = color_choice_frame(root, run_command)
    colors_widget.place(x=215, y=138, anchor="nw")
    
    # create the run button
    run_button = run_widget(root, run_command)
    run_button.place(x=35, y=145)
    
    #c reates exit button to close the programa
    exit_button = exit_widget(root)
    exit_button.place(relx=1.0, rely=0.0, anchor="ne")
    
    choice.set("1")
    run_command()
    mainloop()

if __name__ == "__main__":
    main()
    

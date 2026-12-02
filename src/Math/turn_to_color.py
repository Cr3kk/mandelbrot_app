import numpy as np

# TODO Comment and refactor

def count_to_bw(input_array, max_iter):
    height, width = input_array.shape
    
    escaped = (input_array == max_iter)
    is_even = (input_array % 2) == 0
    
    color = np.zeros((height, width, 3), dtype=np.uint8) # starts all pixels at value 0 (black)
    color[is_even] = 255 # even numbers get 255 (white) BUG idk why even/odd and black/white are swapped, i think i changed something somewhere else, but it works
    color[escaped] = 0 # if the process stays bounded, black
    
    header = f"P6\n{width} {height}\n255\n".encode()
    return header + color.tobytes()

def count_to_rgb(input_array, max_iter):
    width, height = input_array.shape
    escaped = input_array == max_iter
    c = input_array.astype(np.float64)
    
    red_start = 80
    blue_end = 20
    blend = 10
    speed = 0.1

    # zone weights (one-way ramps: blue far away, green in the middle, red near the set)
    red_w   = np.clip((c - red_start) / blend, 0, 1)
    blue_w  = 1 - np.clip((c - blue_end) / blend, 0, 1)
    green_w = np.clip(1 - red_w - blue_w, 0, 1)

    # brightness: loops from near black (0.1) up to full (1.0), then jumps back
    v = 0.1 + 0.9 * ((c * speed) % 1.0)

    color = np.zeros((width, height, 3), dtype=np.uint8)
    color[..., 0] = 255 * v * red_w
    color[..., 1] = 255 * v * green_w
    color[..., 2] = 255 * v * blue_w

    color[escaped] = 0
  
    header = f"P6\n{width} {height}\n255\n".encode()
    return header + color.tobytes()

def count_to_ycm(input_array, max_iter):
    width, height = input_array.shape
    escaped = input_array == max_iter
    c = input_array.astype(np.float64)
    
    yellow_start = 80
    magenta_end = 20
    blend = 10
    speed = 0.1

    yellow = np.clip((c - yellow_start) / blend, 0, 1)
    magenta = 1 - np.clip((c - magenta_end) / blend, 0, 1)
    cyan = np.clip(1 - yellow - magenta, 0, 1)

    v = 0.1 + 0.9 * ((c * speed) % 1.0)

    color = np.zeros((width, height, 3), dtype=np.uint8)
    color[..., 0] = 255 * v * (yellow + magenta)   
    color[..., 1] = 255 * v * (yellow + cyan)   
    color[..., 2] = 255 * v * (cyan + magenta)   

    color[escaped] = 0
  
    header = f"P6\n{width} {height}\n255\n".encode()
    return header + color.tobytes()

def count_to_lsd(input_array, max_iter):
    height, width = input_array.shape
    
    escaped = (input_array == max_iter)
    escape_speed = input_array / max_iter
    phase = input_array / 25 * 2 * np.pi
    
    color = np.zeros((height, width, 3), dtype=np.uint8) # starts all pixels at value 0 (black)
    color[..., 0] = (np.sin(phase)                  * 0.5 + 0.5) * 255   # red
    color[..., 1] = (np.sin(phase + 2 * np.pi / 3)  * 0.5 + 0.5) * 255   # green
    color[..., 2] = (np.sin(phase + 4 * np.pi / 3)  * 0.5 + 0.5) * 255   # blue
    color[escaped] = 0
  
    header = f"P6\n{width} {height}\n255\n".encode()
    return header + color.tobytes()

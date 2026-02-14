import tkinter as tk
import time
import logic
import random
from tkinter import filedialog

root = tk.Tk()
root.title("Queens Linkedin Game")
root.geometry("640x640")
root.resizable(False, False)

matrix_coordinate = None
matrix_color = None

# Color Pallete
header_color = "orange"
header_line_color = "black"
body_color = "brown"
footer_color = "darkred"
body_line_color = "black"

# Onclick button actions
def on_click_upload_file():
    file_path = filedialog.askopenfilename(title="Upload a file", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    m = []
    color_list = {}
    if file_path:
        with open(file_path, 'r') as file:
            for line in file:
                line = line.rstrip('\n\r')
                l = []
                for char in line:
                    l.append(char)
                    if char not in color_list:
                        # Get random colors for each char
                        r = (random.randint(0, 255))
                        g = (random.randint(0, 255))
                        b = (random.randint(0, 255))

                        rgb_color = f"#{r:02x}{g:02x}{b:02x}"  
                        color_list[char] = rgb_color                      
                m.append(l)

        # Generate color matrix with rgb values
        color_matrix = []
        for row in m:
            color_i_line = []
            for col in row:
                color = color_list[col]
                color_i_line.append(color)

            color_matrix.append(color_i_line)
        create_grid_board(color_matrix)

        upload_file_button.pack_forget()
        start_button.pack()

        # Retrieve the values
        matrix_coordinate = m
        matrix_color = color_matrix
        
    else:
        return None

def on_click_start():
    start_button.pack_forget()
    header.pack_forget()
    header_line_1.pack_forget()
    header_line_2.pack_forget()
    body.pack_forget()
    box.pack_forget()
    footer.pack_forget()

    create_n_squares(8)
# Helper Functions
def create_grid_board(m):
    for i in range(len(m)):
        for j in range(len(m)):
            grid_board.create_rectangle(
                j * (350 // len(m)),
                i * (350 // len(m)),
                j * (350 // len(m)) + (350 // len(m)),
                i * (350 // len(m)) + (350 // len(m)),
                fill= m[i][j], outline="black" 
            )

def create_n_squares(n):
    # New page
    new_page = tk.Frame(root, bg=body_color, height=640)
    new_page.pack(fill="both")
    new_page.pack_propagate(False)

    new_canvas = tk.Canvas(new_page, width=640, height=640, bg="brown", highlightthickness=0)
    new_canvas.pack(fill="both")

    # Create n x n squares on new page
    board = 640 - 2 * 20
    cell = (board - (8-1) * 6) // 8
    for i in range(n):
        for j in range(n):
            x1 = 20 + j * (cell + 20)
            y1 = 20 + i * (cell + 20)
            x2 = x1 + cell
            y2 = y1 + cell
            r = (random.randint(0, 255))
            g = (random.randint(0, 255))
            b = (random.randint(0, 255))
            rgb_color = f"#{r:02x}{g:02x}{b:02x}"  
            new_canvas.create_rectangle(x1, y1, x2, y2, fill=rgb_color, outline="black", width=1)            

# Frame header
header_line_1 = tk.Frame(root, bg=header_line_color, height=2)
header_line_1.pack(fill="x")

header = tk.Frame(root, bg=header_color, height=100)
header.pack(fill="x")
header.pack_propagate(False)

header_line_2 = tk.Frame(root, bg=header_line_color, height=2)
header_line_2.pack(fill="x")

header_title = tk.Label(header, bg=header_color, text="Queens Linkedin Game", font=("Times New Roman", 25, "bold"))
header_title.place(relx=0.5, rely=0.5, anchor="center")

# Frame Body
body = tk.Frame(root, bg=body_color, height= 500)
body.pack(fill="both")
body.pack_propagate(False)

box = tk.Frame(body, bg="white", width=350, height=350, highlightbackground="black", highlightthickness=2)
box.pack(pady=40)
box.pack_propagate(False)

grid_board = tk.Canvas(box, width=350, height=350, bg="white", highlightthickness=2, highlightbackground="black")
grid_board.pack(fill="both", expand=True)

upload_file_button = tk.Button(body, text="Upload File", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=on_click_upload_file)
upload_file_button.pack()

start_button = tk.Button(body, text="Start", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=on_click_start)

body_line_1 = tk.Frame(root, bg=body_line_color, height=2)
body_line_1.pack(fill="x")

# Footer
footer = tk.Frame(root, bg=footer_color, height= 500)
footer.pack(fill="both")

# Launch GUI
root.mainloop()
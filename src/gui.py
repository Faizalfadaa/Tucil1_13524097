import tkinter as tk
import logic
import random
from tkinter import filedialog

root = tk.Tk()
root.title("Queens Linkedin Game")
root.geometry("640x640")
root.resizable(False, False)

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

        upload_file_button.place_forget()
        start_button.pack()
    else:
        return None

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

start_button = tk.Button(body, text="Start", font=("Times New Roman", 16, "bold"), bg="white", fg="black")

body_line_1 = tk.Frame(root, bg=body_line_color, height=2)
body_line_1.pack(fill="x")

# Footer
footer = tk.Frame(root, bg=footer_color, height= 500)
footer.pack(fill="both")

# Launch GUI
root.mainloop()
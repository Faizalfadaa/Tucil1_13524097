import tkinter as tk
import time
import logic
import random
from tkinter import filedialog
from PIL import Image
from PIL import ImageTk
from PIL import ImageDraw

root = tk.Tk()
root.title("Queens Linkedin Game")
root.geometry("640x640")
root.resizable(False, False)
queen_image = Image.open("crown.png")
queen_image_itr = None
queen_image_final = None

# Initialize Global Variable
matrix_coordinate = None
matrix_color = None
coordinate_list = []
number_of_color = []
index_for_iteration = []
result = []
idx_iteration = 0
found = False
case_count = 0
final_result = []
time_taken = 0
text_output = ""

live_canvas = None
new_page = None
slot_cell = 0
inner_cell = 0
board_n = 0

final_page = None

# Color Pallete
header_color = "orange"
header_line_color = "black"
body_color = "brown"
footer_color = "darkred"
body_line_color = "black"

# Onclick button actions
def on_click_upload_file():
    global matrix_color, matrix_coordinate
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
        create_grid_board(color_matrix, grid_board, 350, 0, 0)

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
    body_line_1.pack_forget()
    box.pack_forget()
    footer.pack_forget()

    create_n_squares(5)
    solve_game()

def solve_game():
    game_logic(matrix_coordinate)

# Helper Functions
def create_grid_board(m, board, size, x, y):
    for i in range(len(m)):
        for j in range(len(m)):
            board.create_rectangle(
                x + j * (size // len(m)),
                y + i * (size // len(m)),
                x + j * (size // len(m)) + (size // len(m)),
                y + i * (size // len(m)) + (size // len(m)),
                fill= m[i][j], outline="black" 
            )

def create_n_squares(n):
    global live_canvas, slot_cell, inner_cell, board_n, new_page, queen_image_itr
    # New page
    new_page = tk.Frame(root, bg=body_color, height=640)
    new_page.pack(fill="both")
    new_page.pack_propagate(False)

    new_canvas = tk.Canvas(new_page, width=640, height=640, bg="brown", highlightthickness=0)
    new_canvas.pack(fill="both")

    live_canvas = new_canvas
    # Create n x n squares on new page for live update
    board = 640 - 2 * 20
    cell = (board - (n-1) * 6) // n
    slot_cell = cell

    board_n = len(matrix_color)
    inner_cell = (cell - 4) // board_n
    queen_image_itr = ImageTk.PhotoImage(queen_image.resize((inner_cell, inner_cell), Image.Resampling.LANCZOS))

    for i in range(n):
        for j in range(n):
            x1 = 20 + j * (cell + 6)
            y1 = 20 + i * (cell + 6)
            create_grid_board(matrix_color, new_canvas, cell - 4, x1 + 3, y1 + 3)   

def is_list_coordinates_valid(m):
    x_coordinates = []
    y_coordinates = []

    condition = True
    for i in range(len(m)):
        if m[i][0] not in x_coordinates and m[i][1] not in y_coordinates:
            x_coordinates.append(m[i][0])
            y_coordinates.append(m[i][1])
        else:
            condition = False

    # Check corners
    for i in range(len(m)):
        for j in range(len(m)):
            if ((m[j][0] + 1 == m[i][0] and m[j][1] + 1 == m[i][1]) 
                or (m[j][0] - 1 == m[i][0] and m[j][1] + 1 == m[i][1]) 
                or (m[j][0] + 1 == m[i][0] and m[j][1] - 1 == m[i][1]) 
                or (m[j][0] - 1 == m[i][0] and m[j][1] - 1 == m[i][1])):
                condition = False
    
    if condition == True:
        return True
    else:
        return False

def game_logic(m):
    global color_list, coordinate_list, number_of_color, index_for_iteration, result, idx_iteration, found, case_count, final_result, time_taken, matrix_color, text_output
    start_time = time.perf_counter()
    color_list = logic.get_coordinates(m)
    coordinate_list = []

    # Get All of the index
    for color, coordinates in color_list.items():
        coordinate_list.append(coordinates)

    # Get the number of coordinates in all of the color
    # Initialize index for iteration
    number_of_color = []
    index_for_iteration = []
    for i in range(len(coordinate_list)):
        number_of_color.append(len(coordinate_list[i]) - 1)
        index_for_iteration.append(0)

    result = []
    idx_iteration = 0
    found = False
    case_count = 0

    snapshots = []
    print("Searching for answers ... (wait)")
    while(found == False):
        result.append(coordinate_list[idx_iteration][index_for_iteration[idx_iteration]])
        if is_list_coordinates_valid(result) == True:
            if len(result) == len(number_of_color):
                found = True
                snapshots.append(result[:])
                render(snapshots)
                break
            idx_iteration += 1
        else:
            result.pop()
            index_for_iteration[idx_iteration] += 1
            while(True):
                if index_for_iteration[idx_iteration] > number_of_color[idx_iteration]:
                    if result:
                        result.pop()
                    
                    if idx_iteration == 0:
                        found = True
                        render(snapshots)
                        break
                    else:
                        index_for_iteration[idx_iteration] = 0
                        idx_iteration -= 1
                        index_for_iteration[idx_iteration] += 1
                else:
                    break
        case_count += 1
        snapshots.append(result[:])

        if len(snapshots) == 25:
            render(snapshots)
            snapshots = []
            delay_next_iteration(100)

    final_result = m        
    if found == True and result:
        for i in range(len(result)):
            final_result[result[i][0]][result[i][1]] = '#'
            
        logic.print_matrix(final_result)
    else:
        print("No Answer")
    
    matrix_output = ""
    for i in range(len(final_result)):
        line = ""
        for j in range(len(final_result)):
            line += final_result[i][j]
        matrix_output += line
        matrix_output += "\n" 

    stop_time = time.perf_counter()
    time_taken = (stop_time - start_time) * 1000

    text_output = f"{matrix_output}\nWaktu pencarian: {time_taken: .2f} ms\nBanyak kasus yang ditinjau: {case_count}"

    print(f"Waktu pencarian: {time_taken:.2f} ms")
    print(f"Banyak Kasus yang ditinjau: {case_count}")

    delay_next_iteration(1000)
    show_final_page()

def delay_next_iteration(milli_second):
    val = tk.IntVar(value=0)
    root.after(milli_second, lambda: val.set(1))
    root.wait_variable(val)

def render(s):
    live_canvas.delete("queen")
    for i in range(min(25, len(s))):
        si = i // 5
        sj = i % 5

        x_slot = 20 + sj * (slot_cell + 6)
        y_slot = 20 + si * (slot_cell + 6)

        base_x = x_slot + 3
        base_y = y_slot + 3

        for (r, c) in s[i]:
            if 0 <= r < board_n and 0 <= c < board_n:
                x1 = base_x + c * inner_cell
                y1 = base_y + r * inner_cell
                x2 = x1 + inner_cell // 2
                y2 = y1 + inner_cell // 2
                live_canvas.create_image(x2, y2, image=queen_image_itr, tags=("queen"))

def show_final_page():
    global queen_image_final, final_page, matrix_color, found
    # Clear recent page
    live_canvas.destroy()
    new_page.destroy()

    final_page = tk.Frame(root, bg=body_color)
    final_page.pack(expand=True, fill="both")

    header_line_1 = tk.Frame(final_page, bg=header_line_color, height=2)
    header_line_1.pack(fill="x")

    header = tk.Frame(final_page, bg=header_color, height=100)
    header.pack(fill="x")
    header.pack_propagate(False)

    header_line_2 = tk.Frame(final_page, bg=header_line_color, height=2)
    header_line_2.pack(fill="x")

    header_title = tk.Label(header, bg=header_color, text="Game Solution", font=("Times New Roman", 25, "bold"))
    header_title.place(relx=0.5, rely=0.5, anchor="center")

    # Frame Body
    body = tk.Frame(final_page, bg=body_color, height= 500)
    body.pack(fill="both")
    body.pack_propagate(False)

    content_body = tk.Frame(body, bg=body_color)
    content_body.pack(fill="both", expand=True)

    left_body = tk.Frame(content_body, bg=body_color)
    left_body.pack(side="left", anchor="nw", padx=20, pady=40)

    right_body = tk.Frame(content_body, bg=body_color)
    right_body.pack(side="right", anchor="nw", padx=20, pady=40)

    result_frame = tk.Frame(right_body, bg=footer_color, width=350, height=350, highlightbackground="black", highlightthickness=3)
    result_frame.pack()
    result_frame.propagate(False)

    result_header = tk.Label(result_frame, text="Result", bg=footer_color, anchor="center", font=("Times New Roman", 16, "bold"))
    result_header.pack(fill="x", expand=True, padx=10, pady=10)

    if found == True and result:
        result_text = tk.Label(result_frame, text=f"Time taken :\n{time_taken:.2f} ms\n\nCase count :\n{case_count}", bg=footer_color, justify="left", anchor="nw", font=("Times New Roman", 14))
        result_text.pack(fill="both", expand=True, padx=10, pady=10)
    else:
        # No Answer
        result_text = tk.Label(result_frame, text=f"Time taken : {time_taken:.2f} ms\nCase count : {case_count}\nNo Answer", bg=footer_color, justify="left", anchor="nw", font=("Times New Roman", 14))
        result_text.pack(fill="both", expand=True, padx=10, pady=10)
        
    box = tk.Frame(left_body, bg="white", width=350, height=350, highlightbackground="black", highlightthickness=2)
    box.pack()
    box.pack_propagate(False)

    grid_board = tk.Canvas(box, width=350, height=350, bg="white", highlightthickness=2, highlightbackground="black")
    grid_board.pack(fill="both", expand=True)
    create_grid_board(matrix_color, grid_board, 350, 0, 0)
    
    cell_size = 350 // len(matrix_color)
    queen_image_final = ImageTk.PhotoImage(queen_image.resize((cell_size, cell_size), Image.Resampling.LANCZOS))

    grid_board.delete("queen")
    for(r, c) in result:
        x = c * (350 // len(matrix_color)) + (350 // len(matrix_color)) // 2
        y = r * (350 // len(matrix_color)) + (350 // len(matrix_color)) // 2
        grid_board.create_image(x, y, image= queen_image_final, tags=("queen"))

    grid_board.tag_raise("queen")

    # Buttons 
    button_row = tk.Frame(body, bg=body_color, width=350)
    button_row.pack(side="bottom", fill="x", pady=20, padx=20)

    try_again_button = tk.Button(button_row, text="Try Again", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=on_click_try_again)
    try_again_button.pack(side="left")

    save_as_txt_button = tk.Button(button_row, text="Save as Txt", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=on_click_save_txt)
    save_as_txt_button.pack(side="left", expand=True)
    save_as_txt_button.pack_configure(anchor="center")

    save_as_image_button = tk.Button(button_row, text="Save as image", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=on_click_save_image)
    save_as_image_button.pack(side="right")

    body_line_1 = tk.Frame(final_page, bg=body_line_color, height=2)
    body_line_1.pack(fill="x")
    
    # Footer
    footer = tk.Frame(final_page, bg=footer_color, height= 500)
    footer.pack(fill="both")
    
def on_click_save_txt():
    global text_output
    txt_save_file = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
    with open(txt_save_file, "w") as text_file:
        text_file.write(text_output)

def on_click_save_image():
    global matrix_color, result
    new_image = Image.new("RGB", (350, 350), (255, 255, 255))
    draw_image = ImageDraw.Draw(new_image)

    for i in range(len(matrix_color)):
        for j in range(len(matrix_color)):
            x1 = j * (350 / len(matrix_color))
            y1 = i* (350 / len(matrix_color))
            x2 = (j + 1) * (350 / len(matrix_color))
            y2 = (i + 1) * (350 / len(matrix_color))
            draw_image.rectangle([(x1, y1), (x2, y2)], fill=matrix_color[i][j], outline="black")
    
    queen = queen_image.resize((int(350 / len(matrix_color)), int(350 / len(matrix_color))), Image.Resampling.LANCZOS)
    for (r, c) in result:
        new_image.paste(queen, (int(c * 350 / len(matrix_color)), int(r * 350 / len(matrix_color))), queen)
    
    image_save_file = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
    new_image.save(image_save_file)

def on_click_try_again():
    global matrix_coordinate, matrix_color, coordinate_list, number_of_color, index_for_iteration, result
    global idx_iteration, found, case_count, final_result, time_taken, final_page

    # Reset all global variables
    matrix_coordinate = None
    matrix_color = None
    coordinate_list = []
    number_of_color = []
    index_for_iteration = []
    result = []
    idx_iteration = 0
    found = False
    case_count = 0
    final_result = []
    time_taken = 0

    final_page.destroy()
    # Frame header
    header_line_1.pack(fill="x")
    header.pack(fill="x")
    header_line_2.pack(fill="x")  
    header_title.place(relx=0.5, rely=0.5, anchor="center")
    
    # Frame Body
    body.pack(fill="both")
    box.pack(pady=40)
    
    grid_board.pack(fill="both", expand=True)
    upload_file_button.pack()
    body_line_1.pack(fill="x")

    footer.pack(fill="both")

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

start_button = tk.Button(body, text="Start solving", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=on_click_start)

body_line_1 = tk.Frame(root, bg=body_line_color, height=2)
body_line_1.pack(fill="x")

# Footer
footer = tk.Frame(root, bg=footer_color, height= 500)
footer.pack(fill="both")

# Launch GUI
root.mainloop()
import tkinter as tk
import random

from logic import GameLogic
from tkinter import filedialog
from PIL import Image
from PIL import ImageTk
from PIL import ImageDraw

class GameGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Queens Linkedin Game")
        self.root.geometry("640x640")
        self.root.resizable(False, False)

        self.queen_image = Image.open("crown.png")
        self.queen_image_itr = None
        self.queen_image_final = None

        self.logic = GameLogic(self.render, self.delay_next_iteration, self.show_final_page)
        self.matrix_color = None
        self.matrix_coordinate = None

        self.live_canvas = None
        self.new_page = None
        self.slot_cell = 0
        self.inner_cell = 0
        self.board_n = 0

        self.is_upload_file_valid = False
        self.final_page = None

        # Color Pallete
        self.header_color = "orange"
        self.header_line_color = "black"
        self.body_color = "brown"
        self.footer_color = "darkred"
        self.body_line_color = "black"

        # Frame header
        self.header_line_1 = tk.Frame(self.root, bg=self.header_line_color, height=2)
        self.header_line_1.pack(fill="x")

        self.header = tk.Frame(self.root, bg=self.header_color, height=100)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        self.header_line_2 = tk.Frame(self.root, bg=self.header_line_color, height=2)
        self.header_line_2.pack(fill="x")

        self.header_title = tk.Label(self.header, bg=self.header_color, text="Queens Linkedin Game", font=("Times New Roman", 25, "bold"))
        self.header_title.place(relx=0.5, rely=0.5, anchor="center")

        # Frame Body
        self.body = tk.Frame(self.root, bg=self.body_color, height= 500)
        self.body.pack(fill="both")
        self.body.pack_propagate(False)

        self.box = tk.Frame(self.body, bg="white", width=350, height=350, highlightbackground="black", highlightthickness=2)
        self.box.pack(pady=40)
        self.box.pack_propagate(False)

        self.grid_board = tk.Canvas(self.box, width=350, height=350, bg="white", highlightthickness=2, highlightbackground="black")
        self.grid_board.pack(fill="both", expand=True)

        self.not_valid_text = tk.Label(self.box, text="Input not Valid\n(Input harus board N x N)", bg="white", anchor="center", font=("Times New Roman", 16, "bold"))
        self.upload_file_button = tk.Button(self.body, text="Upload File", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=self.on_click_upload_file)
        self.upload_file_button.pack()

        self.start_button = tk.Button(self.body, text="Start solving", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=self.on_click_start)

        self.body_line_1 = tk.Frame(self.root, bg=self.body_line_color, height=2)
        self.body_line_1.pack(fill="x")

        # Footer
        self.footer = tk.Frame(self.root, bg=self.footer_color, height= 500)
        self.footer.pack(fill="both")

    # Onclick button actions
    def on_click_upload_file(self):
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
            
            # Validate input file
            row = len(m)
            col = len(m[0])
            if row != col:
                self.is_upload_file_valid = False
            else:
                self.is_upload_file_valid = True

            if self.is_upload_file_valid == True:
                # Generate color matrix with rgb values
                color_matrix = []
                for row in m:
                    color_i_line = []
                    for col in row:
                        color = color_list[col]
                        color_i_line.append(color)

                    color_matrix.append(color_i_line)
                self.not_valid_text.place_forget()
                self.grid_board.pack()
                self.create_grid_board(color_matrix, self.grid_board, 350, 0, 0)

                self.upload_file_button.pack_forget()
                self.start_button.pack()

                # Retrieve the values
                self.matrix_coordinate = m
                self.matrix_color = color_matrix
            else:
                # Move to try again UI
                self.grid_board.pack_forget()
                self.not_valid_text.place(relx=0.5, rely=0.5, anchor="center")
                self.not_valid_text.lift()
                return None

        else:
            return None

    def on_click_start(self):
        self.start_button.pack_forget()
        self.header.pack_forget()
        self.header_line_1.pack_forget()
        self.header_line_2.pack_forget()
        self.body.pack_forget()
        self.body_line_1.pack_forget()
        self.box.pack_forget()
        self.footer.pack_forget()

        # Start iterating / live update
        self.create_n_squares(5)
        self.solve_game()

    def solve_game(self):
        self.logic.game_logic(self.matrix_coordinate)

    # Helper Functions
    def create_grid_board(self, m, board, size, x, y):
        for i in range(len(m)):
            for j in range(len(m)):
                board.create_rectangle(
                    x + j * (size // len(m)),
                    y + i * (size // len(m)),
                    x + j * (size // len(m)) + (size // len(m)),
                    y + i * (size // len(m)) + (size // len(m)),
                    fill= m[i][j], outline="black" 
                )

    def create_n_squares(self, n):
        # New page
        self.new_page = tk.Frame(self.root, bg=self.body_color, height=640)
        self.new_page.pack(fill="both")
        self.new_page.pack_propagate(False)

        self.new_canvas = tk.Canvas(self.new_page, width=640, height=640, bg="brown", highlightthickness=0)
        self.new_canvas.pack(fill="both")

        self.live_canvas = self.new_canvas
        
        # Create n x n squares on new page for live update
        board = 640 - 2 * 20
        cell = (board - (n-1) * 6) // n
        self.slot_cell = cell

        self.board_n = len(self.matrix_color)
        self.inner_cell = (cell - 4) // self.board_n
        self.queen_image_itr = ImageTk.PhotoImage(self.queen_image.resize((self.inner_cell, self.inner_cell), Image.Resampling.LANCZOS))

        for i in range(n):
            for j in range(n):
                x1 = 20 + j * (cell + 6)
                y1 = 20 + i * (cell + 6)
                self.create_grid_board(self.matrix_color, self.new_canvas, cell - 4, x1 + 3, y1 + 3)   

    def delay_next_iteration(self, milli_second):
        val = tk.IntVar(value=0)
        self.root.after(milli_second, lambda: val.set(1))
        self.root.wait_variable(val)

    def render(self, s):
        self.live_canvas.delete("queen")
        for i in range(min(25, len(s))):
            si = i // 5
            sj = i % 5

            x_slot = 20 + sj * (self.slot_cell + 6)
            y_slot = 20 + si * (self.slot_cell + 6)

            base_x = x_slot + 3
            base_y = y_slot + 3

            for (r, c) in s[i]:
                if 0 <= r < self.board_n and 0 <= c < self.board_n:
                    x1 = base_x + c * self.inner_cell
                    y1 = base_y + r * self.inner_cell
                    x2 = x1 + self.inner_cell // 2
                    y2 = y1 + self.inner_cell // 2
                    self.live_canvas.create_image(x2, y2, image=self.queen_image_itr, tags=("queen"))

    def show_final_page(self):
        # Clear recent page
        self.live_canvas.destroy()
        self.new_page.destroy()

        self.final_page = tk.Frame(self.root, bg=self.body_color)
        self.final_page.pack(expand=True, fill="both")

        header_line_1 = tk.Frame(self.final_page, bg=self.header_line_color, height=2)
        header_line_1.pack(fill="x")

        header = tk.Frame(self.final_page, bg=self.header_color, height=100)
        header.pack(fill="x")
        header.pack_propagate(False)

        header_line_2 = tk.Frame(self.final_page, bg=self.header_line_color, height=2)
        header_line_2.pack(fill="x")

        header_title = tk.Label(header, bg=self.header_color, text="Game Solution", font=("Times New Roman", 25, "bold"))
        header_title.place(relx=0.5, rely=0.5, anchor="center")

        # Frame Body
        body = tk.Frame(self.final_page, bg=self.body_color, height= 500)
        body.pack(fill="both")
        body.pack_propagate(False)

        content_body = tk.Frame(body, bg=self.body_color)
        content_body.pack(fill="both", expand=True)

        left_body = tk.Frame(content_body, bg=self.body_color)
        left_body.pack(side="left", anchor="nw", padx=20, pady=40)

        right_body = tk.Frame(content_body, bg=self.body_color)
        right_body.pack(side="right", anchor="nw", padx=20, pady=40)

        result_frame = tk.Frame(right_body, bg=self.footer_color, width=350, height=350, highlightbackground="black", highlightthickness=3)
        result_frame.pack()
        result_frame.propagate(False)

        result_header = tk.Label(result_frame, text="Result", bg=self.footer_color, anchor="center", font=("Times New Roman", 16, "bold"))
        result_header.pack(fill="x", expand=True, padx=10, pady=10)

        if self.logic.found == True and self.logic.result:
            result_text = tk.Label(result_frame, text=f"Time taken :\n{self.logic.time_taken:.2f} ms\n\nCase count :\n{self.logic.case_count}", bg=self.footer_color, justify="left", anchor="nw", font=("Times New Roman", 14))
            result_text.pack(fill="both", expand=True, padx=10, pady=10)
        else:
            # No Answer
            result_text = tk.Label(result_frame, text=f"Time taken : {self.logic.time_taken:.2f} ms\nCase count : {self.logic.case_count}\nNo Answer", bg=self.footer_color, justify="left", anchor="nw", font=("Times New Roman", 14))
            result_text.pack(fill="both", expand=True, padx=10, pady=10)

        box = tk.Frame(left_body, bg="white", width=350, height=350, highlightbackground="black", highlightthickness=2)
        box.pack()
        box.pack_propagate(False)

        grid_board = tk.Canvas(box, width=350, height=350, bg="white", highlightthickness=2, highlightbackground="black")
        grid_board.pack(fill="both", expand=True)
        self.create_grid_board(self.matrix_color, grid_board, 350, 0, 0)

        cell_size = 350 // len(self.matrix_color)
        self.queen_image_final = ImageTk.PhotoImage(self.queen_image.resize((cell_size, cell_size), Image.Resampling.LANCZOS))

        grid_board.delete("queen")
        for(r, c) in self.logic.result:
            x = c * (350 // len(self.matrix_color)) + (350 // len(self.matrix_color)) // 2
            y = r * (350 // len(self.matrix_color)) + (350 // len(self.matrix_color)) // 2
            grid_board.create_image(x, y, image= self.queen_image_final, tags=("queen"))

        grid_board.tag_raise("queen")

        # Buttons 
        button_row = tk.Frame(body, bg=self.body_color, width=350)
        button_row.pack(side="bottom", fill="x", pady=20, padx=20)

        try_again_button = tk.Button(button_row, text="Try Again", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=self.on_click_try_again)
        try_again_button.pack(side="left")

        save_as_txt_button = tk.Button(button_row, text="Save as Txt", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=self.on_click_save_txt)
        save_as_txt_button.pack(side="left", expand=True)
        save_as_txt_button.pack_configure(anchor="center")

        save_as_image_button = tk.Button(button_row, text="Save as image", font=("Times New Roman", 16, "bold"), bg="white", fg="black", command=self.on_click_save_image)
        save_as_image_button.pack(side="right")

        body_line_1 = tk.Frame(self.final_page, bg=self.body_line_color, height=2)
        body_line_1.pack(fill="x")

        # Footer
        footer = tk.Frame(self.final_page, bg=self.footer_color, height= 500)
        footer.pack(fill="both")

    def on_click_save_txt(self):
        txt_save_file = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        with open(txt_save_file, "w") as text_file:
            text_file.write(self.logic.text_output)

    def on_click_save_image(self):
        new_image = Image.new("RGB", (350, 350), (255, 255, 255))
        draw_image = ImageDraw.Draw(new_image)

        for i in range(len(self.matrix_color)):
            for j in range(len(self.matrix_color)):
                x1 = j * (350 / len(self.matrix_color))
                y1 = i* (350 / len(self.matrix_color))
                x2 = (j + 1) * (350 / len(self.matrix_color))
                y2 = (i + 1) * (350 / len(self.matrix_color))
                draw_image.rectangle([(x1, y1), (x2, y2)], fill=self.matrix_color[i][j], outline="black")

        queen = self.queen_image.resize((int(350 / len(self.matrix_color)), int(350 / len(self.matrix_color))), Image.Resampling.LANCZOS)
        for (r, c) in self.logic.result:
            new_image.paste(queen, (int(c * 350 / len(self.matrix_color)), int(r * 350 / len(self.matrix_color))), queen)

        image_save_file = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
        new_image.save(image_save_file)

    def on_click_try_again(self):
        # Reset all global variables
        self.matrix_coordinate = None
        self.matrix_color = None
        
        self.logic.coordinate_list = []
        self.logic.number_of_color = []
        self.logic.index_for_iteration = []
        self.logic.result = []
        self.logic.idx_iteration = 0
        self.logic.found = False
        self.logic.case_count = 0
        self.logic.final_result = []
        self.logic.time_taken = 0

        self.final_page.destroy()
        # Frame header
        self.header_line_1.pack(fill="x")
        self.header.pack(fill="x")
        self.header_line_2.pack(fill="x")  
        self.header_title.place(relx=0.5, rely=0.5, anchor="center")

        # Frame Body
        self.body.pack(fill="both")
        self.box.pack(pady=40)

        self.grid_board.pack(fill="both", expand=True)
        self.upload_file_button.pack()
        self.body_line_1.pack(fill="x")

        self.footer.pack(fill="both")

    def main(self):
        self.root.mainloop()

# Launch GUI
if __name__ == "__main__":
    gui = GameGUI()
    gui.main()
import tkinter as tk

root = tk.Tk()
root.title("Queens Linkedin Game")
root.geometry("640x640")

# Color Pallete
header_color = "orange"
header_line_color = "black"
body_color = "brown"
footer_color = "darkred"
body_line_color = "black"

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

# Frame Image / Body
body = tk.Frame(root, bg=body_color, height= 500)
body.pack(fill="both")
body.pack_propagate(False)

box = tk.Frame(body, bg="white", width=350, height=350, highlightbackground="black", highlightthickness=2)
box.pack(pady=40)
box.pack_propagate(False)

body_line_1 = tk.Frame(root, bg=body_line_color, height=2)
body_line_1.pack(fill="x")

# Footer
footer = tk.Frame(root, bg=footer_color, height= 500)
footer.pack(fill="both")

# Launch GUI
root.mainloop()
import tkinter as tk
from tkinter import filedialog, messagebox
import os

#Constants
BUTTON_FONT = ("Segoe UI", 16, "bold")
ROOT_BACKGROUND = "#F2EFE7"
BUTTON_COLOR = "#9ACBD0"

#Initialize Root
root = tk.Tk()
root.title("Simple File Sorter")
root.config(width = 800, height = 400, bg = ROOT_BACKGROUND,
            pady = 20, padx = 20)

#Select Folder Function
def select_folder():
    folder_path = filedialog.askdirectory(mustexist = True)
    if folder_path == "":
        messagebox.showerror(title = "No Folder Selected",
                             message = "Please Upload a Folder to Continue.")
        return
    else:
        print("Success")




#Select Folder Button
select_folder_button = tk.Button(text = "Select Folder", font = BUTTON_FONT,
                                 relief = "raised", border = 4, bg = BUTTON_COLOR,
                                 width = 15, height = 2, command = select_folder)
select_folder_button.grid(column = 1, row = 0, pady = 10, padx = 10)


root.mainloop()
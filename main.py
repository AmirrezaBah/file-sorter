import tkinter as tk
from tkinter import filedialog, messagebox
import os

#Constants
BUTTON_FONT = ("Calibri", 14)
LABEL_FONT = ("Calibri", 16)
LISTBOX_FONT = ("Calibri", 12)
ROOT_BACKGROUND = "#F2EFE7"
BUTTON_COLOR = "#9ACBD0"
LISTBOX_COLOR = "#48A6A7"
COMMON_FILE_TYPES = [
    ".txt", ".pdf", ".docx", ".xlsx", ".csv", ".json", ".xml", ".yaml",
    ".py", ".sh", ".js", ".html", ".css",
    ".jpg", ".png", ".mp3", ".mp4",
    ".log", ".ini", ".env", ".zip"
]

#Global Variables
folder_path = ""

#Initialize Root
root = tk.Tk()
root.title("Simple File Sorter")
root.config(width = 800, height = 400, bg = ROOT_BACKGROUND,
            pady = 20, padx = 20)

#Show Instructions Command
def show_instructions():
    messagebox.showinfo(title = "Instructions",
                        message = "First, Select a Folder Using the Select Folder Button.")

#Instructions Button
instructions_button = tk.Button(text = "Instructions", font = BUTTON_FONT,
                                relief = "raised", border = 4, bg = BUTTON_COLOR,
                                width = 15, command = show_instructions)
instructions_button.grid(column = 0, row = 0, pady = 10, padx = 10)

#Select Folder Function
def select_folder():
    global folder_path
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
                                 width = 15, command = select_folder)
select_folder_button.grid(column = 1, row = 0, pady = 10, padx = 10)

#Formats Label
formats_label = tk.Label(text = "Formats:", font = LABEL_FONT,
                         bg = ROOT_BACKGROUND, highlightthickness = 0)
formats_label.grid(column = 0, row = 1, padx = 10, pady = 10, sticky = "w")

#Formats Listbox
formats_listbox = tk.Listbox(selectmode = "multiple", font = LISTBOX_FONT,
                             relief = "sunken", bg = LISTBOX_COLOR,
                             highlightthickness = 0)
formats_listbox.grid(column = 0, row = 2)
formats_listbox.insert(0, *COMMON_FILE_TYPES)

scrollbar = tk.Scrollbar(root, orient="vertical")
scrollbar.config(command=formats_listbox.yview)
scrollbar.grid(column=0, row=2, sticky="nse")

formats_listbox.config(yscrollcommand=scrollbar.set)

root.mainloop()
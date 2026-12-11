import tkinter as tk
from tkinter import filedialog, messagebox, IntVar
import os
from pathlib import Path
from sorter import sort_folder

#Constants
BUTTON_FONT = ("Calibri", 14)
LABEL_FONT = ("Calibri", 16)
LISTBOX_RADIOBUTTON_FONT = ("Calibri", 12)
ROOT_BACKGROUND = "#F2EFE7"
BUTTON_COLOR = "#9ACBD0"
LISTBOX_COLOR = "#B5FCCD"
CONFIRM_BUTTON_COLOR = "#48A6A7"
COMMON_FILE_TYPES = [
    ".txt", ".pdf", ".docx", ".xlsx", ".csv", ".json", ".xml", ".yaml",
    ".py", ".sh", ".js", ".html", ".css",
    ".jpg", ".png", ".mp3", ".mp4",
    ".log", ".ini", ".env", ".zip"
]

#Global Variables
folder_path = ""
formats = []
sort_method = None
desktop_path = Path(os.getenv('DESKTOP_PATH') or Path.home() / 'Desktop')
if not desktop_path.is_dir():
    desktop_path = Path.home()

#Initialize Root
root = tk.Tk()
root.title("Simple File Sorter")
root.config(width = 800, height = 400, bg = ROOT_BACKGROUND,
            pady = 20, padx = 20)

#Show Instructions Command
def show_instructions():
    messagebox.showinfo(
        title="Instructions",
        message="Select a source folder and a sorting method.\n\n"
                "1. Extension Only: Group files by their selected extensions.\n"
                "2. Date Only: Group entries by their original file dates.\n"
                "3. Extension & Date: Group files by extension, then date.\n\n"
                "Select formats for methods 1 and 3. Other files go to Miscellaneous. "
                "Subfolders are copied intact; extension-based methods place them in Folders.\n\n"
                "Click Confirm & Sort and select an output location outside the source. "
                "A new sorted copy is created; the original is not moved or deleted. "
                "Dates use creation time when available, otherwise modification time. "
                "Symbolic links and directory junctions are skipped.")
 
#Instructions Button
instructions_button = tk.Button(text = "Instructions", font = BUTTON_FONT,
                                relief = "raised", border = 4, bg = BUTTON_COLOR,
                                width = 15, command = show_instructions)
instructions_button.grid(column = 0, row = 0, pady = 10, padx = 10)

#Select Folder Function
def select_folder():
    global folder_path
    selected = filedialog.askdirectory(mustexist=True)
    if selected:
        folder_path = selected
        messagebox.showinfo(title="Folder Selected", message=folder_path)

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
formats_listbox = tk.Listbox(selectmode = "multiple", exportselection=False, font = LISTBOX_RADIOBUTTON_FONT,
                             relief = "sunken", bg = LISTBOX_COLOR,
                             highlightthickness = 0)
formats_listbox.grid(column = 0, row = 2, rowspan = 6)
formats_listbox.insert(0, *COMMON_FILE_TYPES)

#Listbox ScrollBar
scrollbar = tk.Scrollbar(root, orient="vertical")
scrollbar.config(command=formats_listbox.yview)
scrollbar.grid(column=0, row=2, rowspan = 6, sticky="nse")
formats_listbox.config(yscrollcommand=scrollbar.set)

#Sorting Query Label
sorting_query_label = tk.Label(text = "Sort Files Based on:", font = LABEL_FONT,
                               bg = ROOT_BACKGROUND, highlightthickness = 0)
sorting_query_label.grid(column = 1, row = 3, sticky = "w", padx = 10)

#Change Sorting Method Function
def set_sorting_method():
    global sort_method
    sort_method = int(sort_var.get())

#Vraible to Determine What Radio Button the User Checked
sort_var = IntVar()
#Sorting Query Radio Button
sort_on_file_extension_only_radiobutton = tk.Radiobutton(text = "Only File Extension",
                                                         font = LISTBOX_RADIOBUTTON_FONT,
                                                         highlightthickness = 0,
                                                         bg = ROOT_BACKGROUND,
                                                         variable = sort_var,
                                                         value = 1,
                                                         command = set_sorting_method)
sort_on_file_extension_only_radiobutton.grid(column = 1, row = 4, sticky = "w",
                                             padx = 10)

sort_on_date_only_radiobutton = tk.Radiobutton(text = "Only File Date",
                                               font = LISTBOX_RADIOBUTTON_FONT,
                                               bg = ROOT_BACKGROUND,
                                               variable = sort_var,
                                               value = 2,
                                               highlightthickness = 0,
                                               command = set_sorting_method)
sort_on_date_only_radiobutton.grid(column = 1, row = 5, sticky = "w",
                                             padx = 10)

sort_on_date_and_extension_radiobutton = tk.Radiobutton(text = "Extension + Date",
                                                        font = LISTBOX_RADIOBUTTON_FONT,
                                                        bg = ROOT_BACKGROUND,
                                                        variable = sort_var,
                                                        value = 3,
                                                        highlightthickness = 0,
                                                        command = set_sorting_method)
sort_on_date_and_extension_radiobutton.grid(column = 1, row = 6, sticky = "w",
                                            padx = 10)

#Disable Buttons During Process Function:
def disable_buttons():
    instructions_button.config(state = "disabled")
    select_folder_button.config(state = "disabled")
    confirm_and_sort_button.config(state = "disabled")

#Re-enable Buttons After Process
def enable_buttons():
    instructions_button.config(state = "normal")
    select_folder_button.config(state = "normal")
    confirm_and_sort_button.config(state = "normal")

#Confirm and Sort Function
def confirm_and_sort():
    global formats
    formats = [formats_listbox.get(index) for index in formats_listbox.curselection()]
    if not folder_path:
        messagebox.showerror("No Folder Selected", "Select a source folder first.")
        return
    if sort_method not in (1, 2, 3):
        messagebox.showerror("No Sorting Method", "Select a sorting method first.")
        return
    if sort_method != 2 and not formats:
        messagebox.showerror("No Formats Selected", "Select at least one file extension.")
        return

    destination = filedialog.askdirectory(
        title="Choose where to save the sorted copy",
        initialdir=str(desktop_path), mustexist=True)
    if not destination:
        return

    disable_buttons()
    root.update_idletasks()
    try:
        output, skipped = sort_folder(folder_path, destination, sort_method, formats)
    except (OSError, ValueError, OverflowError) as error:
        messagebox.showerror("Sorting Failed", str(error))
    else:
        message = f"Sorted folder saved at:\n\n{output}"
        if skipped:
            message += f"\n\nSkipped {skipped} top-level link(s) or unsupported entries."
        messagebox.showinfo("Sorting Successful", message)
    finally:
        enable_buttons()

#Confirm and Sort Button
confirm_and_sort_button = tk.Button(text = "Confirm & Sort",
                                    font = BUTTON_FONT, relief = "raised", border = 4,
                                    bg = CONFIRM_BUTTON_COLOR, command = confirm_and_sort)
confirm_and_sort_button.grid(column = 1, row = 7, padx = 10, pady = 10, sticky = "w")

root.mainloop()

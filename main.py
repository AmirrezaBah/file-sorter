import tkinter as tk
from tkinter import filedialog, messagebox, IntVar
import os
import shutil
import datetime as dt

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
desktop_path = os.getenv("DESKTOP_PATH")

#Initialize Root
root = tk.Tk()
root.title("Simple File Sorter")
root.config(width = 800, height = 400, bg = ROOT_BACKGROUND,
            pady = 20, padx = 20)

#Show Instructions Command
def show_instructions():
    messagebox.showinfo(title = "Instructions",
                        message = "First, Select a Folder Using the Select Folder Button.\n"
                                  "Afterwards, Choose the method Based on Which "
                                  "You would Like Your Files Sorted:\n\n"
                                  "   1. Extension Only: Group Files Only Based on Their Extension\n"
                                  "   2. Date Only: Group Files Only Based on Their Creation Date\n"
                                  "   3. Extension & Date: "
                                  "Group Files Firstly Based on Their Extension and Then "
                                  "Based on Their Creation Date.\n\n"
                                  "Finally, If Your Method Needs so, "
                                  "Choose the Formats (Extensions) On Which You'd Like the Sorting to be Done"
                                  " and Click on Confirm & Sort. "
                                  "The Sorted Folder will be Saved on your Desktop"
                                  " (The Original Folder Will not be Affected).\n\n"
                                  " (Tip: Choose Extension(s) "
                                  "that Most of the Files inside the Selected Folder Match For Better Sorting.)")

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
        messagebox.showinfo(title = "Folder Selection Successful",
                            message = "Please Proceed to the Next Steps.")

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
formats_listbox = tk.Listbox(selectmode = "multiple", font = LISTBOX_RADIOBUTTON_FONT,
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

sort_on_date_only_radiobutton = tk.Radiobutton(text = "Only Creation Date",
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
    global formats, folder_path
    formats.clear()
    selected_formats_indices = formats_listbox.curselection()
    for index in selected_formats_indices:
        formats.append(formats_listbox.get(index))
    if folder_path == "":
        messagebox.showerror(title = "No Folder Selected.",
                             message = "Please Select a folder First.")
        return
    else:
        new_folder_name = os.path.basename(folder_path)
        if sort_method != 2 and formats == []:
            messagebox.showerror(title = "No Formats Selected",
                                 message = "Please Select Sorting Formats or Change Sorting Method.")
            return
        elif formats and sort_method != 2:
            disable_buttons()
            if sort_method == 1 or sort_method == 3:
                #Create Sorted Folder
                if sort_method == 1:
                    new_folder_create_path = os.path.join(desktop_path, f"Sorted-{new_folder_name}-Extension_Only")
                else:
                    new_folder_create_path = os.path.join(desktop_path, f"Sorted-{new_folder_name}-Extension_Date")
                os.makedirs(new_folder_create_path, exist_ok = True)
                #Create Nested Folders  in Sorted Folder
                for extension in formats:
                    extension_folder_name = os.path.join(new_folder_create_path, extension.split(".")[1].upper())
                    os.makedirs(extension_folder_name, exist_ok = True)
                miscellaneous_folder = os.path.join(new_folder_create_path, "Miscellaneous")
                os.makedirs(miscellaneous_folder, exist_ok = True)
                #Organize Files
                for instance in os.listdir(folder_path):
                    instance_inside_folder_path = os.path.join(folder_path, instance)
                    if os.path.isfile(instance_inside_folder_path):
                        filename, file_extension = os.path.splitext(instance_inside_folder_path)
                        #If File Extension Mentioned, Place file in Folder and if Not, Place it in Miscellaneous
                        if file_extension in formats:
                            folder_to_place_file_path = os.path.join(new_folder_create_path, file_extension.split(".")[1].upper())
                            shutil.copy(instance_inside_folder_path, folder_to_place_file_path)
                        else:
                            shutil.copy(instance_inside_folder_path, miscellaneous_folder)
                    else:
                        folder_name = os.path.basename(instance_inside_folder_path)
                        folder_to_place_folder_path = os.path.join(new_folder_create_path, folder_name)
                        shutil.copytree(instance_inside_folder_path, folder_to_place_folder_path)
                if sort_method == 1:
                    messagebox.showinfo(title = "Sorting Successful",
                                        message = f"Sorted Folder Saved at:\n\n"
                                                  f"{new_folder_create_path}")
                    enable_buttons()
                    return
                elif sort_method == 3:
                    for nested_folder in os.listdir(new_folder_create_path):
                        nested_folder_path = os.path.join(new_folder_create_path, nested_folder)
                        for instance in os.listdir(nested_folder_path):
                            instance_inside_folder_path = os.path.join(nested_folder_path, instance)
                            creation_date = os.path.getctime(instance_inside_folder_path)
                            epoch_to_date_format = str(dt.datetime.fromtimestamp(creation_date).date())
                            date_nested_folder_path = os.path.join(nested_folder_path, epoch_to_date_format)
                            os.makedirs(date_nested_folder_path, exist_ok = True)
                            if os.path.isfile(instance_inside_folder_path):
                                shutil.move(instance_inside_folder_path, date_nested_folder_path)
                            elif os.path.isdir(instance_inside_folder_path):
                                folder_name = os.path.basename(instance_inside_folder_path)
                                folder_to_place_folder_path = os.path.join(date_nested_folder_path, folder_name)
                                shutil.copytree(instance_inside_folder_path, folder_to_place_folder_path)
                    messagebox.showinfo(title="Sorting Successful",
                                        message=f"Sorted Folder Saved at:\n\n"
                                                f"{new_folder_create_path}")
                    enable_buttons()
                    return
        elif sort_method == 2 and formats == []:
            disable_buttons()
            new_folder_create_path = os.path.join(desktop_path, f"Sorted-{new_folder_name}-Date_Only")
            os.makedirs(new_folder_create_path, exist_ok=True)
            #Get Creation Dates
            for instance in os.listdir(folder_path):
                instance_inside_folder_path = os.path.join(folder_path, instance)
                creation_date = os.path.getctime(instance_inside_folder_path)
                epoch_to_date_format = str(dt.datetime.fromtimestamp(creation_date).date())
                date_folder_name = os.path.join(new_folder_create_path, epoch_to_date_format)
                os.makedirs(date_folder_name, exist_ok=True)
                if os.path.isfile(instance_inside_folder_path):
                    shutil.copy(instance_inside_folder_path, date_folder_name)
                elif os.path.isdir(instance_inside_folder_path):
                    folder_name = os.path.basename(instance_inside_folder_path)
                    folder_to_place_folder_path = os.path.join(date_folder_name, folder_name)
                    shutil.copytree(instance_inside_folder_path, folder_to_place_folder_path)
            messagebox.showinfo(title="Sorting Successful",
                                message=f"Sorted Folder Saved at:\n\n"
                                        f"{new_folder_create_path}")
    enable_buttons()

#Confirm and Sort Button
confirm_and_sort_button = tk.Button(text = "Confirm & Sort",
                                    font = BUTTON_FONT, relief = "raised", border = 4,
                                    bg = CONFIRM_BUTTON_COLOR, command = confirm_and_sort)
confirm_and_sort_button.grid(column = 1, row = 7, padx = 10, pady = 10, sticky = "w")

root.mainloop()
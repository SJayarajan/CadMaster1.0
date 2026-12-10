
#ALL THE FILE MANIPULATION FUNCTIONS
from tkinter import filedialog,messagebox
import os
from database.db_manager import add_drawing,drawing_exists

selected_files = []

#SELECTION OF FILES THAT ARE SELECTED AND PUT IN LIST BOX
def select_files(listbox,label):
    global selected_files
    files = filedialog.askopenfilenames(title="Select CAD Files",
        filetypes=[
            ("DXF Files", "*.dxf"),
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
                  ]
    )
    selected_files = list(files)
    listbox.delete(0, "end")

    for file in selected_files:
        File_Name = os.path.basename(file)
        listbox.insert("end", File_Name)
    label.config(text=f"Files Selected : {len(selected_files)}")

#def start_processing():
 #   print("Files selected:")
  #  for file in selected_files:
   #     print(file)

#REMOVE SELECTED FILES FROM THE SELECTED FILES LISTBOX
def remove_selected_files(listbox,label):
    global selected_files
    selected_indexes = listbox.curselection()
    if not selected_indexes:
        (messagebox.showwarning
            (
            "Warning",
            "Select at least one file."
            ))
        return

    for index in reversed(selected_indexes):
        listbox.delete(index)
        del selected_files[index]
    label.config(text=f"Files Selected : {len(selected_files)}")

#SAVING OF THE SELECTED FILES TO THE DATABASES
def save_selected_files_to_database():
    project_id = 1
    for file_path in selected_files:
        file_name = os.path.basename(
            file_path
        )
        if drawing_exists(file_path):
            print(
                f"{file_name} already exists."
            )
        else:
           drawing_id = add_drawing(
                project_id,
                file_name,
                file_path
            )
           print(f"Saved Drawing ID : {drawing_id}")

#START THE WORKFLOW OF PROCESSING ALL SELECTED FILES
def start_processing():
    print("Files Selected")
    for file in selected_files:
        print(file)
    save_selected_files_to_database()

#CLEAR THE PROGRESS LISTBOX CONTENTS..DO AT START
def clear_progress(progress_listbox):
    progress_listbox.delete(
        0,
        "end"
    )

#LOG THE PROGRESS IN THE PROGRESS LISTBOX FOR WORKFLOW
def log_progress(
        progress_listbox,
        message
):
    progress_listbox.insert(
        "end",
        message
    )
    progress_listbox.see("end")
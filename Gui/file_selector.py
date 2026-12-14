
#ALL THE FILE MANIPULATION FUNCTIONS
from tkinter import filedialog,messagebox
import os
from database.db_manager import add_drawing,drawing_exists,get_all_drawings,add_block,get_block_summary,get_classified_summary,delete_blocks_for_drawing,get_unclassified_blocks,clear_blocks
from dxf.dxf_reader import extract_block_details,is_valid_block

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
def start_processing(
            Progress_Listbox,project_name

    ):
        clear_progress(
            Progress_Listbox
        )
        log_progress(
            Progress_Listbox,
            "=================================="
        )
        log_progress(
            Progress_Listbox,
            "CAD MASTER Ver 1.0 Process Started..."
        )
        log_progress(
            Progress_Listbox,
            "=================================="
        )
        log_progress(
            Progress_Listbox,
            "Clearing Previous Extraction Data..."
        )
        clear_blocks()
        log_progress(
            Progress_Listbox,
            "Blocks Table Cleared"
        )


        drawings = get_all_drawings()
        log_progress(
            Progress_Listbox,
            f"Drawings Loaded : {len(drawings)}"
        )
        for drawing in drawings:
            drawing_id = drawing[0]
            drawing_name = drawing[1]
            drawing_path = drawing[2]
            log_progress(
                Progress_Listbox,
                ""
            )
            log_progress(
                Progress_Listbox,
                f"Processing : {drawing_name}"
            )
            log_progress(
                Progress_Listbox,
                "Opening DXF File..."
            )
            blocks = extract_block_details(
                drawing_path
            )
            log_progress(
                Progress_Listbox,
                f"INSERT Entities Found : {len(blocks)}"
            )
            saved_count = 0
            log_progress(
                Progress_Listbox,
                "Removing Existing Blocks..."
            )
            delete_blocks_for_drawing(
                drawing_id
            )
            for (
                    block_name,
                    layer_name,
                    x,
                    y,
                    rotation
            ) in blocks:
                if is_valid_block(
                        block_name
                ):
                    add_block(
                        drawing_id,
                        block_name,
                        layer_name,
                        x,
                        y,
                        rotation
                    )

                    saved_count += 1
            log_progress(
                Progress_Listbox,
                f"Valid Blocks Saved : {saved_count}"
            )
        log_progress(
            Progress_Listbox,
            ""
        )
        log_progress(
            Progress_Listbox,
            "Generating Block Summary..."
        )
        summary = get_block_summary()
        log_progress(
            Progress_Listbox,
            ""
        )
        log_progress(
            Progress_Listbox,
            "Top Engineering Objects.."
        )
        for block_name, qty in summary[:10]:
            log_progress(
                Progress_Listbox,
                f"{block_name} : {qty}"
            )
        log_progress(
            Progress_Listbox,
            ""
        )
        log_progress(
            Progress_Listbox,
            "Generating Classification Summary..."
        )
        classified_summary = get_classified_summary()
        from reports.report_generator import (generate_excel_report)
        log_progress(
            Progress_Listbox,
            ""
        )
        log_progress(
            Progress_Listbox,
            "Generating Excel Report..."
        )
        report_path = (
            generate_excel_report(
                project_name
            )
        )
        log_progress(
            Progress_Listbox,
            f"Report Saved : {report_path}"
        )
        for category, qty in classified_summary:
            log_progress(
                Progress_Listbox,
                f"{category} : {qty}"
            )
        log_progress(
            Progress_Listbox,
            ""
        )
        log_progress(
            Progress_Listbox,
            f"Classified Objects : {sum(qty for _, qty in classified_summary)}"
        )
        log_progress(
            Progress_Listbox,
            f"Unclassified Objects : {len(get_unclassified_blocks())}"
        )
        log_progress(
            Progress_Listbox,
            "✅ Processing Complete"
        )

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
    progress_listbox.update()
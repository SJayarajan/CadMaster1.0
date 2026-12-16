
#ALL THE FILE MANIPULATION FUNCTIONS
from tkinter import filedialog,messagebox
import os
from database.db_manager import add_drawing,drawing_exists,get_all_drawings,add_block,get_block_summary,get_classified_summary,delete_blocks_for_drawing,get_unclassified_blocks,clear_blocks,delete_drawings_from_database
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
            Progress_Listbox,project_name,Progress_Bar

    ):
        #STEP-1
        delete_drawings_from_database()
        log_progress(Progress_Listbox,"Step-1 Flushed Drawing Files from Drawings Database Table..." )
        update_progressbar(Progress_Bar,15)

        #STEP-2
        save_selected_files_to_database()
        log_progress(Progress_Listbox,"Step-2 Saved Files in Database....")

        clear_progress(Progress_Listbox)

        log_progress(Progress_Listbox,"================================================")
        update_progressbar(Progress_Bar, 30)
        log_progress(Progress_Listbox,"CAD MASTER Ver 1.0 Extraction Process Started..." )

        log_progress(Progress_Listbox,"=================================================")

        log_progress(Progress_Listbox,"Clearing Previous Extraction Data...")


        #STEP-3 CLEAR BLOCKS
        clear_blocks()

        log_progress(Progress_Listbox,"Step-3 Blocks Table Cleared...")
        update_progressbar(Progress_Bar, 45)

        #STEP-4 LOADING DRAWINGS
        drawings = get_all_drawings()
        log_progress(Progress_Listbox,f"Step-4 Drawings Loaded : {len(drawings)}")
        update_progressbar(Progress_Bar, 60)
        for drawing in drawings:
            drawing_id = drawing[0]
            drawing_name = drawing[1]
            drawing_path = drawing[2]
            log_progress(Progress_Listbox,"" )

            log_progress(Progress_Listbox,f"Processing : {drawing_name}")

            log_progress(Progress_Listbox,"Opening DXF File...")

            blocks = extract_block_details(drawing_path)
            log_progress(Progress_Listbox,f"INSERT Entities Found : {len(blocks)}")
            update_progressbar(Progress_Bar, 60)

            #STEP-5 REMOVING EXISTING BLOCKS
            saved_count = 0
            log_progress(Progress_Listbox,"Step-5 Removing Existing Blocks...")
            update_progressbar(Progress_Bar, 75)
            delete_blocks_for_drawing(drawing_id)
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
            log_progress( Progress_Listbox,f"Valid Blocks Saved : {saved_count}")

        log_progress(Progress_Listbox,"")


        #STEP-6 GENERATING BLOCK SUMMARY
        log_progress(Progress_Listbox,"Step-6 Generating Block Summary...")
        update_progressbar(Progress_Bar, 90)

        summary = get_block_summary()
        log_progress(Progress_Listbox,"")

        log_progress(Progress_Listbox,"Top Engineering Objects..")


        for block_name, qty in summary[:10]:
            log_progress(Progress_Listbox,f"{block_name} : {qty}")

        log_progress(Progress_Listbox,"")

        log_progress(Progress_Listbox,"Step-7 Generating Classification Summary...")
        update_progressbar(Progress_Bar, 105)
        classified_summary = get_classified_summary()

        #STEP-8 GENERATING EXCL REPORTS
        from reports.report_generator import (generate_excel_report)
        log_progress(Progress_Listbox,"")
        update_progressbar(Progress_Bar, 120)
        log_progress(Progress_Listbox,"Step-8 Generating Excel Report...")

        #STEP-9 SAVING EXCEL REPORT
        report_path = (generate_excel_report(project_name) )
        log_progress(Progress_Listbox,f"Step-9 Report Saved : {report_path}" )
        update_progressbar(Progress_Bar, 135)

        for category, qty in classified_summary:
            log_progress(Progress_Listbox,f"{category} : {qty}")
        log_progress(Progress_Listbox,"")


        log_progress(Progress_Listbox,f"Classified Objects : {sum(qty for _, qty in classified_summary)}")

        log_progress(Progress_Listbox,f"Unclassified Objects : {len(get_unclassified_blocks())}")
        update_progressbar(Progress_Bar, 150)
        log_progress(Progress_Listbox,"✅ Processing Complete")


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
    progress_listbox.configure(bg="lightgreen")
    progress_listbox.see("end")
    progress_listbox.update()

#UPDATE THE PROGRESS BAR
def update_progressbar(
        progress_bar,
       value
):
    progress_bar['value'] =value*100/150
    progress_bar['text']="Completed:"+str(value*100/150)+" %"
    progress_bar.update()


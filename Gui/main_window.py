##**************************************************************************
# CAD MASTER  VER 1.0 DESIGNED AND PROGRAMMED BY :
# SANTHOSH JAYARAJAN .
# PROGRAMMING START ON 4/12/2026.
# NO EARLIER REVISIONS.
# NOTES:
#
#**************************************************************************#
#
#
#**************************************************************************#
# IMPORT LIBRARIES
import tkinter
from tkinter import *
from tkinter import messagebox, LabelFrame
from tkinter import ttk
from tkinter import filedialog
from math import *
import sys
import xlwt
import math
import numpy
import pandas as pd
import datetime
from datetime import date
from PIL import ImageTk, Image
from io import BytesIO
import os

from Gui import file_selector
from Gui.file_selector import (select_files,start_processing,remove_selected_files,save_selected_files_to_database,log_progress,clear_progress)
from Gui.dialogs import (about,quit_app)

##########################################################################################################
####################################START OF PROGRAM######################################################
##########################################################################################################
root = Tk()
root.wm_title("CAD Master Ver 1.0 December 2026 - SEED Engineering")
root.resizable(0, 0)
root.config(bg="LIGHTGREEN")

root.geometry("1025x650")
tabControl = ttk.Notebook(root)

##### TAB SETTINGS #####
Tab1 = Frame(tabControl,bg='aliceblue')
Tab2 = Frame(tabControl,bg='wheat')
tabControl.add(Tab1, text=' Cad File Selection ',padding=5)
tabControl.add(Tab2, text=' Updates and Revisions ',padding=5)
tabControl.pack(expand=1, fill="both")

#MAIN PROJECT LABEL
Title_Lbl = Label(
    Tab1,
    text="CAD Master Version 1.0 2026",
    font=("Calibri", 18, "bold"),
    bg="darkblue",
    fg="gold",
    pady=5,
    padx=5,
    bd=3,

)
Title_Lbl.grid(
    row=0,
    column=0,
    columnspan=5,
    sticky="ew"
)

#PROJECT SUBTITLE LABEL
Subtitle_Lbl = Label(
    Tab1,
    text="MEP CAD Intelligence Platform",
    bg="aliceblue",
    font=("Calibri", 11)
)
Subtitle_Lbl.grid(
    row=1,
    column=0,
    columnspan=5
)

### PROJECT DETAILS ###
Basic_Proj_Lbl = Label(Tab1, text='Basic Project Details:', bg="lightblue", fg="red", font='Calbri 12 bold',relief=RIDGE, width=25).grid(row=5, column=0)
Name_Proj_Lbl = Label(Tab1, text='Name of Project:', relief=RIDGE, width=25).grid(row=6, column=0)
Name_Proj_Entry = Entry(Tab1, bg='yellow', relief=RIDGE, width=30)
Name_Proj_Entry.grid(row=6, column=1)

#TIME AND DATE DISPLAY
##### AUTO DATE RETRIVAL #####
Current_Time = datetime.datetime.now()
Hr = Current_Time.hour
Min = Current_Time.minute
Sec = Current_Time.second
Date_Today = date.today()
day=Date_Today.day
month=Date_Today.month
year=Date_Today.year

##### AUTO DATE ENTRY #####
Date_Lbl = Label(Tab1, text='Date/Time:', relief=RIDGE, width=25).grid(row=7, column=0,padx=5,pady=5)
Date_Entry = Label(Tab1, bg='lightblue', relief=RIDGE, width=25, text= "Date:"+str(day) + "/" + str(month) + "/" + str(year)+"   "+"Time"+str(Hr) + ":" + str(Min) + ":" + str(Sec)).grid(row=7, column=1,padx=10,pady=10)

#LIST BOX LABEL FOR FILE SELECTION
Files_Selected_Lbl = Label(Tab1, text='Files Selected:',bg='aliceblue', font='Calbri 12 bold', width=15, anchor='w')
Files_Selected_Lbl.grid(row=12, column=0,columnspan=2,padx=1,pady=1)

#FILES SELECTED LIST BOX CONTROL
File_Listbox = (Listbox (Tab1, width=80,height=15,selectmode=EXTENDED))
File_Listbox.grid(row=13,column=0,columnspan=2,padx=1,pady=1,sticky="nsew")
File_Scrollbar = Scrollbar(Tab1,orient=VERTICAL)
File_Listbox.config(yscrollcommand=File_Scrollbar.set)
File_Scrollbar.config(command=File_Listbox.yview)
File_Scrollbar.grid(row=13,column=2,sticky="ns")


#PROGRESS LIST BOX LABEL
Progress_Lbl = Label(Tab1, text='Workflow Progress:',bg='aliceblue', font='Calbri 12 bold', width=15, anchor='w')
Progress_Lbl.grid(row=12, column=3,columnspan=2,padx=1,pady=1)

#PROGRESS LIST BOX
Progress_Listbox = (Listbox (Tab1, width=80,height=15,selectmode=EXTENDED))
Progress_Listbox.grid(row=13,column=3,columnspan=2,padx=1,pady=1)
Progress_Scrollbar = Scrollbar(Tab1,orient=VERTICAL)
Progress_Listbox.config(yscrollcommand=Progress_Scrollbar.set)
Progress_Scrollbar.config(command=Progress_Listbox.yview)
Progress_Scrollbar.grid(row=13,column=5,sticky="ns")

#BUTTON FRAME
Button_Frame = LabelFrame(Tab1, bg="aliceblue",padx=10,pady=7,highlightbackground="blue", highlightthickness=1)
Button_Frame.grid(row=14,column=0,columnspan=12,sticky="ew",pady=30,padx=50)
for i in range(5):
    (Button_Frame.grid_columnconfigure
    (
    i,
    weight=1
    ))
#SELECT BUTTON
Select_Button = (Button
(
    Button_Frame,
    text="Select DXF/TXT Files",
    font='Calbri 9',
    width=20,
    command=lambda: select_files(File_Listbox,Files_Selected_Lbl),

))
Select_Button.grid(row=0,column=0,padx=10)

#REMOVE BUTTON
Remove_Button = (Button
(
    Button_Frame,
    text="Remove Selected Files",
    font='Calbri 9',
    width=20,
    command=lambda: remove_selected_files(File_Listbox,Files_Selected_Lbl),
))
Remove_Button.grid(row=0,column=1,padx=10)
# START PROCESSING
Start_Processing_Button = (Button
(
    Button_Frame,
    text="Start Processing Files",
    font='Calbri 9 bold',
    width=20,
    bg="green",
    fg="white",
    command=lambda: start_processing(
        Progress_Listbox,
        Name_Proj_Entry.get(),
        Progress_Bar
    ),
))
Start_Processing_Button.grid(row=0,column=2,padx=10)

#ABOUT THE APP BUTTON
Abt = (Button
(
    Button_Frame,
    text='About this Application',
    font='Calbri 9',
    width=20,
    command=about
))
Abt.grid(row=0,column=3,padx=10)

#QUIT BUTTON
Quitter = (Button
(
    Button_Frame,
    text='Quit',
    font='Calbri 9',
    width=20,
    command=quit_app
))
Quitter.grid(row=0,column=4,padx=10)


# REPORT IN EXCEL CHECKBOX
Excel_Report = IntVar()
Report_Check_Box = Checkbutton(Button_Frame, text="Save Report to Excel", onvalue=1, offvalue=0, font='Calbri 9 bold',
                               variable=Excel_Report,bg="aliceblue")
Report_Check_Box.grid(row=1, column=0, pady=5,padx=5)

#PROGRESS BAR
Progress_Bar_Lbl = Label(Button_Frame, text='Workflow Progress:',font='Calbri 10 bold', width=15, anchor='w',bg="aliceblue")
Progress_Bar_Lbl.grid(row=2, column=0, pady=5,padx=1)
Progress_Bar = ttk.Progressbar(Button_Frame, orient=HORIZONTAL, length=150, mode='determinate')
Progress_Bar.grid(row=2, column=1, pady=5,padx=1)


Excel_Workbook = xlwt.Workbook()

#FOOTER LABEL FOR PROJECT
Footer_Frame = Frame(
    Tab1,
    bg="dark khaki",
    height=25
)

Footer_Frame.grid(
    row=15,
    column=0,
    columnspan=20,
    sticky="ew",
    pady=(10, 0)
)

Footer_Lbl = Label(
    Footer_Frame,
    text="CAD Master v1.0 | SQLite Connected | © SEED Engineering",
    bg="dark khaki",
    fg="brown1"
)

Footer_Lbl.pack(side="left", padx=10)

def start_application():
    root.mainloop()



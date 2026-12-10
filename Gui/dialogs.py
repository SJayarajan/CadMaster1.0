
#THIS FILES HAS ALL THE DIALOGS FOR THE PROGRAM,LIKE ABOUT ETC
from tkinter import messagebox
import sys

#DISPLAY THE ABOUT MESSAGE BOX
def about():
    (messagebox.showinfo
        (
        "About",
        "Developed in December 2026 by Santhosh Jayarajan"
       ))

#QUIT THE APPLICATION
def quit_app():
    sys.exit()

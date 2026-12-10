#ENTRY POINT FOR THE PROGRAM
#PROGRAMMED BY SANTHOSH JAYARAJAN
#DEC 2026
from Gui.main_window import start_application
from database.db_manager import get_connection, show_tables

#MAIN START OF THE PROGRAM
def main():
    conn = get_connection()
    if conn:
        conn.close()
    start_application()

if __name__ == "__main__":
    main()










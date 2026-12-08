from Gui.main_window import start_application
from database.db_manager import get_connection, show_tables


def main():
    conn = get_connection()
    show_tables()
    if conn:
        conn.close()
    start_application()

if __name__ == "__main__":
    main()










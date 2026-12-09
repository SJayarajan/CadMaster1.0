#ALL DATABASE RELATED FUNCTION ARE SAVED HERE
#from Gui.main_window import Progress_Listbox
import sqlite3
DB_PATH = "data/mepcad.db"
def get_connection():
    try:
        conn = sqlite3.connect(DB_PATH)
        print("Database Connected Successfully")
        return conn
    except Exception as e:
        print("Database Connection Error")
        print(e)
        return None

#SHOWING ALL THE TABLES AVAILABLE IN THE DATABASE

def show_tables():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        """
    )
    tables = cur.fetchall()
    for table in tables:
        print(table[0])
    conn.close()

#ADD THE NAME OF PROJECT INTO THE PROJECTS TABLE
def add_project(project_name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
            """
            INSERT INTO projects
            (project_name)
            VALUES (?)
            """,
            (project_name,)
        )
    conn.commit()
    conn.close()
    print("Project Added")


#ADD THE DRAWING NUMBER INTO THE DRAWINGS TABLE
def add_drawing(
        project_id,
        drawing_name,
        drawing_path
):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO drawings
        (
            project_id,
            drawing_name,
            drawing_path
        )
        VALUES
        (?, ?, ?)
        """,
        (
    project_id,
    drawing_name,
    drawing_path
        )
    )
    conn.commit()
    conn.close()
    print("Drawing Added")

#CHECKING IF DRAWING ALREADY HAS BEEN SAVED RETURN TRUE IF AVAILABLE
def drawing_exists(
        drawing_path
):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT COUNT(*)
        FROM drawings
        WHERE drawing_path=?
        """,
        (drawing_path,)
    )
    result = cur.fetchone()[0]
    conn.close()
    return result > 0

#RETURN THE LIST OF DRAWINGS IN THE DRAWINGS TABLE
def get_all_drawings():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT
            drawing_id,
            drawing_name,
            drawing_path
        FROM drawings
        """
    )
    drawings = cur.fetchall()
    conn.close()
    return drawings

def add_block(
        drawing_id,
        block_name
):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO blocks
        (
            drawing_id,
            block_name
        )
        VALUES
        (?, ?)
        """,
        (
            drawing_id,
            block_name
        )
    )
    conn.commit()
    conn.close()
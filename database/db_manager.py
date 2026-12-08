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
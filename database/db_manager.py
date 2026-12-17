#ALL DATABASE RELATED FUNCTION ARE SAVED HERE

import sqlite3
import os
DB_PATH = "data/mepcad.db"

#OPEN THE DATABASE THAT IS STORED IN DB_PATH AND ONLY DISPLAY IF THERE IS AN ERROR
def get_connection():
    try:
        conn = sqlite3.connect(DB_PATH)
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

#ADDING THE BLOCK DETAILS TO THE DATABASE
def add_block(
        drawing_id,
        block_name,
        layer_name,
        x,
        y,
        rotation
):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO blocks
        (
            drawing_id,
            block_name,
            layer_name,
            x,
            y,
            rotation
        )
        VALUES
        (?, ?, ?, ?, ?, ?)
        """,
        (
            drawing_id,
            block_name,
            layer_name,
            x,
            y,
            rotation
        )
    )
    conn.commit()
    conn.close()

#GETTING THE BLOCK SUMMARY
def get_block_summary():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT
            block_name,
            COUNT(*) AS qty
        FROM blocks
        GROUP BY block_name
        ORDER BY qty DESC
        """
    )
    results = cur.fetchall()
    conn.close()
    return results

#GET LAYER SUMMARY FROM THE DATABASE
def get_layer_summary():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT
            layer_name,
            COUNT(*) AS qty
        FROM blocks
        GROUP BY layer_name
        ORDER BY qty DESC
        """
    )
    results = cur.fetchall()
    conn.close()
    return results

#GET ALL THE CLASSIFICATION FROM THE BLOCKS
def get_unclassified_blocks():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT DISTINCT
            block_name
        FROM blocks
        WHERE block_name NOT IN
        (
            SELECT object_name
            FROM classifications
        )
        ORDER BY block_name
        """
    )
    results = cur.fetchall()
    conn.close()
    return results

#CLASSIFIED SUMMARY
def get_classified_summary():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT
            c.category,
            COUNT(*) AS qty
        FROM blocks b
        INNER JOIN classifications c
        ON TRIM(UPPER(b.block_name))
           =
           TRIM(UPPER(c.object_name))
        GROUP BY c.category
        ORDER BY qty DESC
        """
    )
    results = cur.fetchall()
    conn.close()
    return results

#DELETE ALL THE DRAWING BLOCKS BEFORE START
def delete_blocks_for_drawing(
        drawing_id
):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        DELETE FROM blocks
        WHERE drawing_id = ?
        """,
        (drawing_id,)
    )
    conn.commit()
    conn.close()

#CLEAR ALL THE DATABASES
def clear_blocks():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        DELETE FROM blocks
        """
    )
    conn.commit()
    conn.close()

#CLEAR TEXT ENTITIES
def clear_text_entities():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        DELETE FROM text_entities
        """
    )
    conn.commit()
    conn.close()

#CLEAR ALL THE DRAWINGS FROM THE DRAWINGS DATABASE
def delete_drawings_from_database():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        DELETE FROM drawings
        """
    )
    conn.commit()
    conn.close()

#STORING POLYLINE DATA IN DATABASE
# SAVE EXTRACTED POLYLINE INTO DATABASE
def add_polyline(drawing_id,handle,entity_type,layer_name,entity_colour,effective_colour,vertices,length):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO polylines
        (
            drawing_id,
            handle,
            entity_type,
            layer_name,
            entity_colour,
            effective_colour,
            vertices,
            length
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            drawing_id,
            handle,
            entity_type,
            layer_name,
            entity_colour,
            effective_colour,
            vertices,
            length
        )
    )
    conn.commit()
    conn.close()
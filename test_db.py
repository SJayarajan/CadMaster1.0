from database.db_manager import get_connection
conn = get_connection()

cur = conn.cursor()

cur.execute(
    """
    SELECT COUNT(*)
    FROM classifications
    """
)

print(
    cur.fetchone()
)

conn.close()

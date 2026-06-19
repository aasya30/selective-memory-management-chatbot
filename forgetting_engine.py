from database import connect_db



def forget_low_importance_memories():

    conn = connect_db()
    cursor = conn.cursor()

    # Move low importance memories to forgotten table
    cursor.execute("""
    SELECT content FROM memories
    WHERE importance <= 2
    """)

    rows = cursor.fetchall()

    for row in rows:

        cursor.execute("""
        INSERT INTO forgotten_memories (content)
        VALUES (?)
        """, (row[0],))

    # Delete from active memory
    cursor.execute("""
    DELETE FROM memories
    WHERE importance <= 2
    """)

    conn.commit()
    conn.close()
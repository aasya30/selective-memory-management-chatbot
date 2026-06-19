from database import connect_db

IMPORTANT_KEYWORDS = [
    "name",
    "goal",
    "career",
    "favorite",
    "study",
    "project",
    "dream",
    "job",
    "hobby",
    "like",
    "love",
    "prefer",
    "interested",
    "want"
]


def calculate_importance(message):

    score = 1

    message = message.lower()

    for word in IMPORTANT_KEYWORDS:

        if word in message:
            score += 2

    # Extra scoring
    if "i like" in message:
        score += 1

    if "my favorite" in message:
        score += 2

    return min(score, 10)


def memory_decision(score):

    if score >= 4:
        return "important"

    elif score >= 2:
        return "ask_user"

    else:
        return "ignore"


def store_memory(message, importance):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO memories (content, importance)
    VALUES (?, ?)
    """, (message, importance))

    conn.commit()
    conn.close()


def get_memories():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT content, importance, created_at
    FROM memories
    ORDER BY importance DESC
    """)

    memories = cursor.fetchall()

    conn.close()

    return memories


def delete_memory(memory_text):
    
    conn = connect_db()
    cursor = conn.cursor()

    # Find matching memories (case-insensitive)
    cursor.execute("""
    SELECT content FROM memories
    WHERE LOWER(content) LIKE LOWER(?)
    """, ('%' + memory_text + '%',))

    rows = cursor.fetchall()

    # Store deleted memories in forgotten table
    for row in rows:

        cursor.execute("""
        INSERT INTO forgotten_memories (content)
        VALUES (?)
        """, (row[0],))

    # Delete matching memories
    cursor.execute("""
    DELETE FROM memories
    WHERE LOWER(content) LIKE LOWER(?)
    """, ('%' + memory_text + '%',))

    conn.commit()

    deleted_count = cursor.rowcount

    conn.close()

    return deleted_count


def get_forgotten_memories():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT content, deleted_at
    FROM forgotten_memories
    ORDER BY deleted_at DESC
    """)

    memories = cursor.fetchall()

    conn.close()

    return memories
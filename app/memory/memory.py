from app.database.db import get_connection


def save_memory(kind, user_input, output):

    conn = get_connection()

    conn.execute(
        """
        INSERT INTO history(type,input,output)

        VALUES(?,?,?)
        """,
        (
            kind,
            user_input,
            output
        )
    )

    conn.commit()
    conn.close()


def get_history(limit=10):

    conn = get_connection()

    rows = conn.execute(
        """
        SELECT type,input,output,created

        FROM history

        ORDER BY id DESC

        LIMIT ?
        """,
        (limit,)
    ).fetchall()

    conn.close()

    return rows
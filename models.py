import sqlite3

def get_db(database):
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    return connection

def init_db(database):
    with get_db(database) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                priority TEXT NOT NULL DEFAULT 'Média',
                status TEXT NOT NULL DEFAULT 'A Fazer'
            )
        """)

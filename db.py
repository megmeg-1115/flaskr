import os, sqlite3

BASEDIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASEDIR, 'database.db')

def create_books_table():
    con = sqlite3.connect(DATABASE)
    con.execute("""
        CREATE TABLE IF NOT EXISTS books (
            title TEXT,
            price INTEGER,
            arrival_day TEXT
        )
    """)
    con.commit()
    con.close()

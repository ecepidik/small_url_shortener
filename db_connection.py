import sqlite3


def connect_db():
    # Use a file-backed SQLite DB and allow access across threads used by the dev server
    conn = sqlite3.connect('urls.db', check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS CustomUrls (
            id INTEGER PRIMARY KEY,
            original_url TEXT NOT NULL,
            shortened_url TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn

def insert_url():
    return '''
    INSERT INTO CustomUrls (original_url, shortened_url)
    VALUES (?, ?);
    '''

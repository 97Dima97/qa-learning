import sqlite3

class CommentsDbClient:
    def __init__(self, db_path: str):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS comments (
        id INTEGER PRIMARY KEY,
        post_id INTEGER,
        name TEXT,
        email TEXT,
        body TEXT
        )""")
        self.cursor.execute("DELETE FROM comments")
        self.conn.commit()
    def save_comment(self, post_id: int, name: str, email: str, body: str):
        self.cursor.execute("INSERT INTO comments (post_id, name, email, body ) VALUES (?,?,?,?)", (post_id, name, email, body))    
        self.conn.commit()
    def get_comment_by_email(self, email: str):
        self.cursor.execute("SELECT post_id, name, email, body FROM comments WHERE email = ?",(email,))
        return self.cursor.fetchone()
    def close(self):
        self.conn.close()
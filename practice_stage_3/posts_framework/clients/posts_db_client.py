
import sqlite3

class PostsDbClient:
    def __init__(self, db_path: str):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY, user_id INTEGER, title TEXT, body TEXT)")
        self.cursor.execute("DELETE FROM posts")
        self.conn.commit()

    def save_post(self, user_id: int, title: str, body: str):
        self.cursor.execute("INSERT INTO posts (user_id, title, body ) VALUES (?,?,?)", (user_id, title, body))
        self.conn.commit()

    def get_post_by_title(self, title: str):
        self.cursor.execute('SELECT user_id, title, body FROM posts WHERE title = ?',(title,))
        return self.cursor.fetchone()

    def close(self):
       self.conn.close()    

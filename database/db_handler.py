import os
import sqlite3

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class DATABASE:
    def __init__(self):
        self.conn = sqlite3.connect("DB.db")
        self.conn.row_factory = sqlite3.Row

    def execute_query(self, query, params=None):
        cursor = self.conn.cursor()
        cursor.execute(query, params or ())

        self.commit()
        return cursor
    
    def fetch_all(self, query, params=None):
        cursor = self.conn.cursor()
        cursor.execute(query, params or ())

        return cursor.fetchall()
    
    def fetch_one(self, query, params=None):
        cursor = self.conn.cursor()
        cursor.execute(query, params or ())

        return cursor.fetchone()

    def commit(self):
        self.conn.commit()

    def close(self):
        self.conn.close()









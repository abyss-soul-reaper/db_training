import os
import sqlite3

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class DATABASE:
    def __init__(self):
        self.conn = self._get_connection()
        self.conn.row_factory = sqlite3.Row

    def _get_connection(self):
        conn = sqlite3.connect("DB.db")
        conn.execute("PRAGMA foreign_keys = ON")
        return conn
    
    def execute_query(self, query, params=None):
        checked_params = self.check_params(params)

        cursor = self.conn.cursor()
        cursor.execute(query, checked_params or ())

        self.commit()
        return cursor
    
    def fetch_all(self, query, params=None):
        checked_params = self.check_params(params)

        cursor = self.conn.cursor()
        cursor.execute(query, checked_params or ())

        return cursor.fetchall()
    
    def fetch_one(self, query, params=None):
        checked_params = self.check_params(params)

        cursor = self.conn.cursor()
        cursor.execute(query, checked_params or ())

        return cursor.fetchone()

    def commit(self):
        self.conn.commit()

    def close(self):
        self.conn.close()


    @staticmethod
    def check_params(params):
        if params and not isinstance(params, (tuple, list)):
            params = (params,)

        return params


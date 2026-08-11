import sqlite3

class DatabaseManager:
    def __init__(self, db_name="analiz_gecmisi.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analizler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                original_text TEXT,
                masked_text TEXT,
                ai_result TEXT,
                tarih TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()

    def add_record(self, original_text, masked_text, ai_result):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO analizler (original_text, masked_text, ai_result) VALUES (?, ?, ?)",
            (original_text, masked_text, ai_result)
        )
        self.conn.commit()
        return cursor.lastrowid  # Eklenen kaydın ID'sini döndürür

    def get_all_records(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM analizler ORDER BY id DESC")
        return cursor.fetchall()

    def get_record_by_id(self, record_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM analizler WHERE id=?", (record_id,))
        return cursor.fetchone()
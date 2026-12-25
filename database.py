import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name="library.db"):
        self.db_name = db_name
        self.create_tables()

    def _connect(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        with self._connect() as conn:
            cursor = conn.cursor()
            # ১. বইয়ের টেবিল
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    book_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    total_copies INTEGER NOT NULL,
                    available_copies INTEGER NOT NULL
                )
            """)
            # ২. সদস্যদের (Members) টেবিল
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS members (
                    member_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL
                )
            """)
            # ৩. লেনদেনের (Transactions) টেবিল
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    trans_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    member_id TEXT NOT NULL,
                    book_id TEXT NOT NULL,
                    borrow_date TEXT NOT NULL,
                    return_date TEXT,
                    FOREIGN KEY (member_id) REFERENCES members(member_id),
                    FOREIGN KEY (book_id) REFERENCES books(book_id)
                )
            """)

    # --- Book Methods ---
    def insert_book(self, book):
        try:
            with self._connect() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO books (book_id, title, author, total_copies, available_copies)
                    VALUES (?, ?, ?, ?, ?)
                """, (book.book_id, book.title, book.author, book.total_copies, book.available_copies))
                return True
        except sqlite3.IntegrityError:
            return False

    def fetch_all_books(self):
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT book_id, title, author, total_copies, available_copies FROM books")
            return cursor.fetchall()

    def get_book_by_id(self, book_id):
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM books WHERE book_id = ?", (book_id,))
            return cursor.fetchone()

    def update_available_copies(self, book_id, new_copies):
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE books SET available_copies = ? WHERE book_id = ?", (new_copies, book_id))

    # --- Member Methods ---
    def insert_member(self, member):
        try:
            with self._connect() as conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO members (member_id, name, phone) VALUES (?, ?, ?)",
                               (member.member_id, member.name, member.phone))
                return True
        except sqlite3.IntegrityError:
            return False

    def get_member_by_id(self, member_id):
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM members WHERE member_id = ?", (member_id,))
            return cursor.fetchone()

    def fetch_all_members(self):
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM members")
            return cursor.fetchall()

    # --- Transaction Methods ---
    def record_borrow(self, member_id, book_id):
        today = datetime.now().strftime("%Y-%m-%d %H:%M")
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO transactions (member_id, book_id, borrow_date, return_date)
                VALUES (?, ?, ?, NULL)
            """, (member_id, book_id, today))

    def get_active_transaction(self, member_id, book_id):
        # সদস্য বইটি ধার নিয়েছে কি না এবং এখনো ফেরত দেয়নি (return_date IS NULL) তা চেক করবে
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT trans_id FROM transactions 
                WHERE member_id = ? AND book_id = ? AND return_date IS NULL
            """, (member_id, book_id))
            return cursor.fetchone()

    def record_return(self, trans_id):
        today = datetime.now().strftime("%Y-%m-%d %H:%M")
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE transactions SET return_date = ? WHERE trans_id = ?", (today, trans_id))

    def fetch_transactions(self):
        # SQL JOIN ব্যবহার করে সদস্যের নাম এবং বইয়ের নাম একসাথে আনা হচ্ছে
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT t.trans_id, m.name, b.title, t.borrow_date, t.return_date
                FROM transactions t
                JOIN members m ON t.member_id = m.member_id
                JOIN books b ON t.book_id = b.book_id
                ORDER BY t.trans_id DESC
            """)
            return cursor.fetchall()

from book import Book
from member import Member
from database import DatabaseManager
from logger_config import setup_logger

logger = setup_logger()

class Library:
    def __init__(self):
        self.db = DatabaseManager()
        logger.info("লাইব্রেরি সিস্টেম চালু হয়েছে।")

    def add_book(self, book):
        if self.db.insert_book(book):
            print(f"'{book.title}' বইটি যোগ করা হয়েছে।")
            logger.info(f"নতুন বই যোগ হয়েছে: ID={book.book_id}, Title='{book.title}'")
        else:
            print(f"এরর: '{book.book_id}' আইডির বই ইতিমধ্যেই আছে!")
            logger.warning(f"ডুপ্লিকেট বই যোগ করার চেষ্টা: ID={book.book_id}")

    def display_books(self):
        rows = self.db.fetch_all_books()
        if not rows:
            print("লাইব্রেরিতে কোনো বই নেই।")
            return
        for row in rows:
            book = Book(row[0], row[1], row[2], row[3])
            book.available_copies = row[4]
            print(book)

    def add_member(self, member):
        if self.db.insert_member(member):
            print(f"সদস্য '{member.name}' সফলভাবে নিবন্ধিত হয়েছেন।")
            logger.info(f"নতুন সদস্য নিবন্ধিত: ID={member.member_id}, Name='{member.name}'")
        else:
            print(f"এরর: '{member.member_id}' আইডির সদস্য ইতিমধ্যেই আছেন!")
            logger.warning(f"ডুপ্লিকেট সদস্য যোগ করার চেষ্টা: ID={member.member_id}")

    def display_members(self):
        rows = self.db.fetch_all_members()
        if not rows:
            print("কোনো নিবন্ধিত সদস্য নেই।")
            return
        for row in rows:
            print(Member(row[0], row[1], row[2]))

    def borrow_book(self, member_id, book_id):
        member = self.db.get_member_by_id(member_id)
        if not member:
            print("ভুল মেম্বার আইডি! আগে সদস্য হিসেবে নিবন্ধন করুন।")
            logger.warning(f"ভুল মেম্বার আইডি দিয়ে বই ধারের চেষ্টা: MemberID={member_id}")
            return

        book = self.db.get_book_by_id(book_id)
        if not book:
            print("এই আইডির কোনো বই পাওয়া যায়নি।")
            logger.warning(f"ভুল বুক আইডি দিয়ে ধারের চেষ্টা: BookID={book_id}")
            return

        if self.db.get_active_transaction(member_id, book_id):
            print("আপনি ইতিমধ্যেই এই বইটি ধার নিয়েছেন এবং এখনো ফেরত দেননি!")
            return

        title, available_copies = book[1], book[4]
        if available_copies > 0:
            self.db.update_available_copies(book_id, available_copies - 1)
            self.db.record_borrow(member_id, book_id)
            print(f"'{member[1]}' কে '{title}' বইটি ধার দেওয়া হয়েছে।")
            logger.info(f"বই ধার দেওয়া হয়েছে: BookID={book_id} -> MemberID={member_id}")
        else:
            print("দুঃখিত, এই বইটির কোনো কপি এখন উপলব্ধ নেই।")
            logger.warning(f"স্টক না থাকায় বই ধার দেওয়া যায়নি: BookID={book_id}")

    def return_book(self, member_id, book_id):
        active_trans = self.db.get_active_transaction(member_id, book_id)
        if not active_trans:
            print("এই সদস্যের নামে এই বইটির কোনো চলমান ধারের রেকর্ড পাওয়া যায়নি!")
            return

        book = self.db.get_book_by_id(book_id)
        title, available_copies = book[1], book[4]
        
        self.db.update_available_copies(book_id, available_copies + 1)
        self.db.record_return(active_trans[0])
        print(f"'{title}' বইটি সফলভাবে ফেরত নেওয়া হয়েছে।")
        logger.info(f"বই ফেরত নেওয়া হয়েছে: BookID={book_id} <- MemberID={member_id}")

    def display_transactions(self):
        rows = self.db.fetch_transactions()
        if not rows:
            print("এখনো কোনো লেনদেন (Transaction) হয়নি।")
            return
        print("\n--- লেনদেনের ইতিহাস ---")
        for row in rows:
            status = f"ফেরত: {row[4]}" if row[4] else "এখনো ফেরত দেওয়া হয়নি (Borrowed)"
            print(f"ID: {row[0]} | সদস্য: {row[1]} | বই: {row[2]} | তারিখ: {row[3]} | অবস্থা: {status}")

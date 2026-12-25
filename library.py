from book import Book

class Library:
    def __init__(self):
        self.books = []     # আপাতত লিস্টে রাখছি, পরে ফাইল বা SQLite-এ সেভ করবেন

    def add_book(self, book):
        self.books.append(book)
        print(f"'{book.title}' লাইব্রেরিতে যোগ করা হয়েছে।")

    def display_book(self):
        if not self.books:
            print("লাইব্রেরিতে কোনো বই নেই।")
            return
        for book in self.books:
            print(book)

    def borrow_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available_copies > 0:
                    book.available_copies -= 1
                    print(f"আপনি '{book.title}' বইটি ধার নিয়েছেন।")
                else:
                    print("দুঃখিত, এই বইটির কোনো কপি এখন উপলব্ধ নেই।")
                    return
        print("এই আইডির কোনো বই পাওয়া যায়নি।")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available_copies < book.total_copies:
                    book.available_copies += 1
                    print(f"'{book.title}' বইটি সফলভাবে ফেরত নেওয়া হয়েছে।")
                    return
                else:
                    print("এই বইয়ের সব কপি ইতিমধ্যেই লাইব্রেরিতে আছে।")

        print("ভুল বুক আইডি!")


        



        
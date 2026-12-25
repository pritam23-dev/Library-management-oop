class Book:
    def __init__(self, book_id, title, author, total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def __str__(self):
        return f"[{self.book_id}] {self.title} - {self.author} (Available: {self.available_copies}/{self.total_copies})"
    
   
from book import Book
from library import Library

def main():
    my_library = Library()

    while True:
        print("\n--- লাইব্রেরি ম্যানেজমেন্ট সিস্টেম ---")
        print("১. নতুন বই যোগ করুন")
        print("২. সব বই দেখুন")
        print("৩. বই ধার নিন")
        print("৪. বই ফেরত দিন")
        print("৫. বের হয়ে যান")

        choice = input("আপনার পছন্দ লিখুন (১-৫): ")

        if choice == '1':
            b_id = input("বইয়ের আইডি: ")
            title = input("বইয়ের নাম: ")
            author = input("লেখকের নাম: ")
            try:
                copies = int(input("কতটি কপি: "))
                new_book = Book(b_id, title, author, copies)
                my_library.add_book(new_book)
            except ValueError:
                print("দয়া করে কপির সংখ্যায় সঠিক নম্বর দিন।")

        elif choice == '2':
            my_library.display_book()

        elif choice == '3':
            b_id = input("যে বইটি ধার নিতে চান তার আইডি দিন: ")
            my_library.borrow_book(b_id)

        elif choice == '4':
            b_id = input("যে বইটি ফেরত দিতে চান তার আইডি দিন: ")
            my_library.return_book(b_id)

        elif choice == '5':
            print("ধন্যবাদ! প্রোগ্রাম বন্ধ হচ্ছে।")
            break

        else:
            print("ভুল অপশন! আবার চেষ্টা করুন।")
            

if __name__ == "__main__":
    main()
        
        




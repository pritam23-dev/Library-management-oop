from book import Book
from member import Member
from library import Library

def main():
    my_library = Library()

    while True:
        print("\n=== লাইব্রেরি ম্যানেজমেন্ট সিস্টেম ===")
        print("১. নতুন বই যোগ করুন")
        print("২. সব বই দেখুন")
        print("৩. নতুন সদস্য (Member) যোগ করুন")
        print("৪. সব সদস্য দেখুন")
        print("৫. বই ধার দিন")
        print("৬. বই ফেরত নিন")
        print("৭. লেনদেনের ইতিহাস (Transactions) দেখুন")
        print("৮. বের হয়ে যান")

        choice = input("আপনার পছন্দ লিখুন (১-৮): ")

        if choice == '1':
            b_id = input("বইয়ের আইডি: ")
            title = input("বইয়ের নাম: ")
            author = input("লেখকের নাম: ")
            try:
                copies = int(input("কতটি কপি: "))
                my_library.add_book(Book(b_id, title, author, copies))
            except ValueError:
                print("দয়া করে কপির সংখ্যায় সঠিক নম্বর দিন।")

        elif choice == '2':
            my_library.display_books()

        elif choice == '3':
            m_id = input("সদস্যের আইডি: ")
            name = input("সদস্যের নাম: ")
            phone = input("ফোন নম্বর: ")
            my_library.add_member(Member(m_id, name, phone))

        elif choice == '4':
            my_library.display_members()

        elif choice == '5':
            m_id = input("সদস্যের আইডি দিন: ")
            b_id = input("বইয়ের আইডি দিন: ")
            my_library.borrow_book(m_id, b_id)

        elif choice == '6':
            m_id = input("সদস্যের আইডি দিন: ")
            b_id = input("বইয়ের আইডি দিন: ")
            my_library.return_book(m_id, b_id)

        elif choice == '7':
            my_library.display_transactions()

        elif choice == '8':
            print("ধন্যবাদ! প্রোগ্রাম বন্ধ হচ্ছে।")
            break
        else:
            print("ভুল অপশন! আবার চেষ্টা করুন।")

if __name__ == "__main__":
    main()

from datetime import date

from library import Library

if __name__ == "__main__":
    lib = Library()
    lib.add_book("111", "Clean Code", "Robert Martin", copies=2)
    lib.add_book("222", "Python Crash Course", "Eric Matthes")
    lib.register_member(1, "Julia")

    due = lib.borrow_book(1, "111", date(2026, 12, 1))
    print("Due date:", due)
    print("Search 'python':", lib.search("python"))
    print("Fine:", lib.return_book(1, "111", date(2026, 12, 20)))
    print("debug: remove me")

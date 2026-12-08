from datetime import date

from library import Library


def test_add_book_stores_title_and_copies():
    lib = Library()
    lib.add_book("111", "Clean Code", "Robert Martin", copies=2)
    assert lib.books["111"]["title"] == "Clean Code"
    assert lib.books["111"]["copies"] == 2


def test_register_member_stores_name():
    lib = Library()
    lib.register_member(1, "Julia")
    assert lib.members[1]["name"] == "Julia"


def test_borrow_book_returns_due_date_14_days_later():
    lib = Library()
    lib.add_book("111", "Clean Code", "Robert Martin")
    lib.register_member(1, "Julia")
    due = lib.borrow_book(1, "111", date(2026, 12, 1))
    assert due == date(2026, 12, 15)



def test_search_empty_library_returns_empty_list():
    lib = Library()
    assert lib.search("python") == []


def test_search_with_one_book_finds_it():
    lib = Library()
    lib.add_book("111", "Clean Code", "Robert Martin")
    assert lib.search("clean") == ["111"]


def test_search_with_three_books_returns_only_matches():
    lib = Library()
    lib.add_book("1", "Python Basics", "Ali")
    lib.add_book("2", "Clean Code", "Robert Martin")
    lib.add_book("3", "Advanced Python", "Sara")
    assert lib.search("python") == ["1", "3"]
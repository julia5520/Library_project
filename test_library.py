from datetime import date
import pytest
from library import FINE_PER_DAY, Library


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



@pytest.fixture
def library():
    """A fresh library with 2 books and 1 member for each test."""
    lib = Library()
    lib.add_book("111", "Clean Code", "Robert Martin", copies=2)
    lib.add_book("222", "Python Crash Course", "Eric Matthes")
    lib.register_member(1, "Julia")
    return lib


# Requirement: borrowing a book reduces available copies by one
def test_borrow_book_decreases_copies(library):
    library.borrow_book(1, "111", date(2026, 12, 1))
    assert library.books["111"]["copies"] == 1


# Requirement: returning a book makes the copy available again
def test_return_book_restores_copy(library):
    library.borrow_book(1, "111", date(2026, 12, 1))
    library.return_book(1, "111", date(2026, 12, 5))
    assert library.books["111"]["copies"] == 2


# Requirement: fine = late days x FINE_PER_DAY, and never negative
# (borrowed on Dec 1, so the due date is Dec 15)
@pytest.mark.parametrize("return_date, late_days", [
    (date(2026, 12, 10), 0),   # returned early
    (date(2026, 12, 15), 0),   # returned exactly on the due date
    (date(2026, 12, 16), 1),   # one day late
    (date(2026, 12, 20), 5),   # five days late
])
def test_return_book_fine_depends_on_days_late(library, return_date, late_days):
    library.borrow_book(1, "111", date(2026, 12, 1))
    fine = library.return_book(1, "111", return_date)
    assert fine == late_days * FINE_PER_DAY



# Requirement: a book title must contain at least one non-space character
@pytest.mark.parametrize("bad_title", ["", "   "])
def test_add_book_rejects_blank_title(library, bad_title):
    with pytest.raises(ValueError, match="cannot be empty"):
        library.add_book("333", bad_title, "Someone")


# Requirement: number of copies must be positive
@pytest.mark.parametrize("bad_copies", [0, -1, -5])
def test_add_book_rejects_non_positive_copies(library, bad_copies):
    with pytest.raises(ValueError, match="must be positive"):
        library.add_book("333", "New Book", "Someone", copies=bad_copies)


# Requirement: a member cannot borrow the same book twice
def test_borrow_same_book_twice_is_rejected(library):
    library.borrow_book(1, "111", date(2026, 12, 1))
    with pytest.raises(ValueError, match="already borrowed"):
        library.borrow_book(1, "111", date(2026, 12, 2))


# Requirement: only registered members can borrow
def test_borrow_with_unknown_member_is_rejected(library):
    with pytest.raises(ValueError, match="Unknown member"):
        library.borrow_book(99, "111", date(2026, 12, 1))


# Requirement: a member can hold at most 3 books at the same time
def test_borrow_limit_is_enforced(library):
    library.add_book("333", "Book 3", "Author A")
    library.add_book("444", "Book 4", "Author B")
    for isbn in ["111", "222", "333"]:
        library.borrow_book(1, isbn, date(2026, 12, 1))
    with pytest.raises(ValueError, match="limit"):
        library.borrow_book(1, "444", date(2026, 12, 1))


# Requirement: a loan can be renewed once, extending it by 7 days
def test_renew_book_only_once(library):
    library.borrow_book(1, "111", date(2026, 12, 1))
    new_due = library.renew_book(1, "111")
    assert new_due == date(2026, 12, 22)
    with pytest.raises(ValueError, match="already renewed"):
        library.renew_book(1, "111")



# Requirement: removing a book that is not in the catalog returns False
# and leaves the catalog unchanged (regression test for the remove_book defect)
def test_remove_missing_book_returns_false(library):
    result = library.remove_book("999")
    assert result is False
    assert list(library.books) == ["111", "222"]


# Requirement: removing an existing book returns True and removes it
def test_remove_existing_book_returns_true_and_removes_it(library):
    result = library.remove_book("111")
    assert result is True
    assert "111" not in library.books   
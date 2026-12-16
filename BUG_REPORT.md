# Bug Report

**Title:** Removing a missing book reports success

## Environment
- Python version: 3.14.3
- Commit / version: "Add remove_book (contains a known defect)"
- Operating system: Windows

## Steps to reproduce
1. Create a library containing books "111" and "222".
2. Call `remove_book("999")`, a book that is not in the catalog.

## Expected result
The function returns `False` and the catalog stays unchanged.

## Actual result
The function returns `True` even though nothing was removed.

## Evidence
Failing test before the fix:

    FAILED test_library.py::test_remove_missing_book_returns_false - assert True is False
    1 failed, 22 passed

After the fix: all tests pass (23 passed).

## Severity / impact
A caller could tell the user that a book was removed when it was not,
which hides mistakes such as a wrong ISBN.

## Fix
`remove_book` now returns `False` when the ISBN is not in the catalog.
Regression tests: `test_remove_missing_book_returns_false` and
`test_remove_existing_book_returns_true_and_removes_it`.
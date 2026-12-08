# LibraryHub - Maintenance Requests

## 1. Corrective (fixing an existing fault)
- **Change requested:** Fix 3 bugs: a member can borrow the same book twice, early return gives a negative fine, and add_book accepts an empty title or negative copies.
- **Risk:** Fixing the fine calculation might break the normal late-return fine, which was working correctly before.
- **How to verify:** Write tests for early return, on-time return, and late return, then run all tests to make sure nothing else broke.

## 2. Adaptive (adjusting to a changed environment)
- **Change requested:** Stop passing `today` manually to borrow_book and return_book. Use the system date by default (date.today()), but still allow passing a date.
- **Risk:** Tests that depend on the current date become unpredictable, and existing code that passes `today` could break if the parameter changes.
- **How to verify:** Keep `today` as an optional parameter, then run the existing tests with fixed dates and add a test that uses the default date.

## 3. Perfective (improving or adding a feature)
- **Change requested:** Add a `renew_book` method that lets a member extend a loan by 7 days, only once per book.
- **Risk:** The new method could break existing borrow and return logic, and a member might renew the same book more than once if the rule is not enforced.
- **How to verify:** Write tests for a first renewal (accepted), a second renewal (rejected), and renewing a book that was not borrowed (rejected).

## 4. Preventive (reducing future maintenance risk)
- **Change requested:** Move the repeated member and book existence checks into one helper function, and add tests before refactoring.
- **Risk:** The refactoring could change an error message or behavior that other code depends on.
- **How to verify:** Run the full test suite before and after the refactoring and confirm the results are identical.

## Difference between Corrective and Preventive
Corrective maintenance fixes a fault that already exists and users have noticed. Preventive maintenance changes the code before any fault happens, to make future changes safer.
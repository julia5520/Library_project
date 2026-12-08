# Session 2 Notes

Staging (git add) is choosing which changes will go into the next commit, but nothing is saved in history yet.
Committing (git commit) takes the staged changes and saves them as a permanent, labeled snapshot in the project history.


# Session 3 Notes

## Commits
1. **Reject borrowing the same book twice** - Added a check in borrow_book so a member cannot borrow a book they already have. This fixes a bug where one member could take multiple copies of the same title.
2. **Fix negative fine on early return** - Used max(0, ...) when calculating late days, so returning a book early gives a fine of 0 instead of a negative number.
3. **Validate book title and copies in add_book** - Added checks that reject an empty title and a copies value of zero or less, so invalid books are never stored.

## Undo commands used
- `git restore main.py` discarded an unwanted edit that was not committed yet.
- `git revert HEAD` created a new commit that undid the "Add debug print" commit without deleting history.


# Session 4 Notes

## Branch diagram
```
*   Resolve fine per day merge conflict (use 4)   <- main
|\
| * Set fine per day to 5                         <- fix/fine-b
* | Set fine per day to 3                         <- fix/fine-a
|/
* Fix add_book indentation
* Add renew_book method
```

## Commands used
```
git switch -c feature/renew-book
git add library.py
git commit -m "Add renew_book method"
git switch main
git merge feature/renew-book        # fast-forward
git branch -d feature/renew-book

git switch -c fix/fine-a            # changed FINE_PER_DAY to 3, committed
git switch main
git switch -c fix/fine-b            # changed FINE_PER_DAY to 5, committed
git switch main
git merge fix/fine-a                # fast-forward
git merge fix/fine-b                # CONFLICT in library.py
git add library.py
git commit -m "Resolve fine per day merge conflict (use 4)"
```

## How I resolved the conflict
Both branches changed the same line, FINE_PER_DAY, to different values (3 and 5), so Git could not choose automatically. I removed the conflict markers and chose 4 as a compromise, then ran the program to check it still worked (the fine for 5 late days became 20).

## Why test after resolving a conflict
Git only checks that the text merges, not that the code still behaves correctly. A resolved file can still have a syntax error or wrong logic, for example if a conflict marker is left behind or the chosen value breaks other behavior. Running tests confirms that the merged result works before it is committed.


# Session 6 Notes

## Why each test case was chosen
- **Fine calculation (parametrized, 4 cases):** Early return (Dec 10) and return exactly on the due date (Dec 15) are boundary cases that must give a fine of 0. One day late (Dec 16) is the first case where a fine appears. Five days late (Dec 20) is an ordinary late return. Together they cover the bug we fixed (negative fine) and the boundary where lateness starts.
- **Blank title (parametrized, "" and spaces only):** An empty string and a spaces-only string are the two typical ways a title can be "empty", and both must be rejected.
- **Non-positive copies (parametrized, 0, -1, -5):** Zero is the boundary, and negative values are the invalid inputs that used to be accepted.
- **Borrow the same book twice:** Verifies the bug fix from the first commit.
- **Borrow limit:** Checks the rule that a member can hold at most 3 books by borrowing 3 and expecting the 4th to fail.
- **Unknown member:** Checks that invalid input is rejected with a clear error.
- **Renew only once:** Checks the new feature, both the normal case (7 extra days) and the rejected second renewal.
- **Borrow decreases copies / return restores copy:** Check that the stock stays consistent.
- **Search with empty, one and three books:** Covers an empty collection, a single item, and several items where only some match.
- **Fixture `library`:** Creates a fresh library with 2 books and 1 member for every test, so tests stay independent and the setup is not repeated.

## Behaviors still untested
- Borrowing a book that does not exist, or one with no copies left.
- Returning a book that the member did not borrow, or using an unknown member when returning.
- Registering the same member id twice.
- Adding a book with an ISBN that already exists (copies should increase).
- Search by author name and case-insensitive search.
- Renewing a book that was not borrowed, and renewal being cleared after the book is returned.
- Some product decisions are still undefined, such as whether two members may share the same name.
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
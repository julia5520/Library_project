"""LibraryHub - a small library management system (starter version v1.0)."""

LOAN_DAYS = 14      # how long a book can be kept
MAX_BOOKS = 3       # max books per member at the same time
FINE_PER_DAY = 4    # fine (EGP) for each late day


class Library:
    def __init__(self):
        # isbn -> {"title": str, "author": str, "copies": int}
        self.books = {}
        # member_id -> {"name": str, "borrowed": {isbn: due_date}}
        self.members = {}
        self.renewed = set()

    # ---------- books ----------
    def add_book(self, isbn, title, author, copies=1):
         if not title.strip():
            raise ValueError("Book title cannot be empty")
         if copies <= 0:
            raise ValueError("Copies must be positive")
         if isbn in self.books:
            self.books[isbn]["copies"] += copies
         else:
            self.books[isbn] = {"title": title, "author": author, "copies": copies}

    def remove_book(self, isbn):
        if isbn not in self.books:
            return True  # BUG: says success when nothing was removed
        del self.books[isbn]
        return True
    
    def search(self, query):
        """Return list of ISBNs whose title or author contains the query."""
        query = query.lower()
        return [
            isbn
            for isbn, b in self.books.items()
            if query in b["title"].lower() or query in b["author"].lower()
        ]

    # ---------- members ----------
    def register_member(self, member_id, name):
        if member_id in self.members:
            raise ValueError("Member already exists")
        self.members[member_id] = {"name": name, "borrowed": {}}

    # ---------- borrowing ----------
    def borrow_book(self, member_id, isbn, today):
        """Lend a book. Returns the due date."""
        if member_id not in self.members:
            raise ValueError("Unknown member")
        if isbn not in self.books:
            raise ValueError("Unknown book")
        member = self.members[member_id]
        book = self.books[isbn]
        if book["copies"] <= 0:
            raise ValueError("No copies available")
        if len(member["borrowed"]) >= MAX_BOOKS:
            raise ValueError("Borrow limit reached")
        if isbn in member["borrowed"]:
            raise ValueError("Member already borrowed this book")

        from datetime import timedelta
        due = today + timedelta(days=LOAN_DAYS)
        member["borrowed"][isbn] = due
        book["copies"] -= 1
        return due
    
    def renew_book(self, member_id, isbn):
        """Extend a loan by 7 days (only once per book). Returns new due date."""
        if member_id not in self.members:
            raise ValueError("Unknown member")
        member = self.members[member_id]
        if isbn not in member["borrowed"]:
            raise ValueError("This member did not borrow this book")
        if (member_id, isbn) in self.renewed:
            raise ValueError("Book already renewed")

        from datetime import timedelta
        member["borrowed"][isbn] += timedelta(days=7)
        self.renewed.add((member_id, isbn))
        return member["borrowed"][isbn]
    
    def return_book(self, member_id, isbn, today):
        """Take a book back. Returns the fine (0 if on time)."""
        if member_id not in self.members:
            raise ValueError("Unknown member")
        member = self.members[member_id]
        if isbn not in member["borrowed"]:
            raise ValueError("This member did not borrow this book")

        due = member["borrowed"].pop(isbn)
        self.renewed.discard((member_id, isbn))
        self.books[isbn]["copies"] += 1
        days_late = max(0, (today - due).days)
        return days_late * FINE_PER_DAY

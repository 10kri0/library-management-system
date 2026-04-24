import sqlite3
import random
from datetime import datetime, timedelta

db_path = '/home/krishpatel/Documents/jayesh/backend/db.sqlite3'

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

random.seed()

# Categories
categories = ['Fiction', 'Science', 'History', 'Technology', 'Biography', 'Mystery', 'Philosophy']

# Sample Book Data
books_data = [
    ('The Great Gatsby', 'F. Scott Fitzgerald', 'Fiction', 5, '9780743273565'),
    ('A Brief History of Time', 'Stephen Hawking', 'Science', 3, '9780553380163'),
    ('Sapiens', 'Yuval Noah Harari', 'History', 10, '9780062316097'),
    ('Clean Code', 'Robert C. Martin', 'Technology', 4, '9780132350884'),
    ('The Hobbit', 'J.R.R. Tolkien', 'Fiction', 7, '9780547928227'),
    ('The Art of War', 'Sun Tzu', 'Philosophy', 12, '9781590302255'),
    ('Steve Jobs', 'Walter Isaacson', 'Biography', 2, '9781451648539'),
    ('Sherlock Holmes', 'Arthur Conan Doyle', 'Mystery', 8, '9780553212419'),
]

# Ensure there are books to attach issue records to.
cursor.execute("SELECT COUNT(*) FROM library_book")
book_count = cursor.fetchone()[0]

if book_count == 0:
    print("Inserting 50 books...")
    for i in range(50):
        if i < len(books_data):
            title, author, category, qty, isbn = books_data[i]
        else:
            title = f"Book Title {i+1}"
            author = f"Author {random.randint(1, 20)}"
            category = random.choice(categories)
            qty = random.randint(1, 15)
            isbn = f"ISBN-{random.randint(100000, 999999)}"

        cursor.execute("""
            INSERT INTO library_book (title, author, category, quantity, isbn)
            VALUES (?, ?, ?, ?, ?)
        """, (title, author, category, qty, isbn))

    conn.commit()

# Remove all existing issue records.
print("Clearing existing issue records...")
cursor.execute("DELETE FROM library_issuerecord")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='library_issuerecord'")

# Get book IDs
cursor.execute("SELECT id FROM library_book")
book_ids = [row[0] for row in cursor.fetchall()]

if not book_ids:
    raise RuntimeError("No books available to attach issue records.")

# Generate 500 issue records
print("Inserting 500 issue records...")
students = [
    'Alice Smith', 'Bob Johnson', 'Charlie Brown', 'David Wilson', 'Eve Davis',
    'Frank Miller', 'Grace Lee', 'Hannah Moore', 'Ian Clark', 'Jane Taylor',
    'Kevin White', 'Laura Hall', 'Mason Young', 'Nina King', 'Oscar Wright'
]

now = datetime.now().date()

for i in range(500):
    student = random.choice(students)
    book_id = random.choice(book_ids)
    
    # Random dates
    issue_date = now - timedelta(days=random.randint(1, 30))
    due_date = issue_date + timedelta(days=14)
    issue_date_value = issue_date.isoformat()
    due_date_value = due_date.isoformat()
    
    # 60% chance of being returned
    is_returned = random.random() < 0.6
    
    if is_returned:
        return_date = issue_date + timedelta(days=random.randint(1, 20))
        return_date_value = return_date.isoformat()
        status = 'Returned'
        # Calculate fine
        fine = 0
        if return_date > due_date:
            fine = (return_date - due_date).days * 5
    else:
        return_date_value = None
        status = 'Issued'
        fine = 0
        if now > due_date:
            fine = (now - due_date).days * 5 # Note: This will be calculated in view usually, but we store it if we want.

    cursor.execute("""
        INSERT INTO library_issuerecord (student_name, book_id, issue_date, due_date, return_date, fine, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (student, book_id, issue_date_value, due_date_value, return_date_value, fine, status))

conn.commit()
conn.close()
print("Done!")

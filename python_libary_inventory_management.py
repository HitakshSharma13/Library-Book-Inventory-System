import sqlite3

# Create table
def create_table():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            available INTEGER DEFAULT 1
        )
    ''')
    conn.commit()
    conn.close()

# Add book
def add_book(title, author):
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO books (title, author) VALUES (?, ?)', (title, author))
    conn.commit()
    conn.close()
    print("Book added!")

# View books
def view_books():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM books')
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print("ID | Title | Author | Available")
        for row in rows:
            avail = "Yes" if row[3] else "No"
            print(f"{row[0]} | {row[1]} | {row[2]} | {avail}")
    else:
        print("No books in inventory.")

# Borrow book
def borrow_book(book_id):
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE books SET available = 0 WHERE id = ? AND available = 1', (book_id,))
    if cursor.rowcount > 0:
        print("Book borrowed!")
    else:
        print("Book not available or not found.")
    conn.commit()
    conn.close()

# Return book
def return_book(book_id):
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE books SET available = 1 WHERE id = ? AND available = 0', (book_id,))
    if cursor.rowcount > 0:
        print("Book returned!")
    else:
        print("Book was not borrowed or not found.")
    conn.commit()
    conn.close()

# Delete book
def delete_book(book_id):
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
    conn.commit()
    conn.close()
    print("Book deleted!")

# Main menu
def main():
    create_table()
    while True:
        print("\nLibrary Inventory System")
        print("1. Add Book")
        print("2. View Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Exit")
        choice = input("Choose: ")
        
        if choice == '1':
            title = input("Title: ")
            author = input("Author: ")
            add_book(title, author)
        elif choice == '2':
            view_books()
        elif choice == '3':
            book_id = int(input("Book ID: "))
            borrow_book(book_id)
        elif choice == '4':
            book_id = int(input("Book ID: "))
            return_book(book_id)
        elif choice == '5':
            book_id = int(input("Book ID: "))
            delete_book(book_id)
        elif choice == '6':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
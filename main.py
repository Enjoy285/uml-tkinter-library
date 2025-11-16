import tkinter as tk
from tkinter import messagebox


# ------------------------------
# Model classes (from UML)
# ------------------------------
class Book:
    def __init__(self, title, author, year, isbn):
        self.title = title
        self.author = author
        self.year = year
        self.isbn = isbn

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year}) [ISBN: {self.isbn}]"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, title):
        self.books = [b for b in self.books if b.title != title]

    def search(self, keyword):
        return [b for b in self.books if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower()]

    def get_all(self):
        return self.books


# ------------------------------
# GUI (Tkinter)
# ------------------------------
class LibraryApp:
    def __init__(self, root):
        self.library = Library()
        self.root = root
        self.root.title("Library Management System")

        # --- Entry Fields ---
        tk.Label(root, text="Title").grid(row=0, column=0)
        tk.Label(root, text="Author").grid(row=1, column=0)
        tk.Label(root, text="Year").grid(row=2, column=0)
        tk.Label(root, text="ISBN").grid(row=3, column=0)

        self.title_text = tk.StringVar()
        self.author_text = tk.StringVar()
        self.year_text = tk.StringVar()
        self.isbn_text = tk.StringVar()

        self.entry_title = tk.Entry(root, textvariable=self.title_text)
        self.entry_title.grid(row=0, column=1)
        self.entry_author = tk.Entry(root, textvariable=self.author_text)
        self.entry_author.grid(row=1, column=1)
        self.entry_year = tk.Entry(root, textvariable=self.year_text)
        self.entry_year.grid(row=2, column=1)
        self.entry_isbn = tk.Entry(root, textvariable=self.isbn_text)
        self.entry_isbn.grid(row=3, column=1)

        # --- Buttons ---
        tk.Button(root, text="Add Book", width=12, command=self.add_book).grid(row=4, column=0)
        tk.Button(root, text="View All", width=12, command=self.view_all).grid(row=4, column=1)
        tk.Button(root, text="Search", width=12, command=self.search_book).grid(row=5, column=0)
        tk.Button(root, text="Delete", width=12, command=self.delete_book).grid(row=5, column=1)
        tk.Button(root, text="Close", width=12, command=root.quit).grid(row=6, column=0, columnspan=2)

        # --- Listbox + Scrollbar ---
        self.listbox = tk.Listbox(root, height=10, width=50)
        self.listbox.grid(row=0, column=2, rowspan=7, padx=10, pady=5)

        scrollbar = tk.Scrollbar(root)
        scrollbar.grid(row=0, column=3, rowspan=7, sticky='ns')

        self.listbox.configure(yscrollcommand=scrollbar.set)
        scrollbar.configure(command=self.listbox.yview)

    def add_book(self):
        title = self.title_text.get()
        author = self.author_text.get()
        year = self.year_text.get()
        isbn = self.isbn_text.get()
        if not title or not author:
            messagebox.showwarning("Input Error", "Please provide both title and author.")
            return
        book = Book(title, author, year, isbn)
        self.library.add_book(book)
        messagebox.showinfo("Success", f"Book '{title}' added!")
        self.view_all()

    def view_all(self):
        self.listbox.delete(0, tk.END)
        for book in self.library.get_all():
            self.listbox.insert(tk.END, str(book))

    def search_book(self):
        keyword = self.title_text.get()
        self.listbox.delete(0, tk.END)
        for book in self.library.search(keyword):
            self.listbox.insert(tk.END, str(book))

    def delete_book(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Selection Error", "Select a book to delete.")
            return
        book_str = self.listbox.get(selected[0])
        title = book_str.split(" by ")[0]
        self.library.remove_book(title)
        self.view_all()


if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()

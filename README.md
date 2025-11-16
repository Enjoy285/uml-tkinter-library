# 🧩 Case Study: Transforming a UML Class Diagram into Python Code (Tkinter)

This project demonstrates how a **UML class diagram** can be transformed into an **object-oriented Python program** with a **Tkinter graphical user interface (GUI)**.

---

## 🎯 Project Objective

The goal is to show how a UML model can be converted into working Python code, and how to create a GUI to manage the resulting objects interactively.

---

## 🧱 UML Model

### Classes

#### 📘 Book
- **Attributes:** `title`, `author`, `year`, `isbn`
- **Methods:** `__str__()`

#### 🏛 Library
- **Attributes:** `books` (list of `Book` objects)
- **Methods:**
  - `add_book(book)` — Add a new book  
  - `remove_book(title)` — Remove a book by title  
  - `search(keyword)` — Search for books by title or author  
  - `get_all()` — Return all books

---

## 💻 Features

- ➕ Add new books  
- 🔍 Search books by title or author  
- 🗑 Delete selected books  
- 📚 View all books  
- ❌ Close the app easily  

---

## 🪟 Graphical User Interface

Built with **Tkinter**, the interface allows:
- Input fields for book details (title, author, year, ISBN)
- A listbox showing all added books
- Buttons for each operation

---

## ⚙️ Installation & Execution

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/uml-tkinter-library.git
cd uml-tkinter-library

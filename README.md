# 📚 Library Management System (LMS)

A Flask-based Library Management System that allows users to browse, search, borrow, and return books through a modern web interface. The project implements user authentication, role-based access control, transaction history tracking, and SQLite database integration.

---

## 📖 About

This project was developed to simulate the core functionality of a real-world library system.

It enables:
- User registration and login
- Book management
- Borrow and return operations
- Search and sorting of books
- History tracking
- Admin-controlled book additions and removals

---

## ✨ Features

- Secure user authentication using password hashing
- Role-based access (Admin / Student)
- Browse all available books
- Search books by title, author, or genre
- Sort books alphabetically or by addition order
- Borrow and return books
- Personal borrowing history for users
- Complete transaction history for admins
- Responsive glassmorphism-based UI

---

## 🛠 Tech Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- Bootstrap 5
- Jinja2 Templates
- Werkzeug Security

---

## 📂 Project Structure

```text
LMS/
│
├── app.py
├── database.py
├── seed_books.py
├── library.db
│
├── templates/
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── add_book.html
│   ├── view_books.html
│   └── history.html


```

---

## 🚀 Getting Started

### Install Dependencies

```bash
pip install flask werkzeug
```

### Seed the Database

```bash
python seed_books.py
```

### Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 🔐 User Roles

### Admin
- Add books
- Remove books
- View complete borrowing history

### Student/User
- Browse books
- Search and sort books
- Borrow and return books
- View personal history

---


## 👩‍💻 Author

**Sheetal D. Shende**


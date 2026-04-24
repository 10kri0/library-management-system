# 📚 Library Management System

A beautiful, full-stack Library Management application designed for library administrators to effortlessly manage book catalogs, track issuances, calculate fines, and oversee library operations through an intuitive dashboard. 🚀

---

## ✨ Features

- **📖 Complete Book Catalog**: Manage books with details like Title, Author, Category, Quantity, and ISBN. Add, edit, delete, and search effortlessly!
- **🎓 Student Issue Tracking**: Issue books to students, track due dates, and monitor active borrowings. Stock updates automatically!
- **📅 Easy Returns & Extensions**: Mark books as returned, automatically calculate late fines (₹5/day), and extend due dates when necessary.
- **📊 Interactive Dashboard**: Get a bird's-eye view of your library with live metrics: Total Books, Issued Books, Overdue Books, and Total Students.
- **🔐 Secure Authentication**: Robust JWT-based authentication system ensuring only authorized admins can access the system and change passwords.

---

## 🛠️ Technology Stack

**Frontend:**
- ⚛️ **React.js** (Single Page Application)
- ⚡ **Vite** (Next Generation Frontend Tooling)
- 💅 **Modern CSS** (Responsive & Modern Aesthetics)
- 📡 **Axios** (API Requests with automatic JWT injection)

**Backend:**
- 🐍 **Django** (High-level Python Web Framework)
- ⚙️ **Django REST Framework (DRF)** (Powerful API building)
- 🗄️ **SQLite** (Default database, easily scalable to PostgreSQL)
- 🔑 **JWT Token Authentication** (Secure stateless sessions)

---

## 🏛️ Application Architecture

### 🔙 Backend API Overview
The backend provides robust REST endpoints (`/api/`) that the frontend consumes:
- `Models`: **Book** (Catalog details) & **IssueRecord** (Borrowing transactions).
- `Authentication`: Login, Token Refresh, and Password Change mechanisms via JWT.
- `Books API`: Complete CRUD operations for the book catalog.
- `Issues API`: Endpoints for issuing books, returning them (with automatic fine calculation and stock restoration), and extending due dates.

### 🖼️ Frontend UI Structure
A clean, responsive dashboard designed for administrative ease:
- **Login Area**: Secure entry point.
- **Dashboard**: Real-time stats and visual indicators (e.g., highlighting overdue books).
- **Books Page**: Searchable data tables for inventory management.
- **Issue & Records Page**: Seamless workflow for lending books and viewing the history of transactions.
- **Profile Settings**: Quick password update functionality.

---

## 🚀 Getting Started (Local Setup)

Want to run this project locally? Follow these simple steps!

### 1️⃣ Backend Setup
Navigate to the backend directory and fire up the Django server:

```bash
cd backend
python -m venv .venv          # Create a virtual environment
source .venv/bin/activate     # Activate it (Windows: .venv\Scripts\activate)
pip install -r requirements.txt # Install dependencies
python manage.py migrate      # Apply database migrations
python manage.py runserver    # Start the server on http://127.0.0.1:8000/
```

*(Note: The backend runs on `http://127.0.0.1:8000/`)*

### 2️⃣ Data Population (Optional but Recommended)
Want some dummy data to play with? Run the seeder script!
```bash
cd backend
python populate_data.py
```

### 3️⃣ Frontend Setup
Open a new terminal, navigate to the frontend directory, and start the React app:

```bash
cd frontend
npm install       # Install Node modules
npm run dev       # Start the Vite dev server
```

*(Note: The frontend runs on `http://localhost:3000/` or the next available port)*

---

## 🔄 How It Works (The Flow)
1. **Login**: Admin logs in ➡️ Receives JWT tokens.
2. **Dashboard**: Admin views current library statistics.
3. **Add Book**: Admin adds a new book to the database.
4. **Issue Book**: Admin issues a book to a student ➡️ Stock goes down 📉.
5. **Return Book**: Student returns the book ➡️ Stock goes up 📈 & fines calculated if late!
6. **Extend Date**: Student needs more time? Admin extends the due date by 7 days.
7. **Security**: Admin can update their password without leaving the app.

---
*Made with ❤️ for efficient library management!*

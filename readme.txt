Library Management System
=========================

Project Summary
---------------
This is a full-stack library management application for an admin user. The system is built to manage books, issue books to students, track returns, extend due dates, calculate fines, and update the admin password from a browser-based dashboard.

The backend is a Django REST Framework API and the frontend is a React single-page application powered by Vite. Authentication is handled with JWT, so every protected request must include a valid access token. The frontend uses a shared Axios client that automatically attaches the token stored in local storage.

The project is designed around a simple workflow:
an admin logs in, manages the book catalog, issues books to students, reviews live issue records, returns books when they are brought back, extends due dates when needed, and changes the account password when required.

What the Application Does
-------------------------
The application covers the main tasks a small library admin normally needs:

- Maintain a catalog of books with title, author, category, quantity, and ISBN.
- Issue a book to a student while storing the student name and due date.
- Decrease available stock when a book is issued.
- Show all issue records in a single records screen.
- Mark a book as returned and increase stock again.
- Extend the due date for an active issued record.
- Compute late fees when a book is returned after the due date.
- Allow the logged-in admin to change the password from inside the app.
- Provide summary cards on the dashboard for quick operational visibility.

Backend Overview
---------------
The backend lives under the `backend/` folder and exposes REST endpoints under `/api/`.

Important backend pieces:

- `backend/library/models.py` defines the `Book` and `IssueRecord` models.
- `backend/library/serializers.py` converts model data to and from JSON.
- `backend/library/views.py` contains the book and issue viewsets plus the password change endpoint.
- `backend/library/urls.py` registers the API routes for books, issues, and password change.
- `backend/library_project/urls.py` wires the API into the Django project and exposes JWT token routes.

Backend Models
--------------
Book:
- `title` - book name shown in the UI.
- `author` - author name.
- `category` - used for grouping and search.
- `quantity` - number of copies currently available.
- `isbn` - optional ISBN field.

IssueRecord:
- `student_name` - the student who received the book.
- `book` - foreign key to the selected book.
- `issue_date` - date the issue was created.
- `due_date` - date the book should be returned.
- `return_date` - populated when the book is returned.
- `fine` - amount calculated for late returns.
- `status` - either `Issued` or `Returned`.

Fine Logic
----------
Fine calculation is handled on the backend. When a returned book is past its due date, the system calculates a fine at a fixed rate of 5 per late day. If the book is not returned yet, the UI can still highlight it as late based on the current date and due date.

Backend API Behavior
--------------------
The main API endpoints are:

Authentication:
- `POST /api/token/` - login endpoint that returns JWT access and refresh tokens.
- `POST /api/token/refresh/` - refreshes the access token.

Books:
- `GET /api/books/` - list all books.
- `POST /api/books/` - create a new book.
- `GET /api/books/{id}/` - retrieve one book.
- `PUT /api/books/{id}/` - update a book.
- `DELETE /api/books/{id}/` - delete a book.

Issue Records:
- `GET /api/issues/` - list all issue records, newest first.
- `POST /api/issues/` - create a new issue record and reduce book quantity.
- `POST /api/issues/{id}/return_book/` - mark the issue as returned, set the return date, calculate fine, and restore stock.
- `POST /api/issues/{id}/extend_due_date/` - update the due date for an active issue record.

Password Management:
- `POST /api/change-password/` - change the password of the currently authenticated user.

Frontend Overview
-----------------
The frontend lives under the `frontend/` folder and is a React app with route-based navigation.

Important frontend pieces:

- `frontend/src/App.jsx` defines the routes and protected navigation shell.
- `frontend/src/api.js` creates a shared Axios client and injects the JWT token.
- `frontend/src/components/Login.jsx` handles admin sign-in.
- `frontend/src/components/Dashboard.jsx` shows summary metrics.
- `frontend/src/components/Books.jsx` handles book management and search.
- `frontend/src/components/IssueBook.jsx` creates new issue records.
- `frontend/src/components/Records.jsx` shows issue history and actions.
- `frontend/src/components/ChangePassword.jsx` lets the user update the password.

Frontend Pages in Detail
------------------------
Login page:
- Accepts username and password.
- Calls the JWT token endpoint.
- Stores access and refresh tokens in local storage.
- Redirects to the dashboard on success.

Dashboard page:
- Shows the total number of books available.
- Shows how many books are currently issued.
- Shows how many active records are overdue.
- Shows the total number of unique students in the system.

Books page:
- Lists all books.
- Supports search by title, author, or category.
- Allows add, edit, and delete operations.

Issue Book page:
- Lets the admin choose a student name.
- Lets the admin select a book with available quantity.
- Requires a due date.
- Sends a create request to the backend.

Records page:
- Displays issue records in a table.
- Shows student name, book title, issue date, due date, return date, fine, and status.
- Lets the admin mark a book as returned.
- Lets the admin extend the due date.
- Defaults to extending the due date by 7 days if no custom date is entered.
- Shows a popup message after a successful extension.

Change Password page:
- Accepts current password, new password, and password confirmation.
- Calls the password change endpoint.
- Clears local storage and returns the user to the login screen after success.

Project Flow
------------
1. The admin opens the frontend in the browser.
2. The admin logs in using JWT authentication.
3. The dashboard loads summary data from the backend.
4. Books are added, edited, and searched from the Books page.
5. A new issue record is created from the Issue Book page.
6. The backend stores the issue record and reduces book quantity.
7. The Records page displays active and returned records.
8. The admin can return a book, which restores stock and calculates fines.
9. The admin can extend a due date when a borrower needs more time.
10. The admin can change the password without leaving the app.

Data Population Script
----------------------
The file `backend/populate_data.py` is a seed script used to refresh the issue record table.

Current behavior:
- Clears all existing issue records.
- Keeps existing books if they are already present.
- Creates sample books only when the book table is empty.
- Inserts 500 new issue records.
- Uses random students, books, and dates to create realistic sample data.
- Writes dates as ISO strings so SQLite inserts are stable and warning free.

Run it like this:
```bash
cd backend
python populate_data.py
```

Local Setup
-----------
Backend setup:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Frontend setup:
```bash
cd frontend
npm install
npm run dev
```

Default local URLs:
- Frontend: `http://localhost:3000/`
- Backend: `http://127.0.0.1:8000/`

Environment Notes
-----------------
- The frontend proxy sends `/api` requests to the Django backend.
- If port 3000 is already in use, Vite may start on the next free port.
- Protected routes require a valid token in local storage.
- The issue list is ordered by newest issue date first.
- Due-date extension only accepts a later date than the current one.
- Returned books cannot be extended.

Testing and Validation
----------------------
The project has been checked with:
- Django system checks.
- Backend API tests for issuing a book.
- Backend API tests for changing password and extending due date.
- Frontend production build with Vite.


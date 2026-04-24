from fpdf import FPDF

class PDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)

# Page 1: Title Page
pdf.add_page()
pdf.set_font("helvetica", "B", 24)
pdf.ln(20)
pdf.cell(0, 15, "A", align="C", ln=True)
pdf.cell(0, 15, "Project Report", align="C", ln=True)
pdf.cell(0, 15, "On", align="C", ln=True)
pdf.set_font("helvetica", "B", 28)
pdf.cell(0, 20, "Library Management System", align="C", ln=True)
pdf.set_font("helvetica", "", 16)
pdf.cell(0, 10, "(Smart Book & Record Management System)", align="C", ln=True)

pdf.ln(30)
pdf.set_font("helvetica", "", 14)
pdf.cell(0, 10, "Submitted by", align="C", ln=True)
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "Tilak, Sahil, Krish", align="C", ln=True)
pdf.set_font("helvetica", "", 14)
pdf.cell(0, 10, "Div: C       MCA - I SEM - II", align="C", ln=True)

pdf.ln(20)
pdf.cell(0, 10, "Under the guidance of", align="C", ln=True)
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "Prof Samad Khan", align="C", ln=True)

pdf.ln(20)
pdf.set_font("helvetica", "", 14)
pdf.cell(0, 10, "For the Academic Year 2025-26", align="C", ln=True)
pdf.cell(0, 10, "Kondhawa, Pune.", align="C", ln=True)

# Page 2: Certificate
pdf.add_page()
pdf.set_font("helvetica", "B", 18)
pdf.cell(0, 20, "CERTIFICATE", align="C", ln=True)
pdf.ln(10)
pdf.set_font("helvetica", "", 12)
text = (
    "This is to certify that our group has successfully completed their project work entitled "
    "\"Library Management System\" in partial fulfillment of MCA - I SEM - II MCA25201: Python Programming Lab "
    "course for the year 2025-2026. They have worked under our guidance and direction."
)
pdf.multi_cell(0, 10, text)
pdf.ln(30)
pdf.cell(0, 10, "Prof Samad Khan", align="R", ln=True)
pdf.cell(0, 10, "Date: 20/04/2026", align="L", ln=True)
pdf.cell(0, 10, "Place: Pune - Maharashtra", align="L", ln=True)

# Page 3: Declaration
pdf.add_page()
pdf.set_font("helvetica", "B", 18)
pdf.cell(0, 20, "DECLARATION", align="C", ln=True)
pdf.ln(10)
pdf.set_font("helvetica", "", 12)
text = (
    "I certify that the work contained in this report is original and has been done by me under the guidance of my guide.\n"
    "- The work has not been submitted to any other Institute for any degree or diploma.\n"
    "- I have followed the guidelines provided by the Institute in preparing the report.\n"
    "- I have conformed to the norms and guidelines given in the Ethical Code of Conduct of the Institute.\n"
    "- Whenever I have used materials (data, theoretical analysis, figures, and text) from other sources, I have "
    "given due credit to them by citing them in the text of the report and giving their details in the references."
)
pdf.multi_cell(0, 10, text)

# Page 4: Index
pdf.add_page()
pdf.set_font("helvetica", "B", 18)
pdf.cell(0, 20, "INDEX", align="C", ln=True)
pdf.ln(10)
pdf.set_font("helvetica", "B", 12)
index_data = [
    ("1", "Introduction", "5"),
    ("2", "Problem Statement", "5"),
    ("3", "Objectives", "6"),
    ("4", "Technology Stack", "6"),
    ("5", "Implementation", "7"),
    ("6", "Course Outcomes", "8"),
    ("7", "Limitations", "8"),
    ("8", "Proposed Enhancements", "9"),
    ("9", "Conclusion", "9"),
    ("10", "Bibliography", "10")
]
pdf.cell(20, 10, "Sr. No.", border=1, align="C")
pdf.cell(140, 10, "Title", border=1, align="C")
pdf.cell(30, 10, "Page No.", border=1, align="C", ln=True)

pdf.set_font("helvetica", "", 12)
for item in index_data:
    pdf.cell(20, 10, item[0], border=1, align="C")
    pdf.cell(140, 10, item[1], border=1, align="L")
    pdf.cell(30, 10, item[2], border=1, align="C", ln=True)

# Page 5: Intro & Problem Statement
pdf.add_page()
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "1. Introduction", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "Library Management System is a full-stack web application designed to empower library administrators to "
    "take control of their library operations. Built using Django as the backend REST API and React.js as the "
    "frontend, the application provides a comprehensive platform to record book details, manage book issues, "
    "track returns, extend due dates, and calculate fines.\n\n"
    "Unlike generic manual logs, this system offers real-time records, structured dashboard, and "
    "integrated workflows - all secured with JWT-based user authentication. The system is aimed at small "
    "to medium libraries that need a simple yet powerful tool to administer their catalog efficiently."
)
pdf.multi_cell(0, 10, text)
pdf.ln(10)

pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "2. Problem Statement", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "Manual library management is a widespread challenge faced by librarians:\n"
    "- Relies on handwritten logs or spreadsheets with no real-time status of issued books.\n"
    "- No automated way to track due dates or calculate fines.\n"
    "- Lack of a centralized, secure, and interactive platform to manage personal records.\n"
    "- Difficult to maintain a consistent availability count when books are checked in and out.\n\n"
    "Solution: Automate cataloging and issuing processes, provide real-time updates for books in circulation, "
    "and secure operations using a Django + React.js web application with JWT authentication."
)
pdf.multi_cell(0, 10, text)

# Page 6: Objectives & Tech Stack
pdf.add_page()
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "3. Objectives", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "The core objectives of the project are:\n"
    "- To build a full-stack library management web application using Django and React.js.\n"
    "- To allow admins to maintain a catalog with details like title, author, category, ISBN, and stock.\n"
    "- To provide an issue book workflow that safely decreases stock and logs the student name and due date.\n"
    "- To enable a return and renewal system, keeping penalty tracking transparent.\n"
    "- To implement secure admin authentication (login) for data privacy."
)
pdf.multi_cell(0, 10, text)
pdf.ln(10)

pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "4. Technology Stack", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "- Backend: Python 3.x, Django Framework, Django REST Framework (DRF) for API endpoints.\n"
    "- Authentication: JWT token-based authentication using djangorestframework-simplejwt.\n"
    "- Frontend: React.js with component-based architecture powered by Vite.\n"
    "- HTTP Client: Axios for API communication between React frontend and Django backend.\n"
    "- Database: SQLite (development); can be upgraded to PostgreSQL for production.\n"
    "- UI/UX: Custom responsive design avoiding complex toolings for faster loads."
)
pdf.multi_cell(0, 10, text)

# Page 7: Implementation
pdf.add_page()
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "5. Implementation", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "Step 1: Backend Setup (Django)\n"
    "Created models for Book and IssueRecord. Set up REST API endpoints for CRUD operations. "
    "Configured JWT token-based authentication for protecting the library management routes.\n\n"
    "Step 2: Frontend Setup (React.js)\n"
    "Created React app and built components like Dashboard, Books, Records, and ChangePassword. "
    "Connected to Django REST API using Axios with automatic token injection.\n\n"
    "Step 3: Key Components\n"
    "- Dashboard - Displays a centralized overview.\n"
    "- BooksTable - Lists the entire catalog, featuring 'Issue' options depending on current stock availability.\n"
    "- IssueRecordsTable - Tabulates currently issued items with options to Return or Extend.\n"
    "- Auth System - Admin-only login keeping workflows robust."
)
pdf.multi_cell(0, 10, text)
pdf.ln(5)

# Page 8: Course Outcomes & Limitations
pdf.add_page()
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "6. Course Outcomes", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "CO1 Develop Python-based web applications using Django framework.\n"
    "CO2 Design and implement RESTful APIs using Django REST Framework.\n"
    "CO3 Build interactive frontend applications using React.js with state management.\n"
    "CO4 Integrate databases with ORM-based data models.\n"
    "CO5 Build full-stack authenticated applications safely."
)
pdf.multi_cell(0, 10, text)
pdf.ln(10)

pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "7. Limitations of the System", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "- Built purely for an admin; no student-facing portal exists yet.\n"
    "- Penalty fine calculations do not include a payment gateway.\n"
    "- No advanced export functionality for issue records (PDF/Excel reports).\n"
    "- Lacks advanced email notifications upon book issuance or near due dates."
)
pdf.multi_cell(0, 10, text)

# Page 9: Proposed Enhancements & Conclusion
pdf.add_page()
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "8. Proposed Enhancements", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "- Introduce a student portal to check catalog availability without logging in as an admin.\n"
    "- Add email notifications for due dates.\n"
    "- Formulate robust search and filter capabilities via advanced DRF filtering.\n"
    "- Generate and export fine receipts and analytical reports."
)
pdf.multi_cell(0, 10, text)
pdf.ln(10)

pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "9. Conclusion", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "The Library Management System project successfully demonstrates the development of a full-stack "
    "application using Django and React.js. The system achieves its core objectives of providing a secure, "
    "intuitive platform to track books and manage issues efficiently.\n\n"
    "This project reinforces practical application of Python and web technologies in building real-world, "
    "useful software systems."
)
pdf.multi_cell(0, 10, text)

# Page 10: Bibliography
pdf.add_page()
pdf.set_font("helvetica", "B", 14)
pdf.cell(0, 10, "10. Bibliography", ln=True)
pdf.set_font("helvetica", "", 12)
text = (
    "- Django Documentation - https://docs.djangoproject.com/\n"
    "- Django REST Framework - https://www.django-rest-framework.org/\n"
    "- React.js Documentation - https://react.dev/\n"
    "- Python Official Documentation - https://docs.python.org/3/\n"
    "- SQLite Documentation - https://www.sqlite.org/docs.html\n"
    "- JWT Authentication - https://django-rest-framework-simplejwt.readthedocs.io/"
)
pdf.multi_cell(0, 10, text)

pdf.output("Project_Report_Library.pdf")
print("PDF generated as Project_Report_Library.pdf")
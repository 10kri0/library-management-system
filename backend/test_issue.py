import requests
import json

# Get JWT token
auth_url = 'http://localhost:8000/api/token/'
auth_data = {
    'username': 'admin',
    'password': 'adminpassword'
}

try:
    response = requests.post(auth_url, json=auth_data)
    token = response.json().get('access')
    print(f"Token obtained: {token[:10]}...")

    # Try to issue a book
    issue_url = 'http://localhost:8000/api/issues/'
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
    
    # Get a book ID first
    books_url = 'http://localhost:8000/api/books/'
    books_response = requests.get(books_url, headers=headers)
    book_id = books_response.json()[0]['id']
    print(f"Using Book ID: {book_id}")

    issue_data = {
        'student_name': 'Test Student',
        'book': book_id,
        'due_date': '2026-05-01'
    }
    
    res = requests.post(issue_url, json=issue_data, headers=headers)
    print(f"Status Code: {res.status_code}")
    print(f"Response: {res.text}")

except Exception as e:
    print(f"Error: {e}")

import sqlite3
import hashlib
import os
import base64
import secrets

def get_django_password_hash(password, salt=None, iterations=720000):
    if salt is None:
        salt = secrets.token_hex(11) # 22 chars
    
    # Generate PBKDF2 hash
    hash_bytes = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), iterations)
    hash_b64 = base64.b64encode(hash_bytes).decode('ascii').strip()
    
    return f"pbkdf2_sha256${iterations}${salt}${hash_b64}"

db_path = '/home/krishpatel/Documents/jayesh/backend/db.sqlite3'

if not os.path.exists(db_path):
    print("Database not found!")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

username = 'admin'
password = 'adminpassword'
email = 'admin@example.com'

# Check if user exists
cursor.execute("SELECT id FROM auth_user WHERE username=?", (username,))
user = cursor.fetchone()

hashed_password = get_django_password_hash(password)

from datetime import datetime
now = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')

if user:
    # Update password
    cursor.execute("UPDATE auth_user SET password=? WHERE username=?", (hashed_password, username))
    print(f"Updated existing user '{username}' with password '{password}'")
else:
    # Insert new user
    cursor.execute("""
        INSERT INTO auth_user 
        (password, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined)
        VALUES (?, 1, ?, '', '', ?, 1, 1, ?)
    """, (hashed_password, username, email, now))
    print(f"Created new superuser '{username}' with password '{password}'")

conn.commit()
conn.close()

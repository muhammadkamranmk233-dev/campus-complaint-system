from getpass import getpass
from werkzeug.security import generate_password_hash
from app import get_db

username = input("Admin username: ").strip()
password = getpass("Admin password: ")

if not username or len(password) < 8:
    print("Username is required and password needs 8+ characters.")
else:
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO admin (username, password_hash) VALUES (%s, %s)",
        (username, generate_password_hash(password)),
    )
    db.commit()
    db.close()
    print("Admin created.")
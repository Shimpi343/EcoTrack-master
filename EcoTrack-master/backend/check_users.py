
from sqlalchemy import text
from db import get_connection

conn = get_connection()

try:
    users = conn.execute(
        text("SELECT id, name, email FROM users")
    ).mappings().all()

    print("\n=== REGISTERED ECOTRACK USERS ===")

    if not users:
        print("No registered users found.")
    else:
        for user in users:
            print(
                f"ID: {user['id']} | "
                f"Name: {user['name']} | "
                f"Email: {user['email']}"
            )
finally:
    conn.close()


from sqlalchemy import text
from db import get_connection

conn = get_connection()

try:
    results = conn.execute(text("""
        SELECT
            u.id,
            u.name,
            COUNT(d.id) AS total_logs,
            MAX(d.log_date) AS latest_log
        FROM users u
        LEFT JOIN daily_logs d ON u.id = d.user_id
        GROUP BY u.id, u.name
        ORDER BY total_logs DESC
    """)).mappings().all()

    print("\n=== ECOTRACK ACCOUNT LOG SUMMARY ===")

    for row in results:
        print(
            f"ID: {row['id']} | "
            f"Name: {row['name']} | "
            f"Daily logs: {row['total_logs']} | "
            f"Latest log: {row['latest_log']}"
        )

finally:
    conn.close()

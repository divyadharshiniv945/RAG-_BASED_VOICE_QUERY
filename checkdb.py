import sqlite3

conn = sqlite3.connect("chat_history.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM chat_history")
rows = cursor.fetchall()

if rows:
    print(f"✅ {len(rows)} messages found in database!\n")
    for row in rows:
        print(f"ID: {row[0]}")
        print(f"Session: {row[1]}")
        print(f"Role: {row[2]}")
        print(f"Message: {row[3]}")
        print(f"Time: {row[4]}")
        print("-----------------")
else:
    print("❌ No messages found in database yet!")

conn.close()
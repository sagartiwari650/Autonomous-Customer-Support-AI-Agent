from app.database.connection import Database

cursor = Database.get_cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets(

    id SERIAL PRIMARY KEY,

    thread_id TEXT,

    customer_name TEXT,

    customer_email TEXT,

    issue TEXT,

    priority TEXT,

    status TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")

Database.commit()

print("✅ tickets table created")
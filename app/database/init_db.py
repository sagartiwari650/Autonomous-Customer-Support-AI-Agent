from app.database.connection import Database

cursor = Database.get_cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pending_reviews(

    id SERIAL PRIMARY KEY,

    thread_id VARCHAR(100) NOT NULL,

    customer_name TEXT NOT NULL,

    customer_email TEXT NOT NULL,

    customer_message TEXT NOT NULL,

    subject TEXT NOT NULL,

    reply TEXT NOT NULL,

    priority VARCHAR(20),

    reason TEXT,

    status VARCHAR(20) DEFAULT 'PENDING',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
""")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_thread
ON conversations(thread_id);
""")

Database.commit()

print("✅ Database Initialized")
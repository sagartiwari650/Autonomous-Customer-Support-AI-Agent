from app.database.connection import Database

cursor = Database.get_cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pending_reviews (

    id SERIAL PRIMARY KEY,

    ticket_id INT NOT NULL REFERENCES tickets(id),

    ai_reply TEXT NOT NULL,

    review_reason TEXT,

    status VARCHAR(20) DEFAULT 'Pending',

    manager_id INT,

    created_at TIMESTAMP DEFAULT NOW(),

    reviewed_at TIMESTAMP
);
""")

Database.commit()

print("pending_reviews table created successfully.")
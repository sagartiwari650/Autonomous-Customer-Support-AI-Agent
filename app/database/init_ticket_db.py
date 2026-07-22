from app.database.connection import Database

cursor = Database.get_cursor()

# =====================================================
# TICKETS
# =====================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets(

    id SERIAL PRIMARY KEY,

    ticket_number TEXT UNIQUE NOT NULL,

    customer_name TEXT NOT NULL,

    customer_email TEXT NOT NULL,

    subject TEXT,

    issue TEXT NOT NULL,

    priority TEXT DEFAULT 'Medium',

    status TEXT DEFAULT 'Open',

    assigned_to TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    closed_at TIMESTAMP

);
""")

# =====================================================
# TICKET MESSAGES
# =====================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS ticket_messages(

    id SERIAL PRIMARY KEY,

    ticket_id INTEGER NOT NULL,

    sender TEXT NOT NULL,

    message TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(ticket_id)
    REFERENCES tickets(id)
    ON DELETE CASCADE

);
""")

# =====================================================
# TICKET EVENTS
# =====================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS ticket_events(

    id SERIAL PRIMARY KEY,

    ticket_id INTEGER NOT NULL,

    event TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(ticket_id)
    REFERENCES tickets(id)
    ON DELETE CASCADE

);
""")

Database.commit()

print("✅ Ticket database initialized successfully.")
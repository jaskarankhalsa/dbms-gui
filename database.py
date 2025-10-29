import sqlite3

def init_db():
    conn = sqlite3.connect("railway.db")
    cur = conn.cursor()

    # Train table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS Train (
            train_id INTEGER PRIMARY KEY AUTOINCREMENT,
            train_no TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            source TEXT NOT NULL,
            destination TEXT NOT NULL,
            seats_available INTEGER NOT NULL
        )
    ''')

    # Passenger reservation table
    cur.execute('''
        CREATE TABLE IF NOT EXISTS Reservation (
            res_id INTEGER PRIMARY KEY AUTOINCREMENT,
            passenger_name TEXT NOT NULL,
            train_no TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            travel_date TEXT NOT NULL,
            FOREIGN KEY (train_no) REFERENCES Train(train_no)
        )
    ''')

    conn.commit()
    conn.close()
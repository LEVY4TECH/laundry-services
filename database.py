import os

import psycopg2


if os.environ.get("DATABASE_URL"):
    # Use Render database
    conn = psycopg2.connect(os.environ.get("DATABASE_URL"))
else:
    # Use your local PostgreSQL credentials
    conn = psycopg2.connect(
        dbname='aqua',
        user='postgres',
        password='leshan1234',
        host='localhost',
        port='5432'
    )

cur = conn.cursor()

def fetch_admin():
    cur.execute('select * from admin;')
    admin = cur.fetchall()
    cur.close()
    return admin

# print(fetch_admin)

def insert_admin(values):
    insert = "insert into admin(full_name, email, password)values(%s,%s,%s)"
    with conn.cursor() as cur:
        cur.execute(insert,values)
    conn.commit()

def fetch_users():
    """Fetch all bookings from the database"""
    with conn.cursor() as cur:
        cur.execute('SELECT * FROM users ORDER BY created_at DESC;')
        bookings = cur.fetchall()
    return bookings

def insert_users(values):
    """Insert a new booking record"""
    insert = """
        INSERT INTO users (full_name, phone_number, email, pickup_location, pickup_time, additional_information)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    with conn.cursor() as cur:
        cur.execute(insert, values)
    conn.commit()

def check_admin(email):
    query = "select * from admin where email = %s"
    with conn.cursor() as cur:
        cur.execute(query, (email,))
        admin = cur.fetchone()
    return admin

# Auto - approving the first admin if no one exists!
def admin_exists():
    cur = conn.cursor() 
    cur.execute("SELECT COUNT(*) FROM admin")
    count = cur.fetchone()[0]
    cur.close()
    return count > 0

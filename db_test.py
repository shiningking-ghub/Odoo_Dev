import psycopg2

#pip install psycopg2

# Database connection parameters
DB_HOST = "localhost"# https://www.facebook.com
DB_NAME = "student_db" # UserData
DB_USER = "python_db"  # facebook
DB_PASS = "123"  # P@ssw8rd908
DB_PORT = "5432"  # 8000

# Connect to the PostgreSQL database
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        port=DB_PORT
    )
    cursor = conn.cursor()
    print("Connected to the database.")

    # cursor.execute("UPDATE students SET grade = 'D+' WHERE name = 'Bob'")
    # conn.commit()
    # # where 
    # # value field
    # # ဘယ်နေရာက (ဘာနဲ့ညီတဲ့Data ကို )
    # # ဘာ အနေနဲ့ ပြောင်းမှာပါ
    # print("\nUpdated Records:")

    # cursor.execute("DELETE FROM students WHERE grade = 'D+' ")
    # conn.commit()
    # print("\nDelete Successful")
except Exception as e:
    print(f"Error: Unable to connect to the database.\n{e}")
    exit()
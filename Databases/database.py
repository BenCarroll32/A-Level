import sqlite3
import csv

db_name = "minibus_booking.db"

#connect to sqlite database and create the database if it don't exist
conn = sqlite3.connect(db_name)

#control structure via a cursor

cursor = conn.cursor()

#create the database and it's fields - field name, data type and rules of the column/field
#create users table

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        firstname TEXT NOT NULL,
        surname TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone TEXT UNIQUE
    );
""")

#create mini_buses table

cursor.execute("""
    CREATE TABLE IF NOT EXISTS mini_buses(
        bus_id INTEGER PRIMARY KEY AUTOINCREMENT,
        plate_num TEXT UNIQUE NOT NULL,
        capacity INTEGER NOT NULL
    );
""")

#create bookings table

cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        bus_id INTEGER NOT NULL,
        booking_date TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(user_id),
        FOREIGN KEY (bus_id) REFERENCES mini_buses (bus_id)
    )          
""")

#commits changes and closes databases
conn.commit()
conn.close()

#open database to insert data into it
conn = sqlite3.connect(db_name)
cursor = conn.cursor()

#create a tuple inside a list
# users = [
#     ("Freddie", "Dictionaries", "Freddo@outlook.com", "64723896377382"),
#     ("Finton", "Walsham", "FintonW@gmail.com", "64723856787382"),
#     ("Frank", "Ocean", "Frankicious@hotmail.com", "64723156797382")
# ]

# bookings = [
#     (1, 1, "24-06-21"),
#     (2, 2, "13-05-22"),
#     (3, 3, "24-09-25")
# ]

# vans = [
#     ("RD32 BTW", 56),
#     ("ID43 FSA", 43),
#     ("JO67 USA", 645)
# ]

# #insert the data from the lists into the database

# cursor.executemany("INSERT INTO users (firstname, surname, email, phone) VALUES (?,?,?,?)", users)
# cursor.executemany("INSERT INTO mini_buses (plate_num, capacity) VALUES (?,?)", vans)
# cursor.executemany("INSERT INTO bookings (user_id, bus_id, booking_date) VALUES (?,?,?)", bookings)

# conn.commit()
# conn.close()

#open connection to database to query data
conn = sqlite3.connect(db_name)
cursor = conn.cursor()

query = """SELECT *
        FROM mini_buses
        WHERE capacity = 56"""
        
cursor.execute(query)

results = cursor.fetchall()

print(f"Minibus {results[0][0]} with the registration {results[0][1]} has a capacity of {results[0][2]}")

conn = sqlite3.connect(db_name)

cursor = conn.cursor()

cursor.execute("""SELECT firstname, surname, booking_date
               FROM users
               JOIN bookings
               ON users.user_id = bookings.user_id
               WHERE booking_date = "24-09-25";
               """)

results = cursor.fetchall()
print(f"User {results[0][0]} {results[0][1]} booked on {results[0][2]}")


conn = sqlite3.connect(db_name)

cursor = conn.cursor()

cursor.execute("""SELECT firstname, surname, booking_date
               FROM ((bookings
                JOIN users
                    ON bookings.user_id = users.user_id)
                JOIN mini_buses
                    ON bookings.bus_id = mini_buses.bus_id)
               WHERE plate_num = "ID43 FSA";
               """)

results = cursor.fetchall()
print(f"User {results[0][0]} {results[0][1]} booked bus 'ID43 FSA' on {results[0][2]}")


data = cursor.execute("""SELECT *
               FROM ((bookings
                JOIN users
                    ON bookings.user_id = users.user_id)
                JOIN mini_buses
                    ON bookings.bus_id = mini_buses.bus_id)
               WHERE phone > 0;
               """)

column_names = [description [0] for description in cursor.description]

with open("output.csv", "w", newline = "") as f:
    writer = csv.writer(f)

    writer.writerow(column_names)
    writer.writerows(data)
# Program Name: Assignment5.py

# Course: IT3883/Section W01

# Student Name: Kenyatta White

# Assignment Number: Lab5 5

# Due Date: 11/20/2026

# Purpose:program shows how Python and SQLite work together to store and analyze data.
# It creates a database and a table, loads temperature readings from a text file into the table,
# and uses SQL to calculate and print the average temperature

# Specific resources used: https://www.geeksforgeeks.org/python/python-sqlite-connecting-to-database/
#  https://www.geeksforgeeks.org/python/introduction-to-sqlite-in-python/, https://www.geeksforgeeks.org/python/python-sqlite-select-data-from-table/
#https://docs.python.org/3/tutorial/inputoutput.html


import sqlite3

# creating the database
conn = sqlite3.connect("temps.db")
cur = conn.cursor()
# creating table
cur.execute("DROP TABLE IF EXISTS Temperatures")
cur.execute("CREATE TABLE Temperatures (ID INTEGER PRIMARY KEY, Day_Of_Week TEXT, Temperature_Value REAL)")
# reading the input file
with open("Assignment5input.txt", "r") as file:
    for line in file:
        # skipping blank lines
        if line.strip() == "":
            continue
        # splitting the line into day and temp
        parts = line.strip().split(" ")
        day = parts[0]
        # removing the $ and making it a float
        temp = float(parts[1].replace("$", ""))
        # inserting into table
        cur.execute("INSERT INTO Temperatures (Day_Of_Week, Temperature_Value) VALUES (?, ?)", (day, temp))
# saving changes
conn.commit()
# getting the averages for sunday and thursday
for day in ["Sunday", "Thursday"]:
    cur.execute("SELECT AVG(Temperature_Value) FROM Temperatures WHERE Day_Of_Week = ?", (day,))
    # fetching result and printing
    avg = cur.fetchone()[0]
    print("Average temperature for", day + ":", round(avg, 2))
# closing the connection
conn.close()

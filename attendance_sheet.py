import csv
from datetime import datetime

def mark_attendance():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")

    date = datetime.now().strftime("%d-%m-%Y")
    time = datetime.now().strftime("%H:%M:%S")

    with open("attendance.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, date, time])

    print("✅ Attendance Marked Successfully!")

# Create CSV file with header (only first time)
def create_file():
    try:
        with open("attendance.csv", "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll No", "Name", "Date", "Time"])
    except FileExistsError:
        pass

create_file()

while True:
    print("\n--- Student Attendance System ---")
    print("1. Mark Attendance")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        mark_attendance()
    elif choice == "2":
        print("👋 Exiting System")
        break
    else:
        print("❌ Invalid Choice")
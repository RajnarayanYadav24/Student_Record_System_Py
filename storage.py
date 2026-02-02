# storage.py
import csv

students = []

def load_students():
    try:
        with open("students.csv", mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["roll"] = int(row["roll"])
                row["age"] = int(row["age"])
                row["marks"] = int(row["marks"])
                students.append(row)
    except FileNotFoundError:
        pass

def save_students():
    with open("students.csv", mode="w", newline="") as file:
        fieldnames = ["roll", "name", "age", "course", "marks"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


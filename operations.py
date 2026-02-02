
from storage import save_students, students

# Adding Student Details

def add_student():
    print("\n--- Add New Student ---")
    try:
        roll = int(input("Enter Roll No: "))
        # Check for duplicate roll number
        for student in students:
            if student["roll"] == roll:
                print("❌ Roll number already exists!")
                return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = int(input("Enter Marks: "))

        student = {
            "roll": roll,
            "name": name,
            "age": age,
            "course": course,
            "marks": marks
        }

        students.append(student)
        save_students()
        print("✅ Student added successfully!")

    except ValueError:
        print("❌ Invalid input! Please enter correct data types.")

# Viewing Student Details

def view_students():
    print("\n--- All Students ---")
    if not students:
        print("❌ No student records found.")
        return

    print("{:<10} {:<20} {:<5} {:<10} {:<6}".format("Roll No", "Name", "Age", "Course", "Marks"))
    print("-"*55)
    for student in students:
        print("{:<10} {:<20} {:<5} {:<10} {:<6}".format(
            student["roll"],
            student["name"],
            student["age"],
            student["course"],
            student["marks"]
        ))

# Searching Student Details

def search_student():
    print("\n--- Search Student ---")
    if not students:
        print("❌ No student records found.")
        return

    try:
        roll_no = int(input("Enter Roll No to search: "))
    except ValueError:
        print("❌ Invalid input! Roll No should be a number.")
        return

    # Linear search
    for student in students:
        if student["roll"] == roll_no:
            print("\n✅ Student Found:")
            print("{:<10} {:<20} {:<5} {:<10} {:<6}".format("Roll No", "Name", "Age", "Course", "Marks"))
            print("-"*55)
            print("{:<10} {:<20} {:<5} {:<10} {:<6}".format(
                student["roll"],
                student["name"],
                student["age"],
                student["course"],
                student["marks"]
            ))
            return

    print("❌ Student with Roll No {} not found.".format(roll_no))


# Updating Student Details

def update_student():
    print("\n--- Update Student ---")
    if not students:
        print("❌ No student records found.")
        return

    try:
        roll_no = int(input("Enter Roll No to update: "))
    except ValueError:
        print("❌ Invalid input! Roll No should be a number.")
        return

    # Search for the student
    for student in students:
        if student["roll"] == roll_no:
            print("\n✅ Student Found:")
            print("{:<10} {:<20} {:<5} {:<10} {:<6}".format("Roll No", "Name", "Age", "Course", "Marks"))
            print("-"*55)
            print("{:<10} {:<20} {:<5} {:<10} {:<6}".format(
                student["roll"],
                student["name"],
                student["age"],
                student["course"],
                student["marks"]
            ))

            # Ask for new values
            print("\nEnter new values (press Enter to keep current value):")

            name = input(f"Name [{student['name']}]: ")
            age = input(f"Age [{student['age']}]: ")
            course = input(f"Course [{student['course']}]: ")
            marks = input(f"Marks [{student['marks']}]: ")

            # Update values only if user entered something
            if name.strip(): student["name"] = name
            if age.strip(): student["age"] = int(age)
            if course.strip(): student["course"] = course
            if marks.strip(): student["marks"] = int(marks)

            save_students()
            print("✅ Student updated successfully!")
            return

    print("❌ Student with Roll No {} not found.".format(roll_no))


# deleting Student Details

def delete_student():
    print("\n--- Delete Student ---")
    if not students:
        print("❌ No student records found.")
        return

    try:
        roll_no = int(input("Enter Roll No to delete: "))
    except ValueError:
        print("❌ Invalid input! Roll No should be a number.")
        return

    for i, student in enumerate(students):
        if student["roll"] == roll_no:
            print("\n⚠ Student Found:")
            print(student)

            confirm = input("Are you sure you want to delete this student? (y/n): ").lower()
            if confirm == "y":
                students.pop(i)
                save_students()
                print("✅ Student deleted successfully!")
            else:
                print("❌ Delete operation cancelled.")
            return

    print("❌ Student with Roll No {} not found.".format(roll_no))


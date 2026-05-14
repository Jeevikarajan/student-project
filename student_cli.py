import json
import os

class StudentManager:
    FILE_NAME = "students.json"

    #load existing data
    def __init__(self):
        self.students = self.load_students()

    def load_students(self):
        if os.path.exists(self.FILE_NAME):
            try:
                with open(self.FILE_NAME, "r") as f:
                    return json.load(f)
            except:
                return []
        return []

    #save data to file
    def save_students(self):
        with open(self.FILE_NAME, "w") as f:
            json.dump(self.students, f, indent=4)
        print("Data saved successfully")

    #add student
    def add_student(self):
        try:
            name = input("Enter student name: ")
            age = int(input("Enter age: "))
            roll = input("Enter roll number: ")

            student = {
                "name": name,
                "age": age,
                "roll": roll
            }

            self.students.append(student)
            print("Student added")

        except ValueError:
            print("Invalid. Age must be a number.")

    #search students
    def search_student(self):
        key = input("Enter name to search: ").lower()

        found = False

        for s in self.students:
            if key in s["name"].lower():
                print("\nStudent Found:")
                print(f"Name: {s['name']}, Age: {s['age']}, Roll: {s['roll']}")
                found = True

        if not found:
            print("No matching student found.")

    #view students
    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\nStudent List:")
        for i, s in enumerate(self.students, start=1):
            print(f"{i}. Name: {s['name']}, Age: {s['age']}, Roll: {s['roll']}")

    #delete student
    def delete_student(self):
        self.view_students()

        if not self.students:
            return

        try:
            index = int(input("Enter student number to delete: ")) - 1

            if 0 <= index < len(self.students):
                removed = self.students.pop(index)
                print(f"Removed: {removed['name']}")
            else:
                print("Invalid number.")

        except ValueError:
            print("Please enter a valid number.")

    #main menu
    def menu(self):
        while True:
            print("\n---- Student Management System ----")
            print("1. Add Student")
            print("2. View Students")
            print("3. Delete Student")
            print("4. Search Student")
            print("5. Save Data")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.delete_student()

            elif choice == "4":
                self.search_student()

            elif choice == "5":
                self.save_students()

            elif choice == "6":
                self.save_students()
                print("Exiting program")
                break

            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    app = StudentManager()
    app.menu()
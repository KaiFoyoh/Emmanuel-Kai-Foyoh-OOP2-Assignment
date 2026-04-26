#operations.py
books={}
members=[]
Genres=("Love","Comic","Horror","Fairy Tale")





def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    grade = input("Enter Grade: ")

    # Using dictionary to store student info
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "grade": grade
    }
    students.append(student)
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No student records found.\n")
    else:
        for student in students:
            # Using tuple for formatted display
            student_info = (student["id"], student["name"], student["age"], student["grade"])
            print("ID: {}, Name: {}, Age: {}, Grade: {}".format(*student_info))
        print()
def search_student():
    search_id = input("Enter Student ID to search: ")
    for student in students:
        if student["id"] == search_id:
            print(f"Found: {student}")
            return
        print("Student not found.\n")

        def main():
            while True:
                print("1. Add Student")
                print("2. View Students")
                print("3. Search Student by ID")
                print("4. Exit")
                choice = input("Enter choice: ")

                if choice == '1':
                    add_student()
                elif choice == '2':
                    view_students()
                elif choice == '3':
                    search_student()
                elif choice == '4':
                    print("Exiting system.")
                    break
                else:
                    print("Invalid choice. Try again.\n")



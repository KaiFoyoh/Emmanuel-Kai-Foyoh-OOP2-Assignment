from Operations import *
def test_delete_dependencies():
    # Clear any existing data
    books.clear()
    members.clear()

    # Reset member counters if that function exists
    if hasattr(members, "counters"):
        members.counters()

    # Add sample student data
    test_students = [
        {"id": "S001", "name": "Alice", "age": 20, "grade": "A"},
        {"id": "S002", "name": "Bob", "age": 22, "grade": "B"},
        {"id": "S003", "name": "Charlie", "age": 21, "grade": "C"},
    ]

    # Clear existing students and load new ones
    students.clear()
    students.extend(test_students)

    # Test 1: View all students
    print("=== Test 1: View Students ===")
    view_students()

    # Test 2: Search for an existing student
    print("=== Test 2: Search for Student S002 ===")
    search_id = "S002"
    found = False
    for student in students:
        if student["id"] == search_id:
            print(f"Found: {student}")
            found = True
        if not found:
            print("Student not found.\n")

 # Test 3: Search for a non-existing student
    print("=== Test 3: Search for Student S999 ===")
    search_id = "S999"
    found = False
    for student in students:
        if student["id"] == search_id:
            print(f"Found: {student}")
            found = True
            break
    if not found:
        print("Student not found.\n")



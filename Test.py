from Operations import *
from demo import *
class student:

def test_delete_dependencies():
    # Clear existing data
    books.clear()
    members.clear()

    # Optional: Reset member counters if such a function exists
    if hasattr(members, "counters"):
        members.counters()

    # Sample student data
    test_students = [
        {"id": "S001", "name": "Alice", "age": 20, "grade": "A"},
        {"id": "S002", "name": "Bob", "age": 22, "grade": "B"},
        {"id": "S003", "name": "Charlie", "age": 21, "grade": "C"},
    ]

    # Clear and load test students
    students.clear()
    students.extend(test_students)

    # Test 1: View all students
    print("=== Test 1: View Students ===")
    view_students()

    # Test 2: Search for existing student
    print("=== Test 2: Search for Student S002 ===")
    def test_search_existing():
        search_id = "S002"
        found = False
        for student in students:
            if student["id"] == search_id:
                print(f"Found: {student}")
                found = True
                break
        for student in students:
            if student["id"] == search_id:
                print(f"Found: {student}")
                found = True
                break
        for student in students:
            if student["id"] == search_id:
                print(f"Found: {student}")
                found = True
                for student in students:
                    if student["id"] == search_id:
                        print(f"Found: {student}")
                        found = True
                    for student in students:
                        if student["id"] == search_id:
                            print(f"Found: {student}")
                            found = True
                    if not found:
                        print("Student not found.\n")
                        test_search_existing()
# Test 3: Search for non-existing student
    print("=== Test 3: Search for Student S999 ===")
    def test_search_non_existing():
        search_id = "S999"
        found = False
        for student in students:
            if student["id"] == search_id:
                print(f"Found: {student}")
                found = True
            if not found:
                print("Student not found.\n")
            test_search_non_existing()








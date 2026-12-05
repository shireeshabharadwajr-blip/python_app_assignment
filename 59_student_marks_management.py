
class InvalidMarksError(Exception):
    pass

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"Name: {self.name}, Marks: {self.marks}"

    def __repr__(self):
        return f"Student('{self.name}', {self.marks})"


def manage_student_marks():
    while True:
        try:
            name = input("Enter student name: ")
            assert name.strip() != "", "Student name cannot be empty!"
            if not name.replace(" ", "").isalpha():
                raise ValueError("Student name should contain only letters!")
            marks = float(input("Enter marks (0-100): "))

            if not (0 <= marks <= 100):
                raise InvalidMarksError("Marks must be between 0 and 100.")

            student = Student(name, marks)

            with open("student_records.txt", "a") as f:
                f.write(str(student) + "\n")

            print("Record saved successfully.")
            print(student)

        except (ValueError, AssertionError, InvalidMarksError) as e:
            print("Error:", e)

        finally:
            choice = input("Do you want to enter another record? (y/n): ")
            if choice.lower() != 'y':
                break

manage_student_marks()

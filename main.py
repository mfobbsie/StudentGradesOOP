import re

# Regular expression for validating email addresses.
EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

# Normalize email by stripping whitespace and converting to lowercase.
def normalize_email(email):
    return email.strip().lower()

# Validate email format using regular expression.
def is_valid_email(email):
    return bool(re.fullmatch(EMAIL_REGEX, email))


class Student:
    # Initialize a student with name, email, and starting grades.
    def __init__(self, name, email, grade1, grade2, grade3):
        self.name = name
        self.email = normalize_email(email)
        self.grades = [grade1, grade2, grade3]

        # Validate email format.
        if not self.validate_email():
            raise ValueError("Invalid email address provided.")

    # Display student information.
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Grade Average: {self.average_grade()}")

    # Validate the student's email address.
    def validate_email(self):
        return is_valid_email(self.email)

    # Calculate average of all grades.
    def average_grade(self):
        return sum(self.grades) / len(self.grades)

    # Add one grade after validation.
    def add_grade(self, score):
        if not isinstance(score, int):
            raise ValueError("Grade must be an integer.")
        if score < 0 or score > 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades.append(score)

    # Return number of current grades.
    def grade_counter(self):
        return len(self.grades)

    # Remove the most recent grade.
    def remove_grade(self):
        if self.grades:
            self.grades.pop()
        else:
            print("No grades left to remove.")

    # Return the first and last grade.
    def first_and_last_grade(self):
        if not self.grades:
            return None, None
        return self.grades[0], self.grades[-1]

    # Return grades as an immutable tuple.
    def grades_tuple(self):
        return tuple(self.grades)

    # Count grades above 90.
    def high_score(self):
        count = sum(1 for grade in self.grades if grade > 90)
        return f"Our student received {count} score(s) above 90."


def prompt_for_grade(student_name, label):
    while True:
        raw_value = input(f"Enter {label} new grade for {student_name} (0-100): ").strip()
        try:
            score = int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number between 0 and 100.")
            continue

        if 0 <= score <= 100:
            return score

        print("Grade out of range. Please enter a number from 0 to 100.")


def main():
    # Create three students.
    student1 = Student("Mia", "mightymia@example.com", 85, 90, 78)
    student2 = Student("Mike", "catlover4life@example.com", 88, 92, 80)
    student3 = Student("Sara", "sarabobara@example.com", 90, 85, 88)

    # Add two new grades for each student.
    for student in (student1, student2, student3):
        new1 = prompt_for_grade(student.name, "first")
        new2 = prompt_for_grade(student.name, "second")
        student.add_grade(new1)
        student.add_grade(new2)

    # Display student information.
    for student in (student1, student2, student3):
        student.display_info()

    # Print unique grades across all students.
    all_grades = set()

    for student in (student1, student2, student3):
        all_grades.update(student.grades)

    print("Unique grades:", all_grades)

    # Print first and last grade for each student.
    for student in (student1, student2, student3):
        print(student.first_and_last_grade())

    # Remove one grade from each student and print updated tuples.
    for student in (student1, student2, student3):
        student.remove_grade()

    print(student1.grades_tuple())
    print(student2.grades_tuple())
    print(student3.grades_tuple())

    # Demonstrate tuple immutability.
    grades_tup = student1.grades_tuple()
    try:
        grades_tup[0] = 100
    except TypeError:
        print("Tuples are immutable—you cannot modify them.")

    # Store students by email.
    student_dict = {
        student1.email: student1,
        student2.email: student2,
        student3.email: student3,
    }

    # Retrieve a student by email.
    email_input = normalize_email(input("Enter an email address to retrieve student information: "))
    if is_valid_email(email_input):
        student = student_dict.get(email_input)
        if student:
            student.display_info()
        else:
            print("No student found with that email address.")
    else:
        print("Invalid email format. Please enter a valid email address.")

    # Count grades above 90 across all students.
    total_above_90 = sum(1 for student in (student1, student2, student3) for grade in student.grades if grade > 90)
    print(f"Our students have {total_above_90} grade(s) above 90.")

    # Print grade count for each student.
    for student in (student1, student2, student3):
        print(student.grade_counter())


if __name__ == "__main__":
    main()

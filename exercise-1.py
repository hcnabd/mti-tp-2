class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")

    def is_passed(self):
        return self.grade >= 10

    def __str__(self):
        status = "Passed" if self.is_passed() else "Failed"
        return f"Student({self.name}, Age: {self.age}, Grade: {self.grade}, Status: {status})"

student1 = Student("Houcine", 22, 15)
student2 = Student("Mohamed", 21, 9)
student3 = Student("Yacine", 23, 12)

students = [student1, student2, student3]

for s in students:
    s.display_info()
    print("Passed?" , "Yes" if s.is_passed() else "No")
    print("-" * 30)

for s in students:
    print(s)
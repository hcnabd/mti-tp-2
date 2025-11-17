class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        return f"{self.name} says: i wanna be kind"


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)   
        self.subject = subject

    def speak(self):
        return f"{self.name} says: smana jaya kayn intero"

    def teach(self):
        return f"{self.name} is teaching {self.subject}"


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)   
        self.grade = grade

    def speak(self):
        return f"{self.name} says: 3yit"
    def study(self):
        return f"{self.name} is studying for grade {self.grade}"


t = Teacher("Houcine", 99, "Computer Science")
s = Student("Karim", 20, "19")

print(t.speak())     
print(t.teach())

print(s.speak())     
print(s.study())

p = Person("Djihad", 30)
print(p.speak())     

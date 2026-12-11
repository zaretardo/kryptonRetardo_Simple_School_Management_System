from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    # ENCAPSULATION
    def get_age(self):
        return self.__age

    @abstractmethod
    def role(self):
        pass

class Student(Person):
    def study(self):
        print(self.name, "is studying")

    # POLYMORPHISM
    def role(self):
        print(self.name, "is a student")

class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")

    def role(self):
        print(self.name, "is a teacher")

class Principal(Person):
    def manage_school(self):
        print(self.name, "is managing the school")

    def role(self):
        print(self.name, "is the principal")

student1 = Student("Lina", 20)
teacher1 = Teacher("Mona", 30)
principal1 = Principal("Mr. X", 55)

people = [student1, teacher1, principal1]

for person in people:
    print("Name:", person.name)
    print("Age:", person.get_age())
    person.role()

    if isinstance(person, Student):
        person.study()

    elif isinstance(person, Teacher):
        person.teach()

    elif isinstance(person, Principal):
        person.manage_school()

    print()

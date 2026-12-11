from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    @abstractmethod
    def role(self):
        pass


class Student(Person):
    def study(self):
        print(self.name, "is studying")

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

print("Name:", student1.name)
print("Age:", student1.get_age())
student1.study()
student1.role()

print()

print("Name:", teacher1.name)
print("Age:", teacher1.get_age())
teacher1.teach()
teacher1.role()

print()

print("Name:", principal1.name)
print("Age:", principal1.get_age())
principal1.manage_school()
principal1.role()

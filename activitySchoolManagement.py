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


class GuidanceCounselor(Person):
    def assist_students(self):
        print(self.name, "is assisting students")

    def role(self):
        print(self.name, "is a guidance counselor")


counselor1 = GuidanceCounselor("Ms. Anna", 35)

print("Name:", counselor1.name)
print("Age:", counselor1.get_age())
counselor1.assist_students()
counselor1.role()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age


class Teacher(Person):
    def teach(self):
        print(self.name, "is teaching")


teacher1 = Teacher("Mona", 30)

print("Name:", teacher1.name)
print("Age:", teacher1.get_age())
teacher1.teach()

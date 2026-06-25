class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display(self):
        print(f"{self.title} - {self.author} ({self.year})")


book = Book("Clean Code", "Robert Martin", 2008)

book.display()


class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Salut, sunt {self.name}")


class Student(Person):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def introduce(self):
        print(f"Salut, sunt studenta pe numele {self.name} si am {self.age} ani!")


person = Person("Daniela")

person.introduce()

student = Student(person.name, 21)

student.introduce()


class User:
    def __init__(self, id, name, age):
        self.id = id
        self.name = name
        self.age = age

    def is_adult(self):
        return self.age >= 18


user = User(1, "Daniela", 21)

print(user.is_adult())

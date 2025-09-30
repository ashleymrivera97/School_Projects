class Person():
    def hello(self):
        print(f'Hello')

    # constructor method, everything here executes when object is initialized
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def __str__(self):
        return f'{self.name} {self.surname}'

class Student(Person):
    def __init__(self, name, surname, id):

        super().__init__(name, surname)

        self.id = id


ashley = Student('Ashley', 'Rivera', 101)

print(ashley.name)
class person:
    def __init__(self, name, surname, age):
        self.name = name
        self.surname = surname
        self._age = age

    def __str__(self):
        return f"Name: {self.name}\nsurname: {self.surname}\nage:{self._age}"


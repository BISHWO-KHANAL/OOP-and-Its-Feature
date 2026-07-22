# ---- implementation of : dir(), __init__, __str__ ----

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age})"

p = Person("Sagar", 22)
print(p)          # uses __str__
print(dir(p))     # lists all attributes/methods of object, including built-ins

#Purpose of __str__ in Python

#In Python, __str__ is a special (magic) method used to define the human-readable
#string representation of an object. It is automatically called when you use
#the str() function or print() on an object. Without it, Python falls back to
#showing the default memory address, which is less informative.

#When implemented, __str__ should return a string that is concise, readable,
# and conveys the essential information about the object. If __str__ is not defined, Python will use __repr__ instead.

class Person:
   def __init__(self, first_name, last_name, age):
       self.first_name = first_name
       self.last_name = last_name
       self.age = age
   def __str__(self):
       return f"Person({self.first_name}, {self.last_name}, {self.age})"
p = Person("John", "Doe", 25)
print(p) # Person(John, Doe, 25)
print(str(p)) # Person(John, Doe, 25)


# Here, print(p) internally calls p.__str__() to produce the output.
# Difference from __repr__
# __str__ → For end-users, readable format.
# __repr__ → For developers, unambiguous and often valid Python code.
# If __str__ is missing, __repr__ is used as a fallback.

class Product:
   def __init__(self, name, price, quantity):
       self.name = name
       self.price = price
       self.quantity = quantity
   def __str__(self):
       return f"{self.name:<15} RS.{self.price:>8.2f} Qty: {self.quantity}"
item = Product("BLDC MOTOR", 1299.99, 5)
print(item)

#__str__: User-friendly string representation.
#__repr__: Official representation, mainly for developers, often used for debugging.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"
print("supply the values")
x = int(input("enter the value of x coordinate: "))
y = int(input("enter the value of y coordinate: "))
pt = Point(x,y)
print(pt)
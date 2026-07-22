#In Python, the __init__ method is a special method known as a constructor.
#It is automatically called when a new instance of a class is created.
#The primary role of __init__is to initialize the attributes of the object with specific values.

# 1.
class Person:
    # __init__ method initializes the Person object
    def __init__(self, name, age):
        self.name = name  # Set the name attribute
        self.age = age    # Set the age attribute

# Creating an instance of Person
p = Person("Alice", 30)

# Accessing the object's attributes
print(p.name)
print(p.age)

# 2.
class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

# Create points with and without arguments
p1 = Point()
p2 = Point(3, 4)

print(p1.x, p1.y)  # Output: 0 0
print(p2.x, p2.y)
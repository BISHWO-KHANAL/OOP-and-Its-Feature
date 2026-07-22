# ---- encapsulation ----
'''bundling data and the methods that work on that data into one unit (a class),
 and restricting direct access to some of it so outside code can't mess with internal state directly.
 You interact through methods, not by poking the variables yourself'''

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance   # double underscore = privatize

    def deposit(self, amt):
        self.__balance += amt

    def get_balance(self):
        return self.__balance

acc = BankAccount(1000)
acc.deposit(500)
print(acc.get_balance())   # can't access acc.__balance directly from outside


# ---- polymorphism ----
#same method name behaving differently
#depending on which object calls it. One interface, many implementations.

class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Bark"

class Cat(Animal):
    def sound(self):
        return "Meow"

for a in [Dog(), Cat()]:
    print(a.sound())   # same method name, different behavior

# Inheritance+ Polymorphism case
import math

# Base/Parent class for shapes
class Shape:
    def area(self):
                             #Calculate area of the shape
        raise NotImplementedError("Subclasses must implement this method")
# the subclasses created from base class must implement the base class method
# otherwise error occurs
# Derived class for rectangle
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        """Calculate area of rectangle"""
        return self.length * self.breadth

# Derived class for circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Calculate area of circle"""
        return math.pi * self.radius ** 2

# Derived class for triangle
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        """Calculate area of triangle"""
        return 0.5 * self.base * self.height

# Function demonstrating polymorphism
def print_area(shape):
    """Prints the area using polymorphism"""
    print(f"The area of the {shape.__class__.__name__} is {shape.area():.2f}")

if __name__ == "__main__":
    shapes = [
        Rectangle(5, 10),
        Circle(7),
        Triangle(6, 8)
    ]

    for shape in shapes:
        print_area(shape)

# __name__ attribute of the class  holds the name of the class as string
# shape._class_ : retrives the class/type of the object shape. its equivalent to
# type(shape) but gives direct access to the call itself.

# Every object in Python has a special attribute __class__,
# which refers to the class (or type) of the object.
shape_ = 10
print(shape_.__class__)  # Output: <class 'int'>


shape_ = 10
print(shape_.__class__.__name__)  # Output: 'int'
#This extracts just the name of the
#class as a string, without the <class> wrapper.



'''
shape.__class__.__name__ → Gets the class name of the object as a string.
[shape.__class__.__name__] → Puts the class name inside a list, often for
 display or logging purposes.
Common in debugging or dynamic type handling in Python programs.'''
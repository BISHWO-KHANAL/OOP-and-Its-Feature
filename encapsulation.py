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

"""10 * (1/0)"""

#Inbuild Exception

"""
4 + spam*3
Traceback (most recent call last):"""


"""while True:
    try:
        n=int(input("Enter the Number  : "))
        p=n/0
    except ValueError:
        print("enter a valid number")
    except ZeroDivisionError as err:
        print("this is error :", err )"""
#Raise Exception 
"""try:
    result = 10 / 0
except ZeroDivisionError:
    print("Logging error...")
    raise"""

"""try:
    open("database.sqlite")
except OSError:
    raise RuntimeError("unable to handle error")"""

#Exception Chaining 

"""def fun():
    raise ConnectError

try:
    fun()
except ConnectError:
    raise DBconnectionError from ConnectError"""
"""
try:
    open('database.sqlite')
except OSError:
    raise RuntimeError from None"""

#uSER DESIFN EXCEPTION

class InvalidAgeException(Exception):
    pass


n=-3
if n<0:
    raise InvalidAgeException("Enter age greate then zero")


✅ Definition

Programs can create their own exceptions by defining a new class.

Custom exceptions should be derived from:

Exception
✅ Syntax
class MyError(Exception):
    pass
✅ Raising Custom Exception
raise MyError("Something went wrong")
✅ Handling Custom Exception
try:
    raise MyError("Error occurred")
except MyError as e:
    print(e)
✅ Custom Exception with Attributes
class PaymentError(Exception):
    def __init__(self, amount):
        self.amount = amount

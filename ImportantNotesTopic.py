
✅ What are Keyword Arguments?

Instead of passing values by position, you pass using:

parameter = value

Example:

def parrot(voltage, state='a stiff', action='voom', type='Norwegian Blue'):
    print(voltage, state, action, type)

Valid calls:

parrot(1000)                         # positional
parrot(voltage=1000)                 # keyword
parrot(voltage=1000, action="VOOM")  # keyword
parrot("1000", state="dead")         # mix
❌ Invalid Calls
parrot()                    # missing required argument
parrot(voltage=5, "dead")   # positional after keyword ❌
parrot(110, voltage=220)    # duplicate value ❌
parrot(actor="John")        # unknown keyword ❌

👉 Rules:

Positional arguments must come before keyword arguments.

A parameter cannot get value twice.

Keyword name must match function parameter.

🔹 *args and **kwargs
def cheeseshop(kind, *args, **kwargs):
    print(kind)
    print(args)      # tuple
    print(kwargs)    # dictionary

Call:

cheeseshop("Limburger",
           "Very runny",
           shopkeeper="Michael",
           client="John")

Output:

Limburger
('Very runny',)
{'shopkeeper': 'Michael', 'client': 'John'}

👉 *args → extra positional → tuple
👉 **kwargs → extra keyword → dictionary

Order must be:

normal → *args → **kwargs
🔹 4.9.3 Special Parameters

Python allows controlling how arguments are passed.

Syntax:

def f(pos1, pos2, /, pos_or_kwd, *, kwd1, kwd2):
Symbol	Meaning
/	Positional-only
*	Keyword-only
1️⃣ Positional-only (before /)

Must pass by position.

def add(a, b, /):
    return a + b

add(2, 3)        ✅
add(a=2, b=3)    ❌
2️⃣ Positional OR Keyword (normal)

After / and before *

def greet(name):
    print(name)

greet("Ash")      ✅
greet(name="Ash") ✅
3️⃣ Keyword-only (after *)

Must use keyword.

def student(name, *, age):
    print(name, age)

student("Ash", age=22)  ✅
student("Ash", 22)      ❌
🔹 Full Combined Example
def demo(a, b, /, c, *, d):
    print(a, b, c, d)
Parameter	Type
a, b	Positional-only
c	Positional OR keyword
d	Keyword-only

Valid:

demo(1, 2, 3, d=4)
demo(1, 2, c=3, d=4)

Invalid:

demo(a=1, b=2, c=3, d=4) ❌
demo(1, 2, 3, 4)         ❌


---------------------------------
📦 1. Package = Folder of Modules


Module = .py file
Package = folder containing modules

Example:

effects/
 ├── __init__.py
 ├── echo.py
 ├── bass.py
🔹 2. Dotted Import
import effects.echo

Meaning:

effects → package
echo → module

Use:

effects.echo.apply_echo()
🔹 3. Import Styles
Full import
import effects.echo
effects.echo.apply_echo("song")
Submodule import
from effects import echo
echo.apply_echo("song")
Direct function import
from effects.echo import apply_echo
apply_echo("song")
🔹 4. Role of __init__.py

Makes Python treat folder as package.

Can be empty:

# __init__.py

Or can control exports.

🔹 5. __all__ (Public API)

Defined inside:

__init__.py

Example:

__all__ = ["echo", "bass"]

Now:

from effects import *

Imports only:

✔ echo
✔ bass
❌ reverb (even if file exists)

🔹 6. Without __all__
from effects import *

Does NOT import all modules automatically.

Only imports:

✔ things defined in __init__.py
✔ already imported modules

🔹 7. Shadowing Problem ⚠

Inside:

# __init__.py

__all__ = ["reverse"]

def reverse(song):
    return song[::-1]

If reverse.py also exists → function overrides module.

Module becomes inaccessible ❌

🔹 8. Why import * is Bad

Avoid in real projects because:

❌ unclear
❌ hidden dependencies
❌ name conflicts

Better:

from effects import echo
🔹 9. Relative Import (Inside Package)

Inside:

effects/reverb.py

Use:

from . import echo

. = same package

Parent package
from ..filters import equalizer
🔹 10. Absolute Import

Used in main file:

from effects import echo

Main file cannot use relative imports ❌

🔹 11. Real Example

Structure:

music_app/
 ├── main.py
 ├── effects/
 │     ├── __init__.py
 │     ├── echo.py
 │     ├── bass.py
 │     ├── reverb.py

Inside __init__.py:

__all__ = ["echo", "bass"]

Inside main.py:

from effects import *

echo.apply_echo("Song")   ✅
bass.boost_bass("Song")   ✅
reverb.add_reverb("Song") ❌



----------------------------

6.1.3. “Compiled” Python files
To speed up loading modules, Python caches the compiled version of each module in the __pycache__ directory under the name module.version.pyc, where the version encodes the format of the compiled file; it generally contains the Python version number. For example, in CPython release 3.3 the compiled version of spam.py would be cached as __pycache__/spam.cpython-33.pyc. This naming convention allows compiled modules from different releases and different versions of Python to coexist.

Python checks the modification date of the source against the compiled version to see if it’s out of date and needs to be recompiled. This is a completely automatic process. Also, the compiled modules are platform-independent, so the same library can be shared among systems with different architectures.

Python does not check the cache in two circumstances. First, it always recompiles and does not store the result for the module that’s loaded directly from the command line. Second, it does not check the cache if there is no source module. To support a non-source (compiled only) distribution, the compiled module must be in the source directory, and there must not be a source module.

Some tips for experts:

You can use the -O or -OO switches on the Python command to reduce the size of a compiled module. The -O switch removes assert statements, the -OO switch removes both assert statements and __doc__ strings. Since some programs may rely on having these available, you should only use this option if you know what you’re doing. “Optimized” modules have an opt- tag and are usually smaller. Future releases may change the effects of optimization.

A program doesn’t run any faster when it is read from a .pyc file than when it is read from a .py file; the only thing that’s faster about .pyc files is the speed with which they are loaded.

The module compileall can create .pyc files for all modules in a directory.



--------------------------

🔹 Executing Modules as Scripts (__name__ == "__main__")

In Python, a file can behave in 2 ways:

Mode	When it happens
Script	When run directly
Module	When imported
🔹 What happens when you run:
python fibo.py

Python sets:

__name__ = "__main__"

But when imported:

import fibo

Python sets:

__name__ = "fibo"
🔹 Why this is useful?

We can control:

👉 Run some code only when file is executed directly
👉 Do NOT run when imported

🔹 Syntax
if __name__ == "__main__":
    # runs only when file executed directly
🔹 Example
fibo.py
def fib(n):
    a, b = 0, 1
    while a < n:
        print(a, end=" ")
        a, b = b, a+b

if __name__ == "__main__":
    import sys
    fib(int(sys.argv[1]))
🔹 Case 1: Run Directly
python fibo.py 50

Output:

0 1 1 2 3 5 8 13 21 34

✔ Code inside if __name__ == "__main__" runs

🔹 Case 2: Import in Another File
import fibo

❌ Command-line code does NOT run
✔ Only functions are available

🔹 Real Use Cases
Use	Why
CLI tools	Make file runnable
Testing	Run test code
Debugging	Quick checks
Reusable modules	Avoid auto execution
🔹 Memory Trick 🧠
Run directly → __main__
Import → module name
🔹 Interview One-Liner

👉 if __name__ == "__main__" prevents execution when module is imported.


-------------------------------------

📦 First understand: Python Packages

Suppose you have this folder structure:

sound/
│
├── __init__.py
├── effects/
│   ├── __init__.py
│   └── echo.py
│
├── filters/
│   ├── __init__.py
│   └── equalizer.py
│
└── formats/
    ├── __init__.py

Here:

sound = main package

effects, filters, formats = sub-packages

echo.py, equalizer.py = modules

✅ Absolute Import

This is the full path from root.

Example:

from sound.effects import echo

➡️ Meaning:

Go to sound → effects → echo

Like a full address:

India → Delhi → Street → House

This works from anywhere in the project.

✅ Relative Import

Relative import means:

👉 Import based on current location

Instead of full path, we use dots .

Dot meaning:
Symbol	Meaning
.	Current folder
..	One folder up
...	Two folders up
Example 1: Inside effects/surround.py

If this file wants to import echo.py (same folder):

from . import echo

Means:

➡️ From current folder import echo

Example 2: Import from parent package
from .. import formats

Means:

➡️ Go one level up (from effects → sound)
➡️ Import formats

Example 3: Import from sibling package
from ..filters import equalizer

Means:

➡️ Go up to sound
➡️ Then go into filters
➡️ Import equalizer

❗ VERY IMPORTANT LINE

Relative imports are based on the name of the current module’s package.



---------------------------------------------------------------------

🔹 1. f-Strings (Modern & Easiest)

Start the string with f

Put variables inside {}

year = 2016
event = "Referendum"

print(f"Results of the {year} {event}")

Output:

Results of the 2016 Referendum

👉 Python replaces {year} and {event} with values.

You can even use expressions:

a = 10
b = 5
print(f"Sum is {a + b}")

Output:

Sum is 15

💡 Best method in modern Python ✅

🔹 2. .format() Method (Older but Powerful)

Instead of putting variables directly, we place {} and pass values later.

yes_votes = 42572654
total_votes = 85705149
percentage = yes_votes / total_votes

print("{:-9} YES votes {:2.2%}".format(yes_votes, percentage))

Output:

 42572654 YES votes 49.67%
What happened here?
Code	Meaning
:-9	Give space of 9 digits
2.2%	Convert to percentage with 2 decimal places

So:

0.4967 → 49.67%

💡 Used when you need alignment / spacing

🔹 3. Manual Formatting (Old Style)

You can build strings manually:

name = "Ashhh"
age = 25

print("My name is " + name + " and I am " + str(age))

But this becomes messy 😅

🔹 4. str() vs repr() (Important 🔥)

Both convert data → string
But for different purposes.

✅ str() → Human Friendly
s = "Hello"
print(str(s))

Output:

Hello

Used for display

✅ repr() → Debug Friendly

Shows actual internal form

s = "Hello"
print(repr(s))

Output:

'Hello'

Notice 👉 quotes added

Another example:

hello = "hello\n"
print(str(hello))
print(repr(hello))

Output:

hello
'hello\n'

👉 repr() shows hidden things like:

\n (newline)

quotes

escape characters

Used for debugging 🛠

Example:

x = 32.5
y = 40000

print("Value of x is " + repr(x) + " and y is " + repr(y))

Output:

Value of x is 32.5 and y is 40000
🔹 5. Template Strings (Simplest but Limited)

From string module.

Uses $ instead of {}

from string import Template

t = Template("Hello $name")
print(t.substitute(name="Ashhh"))

Output:

Hello Ashhh

Works like dictionary:

data = {'name': 'Ashhh', 'age': 25}
t = Template("Name: $name Age: $age")

print(t.substitute(data))

Output:

Name: Ashhh Age: 25

💡 Very easy but less control over formatting.

🔹 Summary (When to Use What?)
Method	Use When
f-strings	Best & modern (use this mostly) ✅
.format()	When alignment/format needed
str()	For user display
repr()	For debugging
Template	Simple substitution


----------------------------
🔹 f-Strings (Formatted String Literals)

Use f before string and write variables inside {}

name = "Ashhh"
print(f"My name is {name}")
🔹 Format Specifier :

Used to control output format

import math
print(f"{math.pi:.3f}")

👉 .3f → 3 decimal places
Output → 3.142

🔹 Width / Alignment
print(f"{name:10}")   # reserve 10 spaces
print(f"{num:10d}")   # integer with width

Align text:

Symbol	Meaning
<	Left
>	Right
^	Center

Example:

print(f"{name:<10}")
print(f"{name:^10}")
🔹 Conversion Flags
Flag	Converts Using
!s	str()
!r	repr()
!a	ascii()
print(f"{name!r}")   # shows quotes
🔹 Debugging =

Prints variable name + value

x = 10
print(f"{x=}")

Output:

x=10
🔹 Common Formats
Format	Use
.2f	2 decimal float
10	Width 10
%	Percentage
print(f"{0.456:.2%}")  # 45.60%
🔹 Summary

{} → insert value

: → formatting

.2f → decimals

!r → debug view

= → auto debug print



"""from string import Template


name="ashhh"
age=34


a = Template("name : $name and age : $age")

result = a.substitute(name=name, age=age)

print(result)
"""
#we can format string in diffrent way"

#1.Using f'
table = {'Sjoerd': 4127, 'Jack': 4098, 'Dcab': 7678}

for name,number in table.items():
    print(f'{name!a:2}      ==>    {number:10d}')

#2. Using .formnat
name="ashhh"
age=23

print("my name sis{} i am {} old".format(name,age))

price = 45.678

print(f"{price:.2f}")   # 45.68
print(f"{price:10.2f}") # padded
print(f"{price:<10.2f}") # left
print(f"{price:^10.2f}") # center


name = "Ashhhhh"
age = 25

print("Name: {name}, Age: {age}".format(**vars()))


JSON Module
import json

Used for:

Process	Meaning
Serialization	Python → JSON
Deserialization	JSON → Python
🔹 9. Convert Python → JSON String
x = [1, "simple", "list"]
json.dumps(x)

Output:

'[1, "simple", "list"]'
🔹 10. Save JSON to File
data = {"name": "Ashhh", "role": "Developer"}

with open("data.json", "w") as f:
    json.dump(data, f)
🔹 11. Read JSON from File
with open("data.json", "r") as f:
    data = json.load(f)


------------------------------------------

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


        --------------------------


        finally is used for cleanup code that must run no matter what happens.

It executes:

✔️ Whether exception occurs or not
✔️ Whether handled or not
✔️ Even if return, break, or continue happens

✅ Basic Example
try:
    raise KeyboardInterrupt
finally:
    print("Goodbye!")

✔️ finally runs always

✅ Execution Flow
Situation	finally runs?
No exception	✅ Yes
Exception handled	✅ Yes
Exception not handled	✅ Yes
Return in try	✅ Yes
Break / Continue	✅ Yes
✅ If Exception NOT handled

Exception is re-raised after finally executes

✅ Example
def divide(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        print("Division by zero")
    finally:
        print("Cleanup done")


        --------------

with open : auto clean same as java try-close:
    🔹 Problem First ❌ (Without Cleanup)

Look at this code:

for line in open("myfile.txt"):
    print(line, end="")

It works ✅
But there is a hidden issue ⚠️

👉 The file remains OPEN after execution

Python may close it later…
But we don’t know when

In:

Small scripts → OK

Large apps / servers → ❌ Dangerous

Because it can cause:

🚨 Memory leak
🚨 File lock issue
🚨 Resource exhaustion
🚨 Server crash

🔹 Traditional Solution ✔ (Using finally)

Earlier we solved this using:

try:
    f = open("myfile.txt")
    for line in f:
        print(line, end="")
finally:
    f.close()

This ensures:

✅ File closes always
Even if error occurs

But this is:

❌ Long
❌ Easy to forget
❌ Not clean

🔹 Modern Python Solution ⭐ → with

Python gives Predefined Cleanup

Objects like:

Files

DB connections

Locks

Network sockets

Know how to clean themselves.

So we use:

with open("myfile.txt") as f:
    for line in f:
        print(line, end="")
🔹 What happens internally?

Behind the scenes:

Python does this:

f = open("myfile.txt")
try:
    for line in f:
        print(line, end="")
finally:
    f.close()



-------------------------------------


Raising Multiple Unrelated Exceptions
✅ Problem

Sometimes multiple errors occur together (e.g., parallel tasks, batch jobs).

Normally Python stops at first error ❌
But we may want to:

✔ Continue execution
✔ Collect all errors
✔ Raise them together

✅ Solution → ExceptionGroup

Used to raise multiple exceptions at once.

raise ExceptionGroup("Errors occurred", [OSError(), SystemError()])

It behaves like a normal exception.

✅ Handling Multiple Errors → except*

Use except* to handle specific errors inside the group.

try:
    f()
except* OSError:
    print("Handled OS error")
except* SystemError:
    print("Handled System error")

✔ Handles matching errors
✔ Remaining errors continue

✅ Real-world Pattern

Used in:

Concurrency

Testing frameworks

Batch processing

excs = []

for test in tests:
    try:
        test.run()
    except Exception as e:
        excs.append(e)

if excs:
    raise ExceptionGroup("Failures", excs)
🔹 8.10 Enriching Exceptions with Notes
✅ Problem

Sometimes error message alone is not enough.

We need context like:

Which iteration failed?

Which module failed?

Which user caused error?

✅ Solution → add_note()

Adds extra information to exception.

try:
    raise TypeError("Bad type")
except Exception as e:
    e.add_note("Occurred in login module")
    raise

Output includes:

✔ Original error
✔ Extra notes

✅ Useful with ExceptionGroup
except Exception as e:
    e.add_note(f"Failed at iteration {i}")
    excs.append(e)

Helps track where each error happened.



Class in pythons =======================================
Class (Python)

A class is a blueprint to create objects.

It bundles:
✅ Data (variables)
✅ Functions (methods)

Example:

class Student:
    pass
🔹 Object

An object is an instance of a class.

s1 = Student()
🔹 __init__ Method

It is a constructor.

Runs automatically when object is created.

Used to initialize object data.

class Student:
    def __init__(self, name):
        self.name = name
🔹 self Keyword

Refers to the current object.

Used to store values inside object.

self.name = name

Without self, Python won’t know where to store data.

🔹 Behind the Scene

When you write:

s1 = Student("Ashish")

Python internally does:

Student.__init__(s1, "Ashish")

So:

👉 self = s1

🔹 Purpose of __init__

Without it ❌

s1 = Student()
s1.name = "Ashish"

With it ✅

s1 = Student("Ashish")

Cleaner & automatic.


=============Namespace===============================
1. Names vs Objects

Variable = name (label)

Data = object

a = [1,2]
b = a

Both point to SAME object → called aliasing

✔ Changes in mutable object affect both

🔹 2. Mutable vs Immutable
Type	Changeable?
int, str, tuple	❌ Immutable
list, dict, set	✅ Mutable
🔹 3. Namespace

👉 Namespace = name → object mapping

Types:

Built-in → print(), len()

Global → module level variables

Local → inside function

Class → inside class

🔹 4. Scope (Where Python looks for variable)

Python follows LEGB Rule

Order	Scope
L	Local
E	Enclosing
G	Global
B	Built-in
🔹 5. global Keyword

Modify global variable inside function.

x = 5
def f():
    global x
    x = 10
🔹 6. nonlocal Keyword

Modify enclosing function variable.

def outer():
    x = 5
    def inner():
        nonlocal x
        x = 10
🔹 7. Assignment Rule

Assignment does ❌ NOT copy object

It only binds name.

b = a   # no copy
🔹 8. del Statement

Removes name, not object.

del x
🔹 9. Passing in Python

Python uses:

👉 Pass by Object Reference

Case	Result
Immutable → reassignment	❌ no change outside
Mutable → modification	✅ change outside
🔹 10. Key Rule

Modify object → original changes

Reassign variable → original safe

🔹 One-Line Summary



a=[5,7,6]
b=a
b.append(4)

print(id(a))
print(id(b))


print(a)
print(b)

output of this code
a address :1439841360000
b address :1439841360000
print a :[5, 7, 6, 4]
print b :[5, 7, 6, 4]




====================================================================


📘 Python Scope Notes – Local vs Nonlocal vs Global
🔹 1. Python Variable Scopes

Python searches variables using:

✅ LEGB Rule
Level	Meaning
L	Local (inside current function)
E	Enclosing (outer function)
G	Global (outside all functions)
B	Built-in

Python checks in this order.

🔹 2. Types of spam in this program

We created 3 possible spam variables

Type	Created where	Keyword
Local spam	inside do_local()	no keyword
Enclosing spam	inside scope_test()	nonlocal can modify
Global spam	outside all functions	global modifies
🔹 3. Code Flow Summary
Step 1 — Enclosing variable created

Inside scope_test():

spam = "test spam"

👉 This is Enclosing scope variable

Step 2 — Local function
def do_local():
    spam = "local spam"

✔️ Creates NEW local spam
❌ Does NOT change outer spam

After running:

spam = "test spam"  (unchanged)
Step 3 — Nonlocal function
def do_nonlocal():
    nonlocal spam
    spam = "nonlocal spam"

✔️ Changes enclosing variable

Now:

scope_test spam = "nonlocal spam"
Step 4 — Global function
def do_global():
    global spam
    spam = "global spam"

✔️ Creates/changes global variable
❌ Does NOT change enclosing spam

Now we have:

Scope	Value
Enclosing (scope_test)	nonlocal spam
Global	global spam
🔹 4. Why enclosing spam not changed?

Because:

👉 global works only in global scope
👉 It does NOT affect outer function variables

So both exist separately.

Same name ≠ same variable

🔹 5. LEGB Lookup in Print

Inside function:

print(spam)

Python finds enclosing spam first → prints:

nonlocal spam

Outside function:

print(spam)

Python finds global spam → prints:

global spam
🔹 6. Final Output Meaning
Line	Reason
After local assignment → outer not changed	
After nonlocal assignment → outer changed	
After global assignment → global created, outer unchanged	
In global scope → prints global spam



def scope_test():
    spam = "test spam"
    def do_local():
        spam = "local spam"
        print("spam inside do_local",spam)
        print("spam inside do_local",id(spam))

    def do_nonlocal():
        nonlocal spam
        spam = "nonlocal spam"
        print("spam inside do_nonlocal",spam)
        print("spam inside do_local",id(spam))

    def do_global():
        global spam
        spam = "global spam"
        print("spam inside do_global",spam)
        print("spam inside do_local",id(spam))

    
    do_local()
    print("After local assignment:", spam)
    print("after local assigment id",id(spam))
    do_nonlocal()
    print("After nonlocal assignment:", spam)
    print("After nonlocal assignment",id(spam))
    do_global()
    print("After global assignment:", spam)
    print("After global assignment",id(spam))

scope_test()
print("In global scope:", id(spam))



🔹 First: What your program proved

Each time spam changes, the id changes.

That means:

👉 Python is NOT modifying the same object
👉 It is pointing the name spam to a NEW object

So scope decides which spam name is used, not which value is changed.

🔹 Now let’s correct your statements

You said:

local is local scope then don't change any outside variable

✅ CORRECT

def do_local():
    spam = "local spam"

This creates a new local variable

It does NOT touch:

scope_test spam ❌

global spam ❌

After function ends → destroyed

🔹 You said:

nonlocal can override just outside variable of method

✅ CORRECT (small wording fix)

nonlocal modifies the nearest enclosing function variable

So:

def do_nonlocal():
    nonlocal spam
    spam = "nonlocal spam"

This changes:

scope_test → spam

Not global.

🔹 You said:

when global variable it not override any variable create outside all function

Almost correct ❗ Let's fix:

👉 global does NOT override enclosing variables

Instead:

It refers ONLY to:

module-level variable (outside all functions)
🔹 Important behavior of global
global spam
spam = "global spam"

This does:

✔️ If global spam exists → modify it
✔️ If global spam does NOT exist → create it

It does NOT touch:

local ❌

enclosing ❌

🔹 So YES — this is correct:

global create outside all function a new variable if not exists

✅ 100% correct

🔹 Final Scope Power Table
Scope	Can create?	Can override?
Local	inside function	only itself
Nonlocal	no	enclosing variable
Global	yes (if not exist)	global only



classs----------============---------------

📦 What Happens When Python Sees a Class?

When Python enters:

class Student:
Step 1 → New Namespace Created

Think of namespace = temporary box

Python creates an empty box to store everything inside class.

Step 2 → Everything inside goes into that box

Example:

class Student:
    name = "Ash"
    
    def say_hello(self):
        print("Hello")

Inside the box now:

Name	Value
name	"Ash"
say_hello	function

So class body = data + functions stored together

Step 3 → Class Ends → Python Wraps the Box

When class finishes, Python:

✔️ Converts that namespace into a class object

So now:

Student

becomes a real thing in memory.

Step 4 → Class Name Gets Assigned

Like variable assignment:

Student = <that class object>

Now you can use it.

🏗️ Example Flow
class Car:
    wheels = 4
    
    def drive(self):
        print("Driving")

Python internally does:

Create empty namespace { }

Add:

wheels → 4
drive → function

Wrap into class object

Assign to name Car

Now:

print(Car.wheels)

Output:

4



🔹 Final Flow

Python sees class

Creates new namespace

Stores variables & functions inside it

Ends class

Builds class object

Assigns it to class name

📌 In simple words:

Class = Namespace creator + Object builder


1. Two Operations

✅ Attribute Reference

Access class variables / methods

MyClass.i
MyClass.f
MyClass.__doc__

You can also modify:

MyClass.i = 100

✅ Instantiation (Object Creation)

Create object using:

x = MyClass()
2. __init__() Constructor

Runs automatically when object is created.

Used to initialize data.

class MyClass:
    def __init__(self):
        self.data = []
3. Constructor with Arguments

Values can be passed while creating object.

class Complex:
    def __init__(self, real, imag):
        self.r = real
        self.i = imag

x = Complex(3.0, -4.5)

🔑 Key Points

MyClass.i → Access attribute

MyClass() → Create object

__init__() → Auto runs on object creation

self → Refers to current object


=================
Instance Object = Real Object

When you create:

x = MyClass()

👉 x is called an instance object

Now what can we do with x?

Only 2 things:

✅ Store data inside it
✅ Use functions of the class

🔸 1. Data Attributes (Object Variables)

These are variables that belong to the object.

In Python ❗
You don't declare them.

They are created when you assign value.

Example:
x.counter = 1

Now object x has a variable called counter

Python creates it automatically.

Loop Example:
x.counter = 1

while x.counter < 10:
    x.counter = x.counter * 2

print(x.counter)

Steps:

1 → 2 → 4 → 8 → 16

Output:

16

Now delete it:

del x.counter

Now counter no longer exists.

✔ Created
✔ Used
✔ Deleted

Just like local variables.

🔸 2. Methods (Object Functions)

Methods = functions that belong to the class

Example Class:
class MyClass:
    def f(self):
        print("Hello")

Create object:

x = MyClass()

Now:

x.f()

works ✅

Because f exists in class.

But:

x.i

❌ Error

Because class does NOT have function i

🔥 Important Point

Class function ≠ Object method

Expression	Meaning
MyClass.f	Just a function
x.f	Method (function linked to object x)

Variable/Attribute
In Python ❗
You don't declare them.

They are created when you assign value.

class MyClass:
    def f(self):
        print("Hello")



b=MyClass()

b.f()

b.i=1

while b.i<10:
    b.i=b.i*2
    print(b.i)

==================================

1. Class Variable vs Instance Variable
✅ Class Variable

Shared by ALL objects

Defined outside __init__

Same value for every object

class Dog:
    kind = 'canine'   # class variable

All dogs are "canine" → so it is shared.

✅ Instance Variable

Unique for EACH object

Defined inside __init__ using self

def __init__(self, name):
    self.name = name   # instance variable

Each dog has its own name → so separate.

🔹 Example
d = Dog('Fido')
e = Dog('Buddy')
Variable	d value	e value	Shared?
kind	canine	canine	✅ Yes
name	Fido	Buddy	❌ No
🔹 2. The BIG Mistake (Mutable Class Variable)

❌ Wrong way:

class Dog:
    tricks = []   # ❌ class variable (shared list)

    def __init__(self, name):
        self.name = name

    def add_trick(self, trick):
        self.tricks.append(trick)

Now:

d = Dog('Fido')
e = Dog('Buddy')

d.add_trick('roll over')
e.add_trick('play dead')

Output:

print(d.tricks)
['roll over', 'play dead']

😱 Why?

Because list is shared.

Memory looks like:

Dog.tricks  →  ONE LIST
                ↑    ↑
               d     e

Both objects are using SAME list.

🔹 3. Correct Way ✅

Each object should get its own list.

✔ Put it inside __init__

class Dog:

    def __init__(self, name):
        self.name = name
        self.tricks = []   # instance variable

    def add_trick(self, trick):
        self.tricks.append(trick)

Now:

d = Dog('Fido')
e = Dog('Buddy')

d.add_trick('roll over')
e.add_trick('play dead')

Output:

print(d.tricks)  # ['roll over']
print(e.tricks)  # ['play dead']

✔ Separate lists created.

Memory now:

d.tricks → ['roll over']
e.tricks → ['play dead']
🔹 Golden Rule 🧠
Use Case	Use
Same value for all objects	Class Variable
Unique value per object	Instance Variable
Mutable data (list, dict)	ALWAYS Instance Variable



Instance vs Class Priority (MOST IMPORTANT)

Python checks attributes in this order:

1️⃣ Instance
2️⃣ Class

Meaning:

👉 If both have same name → instance wins

Example from your text:

class Warehouse:
    purpose = 'storage'
    region = 'west'

w1 = Warehouse()
print(w1.region)   # west (from class)

w2 = Warehouse()
w2.region = 'east'
print(w2.region)   # east (instance overrides class)

Why?

Because:

w2 → has its own region
So Python stops searching

Lookup flow:

w2.region → found in instance ✅
          → class not checked ❌


          =========================================


📝 1. Instance vs Class Attribute Priority

Python checks attributes in this order:

Instance → Class

If same attribute exists in both → instance value is used.

Example:

class A:
    x = 10

obj = A()
obj.x = 20

print(obj.x)  # 20 (instance wins)
📝 2. Class Variable vs Instance Variable
Type	Where defined	Shared?
Class Variable	Outside init	Yes
Instance Variable	Inside init	No

Example:

class A:
    x = []  # shared

class B:
    def __init__(self):
        self.x = []  # personal

Use:

✔ Class → shared data
✔ Instance → personal data

📝 3. No Real Data Hiding in Python

Python does NOT enforce private variables.

Everything is accessible.

Convention used:

_single  → internal use
__double → name mangling

Example:

class A:
    def __init__(self):
        self._safe = 1
        self.__hidden = 2
📝 4. Clients Can Add Attributes Dynamically

Objects are open.

You can add new attributes anytime.

obj.new = 100

Does not affect class methods unless name conflicts.

📝 5. self is Just a Convention

self is NOT a keyword.

It just represents:

👉 Current object

This works but is bad practice:

def __init__(me):

Always use self for readability.

📝 6. Methods are Functions Inside Class

Any function inside class becomes a method.

Even this works:

def f(self):
    return 10

class A:
    fun = f

Now:

A().fun()
📝 7. Methods Call Other Methods Using self

Inside class always use:

self.method()

Example:

class A:
    def a(self):
        print("A")

    def b(self):
        self.a()
📝 8. Methods Use Global Scope

Methods can access:

✔ Imports
✔ Global variables
✔ Functions outside class

Example:

import math

class Circle:
    def area(self,r):
        return math.pi*r*r

Class is NOT global scope.

📝 9. Everything is an Object

Every value has a class/type.

You can check:

print(obj.__class__)

Example:

<class '__main__.Animal'>

Even:

✔ int
✔ list
✔ function
✔ class

are objects.



✅ What is Inheritance?

Inheritance allows a class (child) to reuse properties and methods of another class (parent).

This helps in:

Code reuse

Better organization

Extending functionality

🔹 Syntax of Inheritance
class DerivedClass(BaseClass):
    statements

Example:

class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    pass

Here:

👉 Dog inherits from Animal

🔹 How Python Resolves Attributes

When you call:

d = Dog()
d.speak()

Python searches in this order:

Dog class

Animal class

Parent of Animal (if any)

This process continues up the inheritance chain.

🔹 Derived Class Execution

Creating a derived class works just like a normal class.

When Python creates it:

✔ It remembers the base class
✔ Uses it when something is missing in child

🔹 Method Overriding

Child class can replace parent method.

class Dog(Animal):
    def speak(self):
        print("Dog barks")

Now child version runs instead of parent version.

🔹 Extending Parent Method

Instead of replacing, child can extend parent method.

class Dog(Animal):
    def speak(self):
        super().speak()
        print("Dog barks")

super() calls the parent method safely.

🔹 Important Functions
🔸 isinstance()

Checks if object belongs to class or its parent

isinstance(d, Animal)   # True
🔸 issubclass()

Checks class relationship

issubclass(Dog, Animal)   # True

Example:

issubclass(bool, int)   # True
🔹 Multiple Inheritance

Python allows a class to inherit from more than one parent.

Syntax:
class Child(Base1, Base2):
    pass

Example:

class Father:
    pass

class Mother:
    pass

class Child(Father, Mother):
    pass

Child now has features of both.

🔹 Attribute Search in Multiple Inheritance

Python searches in:

➡ Left to Right order

Example:

class Child(A, B):

Search order:

Child

A

A’s parents

B

B’s parents

🔹 Method Resolution Order (MRO)

Python uses MRO to decide method lookup order.

It ensures:

✔ Each class checked once
✔ Left-to-right priority
✔ Works correctly even in complex “diamond” inheritance

This is required because:

All classes ultimately inherit from object.

So multiple paths can exist.

MRO avoids confusion.

=================================================


🧠 First Understand the Reality

👉 Python has NO real private variables

Unlike Java:

private int data;

Python doesn’t stop access.

Instead, Python uses:

“Don’t touch this” naming style 😄

🔹 Step 1 — Single Underscore _var
class Student:
    def __init__(self):
        self._marks = 90

This means:

👉 _marks = internal use only
👉 But Python does NOT block access

You can still do:

s = Student()
print(s._marks)   # Works

So _ = Just a warning, not protection.

🔹 Step 2 — Double Underscore __var

Now things get interesting 🔥

class Student:
    def __init__(self):
        self.__marks = 90

Try accessing:

s = Student()
print(s.__marks)

❌ ERROR comes.

Now you think:

👉 Ohhh it's private?

NO ❌

Python secretly renamed it

🎭 What Python Actually Did (Magic Trick)

Python changed:

__marks

into:

_Student__marks

So internally it becomes:

self._Student__marks = 90

Now this works:

print(s._Student__marks)

✅ You can still access it

So Python did NOT hide it.

It only changed the name.

This is called:

👉 Name Mangling
🤯 Why Python Does This?

Not for privacy ❌
But for Inheritance Safety

Let’s understand.

🧨 Problem Without Name Mangling

Parent class:

class Parent:
    def update(self):
        print("Parent update")

Child class:

class Child(Parent):
    def update(self):
        print("Child update")

Now child overrides parent method.

Sometimes this breaks parent logic.

🛡️ Solution — Name Mangling

Parent protects method like this:

class Parent:
    def __update(self):
        print("Parent update")

Python converts:

__update → _Parent__update

Now child creates its own:

class Child(Parent):
    def __update(self):
        print("Child update")

Python converts this into:

_Child__update

Now both exist separately:

Original	Becomes
Parent __update	_Parent__update
Child __update	_Child__update

So child cannot accidentally break parent

📦 Real Example From Your Notes
class Mapping:
    def __init__(self, iterable):
        self.items_list = []
        self.__update(iterable)

Here:

self.__update(iterable)

Becomes:

self._Mapping__update(iterable)

So even if subclass makes its own __update,
Parent still calls its own version safely.

🔑 Important Rule

If you write:

__var

Python changes it to:

_ClassName__var

Example:

class Test:
    def __init__(self):
        self.__data = 5

Becomes:

self._Test__data = 5

=================================


Python says:

"If your class is only for storing data… I’ll auto-create init for you."

Use:

from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    dept: str
    salary: int

That’s it 😄

Python automatically creates:

✔ __init__()
✔ __repr__()
✔ __eq__()

So this:

john = Employee("John", "Computer Lab", 1000)

works exactly same as normal class.

Access data:

print(john.name)   # John
print(john.dept)   # Computer Lab
print(john.salary) # 1000

👉 Dataclass = Python version of C struct / Pascal record

Just a data holder

🔹 PART 3 — What is Duck Typing?

Python doesn’t check type ❌
Python checks behavior ✔

Meaning:

If something behaves like a file… Python treats it like file.

Example 👇

Suppose a function expects a file:

def read_data(file):
    print(file.read())

Normally we pass real file:

f = open("data.txt")
read_data(f)

But we can pass FAKE file too 😎

class FakeFile:
    def read(self):
        return "Hello from memory"

Now:

obj = FakeFile()
read_data(obj)

Output:

Hello from memory

Why? 🤔

Because Python only checks:

➡️ Does it have .read() ?

Yes ✅ → allowed

This is called 🦆 Duck Typing

“If it walks like a duck and quacks like a duck, it's a duck.”

🔹 PART 4 — Methods Also Have Data!

In Python, methods are objects too 😲

Example:

m = john.__init__

Now m is a method object.

It has 2 important parts:

1. m.__self__

👉 The object owning the method

print(m.__self__)

Output → john object

Meaning:

"Which object is using this method?"

2. m.__func__

👉 The actual function code

print(m.__func__)

Meaning:

"The real function behind the method"

Think like:

Thing	Meaning
__self__	Owner object
__func__	Real function



issubclass(types.GeneratorType, collections.Iterator)

= Python internally treats Generator as Iterator


Difference

To create iterator we use iter() and to generator we use function along with yield keyword

Generator uses the yield keyword. It saves the local variable

Generator in python helps us top write fast and compact code

Python iterator is much more memory efficient



===============================


STEP 1 — Functions inside Functions (Foundation)

Python allows:

✔ Function inside another function

def outer():
    def inner():
        print("Hello")
    inner()

outer()

Output:

Hello

Here:

inner() exists only inside outer()

🟢 STEP 2 — Functions are RETURNABLE

Python treats functions like values.

You can:

✔ Return a function

def outer():
    def inner():
        print("Hello from inner")
    return inner

Now:

f = outer()
f()

Output:

Hello from inner
🟢 STEP 3 — Variable Scope

Normally:

Inner function can use outer variable.

def outer():
    msg = "Hello"

    def inner():
        print(msg)

    inner()

Output:

Hello

But normally, when outer() finishes — its variables die ❌

🟢 STEP 4 — Closure Concept Starts Here

Now see this:

def outer():
    msg = "Hello"

    def inner():
        print(msg)

    return inner

Call:

f = outer()
f()

Output:

Hello

⚠️ Wait…

Outer function is finished.
Still msg exists 🤯

🔵 WHAT IS CLOSURE?

A Closure happens when:

✔ Inner function remembers outer variables
✔ Even after outer function is gone

So:

Closure = Function + Memory of its environment
🧠 Proof of Closure
print(f.__closure__)

Python secretly stores remembered variables.

🔵 Real Example
Function factory
def multiplier(x):
    def multiply(n):
        return x * n
    return multiply

Use:

double = multiplier(2)
triple = multiplier(3)

print(double(5))   # 10
print(triple(5))   # 15

Each function remembers its own x

✔ Data hiding
✔ State keeping

🔥 Real-world usage of Closures

Used in:

Config storage

Counters

Private variables

Caching

AI pipeline parameters

Example (Counter):

def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

c = counter()
print(c())  # 1
print(c())  # 2
print(c())  # 3

State persists ✅

🟣 NOW — DECORATORS

Decorator = Advanced Closure

🟢 STEP 1 — Functions can be passed
def greet():
    print("Hello")

def run(func):
    func()

run(greet)

Output:

Hello

Function passed like data.

🟢 STEP 2 — Wrap a Function
def decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

Use:

def say_hi():
    print("Hi")

say_hi = decorator(say_hi)
say_hi()

Output:

Before
Hi
After
🔵 WHAT IS DECORATOR?

A function that:

✔ Takes another function
✔ Enhances/modifies it
✔ Returns new version

Without editing original code

✨ Python Shortcut Syntax

Instead of:

say_hi = decorator(say_hi)

Use:

@decorator
def say_hi():
    print("Hi")

Same thing ✅

🧠 Why Decorator Works?

Because of Closure!

Wrapper remembers:

func

So:

👉 Decorator = Closure in action

🟢 Decorator with Arguments Support

Real functions take inputs, so:

def decorator(func):
    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)
        print("After")
        return result
    return wrapper

Use:

@decorator
def add(a, b):
    return a + b

print(add(2,3))

Output:

Before
After
5
🟢 Real Use Case — Logging
def logger(func):
    def wrapper(*args, **kwargs):
        print("Function called:", func.__name__)
        return func(*args, **kwargs)
    return wrapper
🟢 Real Use Case — Timing
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print("Time:", time.time() - start)
        return result
    return wrapper
🟢 Decorator with Parameters
def repeat(n):
    def decorator(func):
        def wrapper():
            for _ in range(n):
                func()
        return wrapper
    return decorator

Use:

@repeat(3)
def hello():
    print("Hello")

hello()


=================aSSERT STATMEMT=--------------

assert condition

If condition = ✅ True → nothing happens
If condition = ❌ False → program stops

🟢 Example 1
x = 10
assert x > 5
print("Passed")

Output:

Passed

Now:

x = 2
assert x > 5
print("Passed")

Output:

AssertionError

Program stops ❌

🟢 Example 2 — With Message
x = -5
assert x > 0, "Number must be positive"

Output:

AssertionError: Number must be positive
🔵 Real Use Case
✔ Validate Inputs
def withdraw(balance, amount):
    assert amount <= balance, "Insufficient balance"
    return balance - amount
✔ Debugging
age = 20
assert age >= 18, "User must be adult"
✔ Check Internal Logic
result = calculate()

assert result is not None



Instead of:

if x < 0:
    raise ValueError("Negative")

We can write:

assert x >= 0, "Negative"

Short & clean.


mAGIV METHOF :

    🔹 Object Creation
Method	Purpose
__init__	Constructor (runs when object created)
🔹 String Representation
Method	Use
__str__	For print()
__repr__	For debugging
🔹 Operator Overloading
Operator	Method
+	__add__
-	__sub__
*	__mul__
/	__truediv__

Lets objects act like numbers.

🔹 Comparison
Symbol	Method
==	__eq__
!=	__ne__
>	__gt__
<	__lt__
🔹 Length
Method	Purpose
__len__	Enables len(obj)
🔹 Indexing
Method	Purpose
__getitem__	obj[index]
__setitem__	obj[index] = value



🟢 Can We Have Multiple Constructors in Python?

👉 Short Answer: NO ❌

Python does NOT support multiple constructors like Java or C++.

You can only have one __init__ method.

🔴 If You Try This
class Test:
    def __init__(self):
        print("Constructor 1")

    def __init__(self, x):
        print("Constructor 2")

Python keeps only:

Constructor 2

Second one overrides first ❌

🟢 Then How Do We Achieve It?

Python uses Workarounds

🔹 Method 1 — Default Arguments
class Test:
    def __init__(self, x=None):
        if x is None:
            print("No argument constructor")
        else:
            print("Parameterized constructor")

Test()
Test(10)
🔹 Method 2 — Class Methods (Factory Constructors) ✅ BEST
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split("-")
        return cls(name, int(age))

Use:

s1 = Student("Ash", 22)
s2 = Student.from_string("Ram-25")

This behaves like multiple constructors.

🔹 Method 3 — Using *args
class Test:
    def __init__(self, *args):
        if len(args) == 0:
            print("No argument")
        elif len(args) == 1:
            print("One argument")
🔹 Method 4 — Using @staticmethod
class Test:

    def __init__(self, x):
        self.x = x

    @staticmethod
    def create_default():
        return Test(0)


    ====================

    🔹 1. map()

👉 Used to transform each element

Syntax:

map(function, iterable)

Example:

nums = [1,2,3,4]

result = list(map(lambda x: x*2, nums))
print(result)

Output:

[2,4,6,8]

✔ Applies function to every item

🔹 2. filter()

👉 Used to select elements

Syntax:

filter(function, iterable)

Example:

nums = [1,2,3,4,5]

result = list(filter(lambda x: x%2==0, nums))
print(result)

Output:

[2,4]

✔ Keeps only True values

🔹 3. reduce()

👉 Used to combine all elements into one

Needs:

from functools import reduce

Example:

from functools import reduce

nums = [1,2,3,4]

result = reduce(lambda x,y: x+y, nums)
print(result)

Output:

10

✔ Accumulates result

=========================


🟢 List Comprehension in Python

👉 Short way to create lists in one line

Used instead of:

✔ for loop
✔ map()
✔ filter()

🔹 Basic Syntax
[expression for item in iterable]
🔹 Example 1 — Normal Way
nums = [1,2,3,4]
squares = []

for x in nums:
    squares.append(x*x)
🔹 Using List Comprehension
squares = [x*x for x in nums]

Output:

[1,4,9,16]

======================


Operator	Meaning
==	Checks VALUE
is	Checks MEMORY
🔵 1. == → Value Comparison

Checks:

👉 Do both objects have same data?

Example:

a = [1,2,3]
b = [1,2,3]

print(a == b)

Output:

True

Because values match ✅

🔵 2. is → Identity Comparison

Checks:

👉 Are both variables pointing to SAME object in memory?

print(a is b)

Output:

False

Because:

They are stored in different memory locations ❌

🔵 Visual Understanding
a → [1,2,3]  (Memory A)
b → [1,2,3]  (Memory B)

Same value ✔
Different object ❌

🔵 Example with Integers
x = 10
y = 10

print(x == y)
print(x is y)




=, shallow and deep copy :


    🔴 Case 1 — Normal Copy
b = a
b[1][1] = 999

print("a =", a)
print("b =", b)

Output:

a = [[10,20,30],[40,999,60],[70,80,90]]
b = [[10,20,30],[40,999,60],[70,80,90]]

Both changed ❌

Because:

👉 Same object

🔵 Case 2 — Shallow Copy
b = a.copy()

b[1][1] = 555

print("a =", a)
print("b =", b)

Output:

a = [[10,20,30],[40,555,60],[70,80,90]]
b = [[10,20,30],[40,555,60],[70,80,90]]

Still changed ❌

Why?

Outer list copied ✔   : may be differnt address for both a and b list different but in internal list is same address pointing so changed
Inner lists SAME ❌

🟢 Case 3 — Deep Copy
import copy

b = copy.deepcopy(a)

b[1][1] = 111

print("a =", a)
print("b =", b)

Output:

a = [[10,20,30],[40,50,60],[70,80,90]]
b = [[10,20,30],[40,111,60],[70,80,90]]

Now:

✔ Only b changed
✔ a stayed same



ifference between xrange and range in Python?
xrange() and range() are quite similar in terms of functionality.
They both generate a sequence of integers, with the only difference that range()
returns a Python list, whereas, xrange() returns an xrange object.



===========================================================

os Module (Operating System Interaction)

👉 Used to interact with system (folders, files, commands)

🔹 Import
import os

⚠️ Avoid:

from os import *

Because os.open() may override built-in open()

🔹 Important Functions
Function	Use
os.getcwd()	Get current directory
os.chdir(path)	Change directory
os.system(cmd)	Run system command

Example:

os.getcwd()
os.chdir('/folder')
os.system('mkdir test')
🔹 Exploration Tools
Function	Use
dir(os)	List all functions
help(os)	Show documentation
📌 shutil Module (High-Level File Handling)

👉 Easier than os for daily file tasks

🔹 Import
import shutil
🔹 Important Functions
Function	Use
shutil.copyfile(src, dest)	Copy file
shutil.move(src, dest)	Move file/folder

Example:

shutil.copyfile('a.txt', 'b.txt')
shutil.move('folder', 'new_location')
🧠 Difference
os	shutil
System interaction	File management
Low level	High level
Complex	Easy
🔥 One-Line Summary

👉 os = talk to system
👉 shutil = manage files easily
====================================================================


Glob: File Wildcards → glob

this is used to reaad file from the directory

import glob
files=glob.glob("*") #return all files
files=glob.glob("*.py") #all files with .py extension"
files=glob.glob("*.text") #all files with .py extension"



====================================================================

How we can pass the variable through command line argument  :

import sys
l=[]
for i in sys.argv[1:]:
    l.append(int(i))

print(l)


sys.argv[0]
sys.argv[1]
sys.argv[2]
sys.argv[3]


=========================


🔹 What is argparse?

A Python module used to read command-line arguments in a clean & professional way.

Used when running programs like:

python top.py --lines 5 file1.txt file2.txt
🔹 Why use it?

Better than sys.argv because:

✔️ Handles input automatically
✔️ Converts data types
✔️ Provides default values
✔️ Shows help menu
✔️ Validates input

🔹 Basic Structure
Step 1: Import
import argparse
Step 2: Create Parser
parser = argparse.ArgumentParser(
    prog='top',
    description='Show top lines'
)
Step 3: Add Required Argument
parser.add_argument('filenames', nargs='+')

👉 Accepts 1 or more filenames

Step 4: Add Optional Argument
parser.add_argument('-l', '--lines', type=int, default=10)
Part	Meaning
-l	short option
--lines	full option
type=int	converts to number
default=10	used if not given
Step 5: Parse Inputs
args = parser.parse_args()
Step 6: Use Values
print(args.lines)
print(args.filenames)
🔹 Run Example
python top.py --lines 5 file1.txt file2.txt

Output:

5
['file1.txt', 'file2.txt']



======stderror =============================================


import sys


sys.stderr.write("this is is nothing")



=========exit()=============

Exit Program → sys.exit()
import sys

print("Start")
sys.exit()
print("This won't run")

Output:

Start

Program stops.

================================

Pattern Matching → re

Used when text is complex.

Example sentence:

which foot or hand fell fastest
📌 Find words starting with "f"
import re

result = re.findall(r'\bf[a-z]*', 'which foot or hand fell fastest')
print(result)

Output:

['foot', 'fell', 'fastest']
📌 Remove duplicate words
re.sub(r'(\b[a-z]+) \1', r'\1', 'cat in the the hat')

Output:

cat in the hat
🔹 When NOT to use regex ❌

If simple:

'tea for too'.replace('too', 'two')

✔ Easier
✔ Faster
✔ More readable

🧠 Real Life Use (Data Engineering + ML)
Tool	Where used
glob	Reading multiple data files
sys.argv	Running pipelines
argparse	Production scripts
stderr	Logging
re	Cleaning raw data
🔥 Example (Real ETL mini script)
import glob
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--folder', default='data')
args = parser.parse_args()

files = glob.glob(args.folder + '/*.csv')

print("Processing:", files)



read parseagrument in warch video of this



======================math operation=============

🔢 math Module

Used for mathematical operations

Examples:

math.cos() → cosine

math.pi → π value

math.log(x, base) → logarithm

🎲 random Module

Used to generate random values

Examples:

random.choice(list) → pick random item

random.sample(range, n) → pick unique items

random.random() → float between 0–1

random.randrange(n) → integer from 0 to n-1

📊 statistics Module

Used for data analysis

Examples:

mean() → average

median() → middle value

variance() → data spread

🚀 SciPy

Advanced library for:

Scientific computing

AI / ML

Numerical analysis


=-===================open url in python"=====================

🔹 urllib.request → Fetch data from internet

Python can read data directly from a URL.


from urllib.request import urlopen

with urlopen('https://docs.python.org/3/') as response:
    for line in response:
        line = line.decode()   # convert bytes → string
        if 'updated' in line:
            print(line.rstrip())
What happens internally?
Step	Meaning
urlopen()	Opens website like a file
response	Raw data comes as bytes
decode()	Converts bytes → readable text
loop	Reads page line-by-line

👉 Output:

Last updated on Nov 11, 2025 (20:11 UTC).

So Python = browser + parser 😄


=======================================================

🌐 Internet Modules
urllib.request
from urllib.request import urlopen

with urlopen("https://docs.python.org/3/") as response:
    for line in response:
        line = line.decode()
        if "Python" in line:
            print(line.strip())
smtplib
import smtplib

server = smtplib.SMTP('localhost')

server.sendmail(
    "sender@example.com",
    "receiver@example.com",
    """Subject: Test Mail

    Hello from Python!
    """
)

server.quit()
📅 Date & Time
from datetime import date

today = date.today()
print("Today:", today)

birthday = date(2000, 1, 1)
age = today - birthday
print("Days lived:", age.days)
🗜️ Data Compression
import zlib

data = b"Python is powerful"

compressed = zlib.compress(data)
print("Compressed:", compressed)

decompressed = zlib.decompress(compressed)
print("Original:", decompressed)
⚡ Performance Measurement
from timeit import Timer

t1 = Timer('a=1; b=2; temp=a; a=b; b=temp')
print("Traditional Swap:", t1.timeit())

t2 = Timer('a=1; b=2; a,b=b,a')
print("Python Swap:", t2.timeit())
🧪 Testing
doctest
def add(a, b):
    """
    >>> add(2, 3)
    5
    """
    return a + b

import doctest
doctest.testmod()
unittest
import unittest

def multiply(a, b):
    return a * b

class TestMath(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(multiply(2, 3), 6)

unittest.main()
🔋 Batteries Included Modules
JSON
import json

data = '{"name": "Ash"}'
parsed = json.loads(data)
print(parsed["name"])
CSV
import csv

with open("test.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age"])
    writer.writerow(["Ash", 25])
SQLite Database
import sqlite3

conn = sqlite3.connect("test.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS users (name TEXT)")
cur.execute("INSERT INTO users VALUES ('Ash')")

conn.commit()
conn.close()
XML
import xml.etree.ElementTree as ET

root = ET.Element("user")
name = ET.SubElement(root, "name")
name.text = "Ash"

tree = ET.ElementTree(root)
tree.write("user.xml")


===================================


🔹 1. reprlib → Show Short Version of Big Data
📌 Problem

Large data crashes logs / UI

✅ Example
import reprlib

data = list(range(1000))
print(reprlib.repr(data))

Output:

[0, 1, 2, 3, 4, 5, ...]
🏢 Used In

Logging big ML outputs

Debugging ETL data

API response previews

🔹 2. pprint → Pretty Print Data
📌 Example
import pprint

user = {
    "name": "Ash",
    "skills": ["Python", "SQL", {"AI": ["NLP", "ML"]}]
}

pprint.pprint(user)
🏢 Used In

Debugging APIs

Data pipelines

JSON logs

🔹 3. textwrap → Format Text
📌 Example
import textwrap

text = "This is a very long text generated from AI system for report generation."

print(textwrap.fill(text, width=30))
🏢 Used In

Report generation

Email formatting

Chatbots

🔹 4. locale → Currency Formatting
📌 Example
import locale

locale.setlocale(locale.LC_ALL, 'en_IN.UTF-8')

amount = 1234567
print(locale.format_string("%d", amount, grouping=True))

Output:

12,34,567
🏢 Used In

Billing systems

Finance apps

GST software

🔹 5. Template → Dynamic Text
📌 Example
from string import Template

invoice = Template("Hello $name, your bill is ₹$amount")

print(invoice.substitute(name="Ash", amount=500))
🏢 Used In

Invoice systems

Email automation

AI generated reports

🔹 6. struct → Binary Data
📌 Example
import struct

data = struct.pack('i', 100)
print(data)

print(struct.unpack('i', data))
🏢 Used In

Image processing

Network packets

File readers

IoT data

🔹 7. threading → Background Work
📌 Example
import threading

def task():
    print("Running in background")

t = threading.Thread(target=task)
t.start()

print("Main program running")
🏢 Used In

API servers

ETL pipelines

File upload systems

🔹 8. logging → Professional Debugging
📌 Example
import logging

logging.basicConfig(level=logging.INFO)

logging.info("App started")
logging.error("Database failed")
🏢 Used In

Microservices

AI systems

Backend apps

🔹 9. weakref → Memory Optimization
📌 Example
import weakref

class User:
    pass

u = User()
ref = weakref.ref(u)

print(ref())

del u

print(ref())
🏢 Used In

Cache systems

AI model memory management

🔹 10. array → Memory Efficient List
📌 Example
from array import array

numbers = array('i', [1,2,3,4])
print(numbers)
🏢 Used In

Data pipelines

Numeric processing

🔹 11. deque → Fast Queue
📌 Example
from collections import deque

tasks = deque(["task1","task2"])
tasks.append("task3")

print(tasks.popleft())
🏢 Used In

Streaming apps

BFS

Job scheduling

🔹 12. bisect → Sorted Insert
📌 Example
import bisect

scores = [100, 200, 400]
bisect.insort(scores, 300)

print(scores)
🏢 Used In

Leaderboards

Ranking engines

🔹 13. heapq → Priority Queue
📌 Example
import heapq

jobs = [5,1,3]
heapq.heapify(jobs)

heapq.heappush(jobs, 0)

print(heapq.heappop(jobs))
🏢 Used In

Job schedulers

AI recommendations

Dijkstra algorithm

🔹 14. decimal → Accurate Money
📌 Example
from decimal import Decimal

print(Decimal('0.1') + Decimal('0.2'))

Output:

0.3
🏢 Used In

Banking

GST systems

Fintech apps

🚀 Real Use Mappin


=================Virtaul Env======================

Suppose you build 2 real projects 👇

🧠 Project A → NLP Resume Parser

Uses:

transformers = 4.20
numpy = 1.21
⚙️ Project B → Data Pipeline (ETL)

Uses:

pandas = 2.0
numpy = 2.0
❌ Problem

Both use numpy

But:

Project	Needs numpy
NLP	1.21
ETL	2.0

Your system Python cannot install both.

Because system Python = global

So:

pip install numpy==1.21

Then NLP works ✅

But ETL breaks ❌

Then:

pip install numpy==2.0

Now ETL works ✅
NLP breaks ❌

This is REAL industry issue.

🟢 PART 2 — SOLUTION

We isolate projects using:

👉 Virtual Environment

Meaning:

Each project gets its own Python world 🌍

🟢 PART 3 — FROM ZERO (Step-by-Step)

Let’s build:

📊 Real Tech Project: Customer Churn Prediction API

Stack:

pandas

numpy

scikit-learn

fastapi

STEP 1 — Create Project Folder
mkdir churn-api
cd churn-api
STEP 2 — Create Virtual Environment
python -m venv .venv

Now project becomes:

churn-api/
   ├── .venv   👈 isolated Python

Inside .venv:

Python copy

pip

libraries folder

STEP 3 — Activate It

👉 Windows:

.venv\Scripts\activate

Now terminal shows:

(.venv)

This means:

🔥 You are now inside a separate Python world

STEP 4 — Install Tech Stack

Now install what THIS project needs:

pip install pandas
pip install numpy
pip install scikit-learn
pip install fastapi

These install only inside .venv

Your system Python stays clean.

STEP 5 — Build Model

Example:

import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression

Works perfectly.

STEP 6 — Save Project Dependencies

Before deploying or sharing:

pip freeze > requirements.txt

Creates:

pandas==2.0
numpy==2.0
scikit-learn==1.3
fastapi==0.110
🟢 PART 4 — REAL INDUSTRY SCENARIO

Now imagine:

You send project to teammate.

He clones repo.

Without virtual env:

❌ It may fail

Because his system versions differ.

WITH Virtual Environment

He runs:

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

💥 Same setup = same results

🟢 PART 5 — SECOND PROJECT

Now you build:

📄 Resume Parser (NLP)

Create separate project:

mkdir resume-parser
cd resume-parser
python -m venv .venv
.venv\Scripts\activate

Install different stack:

pip install transformers==4.20
pip install numpy==1.21

No conflict with churn-api project.

🟢 PART 6 — Real Deployment Case

When deploying API on:

AWS

Docker

Server

You install:

pip install -r requirements.txt

So production matches dev.

🟢 PART 7 — Deactivate When Done
deactivate
🟢 HOW THIS HELPS IN YOUR TECH PATH

Since you're working in:

✔ ML
✔ ETL
✔ Microservices


===============PIP =Python Install Manager===============


🟢 1. First Understand: What is pip?

👉 pip = Python Package Manager

It is used to:

Task	Meaning
install	add library
uninstall	remove library
upgrade	update library
list	see installed libs
freeze	save project dependencies

Think like:

👉 pip = Play Store of Python apps

Libraries come from:

📦 Python Package Index (PyPI)
(online library store)

🟢 2. Real Tech Scenario

You are building:

📊 Fraud Detection System

You need:

pandas

numpy

requests

But Python by default has NONE of these.

So we use pip.

🟡 3. Install Package

Basic install:

python -m pip install requests

What happens internally?

pip connects to PyPI 🌐

Downloads package

Installs inside your venv

Now you can use:

import requests
🟡 4. Install Specific Version (REAL NEED)

In real companies:

You don’t install latest blindly ❌

Because new version may break system.

Example:

Your production API supports:

requests 2.6.0

So install exact version:

python -m pip install requests==2.6.0

Now project stays stable.

🟡 5. Upgrade Package

Later security update comes.

You upgrade:

python -m pip install --upgrade requests

pip:

✔ Removes old version
✔ Installs new version

🟡 6. Remove Package

Suppose you stop using it:

python -m pip uninstall requests

Clean removal.

🟡 7. Check Installed Packages

In real ML / ETL project you may forget what is installed.

Check:

python -m pip list

Example output:

pandas
numpy
scikit-learn
fastapi
🟡 8. See Details of One Package

Useful in debugging production issue:

python -m pip show requests

Shows:

version

install location

dependencies

🟢 9. MOST IMPORTANT — pip freeze 🔥

In real world:

You must save project dependencies.

Because teammate / server needs same setup.

Run:

python -m pip freeze > requirements.txt

Creates:

pandas==2.0
numpy==2.0
requests==2.31

This = project blueprint

🟢 10. Real Company Workflow

Imagine:

You built:

🚀 Loan Prediction API

Now DevOps deploys it on AWS.

They don’t manually install libs.

They just run:

python -m pip install -r requirements.txt

System installs EXACT versions.

No mismatch.

No “works on my machine” issue.

🟢 11. Full Real Project Flow

You start new project:

python -m venv .venv
.venv\Scripts\activate
python -m pip install pandas numpy scikit-learn fastapi
python -m pip freeze > requirements.txt

Teammate / server:

python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt

Same setup = same results ✅

🟢 12. Real Data Engineering Example

ETL pipeline needs:

pyspark==3.3
numpy==1.21

But ML model needs:

numpy==2.0

Both saved separately using:

👉 pip freeze

Each project runs safely.

🟢 13. Simple Mental Model
pip command	Real Meaning
install	add tool
uninstall	remove tool
upgrade	update tool
list	see tools
show	tool details
freeze	save tool list
install -r	restore tools


=====================Short cut to completion function-=

math.sq+ tab convert into math.sqrt


=========check history "
Python remembers what you typed 🧠

It saves commands in a file:

.python_history

Stored in:

👉 Your user directory



==========================================

📌 Floating Point – Short Notes
1. Computers store numbers in Binary (base 2)

Humans use:

👉 Base 10 → 0.1

Computers use:

👉 Base 2 → 0.0001100110011... (infinite)

So some decimal numbers cannot be stored exactly.

2. Example Problem
0.1 + 0.1 + 0.1 == 0.3

Result:

False ❌

Because computer actually stores:

0.1 = 0.10000000000000000555...

So:

0.1 + 0.1 + 0.1 = 0.30000000000000001665...

But:

0.3 = 0.29999999999999998889...

👉 Not exactly equal

3. This is NOT a Python bug

Happens in:

✔ Python
✔ Java
✔ C++
✔ JavaScript

Because of binary representation

4. Rounding doesn't fix it
round(0.1,1) * 3 == round(0.3,1)

Result:

False ❌
5. Correct Way to Compare Floats ✅

Use:

import math

math.isclose(0.1 + 0.1 + 0.1, 0.3)

Output:

True ✅
6. Exact Calculation (Financial Use)

Use Decimal

from decimal import Decimal

Decimal('0.1') + Decimal('0.1') + Decimal('0.1') == Decimal('0.3')

Output:

True ✅
7. Exact Fraction Math
from fractions import Fraction

Fraction(1,10) + Fraction(1,10) + Fraction(1,10)

Output:

Fraction(3, 10)
🧠 Interview One-Liner

Floating point errors happen because:

👉 Many decimal numbers cannot be exactly represented in binary.

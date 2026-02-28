
"""
i = 5
i=6
def f(arg=i):
    print(arg)


f(10)
"""

"""def f(a,L=None):
    if L is None:
        L=[]
    L.append(a)  
    return L

print(f(1))
print(f(2))
print(f(3))
"""

def User(name, age, state="delhi",country="India",gender="male"):
    print("name", name)
    print("state", state)
    print("country", country)
    print("gender", gender)


print(User("rohit",26,state="hr"))
print(User("rohit",27,state="hr",country="UD"))
print(User("siza",23,state="hr",country="UD",gender="femnale"))





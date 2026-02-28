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


name = "Ash"
age = 25

print("Name: {name}, Age: {age}".format(**vars()))

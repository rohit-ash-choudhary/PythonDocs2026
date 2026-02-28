from dataclasses import dataclass

@dataclass
class Employee:
    name:str
    dept:str
    salary:int

e=Employee("rohit","SDE",59999)
print(e.name)

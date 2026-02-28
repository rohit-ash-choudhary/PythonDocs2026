def fun(test,*testb,**testd):
    print("test :"+test)
    for i in testb:
        print(i)
    for key in testd:
        print(key, testd[key])


p=fun("Rohit",1,2,3,name='Karan',age=23)
print(p)


#Most Python devs don’t know this 🔥

def standard_arg(arg):

    print(arg)

def pos_only_arg(arg, /):

    print(arg)

def kwd_only_arg(*, arg):

    print(arg)

def combined_example(pos_only, /, standard, *, kwd_only):

    print(pos_only, standard, kwd_only)


def fun(name,age,/,city, state="delhi",*,gender="female",country="india"):
    print("name",name)
    print("age",age)
    print("state",state)
    print("gender",gender)
    print("country",country)
fun("rohit",34,"delhi",state="hr",gender="male")

"""def fun(n):
    a,b =0,1
    result=[]
    while a<n:
        result.append(a)
        a,b=b,a+b
    return result

n=int(input("enter the number for fac"))

f=fun(n)
print(f)
print(fun(n))"""
      


def ask_ok(promot, retries=4,reminder='Please try again!'):
    while True:
        reply=input(promot)
        if reply in ['y','yes','ye']:
            return True;
        if reply in {'n', 'no', 'nop', 'nope'}:
            return False
        retries = retries - 1
        if retries<0:
            raise ValueError('invalid user response')
        print(reminder)


ask_ok('Do you really want to quit?  ',2,"please enter valud input ")

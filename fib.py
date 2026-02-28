n=int(input("Enter the number : "))
def fibn(n):
    a,b=0,1
    for i in range(n):
        print(a)
        a,b=b,a+b


print(fibn(n))

m=int(input("Enter the number till you want fab: "))


def fibm(m):
    a, b = 0, 1
    while a < m:
        print(a)
        a, b = b, a+b
print(fibm(m))


print(__name__)

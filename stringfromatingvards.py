name = "Ash"
age = 25
test="app"

print("Name: {name}, Age: {age} ,test:{test}".format(**vars()))



for x in range(1,10):
    print('{0}  {1}  {2}'.format(x,x*x,x*x*x))

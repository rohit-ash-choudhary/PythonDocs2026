class Animal:
    color=[]
    def __init__(self,dog):
        self.dog=dog

    def addcolor(self,color):
        self.color.append(color)


dog=Animal("dog")
cat=Animal("car")
dog.addcolor("black")
cat.addcolor("white")


        
print(dog.color)

we mapped here as instance varaible 
class Animal:
    
    def __init__(self,dog):
        self.dog=dog
        self.color=[] #mapped to instance variable 

    def addcolor(self,color):
        self.color.append(color)


dog=Animal("dog")
cat=Animal("car")
dog.addcolor("black")
cat.addcolor("white")


        
print(dog.color)

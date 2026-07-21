class sipna:
    a=10
    b=20

    def demo(self,a,b):  #function 
        self.a=a         #self.a is a of class and a is a of function 
        self.b=b          #same for b 

obj=sipna()
obj1=sipna()

obj.demo(50,60)
print(obj.a)     # accessing from function 
print(obj.b)
print(obj1.a)    # accessing from class
print(obj1.b)



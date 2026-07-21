class sipna:
    def add(self,a,b):
        return a+b
    
class sipna1(sipna):
    def add(self,a,b,c):       #same method name as sipna class 
        return a+b+c

obj=sipna()
obj1=sipna1()

print(obj.add(20,30))
print(obj1.add(10,20,30))


#program 2
# 

class sipna:
    def add(self):
        print("sipna")
class sipna1:
    def add(self):
        print("sipna1")
class sipna2:
    def add(self):
        print("sipna2")

obj=sipna()
obj1=sipna1()
obj2=sipna2()

for i in obj,obj1,obj2:
    i.add()

    
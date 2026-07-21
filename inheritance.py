class demo:

    def add(self,a,b):
        return a+b
    
class calculations(demo):

    def sub(self,a,b):
        return a-b

obj=demo()          # object of parent class
cal=calculations()  #object of child class 

print(cal.add(20,30))
print(cal.sub(30,20))


#multi inheritance 

class demo:
    def add(self,a,b):
        return a+b
    
class demo1:
    def sub(self,a,b):
         return a-b 

class calculations(demo,demo1):
    def mul(self,a,b):
        return a*b

cal=calculations()

print(cal.add(20,30))
print(cal.sub(30,20))
print(cal.mul(2,3))


#multi level inheritance

class demo:
    def add(self,a,b):
        return a+b
    
class demo1(demo):
    def sub(self,a,b):
         return a-b 

class calculations(demo1):
    def mul(self,a,b):
        return a*b

cal=calculations()

print(cal.add(20,30))
print(cal.sub(30,20))
print(cal.mul(2,3))

# Hierarchical Inheritance

class demo:
    def add(self,a,b):
        return a+b
    
class demo1(demo):
    def sub(self,a,b):
         return a-b 

class calculations(demo):
    def mul(self,a,b):
        return a*b
    
obj=demo1()
cal=calculations()

print(obj.add(50,40))
print(cal.add(90,60))

# hybrid inheritance 
#it is a mixed of all types
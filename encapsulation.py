class sipna:
    a=10
    __b=20   #private attribute

    def demo(self):
        __b=20        #private attr only access using funt
        print(__b)

obj=sipna()
print(obj.a)
#print(obj.__b)     it gives error 
obj.demo()             #accessing private attr

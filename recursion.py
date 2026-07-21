
#Factorial using recurion

def calculation(num):
    if(num==1):
        return num
    return num*calculation(num-1)
     
num=int(input("Enter num: "))
print(calculation(num))
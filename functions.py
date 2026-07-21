# def fun(start,end,num):
#     start=int(input("Enter start value: "))
#     end=int(input("Enter the end value: "))
#     num=int(input("Enter the NUmber: "))

#     sumofdiv=0
#     NDS=0
#     for i in range(start,end+1):
#          if i%num==0:
#             sumofdiv+=i
#           else:
#              NDS+=i
#     diff =(sumofdiv - NDS)
#     return diff 

# print(fun(start,end,num))


def demo(*args):
     return sum(args)

print(demo(10,20,30,40))    


# Pattern programs 
#program1 right angle tri

# rows=int(input("enter rows"))

# for i in range(0,rows):
#     for j in range(0,i+1):
#         print("*",end=" ") 
#     print() 


 
#program2
# full triangle     

# rows= int(input("Enter the rows " ))

# for i in range(rows):
#     for j in range(rows-i-1):
#         print(" ", end=" ")
#     for k in range(i+1):
#         print("* " , end=" ")
#     print()        

# rows= int(input("Enter the rows " ))

# for i in range(1,rows+1):
#     for j in range(rows,i-1,-1):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print("*", end=" ")
#     print()

rows=int(input("enter the number of rows: "))

for i in range(rows+1,1,-1):
    for j in range(rows-1):
        print(" ",end="")
    for k in range(i-1):
        print("*",end=" ")
    print()


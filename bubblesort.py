def bubble(arr,size):
    for j in range(size):
        # flag=False
        for i in range (0,size-1):
            if (arr[i+1]<arr[i]):
                # flag=True
                temp=arr[i]
                arr[i]=arr[i+1]
                arr[i+1]=temp
        # if flag==False:
            break        
    return arr

size=int(input("Enter the size : "))
arr=[]
for i in range(0,size):
    arr.append(int(input()))
print(bubble(arr,size))


#lines which is comment out is imp because using that the code get more optimised
#and that comment out to understand 
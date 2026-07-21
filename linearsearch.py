def linearsearch(arr,key):
    for i in range(0,len(arr)):
        if arr[i]==key:
            return i
    return -1


li=[8,5,1,9,75,12,15,63,20,10,17]
key=int(input("Enter the key to found "))
result=linearsearch(li,key)
if(result==-1):
    print("Key not found")
else:
    print("Key found at:",result+1)    

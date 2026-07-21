def binarysearch(arr,key,low,high):

    if(low<=high):
     mid=(low+high)//2
     if(arr[mid]<key):
        return binarysearch(arr,key,mid+1,high)
     elif (arr[mid]>key):
        return binarysearch(arr,key,low,mid-1) 
     else:
        return mid 
    

li=[8,5,1,9,75,12,15,63,20,10,17]
key=int(input("Enter the key to found ")) 
result=binarysearch(li,key,0,len(li)-1)
if(result==None):
    print("Key not found")
else:
    print("Key found at:", (result+1))
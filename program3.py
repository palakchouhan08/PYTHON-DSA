
## Subarray printing 

# arr=[1,2,3,4]
# for i in range(0,5):
#     for j in range(i+1,5):
#         for k in range(i,j):
#             print(arr[k],end=" ")
#         print()     
# 
# using two loop only
# 
arr=[1,2,3,4]
for i in range(0,5):
    for j in range(i+1,5):
      print(arr[i:j],end=" ")
    print()     

    
arr=[1,2,3]
def subset(index,result):
    if index==len(arr):
        print(result)
        return
    
    subset(index+1,result+[arr[index]])

    subset(index+1,result)

subset(0,[])



# ## s(0,[])
# s[1,[1]]
# s[2,[1,2]]      included
# s[3,[1,2,3]] 

# s[1,[]]         exclude

# s[2,[1]]        include
# s[3,[1,2]]

# str1=str(input("enter the string"))
 
# vowels=0
# consonent=0

# for i in str1:
#     if(i=="a" or i=="e" or i=="i" or i=="o" or i=="u" or i=="A" or i=="E" or i=="I" or i=="O" or i=="U"):
#         vowels+=1
#     else:
#         consonent+=1

# print("vowels = ",vowels)
# print("consonent= ",consonent)            
  


  ## other code for same 

str2=str(input("Enter the string: "))

vowels=0
consonent=0
var="AEIOUaeiou"

for i in str2:

    if i not in var:
         consonent+=1
    else:
         vowels+=1

print("vowels = ",vowels)
print("consonent= ",consonent)          
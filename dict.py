# Dictionary and functions 

# di={101:"Palak",102:"Vanshika"}
# print(di)

# print(di.values())
# print(di.keys())

# print(di.get(101))

# di1=di.copy()
# print(di1)

# di1.update({103:"Ashish"})

# print(di1)
li=['palak','vanshika']
li2=['a','b']
# di3=dict.fromkeys('xy,"swanand")
di3=dict.fromkeys(li2,li)
print(di3)

di3.update({'b':"Ashish"})
print(di3)

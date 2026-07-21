# only two functions in tuple count and index 
# it is immutable 

tu=(10,20,30,40)
print(tu)
print(tu.count(10))
print(tu.index(30))

#this is swapping value problem not tuple problem

CounterA=(int(input("Enter the tickets sold at counter A")))
CounterB=(int(input("Enter the tickets sold at counter B")))

print(f'Tickets sold at counter A = {CounterA}')
print(f'Tickets sold at counter B = {CounterB}')

CounterA = CounterA + CounterB
CounterB = CounterA - CounterB
CounterA = CounterA - CounterB

print(f'Tickets sold at counter A = {CounterA}')
print(f'Tickets sold at counter B = {CounterB}')
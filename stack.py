class Stack:
    size=5
    top=0-1
    stack=[0]*size
    
    def overflow(self):
       if(self.top==self.size-1):
          return True
       return False
    def underflow(self):
       if(self.top==-1):
          return True
       return False
    
    def push(self,data):
       if(self.overflow()):
          print("Overflow!")
       else:
          self.top+=1
          self.stack[self.top]=data

    def pop(self):
       if(self.underflow()):
          print("Underflow!")
       else:
          self.top-=1

    def display(self):
       for i in range(self.top,-1,-1):
          print(self.stack[i])
          
s=Stack()
choice=1
while choice!=0:
      print("1.Push")
      print("2.Pop")
      print("3.Display")
      choice=int(input("Enter the choice"))

      if choice==1:
          data=int(input("enter the data"))
          s.push(data)
      elif choice==2:
         s.pop()
      elif choice==3:
         s.display()       

            
            
           

        
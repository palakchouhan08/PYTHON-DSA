class node:
    def __init__(self,data):
        self.data=data
        self.next=next

class LinkedList:
    head=None
    def InsertAtBeg(self,data):
        newnode= node(data)
        if(self.head==None):
            self.head=newnode
            newnode.next=None

        else:
            newnode.next=self.head
            self.head=newnode 

    def InsertAtEnd(self,data):
        newnode=node(data)
        if(self.head==None):
            self.head=newnode
            newnode.next=None

        else:
            temp=self.head
            while(temp.next!=None):
                temp=temp.next
            temp.next=newnode
            newnode.next=None    

    def InsertAtPosition(self,pos,data):
        newnode=node(data)
        if(pos==1):
            self.InsertAtBeg(data)
        else:
            if(self.head==None):
                print("List is empty")   
            else:
                temp=self.head
                i=1
                while(i<pos-1):
                    if temp!=None:
                        temp=temp.next
                        i+=1
                    else:
                        print("Invalid pos!!")
                        return
                    
                newnode.next=temp.next
                temp.next=newnode      

    def DeletAtBeg(self):
        if(self.head==None):
            print("list is empty")
        else:
            self.head=self.head.next  

    def DeletAtEnd(self):
        if(self.head==None):
            print("List is empty")
        else:
            temp=self.head
            while(temp.next.next!=None):
                temp=temp.next
            temp.next=None   

    def DeleteAtPosition(self,pos):
        if(pos==1):
            self.DeletAtBeg()
        else:
            if(self.head==None):
                print("List is empty")
            else:
                temp=self.head 
                i=1
                while(i<pos-1):
                   if(temp!=None):
                      temp=temp.next
                      i+=1
                   else:
                       print("Invalid pos!!")
                       return
                temp.next=temp.next.next     

    def display(self,data):
        if(self.head==None):
            print("Empty")
        else:
            temp=self.head
            while temp!=None:
                print(temp.data,end="->")
                temp=temp.next
            print()    

choice=1
ll=LinkedList()
while choice!=0:
    print("1.InsertAtBeg ")
    print("2.InsertAtEnd")
    print("3.Display")
    print("4.InsertAtPosition")
    print("5.DeleteAtBeg")
    print("6.DeleteAtEnd")
    print("7.DeleteAtposition")

    choice=(int(input("Enter your choice ")))
    if (choice==1):
        data=int(input("Enter the data "))
        ll.InsertAtBeg(data)
    elif(choice==3):
        ll.display(data)    
    elif(choice==2):
        data=int(input("Enter the data "))
        ll.InsertAtEnd(data)    
    elif(choice==4):
        pos=int(input("Enter the position"))
        data=int(input("Enter the data")) 
        ll.InsertAtPosition(pos,data)   
    elif(choice==5):
        ll.DeletAtBeg()    
    elif(choice==6):
        ll.DeletAtEnd()    
    elif(choice==7):
        pos=int(input("Enter the position"))
        ll.DeleteAtPosition(pos)    

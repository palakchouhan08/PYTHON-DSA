from collections import deque
class node:
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None

class Tree:
    def __init__(self):
        self.root=None

    def insert(self,data):
        newnode=node(data)
        if(self.root==None):
           self.root=newnode 
           return
        q=deque([self.root])
        while q:
            temp=q.popleft()
            if(temp.left==None):
               temp.left=newnode
               return   
            else:
               q.append(temp.left)

            if(temp.right==None):
               temp.right=newnode
               return
            else:
               q.append(temp.right)

    def bfs(self):
        if self.root==None:
            print("empty")
            return
        q=deque([self.root])

        while q:
            temp=q.popleft()
            print(temp.data,end=",")
            if temp.left!=None:
                q.append(temp.left)
            if temp.right!=None:
                q.append(temp.right)

t=Tree()
t.insert(10)
t.insert(20)
t.insert(30)
t.insert(40)
t.insert(50)
t.insert(60)
t.insert(70)
t.bfs()                
           
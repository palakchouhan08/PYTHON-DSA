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

    def display(self):
        self.inorder(self.root)           

    # def bfs(self):
    #     if self.root==None:
    #         print("empty")
    #         return
    #     q=deque([self.root])

    #     while q:
    #         temp=q.popleft()
    #         print(temp.data,end=",")
    #         if temp.left!=None:
    #             q.append(temp.left)
    #         if temp.right!=None:
    #             q.append(temp.right)


    def inorder(self,root):
        if(root!=None):
            self.inorder(root.left)
            print(root.data,end=",")
            self.inorder(root.right)
        return
    
    def preorder(self,root):
        if(root!=None):
            print(root.data,end=",")
            self.preorder(root.left)
            self.preorder(root.right)
        return
    
    def postorder(self,root):
        if(root!=None):
            self.preorder(root.left)
            self.preorder(root.right)
            print(root.data,end=",")
        return
    


t=Tree()
t.insert(10)
t.insert(20)
t.insert(50)
t.insert(30)
t.insert(40)
t.insert(60)

# t.display()
t.inorder(t.root)
print()
t.preorder(t.root)
print()
t.postorder(t.root)
# # t.bfs()

                 
            



class node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None

class bst:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            while True:
                temp=self.root
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left

                else:
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right

    def inorder(self,rt): #left-root-right
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(rt,self):
        if rt is None:
            return
        else:
            print(rt.data, end = " ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(rt,self):
        if rt is None:
            return
        else:
                self.postorder(rt.left)
                self.postorder(rt.right)
                print(rt.data,end=" ")

    def findminmax(self):
        if self.root is None:
                print("empty")
                return

        else:
                temp=self.root
                while temp.left:
                    temp=temp.left
                print("min:",temp.data)

                temp=self.root
                while temp.right:
                    temp=temp.right
                print("max:",temp.data)


b=bst()
b.insert(node(34))
b.insert(node(2))
b.insert(node(44))
b.insert(node(12))
b.insert(node(67))
b.inorder()
b.preorder()
b.postorder()
b.findminmax()
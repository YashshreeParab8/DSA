class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LL:
    def __init__(self):
        self.head=None

    def append(self, new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=new_node

    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                temp=temp.next
                p+=1
            new_node.next=temp.next
            temp.next=new_node

    def delete(self,value):
        temp=self.head
        if temp.data==value:
            self.head=self.head.next
        else:
            while(temp.data!=value and temp):
                prev=temp
                temp=temp.next
                if temp==None:
                    print("value not present")
                    return
            prev.next=temp.next
            temp=None

    def print(self):
        print("list elemets ")
        temp=self.head
        while temp:
            print(temp.data,end = " ")
            temp=temp.next  
        print()

    def search(self,val):
        temp=self.head
        while temp:
            if val==temp.data:
                print("value found")
                return
            else:
                print("value not in list")
            temp=temp.next

list1=LL()
list1.append(Node(10))
list1.append(Node(20))
list1.append(Node(30))
list1.append(Node(40))
list1.print()
list1.insert(Node(15),2)
list1.print()
list1.delete(30)
list1.search(10)
list1.print()
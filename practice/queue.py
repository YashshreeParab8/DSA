# simple queue operations using linked list
class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.rear=None
        self.front=None

    def enqueue(self,element):
        new_node=Node(element)
        if self.rear is None:
            self.rear=self.front=new_node
            return
        self.rear.next=new_node
        self.rear=new_node

    def dequeue(self):
        temp=self.front
        if self.rear is None:
            print("Queue is empty")
        temp=self.front
        self.front=temp.next
        if self.front is None:
            self.rear=None
        print("\ndequeued element:",temp.data)


    def print(self):
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next

q1=Queue()
q1.enqueue('A')
q1.enqueue('B')
q1.enqueue('C')
print("Queue elements:")
q1.print()
q1.dequeue()
q1.print()
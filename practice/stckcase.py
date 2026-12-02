class node :
  def __init__(self,ticket_id):
    self.ticket_id = ticket_id
    self.next = None

class RailwayStack():
  def __init__(self):
    self.top = None
    self.count = 0

  def is_empty(self):
    return self.top is None

  def push_ticket(self,ticket_id):
    newnode = node(ticket_id)
    if self.is_empty():
      self.top = newnode
      self.count += 1
      print(f"ticket {newnode.ticket_id}  is booked ")
      return 
    else:
      newnode.next = self.top 
      self.top = newnode
      self.count += 1
      print(f"ticket {newnode.ticket_id} is booked ")

  def display_all(self):
    if self.is_empty():
      print("no tickets booked in a system ")
      return 

    else:
      temp = self.top 
      while temp is not None :
        print(f" ticket id : {temp.ticket_id}")
        temp = temp.next 
      return

  def pop_recently(self):
    if self.is_empty():
      print("no tickets booked in a system ")
      return 
    else :
      temp = self.top 
      print(f"most recently booked ticked {temp.ticket_id}is deleted")
      self.top = self.top.next 
      temp.next = None
      self.count -= 1

  def search(self,ticket_id):
    if self.is_empty():
      print("no tickets booked in a system ")
      return 

    else:
      temp = self.top
      while temp is not None:
        if temp.ticket_id == ticket_id:
          print(f"ticket with ticket_id {temp.ticket_id} found ")
          return temp
        temp= temp.next

      print("ticket not found ")

  def count_ticket(self):
    if self.count>0:
      print(f"total number of booked tickets : ",self.count)

stack = RailwayStack()
stack.push_ticket(10)
stack.push_ticket(20)
stack.push_ticket(30)
stack.push_ticket(40)
stack.push_ticket(50)

stack.display_all()

stack.pop_recently()

stack.search(20)

stack.count_ticket()
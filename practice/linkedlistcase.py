class node :
  def __init__(self,p_id,name,qty,price):
    self.p_id = p_id
    self.name = name 
    self.qty = qty 
    self.price = price 
    self.next = None 

class SupermarketSLL():
  def __init__(self):
    self.head = None

  def add_product(self,newnode):
    if self.head is None:
      self.head = newnode
      print(f"product {newnode.name} added succefully") 
    else :
      temp = self.head 
      while temp.next is not None :
        temp = temp.next 
      temp.next = newnode
      print(f"product {newnode.name} added successfully")

  def search_product(self,p_id):
    if self.head is None :
      print("no products in inventory ")
      return
    else:
      temp = self.head
      while temp is not None :
        if temp.p_id == p_id:
          print(f" found --> pid :{temp.p_id} | name:{temp.name} | qty : {temp.qty} | price : {temp.price}")
          return temp
        temp = temp.next

      print("prooduct not found")
      return None
  def update_quantity(self,p_id,new_qty):
    if self.head is None:
      print("no products in invetory to upadate ")
      return 
    if new_qty<0:
      print("qty can not be negative ")
      return 
    else:
      product = self.search_product(p_id)
      if product is not None:
        product.qty = new_qty

        print(f"updated product{product.p_id} qnty to {new_qty}")

  def delete_product(self,p_id):
    if self.head is None:
      print("no products in invetory to delete  ")
      return 
    else:

      temp = self.head 

      if temp.p_id == p_id:
        self.head = self.head.next
        print("product deleted  ")
        return 
      
      else :
        while temp.next is not None:
          if temp.next.p_id == p_id:
            temp.next = temp.next.next
            print("product deleted  ") 
            return
          temp = temp.next 


  def display_all(self):
    print("list of all products ")
    temp = self.head 
    while temp is not None:
      print(f"pid :{temp.p_id} | name:{temp.name} | qty : {temp.qty} | price : {temp.price}")
      temp = temp.next 
    print("-----------------------")

  def high_price(self):
    if self.head is None:
      print("no products in invetory")
      return 

    max_price = self.head
    temp = self.head.next

    while temp is not None:
      if temp.price > max_price.price:
        max_price = temp 
      temp = temp.next 

    print(f"product with highest price : {max_price.name}") 

  def low_quntity(self,limit):
    temp = self.head 
    print("low quantity : ")
    while temp is not None :
      if temp.qty < limit:
        print(f"pid :{temp.p_id} | name:{temp.name} | qty : {temp.qty} | price : {temp.price}") 
      temp = temp.next 
     

store = SupermarketSLL()
store.add_product(node(101, "Milk", 25, 60))
store.add_product(node(102, "Rice", 8, 120))
store.add_product(node(103, "Oil", 4, 550))

store.display_all()
store.search_product(102)
store.update_quantity(102, 30)
store.high_price()
store.low_quntity(10)
store.delete_product(101)
store.display_all()
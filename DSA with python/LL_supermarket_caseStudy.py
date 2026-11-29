class Node:
    def __init__(self, id, name, quantity, price):
        self.next = None
        self.id = id
        self.name = name
        self.quantity = quantity
        self.price = price

class LL:
    def __init__(self):
        self.head = None

    def insert(self, new_node):
        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def search(self, id):
        if self.head.id==id:
            return True
        else:
            temp = self.head
            while temp.next and temp.id != id:
                temp = temp.next
            if temp.id == id:
                return True
            else:
                return False
            
    def update(self, id, qty):
        if self.head.id == id:
            self.head.quantity = qty
        else:
            temp = self.head
            while temp.next and temp.id != id:
                temp = temp.next
            temp.quantity = qty

    def display(self):
        temp=self.head
        while(temp):
            print(temp.id,temp.name,temp.quantity,temp.price)
            temp=temp.next

    def delete(self, id):
        if self.head.id == id:
            self.head = self.head.next
        else:
            temp = self.head
            prev = None
            while temp.id != id:
                prev = temp
                temp = temp.next
            prev.next = temp.next
            temp = None

    def maxprice(self):
        temp = self.head
        maxprice = self.head.price
        while temp:
            if temp.price > maxprice:
                maxprice = temp.price
                maxname = temp.name
            temp = temp.next
        print(maxname,"has highest price:",maxprice)

    def qtybelowlimit(self,qty):
        temp = self.head
        while temp:
            if temp.quantity < qty:
                print("quantity of follo. product is below than",qty,":",temp.name,temp.quantity)
            temp = temp.next

l = LL()
l.insert(Node(1,'phone',3,20000))
l.insert(Node(2,'tablet',7,16000))
l.insert(Node(3,'laptop',3,70000))
l.insert(Node(4,'speaker',6,2000))
l.display()
print(l.search(5))
l.update(2,8)
l.display()
print()
l.delete(2)
l.display()
l.maxprice()

l.qtybelowlimit(5)

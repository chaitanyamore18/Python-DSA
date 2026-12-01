class Node:
    def __init__(self, data):
        self.next = None
        self.data = data

class Stack:
    def __init__(self):
        self.top = None
    def push(self, new_node):
        if self.top is None:
            self.top = new_node
        else:
            new_node.next = self.top
            self.top = new_node
    def display(self):
        temp = self.top
        while temp:
            print(temp.data)
            temp = temp.next
    def pop(self):
        if self.top is None:
            return
        else:
            temp = self.top
            self.top = self.top.next
            return temp.data
            temp = None
    def search(self,data):
        if self.top is None:
            return
        else:
            temp = self.top
            while temp.next and temp.data!=data:
                temp = temp.next
            if temp.data == data:
                return True
            else:
                return False
    def dispcount(self):
        count = 0
        temp = self.top
        while temp:
            count+=1
            temp = temp.next
        print("count:",count)

s = Stack()
s.push(Node(101))
s.push(Node(102))
s.push(Node(103))
s.push(Node(104))
s.push(Node(105))

s.display()
print("deleted ticket:",s.pop())
s.display()
print("is 102 present:",s.search(102))
s.dispcount()
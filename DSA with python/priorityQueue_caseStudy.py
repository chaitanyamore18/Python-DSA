class Node:
    def __init__(self,id,name,prio):
        self.id = id
        self.name = name
        self.prio = prio
        self.next = None

class PQ:
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self, new_node):
        if self.front is None:
            self.front = new_node
            return

        if self.front.prio>new_node.prio:
            new_node.next = self.front
            self.front = new_node
            return
        else:
            prev = None
            temp = self.front
            while temp and new_node.prio>=temp.prio:
                prev = temp
                temp = temp.next
            prev.next = new_node
            new_node.next = temp
            

    def dispnext(self):
        if self.front is None:
            return
        else:
            print("next patient is :",self.front.id,self.front.name)

    def dequeue(self):
        if self.front is None:
            return
        else:
            temp = self.front
            self.front = self.front.next
            print("patient removed:",temp.id, temp.name)

    def display(self):
        if self.front is None:
            return
        else:
            print("All patients with id, name, priority:")
            temp = self.front
            while temp:
                print(temp.id,temp.name,temp.prio)
                temp = temp.next

q = PQ()
q.enqueue(Node(101,'john',3))
q.enqueue(Node(102,'mark',5))
q.enqueue(Node(103,'ravi',4))
q.enqueue(Node(104,'riya',1))
q.enqueue(Node(105,'kevin',2))

q.display()
q.dispnext()
q.dequeue()
q.display()
q.dispnext()
q.dequeue()
q.dispnext()
q.display()
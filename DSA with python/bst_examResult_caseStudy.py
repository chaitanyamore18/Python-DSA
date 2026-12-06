class Node:
    def __init__(self,data):
        self.right = None
        self.left = None
        self.data = data

class BST:
    def __init__(self):
        self.root = None
        self.count = 0

    def insert(self, new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True:
                if new_node.data < temp.data:
                    if temp.left is None:
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                if new_node.data > temp.data:
                    if temp.right is None:
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end = " ")
            if rt.data > 50:
                self.count+=1
            self.inorder(rt.right)

    def minmax(self):
        if self.root is None:
            return
        temp = self.root
        while temp.left:
            temp = temp.left
        print("\nmin is",temp.data)

        temp = self.root
        while temp.right:
            temp = temp.right
        print("max is",temp.data)

    def search(self, data):
        temp = self.root
        while temp:
            if temp.data == data:
                return True
            if temp.data>data:
                temp = temp.left
            else:
                temp = temp.right
        return False

    def delete(self, rt, val):
        if rt is None:
            return
        else:
            if val < rt.data:
                rt.left = self.delete(rt.left, val)
            elif val > rt.data:
                rt.right = self.delete(rt.right, val)
            else:
                if rt.left is None:
                    return rt.right
                if rt.right is None:
                    return rt.left

                succ = self.get_successor(rt)
                rt.data = succ.data
                rt.right = self.delete(rt.right,succ.data)
        return rt
    
    def get_successor(self, rt):
        if rt is None:
            return
        temp = rt.right
        while temp and temp.left:
            temp = temp.left
        return temp

t = BST()
t.insert(Node(45))
t.insert(Node(78))
t.insert(Node(32))
t.insert(Node(89))
t.insert(Node(56))
t.insert(Node(92))
t.insert(Node(67))
t.insert(Node(34))
t.insert(Node(85))
t.insert(Node(73))
t.insert(Node(61))
t.insert(Node(98))

t.inorder(t.root)
t.minmax()
print("count of 50+ students:",t.count)
print(t.search(98))
t.delete(t.root, 67)
t.inorder(t.root)
class Element:
    def __init__(self, sign, parent=None, left=None, right=None):
        self.sign = sign
        self.parent = parent
        self.left = left
        self.right = right

class root:

    sign = 0
    def __init__(self):
        self.root = Element(root.sign)
        root.sign += 1
    
    def add(self, dept, parent:object):
        #print(parent.__dict__)
        dept -= 1
        Node = Element(root.sign, parent)
        root.sign += 1
        #print(dept, Node.sign, Node.parent)
        if dept == 0: return Node
        Node.left = self.add(dept, Node)
        #print(dept)
        Node.right = self.add(dept, Node)
        return Node
    
    def create_leaf(self, dept):
        #print(dept, self.root.sign)
        self.root.left = self.add(dept, self.root)
        #print(dept)
        self.root.right = self.add(dept, self.root)


    def show(self):
        def recursive(current, dept):
            if not current: return
            if dept == 0:
                print(current.sign)
            else:
                print(" " * ((dept -1) * 4) + "|--" + str(current.sign))

            dept += 1
            recursive(current.left, dept)
            recursive(current.right, dept)

        recursive(self.root, 0)

tree = root()
tree.create_leaf(2)
tree.show()
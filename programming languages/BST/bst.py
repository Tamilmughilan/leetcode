class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
    

class BST:
    def __init__(self):
        self.root = None

    def insert(self,value):
        if self.root is None:
            self.root = Node(value)
        else:
            self.insert_rec(self.root,value)

    def insert_rec(self,node,value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self.insert_rec(node.left,value)

        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self.insert_rec(node.right,value)
    
    def find(self,value):
        return self._find(self.root,value)

    def _find(self,node,value):
        if node is None:
            return False
        
        if node.value == value:
            return True
        
        elif value < node.value:
            return self._find(node.left,value)
        else:
            return self._find(node.right,value)
    

    def inorder(self):
        self._inorder(self.root)
        print()

    def _inorder(self,node):
        if node:
            self._inorder(node.left)
            print(node.value, end= " ")
            self._inorder(node.right)

if __name__ == "__main__":
    tree = BST()
    tree.insert(4)
    tree.insert(1)
    tree.insert(9)
    tree.insert(14)
    tree.insert(10)
    tree.insert(2)
    tree.insert(20)
    tree.insert(0)
    tree.inorder()
    print(tree.find(100))
    print(tree.find(10))
class splayTreeNode:
    def __init__(self,data):
        self.data = data
        self.parent = None
        self.right = None
        self.left = None

class splayTree:
    def __init__(self):
        self.root = None

    def maximum(self,node):
        while node.right is not None:
            node = node.right
        return node
    
    def left_rotate(self,x):
        y = x.right

        x.right = y.left
        if y.left is not None:
            y.left.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y
        y.left = x
        x.parent = y

    def right_rotate(self,x):
        y = x.left
        x.left = y.right
        if y.right is not None:
            y.right.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.right = x
        x.parent = y

    def splay(self,n):
        while n.parent is not None:
            if n.parent == self.root:
                if n == n.parent.right:
                    self.left_rotate(n.parent)
                else:
                    self.right_rotate(n.parent)

            else:
                p = n.parent
                g = p.parent
                if n == p.left and p == g.left:
                    self.right_rotate(g)
                    self.right_rotate(p)

                elif n == p.right and p == g.right:
                    self.left_rotate(g)
                    self.left_rotate(p)
                
                elif n == p.right and p == g.left:
                    self.left_rotate(p)
                    self.right_rotate(g)

                elif n == p.left and p == g.right:
                    self.right_rotate(p)
                    self.left_rotate(g)

    
    def insert(self,x):
        y = None
        temp = self.root
        while temp is not None:
            y = temp
            if x.data < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        
        x.parent = y
        if y is None:
            self.root = x
        elif y.data > x.data:
            y.left = x
        else:
            y.right = x
        self.splay(x)

    def search(self,x):
        return self.search_recursive(self.root,x)
    
    def search_recursive(self,node,x):
        if node is None:
            return None
        if node.data == x:
            self.splay(node)
            return True
        elif x < node.data:
            return self.search_recursive(node.left,x)
        else:
            return self.search_recursive(node.right,x)
    
    def inorder(self,node):
        result = []
        if node is not None:
            result.extend(self.inorder(node.left))
            result.append(node.data)
            result.extend(self.inorder(node.right))
        return result
    
    def delete(self,key):
        self.splay(key)
        right_child = self.root.right
        left_child = self.root.left

        if left_child:
            self.root = left_child
            left_child.parent = None
            if right_child:
                self.maximum(self.root).right = right_child
                right_child.parent = self.maximum(self.root)

        else:
            self.root = right_child
            if right_child:
                right_child.parent = None

if __name__ == "__main__":
    tree = splayTree()

    elements = [10,5,15,3,7,12,17]

    for key in elements:
        tree.insert(splayTreeNode(key))

    print(tree.inorder(tree.root))

    delete = 10

    node_to_delete = tree.search(delete)
    if node_to_delete:
        tree.delete(node_to_delete)
        print(f"Element {delete} is deleted")

    else:
        print("Not found")

    print(tree.inorder(tree.root))


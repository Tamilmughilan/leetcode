class TreeNode:
    def __init__(self, is_leaf=True):
        self.keys = []
        self.children = []
        self.is_leaf = is_leaf

class BPlusTree:
    def __init__(self):
        self.root = TreeNode()

    def search(self, key, node=None):
        if node is None:
            node = self.root
        if node.is_leaf:
            return key in node.keys
        else:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            return self.search(key, node.children[i])

    def insert(self, key):
        if self.search(key):
            return False

        node = self.root
        if len(node.keys) == 0:
            node.keys.append(key)
            return True

        while not node.is_leaf:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            node = node.children[i]

        node.keys.append(key)
        node.keys.sort()

        if len(node.keys) > 5:  # Adjust this value according to B+ tree properties
            self.split(node)
        return True

    def split(self, node):
        mid = len(node.keys) // 2
        left_node = TreeNode(is_leaf=node.is_leaf)
        right_node = TreeNode(is_leaf=node.is_leaf)
        left_node.keys = node.keys[:mid]
        right_node.keys = node.keys[mid:]

        if not node.is_leaf:
            left_node.children = node.children[:mid+1]
            right_node.children = node.children[mid+1:]

        if node.is_leaf:  # Adjust the split key for leaf nodes
            split_key = right_node.keys[0]
            right_node.keys = right_node.keys[1:]
        else:
            split_key = right_node.keys[0]

        node.keys = [split_key]
        node.children = [left_node, right_node]

    def delete(self, key):
        if not self.search(key):
            return False

        node = self.root
        parent = None
        idx = 0
        while not node.is_leaf:
            idx = 0
            while idx < len(node.keys) and key >= node.keys[idx]:
                idx += 1
            parent = node
            node = node.children[idx]

        idx = 0
        while idx < len(node.keys) and key != node.keys[idx]:
            idx += 1

        if idx < len(node.keys) and key == node.keys[idx]:
            node.keys.pop(idx)
            if len(node.keys) < 3:
                if parent is None:
                    self.root = node.children[0]
                else:
                    parent.children.remove(node)
        return True

    def display_tree(self, node=None, level=0):
        if node is None:
            node = self.root

        print("Level", level, ":", node.keys)

        if not node.is_leaf:
            for child in node.children:
                self.display_tree(child, level + 1)

if __name__ == "__main__":
    bptree = BPlusTree()
    keys = [10, 20, 5, 15, 25, 30, 7, 17, 27, 22]

    for key in keys:
        bptree.insert(key)
        bptree.display_tree()

    print("Search 20:", bptree.search(20))
    print("Search 30:", bptree.search(30))

    bptree.delete(20)
    print("Search 20 after deletion:", bptree.search(20))

    bptree.display_tree()

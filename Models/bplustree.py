class BplusTreeNode:
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []
        self.next = None
        self.prev = None

class BplusTree:
    def __init__(self, order):
        self.order = order
        self.root = BplusTreeNode(leaf=True)
        self.head = self.root

    def search(self, key, node=None):
        if node is None:
            node = self.root
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and key == node.keys[i]:
            return True
        elif node.leaf:
            return False
        else:
            return self.search(key=key, node=node.children[i])

    def insert(self, key):
        if self.search(key):
            return
        if len(self.root.keys) == (2 * self.order) - 1:
            new_root = BplusTreeNode()
            new_root.children.append(self.root)
            self.split(new_root, 0)
            self.root = new_root
        self._insert_non_full(key, self.root)

    def _insert_non_full(self, key, node):
        i = len(node.keys) - 1
        if node.leaf:
            node.keys.append(None)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
            node.keys = sorted(node.keys)

            if node.next is not None:
                node.next.prev = node
            if node.prev is not None:
                node.prev.next = node

            if node.prev is None and node != self.head:
                node.next = self.head
                self.head.prev = node
                self.head = node

        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            if len(node.children[i].keys) == (2 * self.order) - 1:
                self.split(node, i)
                if key > node.keys[i]:
                    i += 1
            self._insert_non_full(key, node.children[i])

    def split(self, parent, i):
        order = self.order
        nodeA = parent.children[i]
        nodeB = BplusTreeNode(leaf=nodeA.leaf)
        parent.keys.insert(i, nodeA.keys[order - 1])
        parent.children.insert(i + 1, nodeB)
        nodeB.keys = nodeA.keys[order:(2 * order) - 1]
        nodeA.keys = nodeA.keys[0:order - 1]

        if not nodeA.leaf:
            nodeB.children = nodeA.children[order:(2 * order)]
            nodeA.children = nodeA.children[0:order]

        nodeB.prev = nodeA
        nodeB.next = nodeA.next
        if nodeA.next is not None:
            nodeA.next.prev = nodeB
        nodeA.next = nodeB

    def traverse(self):
        self._traverse(self.root)
        print()

    def _traverse(self, node):
        if node is not None:
            if node.leaf:
                for key in node.keys:
                    print(key, end=' ')
            else:
                for i in range(len(node.children)):
                    self._traverse(node.children[i])
                    if i < len(node.keys):
                        print(node.keys[i], end=" ")

    def delete(self, key):
        if not self.search(key):
            return
        self._delete_recursive(key, self.root)
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]

    def _delete_recursive(self, key, node):
        order = self.order
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1

        if node.leaf:
            if i < len(node.keys) and node.keys[i] == key:
                node.keys.pop(i)
                return
            return

        if i < len(node.keys) and node.keys[i] == key:
            if len(node.children[i].keys) >= order:
                predecessor = self.get_predecessor(node.children[i])
                node.keys[i] = predecessor
                self._delete_recursive(predecessor, node.children[i])
            elif len(node.children[i + 1].keys) >= order:
                successor = self.get_successor(node.children[i + 1])
                node.keys[i] = successor
                self._delete_recursive(successor, node.children[i + 1])
            else:
                self.merge(node, i)
                self._delete_recursive(key, node.children[i])
        else:
            if len(node.children[i].keys) == order - 1:
                self.fix_child(node, i)
            self._delete_recursive(key, node.children[i])

    def merge(self, node, i):
        child = node.children[i]
        sibling = node.children[i + 1]
        child.keys.append(node.keys[i])  # parent to child
        child.keys.extend(sibling.keys)  # siblings joining
        if not child.leaf:
            child.children.extend(sibling.children)  # transferring children of sibling to children of child
        node.keys.pop(i)
        node.children.pop(i + 1)

    def fix_child(self, node, i):
        order = self.order
        if i > 0 and len(node.children[i - 1].keys) >= order:
            self.borrow_from_left(node, i)
        elif i < len(node.children) - 1 and len(node.children[i + 1].keys) >= order:
            self.borrow_from_right(node, i)
        else:
            if i < len(node.keys):
                self.merge(node, i)
            else:
                self.merge(node, i - 1)

    def borrow_from_left(self, node, i):
        child = node.children[i]
        sibling = node.children[i - 1]
        child.keys.insert(0, node.keys[i - 1])
        node.keys[i - 1] = sibling.keys.pop()
        if not child.leaf:
            child.children.insert(0, sibling.children.pop())

    def borrow_from_right(self, node, i):
        child = node.children[i]
        sibling = node.children[i + 1]
        child.keys.append(node.keys[i])
        node.keys[i] = sibling.keys.pop(0)
        if not child.leaf:
            child.children.append(sibling.children.pop(0))

    def get_predecessor(self, node):
        while not node.leaf:
            node = node.children[-1]
        return node.keys[-1]

    def get_successor(self, node):
        while not node.leaf:
            node = node.children[0]
        return node.keys[0]


if __name__ == "__main__":
    tree = BplusTree(4)

    keys = [10, 20, 5, 6, 12, 30, 7, 17, 25, 19]

    # Insert keys into the B+ tree
    print("Inserting keys:")
    for key in keys:
        print(f"Inserting {key}")
        tree.insert(key)
    print("Tree after insertion:")
    tree.traverse()

    # Search for keys in the B+ tree
    print("\nSearching keys:")
    search_keys = [6, 15, 25]
    for key in search_keys:
        found = tree.search(key)
        print(f"Search for {key}: {'Found' if found else 'Not Found'}")

    # Delete keys from the B+ tree
    print("\nDeleting keys:")
    delete_keys = [10, 7, 20]
    for key in delete_keys:
        print(f"Deleting {key}")
        tree.delete(key)
        print("Tree after deletion:")
        tree.traverse()

class Node:

    def __init__(self, val, nbrs = []):
        self.val = val
        self.nbrs = nbrs

a = Node("abc")
b = Node("ab")
c = Node("a")

a.nbrs.append(b)
b.nbrs.append(c)

ans = []

visited = set()

def dfs(src_node):
    ans.append(src_node.val)
    visited.add(src_node)

    for nbr in src_node.nbrs:
        if nbr not in visited:
            dfs(nbr)

dfs(a)
print(ans)
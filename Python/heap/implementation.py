def insertion_heap(heap_tree,val):
    
    heap_tree.append(val)

    #bublle it up
    curr_index = len(heap_tree) - 1

    while curr_index != 0:
        parent = (curr_index - 1) // 2
        if heap_tree[parent] < heap_tree[curr_index]:
            heap_tree[parent], heap_tree[curr_index] = heap_tree[curr_index], heap_tree[parent]
            curr_index = parent
        else:
            break
    return heap_tree

def delete_heap(heap_tree):

    first = 0
    last = len(heap_tree) - 1
    heap_tree[first], heap_tree[last] = heap_tree[last], heap_tree[first]
    heap_tree.pop()

    while first < len(heap_tree):
        #children
        left_child = 0
        right_child = 0

        if 2*first + 1 < len(heap_tree):
            left_child = heap_tree[2*first + 1]
        else:
            right_child = heap_tree[2*first + 2]
        
        if heap_tree[first] >= left_child and heap_tree[first] >= right_child:
            break
        
        else:
            if left_child > right_child:
                heap_tree[first],heap_tree[2*first + 1] = heap_tree[2*first + 1], heap_tree[right_child]
                first = 2*first + 1
            else:
                heap_tree[first], heap_tree[2*first + 2] = heap_tree[2*first + 2], heap_tree[first]
                first = 2 * first + 2
        return heap_tree

heap_tree = []

insertion_heap(heap_tree, 19)
insertion_heap(heap_tree, 14)
insertion_heap(heap_tree, 45)
print(heap_tree)
insertion_heap(heap_tree, 122)
insertion_heap(heap_tree, 32)
insertion_heap(heap_tree, 40)
print(heap_tree)
delete_heap(heap_tree)
delete_heap(heap_tree)
print(heap_tree)
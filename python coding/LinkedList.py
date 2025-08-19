class Node:

    def __init__(self,value):
        
        self.value = value
        self.next = None

class LinkedList:

    def __init__(self, value):

        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def append(self,value):

        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        
        self.length += 1
        return True
    
    def reverse_list(self):

        #swap head and tail
        temp = self.head
        self.head = self.tail
        self.tail = temp

        after = temp.next
        before = None

        for _  in range(self.length):

            after = temp.next
            temp.next = before
            before = temp
            temp = after
    
    def print_list(self):
        temp = self.head

        while temp is not None:
            print(temp.value)
            temp = temp.next
    


my_linked_list = LinkedList(1)
my_linked_list.append(2)
my_linked_list.append(3)
my_linked_list.append(4)

print('LL before reverse():')
my_linked_list.print_list()

my_linked_list.reverse_list()
print('LL after reverse():')
my_linked_list.print_list()

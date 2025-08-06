class Stack:
    def __init__(self):
        self.stack = []

    def push(self,value):
        self.stack.append(value)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return None

    def is_empty(self):
        return len(self.stack) == 0
    
if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    print(s.pop())  
    print(s.pop())
    
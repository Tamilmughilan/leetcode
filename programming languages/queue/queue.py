class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self,value):
        self.queue.append(value)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        return None

    def is_empty(self):
        return len(self.queue) == 0
    
if __name__ == "__main__":
    q = Queue()
    q.enqueue(40)
    q.enqueue(43)
    print(q.dequeue())
    print(q.dequeue())
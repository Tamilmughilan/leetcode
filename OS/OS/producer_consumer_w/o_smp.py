import threading
import time
import queue

# Shared buffer with a fixed size (the buffer size is 5 in this case)
buffer = queue.Queue(maxsize=5)

# Producer class
class Producer(threading.Thread):
    def run(self):
        global buffer
        while True:
            item = produce_item()
            buffer.put(item)  # Blocking if buffer is full
            print(f"Produced: {item}, buffer: {list(buffer.queue)}")
            time.sleep(1)  # Simulating production time

# Consumer class
class Consumer(threading.Thread):
    def run(self):
        global buffer
        while True:
            item = buffer.get()  # Blocking if buffer is empty
            consume_item(item)
            print(f"Consumed: {item}, buffer: {list(buffer.queue)}")
            time.sleep(4)  # Simulating consumption time

# Function to simulate producing an item
def produce_item():
    return "Item"

# Function to simulate consuming an item
def consume_item(item):
    pass  # Processing the item

# Main function to create and start producer and consumer threads
def main():
    producer = Producer()
    consumer = Consumer()
    
    producer.start()
    consumer.start()

    producer.join()
    consumer.join()

if __name__ == "__main__":
    main()

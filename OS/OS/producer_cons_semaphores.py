'''Bounded buffer implementation'''
import threading
import time
import random
from threading import Semaphore

# Buffer and its size
BUFFER_SIZE = 5
buffer = []

# Semaphores for synchronization
empty = Semaphore(BUFFER_SIZE)  # Tracks available empty slots in buffer
full = Semaphore(0)             # Tracks filled slots in buffer
mutex = Semaphore(1)            # Binary semaphore for mutual exclusion

# Producer Function
def producer():
    global buffer
    while True:
        item = random.randint(1, 100)  # Produce an item (random number)
        empty.acquire()                # Wait if buffer is full
        mutex.acquire()                # Enter critical section
        
        buffer.append(item)
        print(f"Produced: {item}, Buffer: {buffer}")
        
        mutex.release()                # Exit critical section
        full.release()                 # Signal that buffer is not empty
        time.sleep(random.uniform(0.1, 1))  # Simulate time taken to produce

# Consumer Function
def consumer():
    global buffer
    while True:
        full.acquire()                 # Wait if buffer is empty
        mutex.acquire()                # Enter critical section
        
        item = buffer.pop(0)
        print(f"Consumed: {item}, Buffer: {buffer}")
        
        mutex.release()                # Exit critical section
        empty.release()                # Signal that buffer has space
        time.sleep(random.uniform(0.1, 1))  # Simulate time taken to consume

# Create producer and consumer threads
producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

# Start the threads
producer_thread.start()
consumer_thread.start()

# Join the threads (in this case, it'll run indefinitely)
producer_thread.join()
consumer_thread.join()

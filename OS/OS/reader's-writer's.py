import threading
import time
import random

# Semaphores
mutex = threading.Semaphore(1)  # for reader count update
rw_mutex = threading.Semaphore(1)  # for accessing the shared resource

# Shared variables
reader_count = 0

# Shared resource (just a dummy variable for demonstration)
shared_resource = "This is shared data."

def reader(reader_id):
    global reader_count
    while True:
        # Reader tries to enter
        mutex.acquire()
        reader_count += 1
        if reader_count == 1:  # First reader locks the resource
            rw_mutex.acquire()
        mutex.release()

        # Reading (Critical Section)
        print(f"Reader {reader_id} is reading the shared resource: {shared_resource}")
        time.sleep(random.uniform(0.5, 2))  # Simulate reading time

        # Reader leaves
        mutex.acquire()
        reader_count -= 1
        if reader_count == 0:  # Last reader unlocks the resource
            rw_mutex.release()
        mutex.release()
        time.sleep(random.uniform(1, 3))  # Simulate time between reads

def writer(writer_id):
    global shared_resource
    while True:
        # Writer tries to enter
        rw_mutex.acquire()

        # Writing (Critical Section)
        shared_resource = f"Data modified by writer {writer_id}"
        print(f"Writer {writer_id} is writing to the shared resource.")
        time.sleep(random.uniform(1, 2))  # Simulate writing time

        # Writer leaves
        rw_mutex.release()
        time.sleep(random.uniform(2, 4))  # Simulate time between writes

if __name__ == "__main__":
    # Create reader and writer threads
    readers = [threading.Thread(target=reader, args=(i,)) for i in range(3)]
    writers = [threading.Thread(target=writer, args=(i,)) for i in range(2)]

    # Start all reader and writer threads
    for r in readers:
        r.start()
    for w in writers:
        w.start()

    # Join all threads
    for r in readers:
        r.join()
    for w in writers:
        w.join()

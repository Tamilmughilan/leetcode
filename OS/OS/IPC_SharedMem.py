from multiprocessing import Process, Value, Semaphore
import time

def server(shared_data, semaphore):
    # Server waits a moment before writing to shared memory
    semaphore.acquire()
    time.sleep(1)
    shared_data.value = 42  # Writing to shared memory
    print("Server: Data written to shared memory.")
    semaphore.release()  # Release semaphore to signal client

def client(shared_data, semaphore):
    semaphore.acquire()  # Acquire semaphore to read safely
    print("Client: Waiting to read data...")
    time.sleep(1)  # Simulate delay
    print(f"Client: Data read from shared memory: {shared_data.value}")

if __name__ == "__main__":
    # Shared memory for an integer value
    shared_data = Value('i', 0)  # Initial value is 0
    semaphore = Semaphore(1)  # Initialized to 0 to sync client and server

    # Create server and client processes
    server_process = Process(target=server, args=(shared_data, semaphore))
    client_process = Process(target=client, args=(shared_data, semaphore))

    # Start the processes
    server_process.start()
    client_process.start()

    # Wait for both processes to complete
    server_process.join()
    client_process.join()



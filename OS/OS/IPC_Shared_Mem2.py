from multiprocessing import Process,Value,Array,Semaphore
import time

def sender(shared_data,semaphore):
    time.sleep(0.7) #Taking time before writing to the shared memory
    semaphore.acquire()
    msg="Hello client. Welcome."
    for i in range(len(msg)):
        shared_data[i]=ord(msg[i])
    print("Message written to shared memory.")
    semaphore.release()

def receiver(shared_data,semaphore):
    semaphore.acquire()
    print("Acquiring the message from shared memory")
    received="".join([chr(shared_data[i]) for i in range(len(shared_data))])
    print(f"Message acquired: {received}")
    #Writing to the server
    response="Hello server!"
    for i in range(len(response)):
        shared_data[i]=ord(response[i])
    semaphore.release()

if __name__=="__main__":
    shared_data=Array("i",50)
    semaphore=Semaphore(0)

    server_process=Process(target=sender,args=(shared_data,semaphore))
    client_process=Process(target=receiver,args=(shared_data,semaphore))

    server_process.start()
    client_process.start()

    server_process.join()
    client_process.join()


'''Using multiprocessing to provide Pipe based communication between processes'''
'''
Two types of Pipes:
--> Anonymous pipes that facilitates the communication (unidirectional) between parent-child processes or reader/writer processes
--> Named pipes that facilitates the communication (unidrectional/bidrectional) between unrelated processes in the subsystem.
'''
from multiprocessing import Pipe,Process
def sender(conn):
    with open("data.txt",'w') as f:
        f.write("Hello this is communication using pipes.")
    
    with open("data.txt",'r') as f1:
        data=f1.read()
    for i in data:
        conn.send(i)
        print(i)
    conn.close()

def receiver(conn):
    while True:
        msg=conn.recv()
        if msg is None:
            break
        print(msg)

if __name__=="__main__":
    sender_proc,receiver_proc=Pipe()
    sender_process=Process(target=sender,args=(sender_proc,))
    reciever_process=Process(target=receiver,args=(receiver_proc,))

    sender_process.start()
    reciever_process.start()

    sender_process.join()
    reciever_process.join()



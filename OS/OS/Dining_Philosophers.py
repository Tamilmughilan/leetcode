from multiprocessing import Semaphore,Process
import time
import random

num_phil=5
forks=[Semaphore(1) for _ in  range(num_phil)]
def phil(id):
    #print philospher is thinking
    print(f"Philosopher {id} is thinking")
    time.sleep(random.uniform(1,3))

    #Picking up left fork
    print(f"Philosopher{id} is picking up the left fork")
    forks[id].acquire()

    #Picking up right fork
    print(f"Philosopher{id} is picking up the right fork")
    forks[(id+1)%num_phil].acquire()

    #Eating
    print(f"Philosopher {id} is eating.")
    time.sleep(random.uniform(1,5))

    #release right fork
    forks[(id+1)%num_phil].release()
    print(f'Philosopher{id} has released the right fork')

    #release left fork
    forks[id].release()
    print(f'Philosopher{id} has released the left fork')

    print(f'Philosopher{id} has gotten back to thinking')

if __name__=="__main__":
    philosopher=[Process(target=phil,args=(i,)) for i in range(num_phil)]
    for p in philosopher:
        p.start()

    for p in philosopher:
        p.join()


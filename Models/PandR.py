import multiprocessing
import random

def calculate_square(numbers):
    total = 0
    for i in numbers:
        total = i*i
    return total

if __name__ == "__main__":
    num_processes = multiprocessing.cpu_count()

    num_elements = int(input("Enter number of elements : "))
    numbers = [random.randint(1,10) for _ in range(num_elements)]
    
    chunk_size = num_elements//num_processes
    chunks = [numbers[i:i+chunk_size] for i in range(0,num_elements,chunk_size)]

    pool = multiprocessing.Pool(processes=num_processes)

    results = pool.map(calculate_square,chunks)

    res = sum(results)
    print(res)
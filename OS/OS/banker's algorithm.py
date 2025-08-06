def is_safe(available, max_demand, allocation):
    num_processes = len(max_demand)
    num_resources = len(available)
    need = [[max_demand[i][j] - allocation[i][j] for j in range(num_resources)] for i in range(num_processes)]
    
    finish = [False] * num_processes
    safe_sequence = []
    work = available[:]

    while len(safe_sequence) < num_processes:
        found = False
        for i in range(num_processes):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(num_resources)):
                for j in range(num_resources):
                    work[j] += allocation[i][j]
                safe_sequence.append(i)
                finish[i] = True
                found = True
                break
        if not found:
            return False, []
    
    return True, safe_sequence

def request_resources(process_num, request, available, max_demand, allocation):
    num_resources = len(available)
    need = [max_demand[process_num][j] - allocation[process_num][j] for j in range(num_resources)]

    if any(request[j] > need[j] for j in range(num_resources)):
        print(f"Process {process_num} requested more resources than it needs.")
        return False

    if any(request[j] > available[j] for j in range(num_resources)):
        print(f"Process {process_num} must wait as resources are not available.")
        return False

    for j in range(num_resources):
        available[j] -= request[j]
        allocation[process_num][j] += request[j]

    safe, _ = is_safe(available, max_demand, allocation)
    if not safe:
        for j in range(num_resources):
            available[j] += request[j]
            allocation[process_num][j] -= request[j]
        print(f"Process {process_num}'s request cannot be granted as it leads to an unsafe state.")
        return False
    
    print(f"Process {process_num}'s request has been granted.")
    return True

if __name__ == "__main__":
    # Example data for a system with 3 resource types and 5 processes
    available = [3, 3, 2]  # Available instances of each resource
    max_demand = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]
    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]

    # Checking if the current state is safe
    safe, safe_sequence = is_safe(available, max_demand, allocation)
    if safe:
        print("The system is in a safe state.")
        print(f"Safe sequence: {safe_sequence}")
    else:
        print("The system is in an unsafe state!")

    # Example of a process requesting resources
    process_num = 1
    request = [1, 0, 2]
    request_resources(process_num, request, available, max_demand, allocation)

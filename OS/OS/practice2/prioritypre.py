import heapq

def compute_times(n,at,bt,priority):
    ct = [0]*n
    tat = [0]*n
    wt = [0]*n

    completed = 0
    is_completed = [False]*n
    min_heap = []
    current = -1
    time = 0

    remaining_time = bt[:]

    while completed < n:

        for i in range(n):
            if at[i] <= time and not is_completed[i]:
                heapq.heappush(min_heap,(priority[i],i))

        if min_heap:
            process_priority, new_process = heapq.heappop(min_heap)

            if current != new_process:
                current = new_process
            
            remaining_time[current] -= 1
            time += 1

            if remaining_time[current] == 0:
                ct[current] = time
                tat[current] = ct[current] - at[current]
                wt[current] = tat[current] - bt[current]
                completed += 1
                is_completed[current] = True
                current = -1

        else:
            time += 1

    return ct, tat, wt

def priority_preemptive(processes, at, bt, priority):

    n = len(processes)

    completion_time, turnaround_time, waiting_time = compute_times(n,at,bt,priority)

    print("Processes\tArrival Time\tBurst Time\tPriority\tCompletion Time\tTurnaround Time\tWaiting Time")
    for i in range(n):
        print(f"{processes[i]}\t\t{arrival_time[i]}\t\t{burst_time[i]}\t\t{priority[i]}\t\t{completion_time[i]}\t\t{turnaround_time[i]}\t\t{waiting_time[i]}")
    
    # Calculate average times
    print("Average Turnaround Time:", sum(turnaround_time) / n)
    print("Average Waiting Time:", sum(waiting_time) / n)


if __name__ == "__main__":

    processes = [1, 2, 3, 4]  # Process IDs
    arrival_time = [0, 2, 4, 6]  # Arrival time of each process
    burst_time = [7, 4, 1, 4]  # Burst time of each process
    priority = [1, 2, 3, 1]  # Priority of each process (lower number = higher priority)
    
    # Call the preemptive priority scheduling function
    priority_preemptive(processes, arrival_time, burst_time, priority)
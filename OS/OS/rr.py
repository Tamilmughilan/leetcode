#Round Robin Scheduling
'''
Key Characteristics:
-->Allows fair use of the CPU resources by all processes
-->If the burst time of a process is greater than the time quantum then the process is preempted
-->Preemptive in Nature
'''
def compute_times(processes, n, burst_time, arrival_time, time_quantum):
    remaining_time = burst_time[:]  # Copy burst_time to keep track of remaining burst time
    time = 0  # Initialize the current time
    completion_time = [0] * n
    waiting_time = [0] * n
    turnaround_time = [0] * n
    completed = 0

    # Queue to maintain the order of processes (index of process in processes list)
    ready_queue = []
    
    # Process arrival management: checking which process to start
    for i in range(n):
        if arrival_time[i] <= time:
            ready_queue.append(i)

    while completed < n:
        if not ready_queue:
            time += 1
            continue
        
        # Get the next process in the queue
        current_process = ready_queue.pop(0)
        
        # Process it for the quantum time or the remaining time (whichever is smaller)
        if remaining_time[current_process] <= time_quantum:
            time += remaining_time[current_process]
            completion_time[current_process] = time
            turnaround_time[current_process] = completion_time[current_process] - arrival_time[current_process]
            waiting_time[current_process] = turnaround_time[current_process] - burst_time[current_process]
            completed += 1
            remaining_time[current_process] = 0  # Mark process as complete
        else:
            time += time_quantum
            remaining_time[current_process] -= time_quantum

        # Check which processes have arrived in the meantime and add them to the queue
        for i in range(n):
            if arrival_time[i] <= time and remaining_time[i] > 0 and i not in ready_queue:
                ready_queue.append(i)

        # If the current process is not yet complete, add it back to the end of the queue
        if remaining_time[current_process] > 0:
            ready_queue.append(current_process)

    return completion_time, turnaround_time, waiting_time

def round_robin(processes, arrival_time, burst_time, time_quantum):
    n = len(processes)
    completion_time, turnaround_time, waiting_time = compute_times(processes, n, burst_time, arrival_time, time_quantum)

    # Output results
    print('Processes\tArrival Time\tBurst Time\tCompletion Time\tTurnaround Time\tWaiting Time')
    for i in range(n):
        print(f'{processes[i]} \t\t{arrival_time[i]} \t\t{burst_time[i]} \t\t{completion_time[i]} \t\t{turnaround_time[i]} \t\t{waiting_time[i]}')

    print("\nAverage Turnaround Time:", sum(turnaround_time) / n)
    print("Average Waiting Time:", sum(waiting_time) / n)

# Main execution
processes = [1, 2, 3, 4]
arrival_time = [0, 1, 2, 3]
burst_time = [7, 4, 1, 4]
time_quantum = 2

round_robin(processes, arrival_time, burst_time, time_quantum)

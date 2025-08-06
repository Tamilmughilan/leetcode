import heapq

# Function to calculate completion time, turnaround time, and waiting time
def compute_times(n, processes, arrival_time, burst_time, priority):
    remaining_time = burst_time[:]  # Copy burst times for tracking remaining execution time
    completion_time = [0] * n
    waiting_time = [0] * n
    turnaround_time = [0] * n
    min_heap = []  # Min-heap to pick the highest priority process (lowest priority number)
    time = 0
    completed = 0
    is_completed = [False] * n
    current_process = -1  # Track the currently running process

    while completed < n:
        # Push all processes that have arrived by current time into the heap
        for i in range(n):
            if arrival_time[i] <= time and not is_completed[i]:
                heapq.heappush(min_heap, (priority[i], i))

        if min_heap:
            # Get the process with the highest priority (smallest priority number)
            current_priority, new_process = heapq.heappop(min_heap)

            # Preempt if needed: check if this new process should preempt the current one
            if current_process != new_process:
                current_process = new_process

            # Execute the current process for 1 time unit
            remaining_time[current_process] -= 1
            time += 1

            if remaining_time[current_process] == 0:
                completion_time[current_process] = time
                turnaround_time[current_process] = completion_time[current_process] - arrival_time[current_process]
                waiting_time[current_process] = turnaround_time[current_process] - burst_time[current_process]
                is_completed[current_process] = True
                completed += 1
                current_process = -1  # Reset current process when completed
        else:
            time += 1  # If no process is ready, increment time
    
    return completion_time, turnaround_time, waiting_time

# Preemptive Priority Scheduling function
def preemptive_priority_scheduling(processes, arrival_time, burst_time, priority):
    n = len(processes)
    completion_time, turnaround_time, waiting_time = compute_times(n, processes, arrival_time, burst_time, priority)

    # Output results
    print("Processes\tArrival Time\tBurst Time\tPriority\tCompletion Time\tTurnaround Time\tWaiting Time")
    for i in range(n):
        print(f"{processes[i]}\t\t{arrival_time[i]}\t\t{burst_time[i]}\t\t{priority[i]}\t\t{completion_time[i]}\t\t{turnaround_time[i]}\t\t{waiting_time[i]}")
    
    # Calculate average times
    print("Average Turnaround Time:", sum(turnaround_time) / n)
    print("Average Waiting Time:", sum(waiting_time) / n)

# Main function to run the scheduling algorithm
if __name__ == "__main__":
    processes = [1, 2, 3, 4]  # Process IDs
    arrival_time = [0, 2, 4, 6]  # Arrival time of each process
    burst_time = [7, 4, 1, 4]  # Burst time of each process
    priority = [1, 2, 3, 1]  # Priority of each process (lower number = higher priority)
    
    # Call the preemptive priority scheduling function
    preemptive_priority_scheduling(processes, arrival_time, burst_time, priority)

import heapq

# Function to calculate completion time, turnaround time, and waiting time
def compute_times(n, processes, arrival_time, burst_time, priority):
    remaining_time = burst_time[:]  # Copy burst times for tracking remaining execution time
    completion_time = [0] * n
    waiting_time = [0] * n
    turnaround_time = [0] * n
    min_heap = []  # Min-heap to pick the process with shortest burst time and highest priority
    time = 0
    completed = 0
    is_completed = [False] * n
    current_process = -1  # Track the currently running process

    while completed < n:
        # Push all processes that have arrived by current time into the heap
        for i in range(n):
            if arrival_time[i] <= time and not is_completed[i]:
                # Push based on (burst_time, priority, process_id) to choose based on both criteria
                heapq.heappush(min_heap, (remaining_time[i], priority[i], i))

        if min_heap:
            # Get the process with the shortest burst time, and in case of a tie, the highest priority
            shortest_burst, current_priority, current_process = heapq.heappop(min_heap)

            # Execute the current process for 1 time unit (since it is preemptive)
            remaining_time[current_process] -= 1
            time += 1

            # If the process finishes execution
            if remaining_time[current_process] == 0:
                completion_time[current_process] = time
                turnaround_time[current_process] = completion_time[current_process] - arrival_time[current_process]
                waiting_time[current_process] = turnaround_time[current_process] - burst_time[current_process]
                is_completed[current_process] = True
                completed += 1
        else:
            time += 1  # If no process is ready, increment time

    return completion_time, turnaround_time, waiting_time

# Shortest Job First with Priority Scheduling function
def sjf_with_priority_scheduling(processes, arrival_time, burst_time, priority):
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

    # Call the SJF with priority scheduling function
    sjf_with_priority_scheduling(processes, arrival_time, burst_time, priority)

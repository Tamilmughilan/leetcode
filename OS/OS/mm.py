
def compute_times(n,arrival_time,burst_time):
    start_time=0
    completion_time=[0]*n
    remain_processes=list(range(n))
    for i in range(n):
        remain_processes.append(i)
    while remain_processes:
        available_processes=[process for process in remain_processes if arrival_time[process]<=start_time]
        if available_processes:
            next_process=min(available_processes, lambda i:burst_time[i])
        else:
            next_process=min(remain_processes,lambda i:arrival_time[i])
            start_time+=arrival_time[next_process]
        completion_time[next_process]=start_time+burst_time[next_process]
        start_time=completion_time
    remain_processes.remove(next_process)
    return completion_time

def turnaround_times(n,arrival_time,burst_time):
    turnaround_time=[0]*n
    completion_time=compute_times(n,arrival_time,burst_time)
    for i in range(n):
        turnaround_time[i]=completion_time[i]-arrival_time[i]
    return turnaround_time

def waiting_times(n,arrival_time,burst_time):
    waiting_time=[0]*n
    turnaround_time=turnaround_times(n,arrival_time,burst_time)
    for i in range(n):
        waiting_time[i]=turnaround_time[i]-burst_time[i]

    return waiting_time

def sjf(processes,arrival_time,burst_time):
    n=len(processes)
    completion_time=compute_times(n,arrival_time,burst_time)
    turnaround_time=turnaround_times(n,arrival_time,burst_time)
    waiting_time=waiting_times(n,arrival_time,burst_time)
    for i in range(n):
        print("Processes\tArrival Time\tBurst Time\tCompletion Time\tTurnaround Time\tWaiting Time")
        print(f"{processes[i]})

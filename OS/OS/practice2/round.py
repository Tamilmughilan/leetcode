def compute_times(n, at, bt, tq):
    ct = [0]*n
    tat = [0]*n
    wt = [0]*n

    time = 0
    completed = 0

    r_time = bt[:]
    ready_q = []

    for i in range(n):
        if at[i] <= time:
            ready_q.append(i)

    while completed < n:

        if not ready_q:
            time += 1
            continue

        current = ready_q.pop(0)

        if r_time[current] <= tq:
            time += r_time[current]
            ct[current] = time
            tat[current] = ct[current] - at[current]
            wt[current] = tat[current] - bt[current]
            completed += 1
            r_time[current] = 0

        else:
            time += tq
            r_time[current] -= tq

        for i in range(n):
            if at[i] <= time and r_time[i] > 0 and i not in ready_q:
                ready_q.append(i)
        
        if r_time[current] > 0:
            ready_q.append(current)
    
    return ct, tat, wt

def round_robin(processes, at, bt, tq):
    n = len(processes)

    ct, tat, wt = compute_times(n, at, bt, tq)

    print("Processes \tArrival time \tBurst time \tCompletion time TAT \t\tWT")

    for i in range(n):
        print(f"p{processes[i]} \t\t{at[i]} \t\t{bt[i]} \t\t{ct[i]} \t\t{tat[i]} \t\t{wt[i]}")
    
    print("Average Tat : ",sum(tat)/n)
    print("Average wt  : ",sum(wt)/n)

if __name__ == "__main__":

    processes = [1,2,3,4]
    at = [0,1,2,3]
    bt = [7,4,1,4]

    time_quantum = 2

    round_robin(processes,at,bt,time_quantum)
        
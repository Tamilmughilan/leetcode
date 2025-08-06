def completion_time(n, at, bt):

    ct = [0]*n
    time = 0
    r_processes = list(range(n))

    while r_processes:

        a_processes = [p for p in r_processes if at[p] <= time]

        if a_processes:
            curr_process = min(a_processes, key= lambda i:bt[i])
        else:
            curr_process = min(r_processes,key= lambda i:at[i])
            time = at[curr_process]
        
        ct[curr_process] = time + bt[curr_process]
        time = ct[curr_process]

        r_processes.remove(curr_process)
    
    return ct

def compute_tat(n,ct,at):

    tat = [0]*n

    for i in range(n):
        tat[i] = ct[i] - at[i]
    
    return tat

def compute_wt(n,tat,bt):

    wt = [0]*n

    for i in range(n):
        wt[i] = tat[i] - bt[i]
    
    return wt

def sjf(processes, at, bt):

    n = len(processes)

    ct = completion_time(n, at, bt)
    tat = compute_tat(n, ct, at)
    wt = compute_wt(n, tat, bt)
                                                                                       
    print("Processes\tArrival time\tBurst Time\tCompletion Time\tTurnaround Time\tWaiting time")
    for i in range(n):
        print(f"{processes[i]} \t\t{at[i]} \t\t{bt[i]} \t\t{ct[i]} \t\t{tat[i]} \t\t{wt[i]}")
    
    print("Average TAT : ",sum(tat)/n)
    print("Average WT  : ",sum(wt)/n)


if __name__ == "__main__":

    processes = [1,2,3,4,5]
    arrival = [2,5,1,0,4]
    burst = [6,2,8,3,4]
    sjf(processes,arrival,burst)
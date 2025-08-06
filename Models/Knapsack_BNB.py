from queue import Queue

class Item:
    def __init__(self,weight,value):
        self.weight = weight
        self.value = value

class Node:
    def __init__(self,level,profit,bound,weight):
        self.level = level
        self.profit = profit
        self.bound = bound
        self.weight = weight

def bound(u,n,W,arr):
    if u.weight >= W:
        return 0
    
    profitBound = u.profit
    j = u.level +1
    totWeight = int(u.weight)

    while j < n and totWeight + int(arr[j].weight) <= W:
        totWeight += int(arr[j].weight)
        profitBound += arr[j].value
        j += 1

    if j < n:
        profitBound += int((W - totWeight) * arr[j].value / arr[j].weight)
    return profitBound

def knapsack_solution(W,arr,n):
    arr.sort(key = lambda x : x.value/x.weight, reverse = True)
    q = Queue()
    u = Node(-1,0,0,0)
    q.put(u)
    maxProfit = 0

    while not q.empty():
        u = q.get()
        if u.level == -1:
            v = Node(0,0,0,0)

        if u.level == n - 1:
            continue

        v = Node(u.level + 1, u.profit + arr[u.level + 1].value, 0, u.weight + arr[u.level + 1].weight)

        if v.weight <= W and v.profit > maxProfit:
            maxProfit = v.profit

        v.bound = bound(v, n, W, arr)

        if v.bound > maxProfit:
            q.put(v)
            
        v = Node(u.level + 1, u.profit, 0, u.weight)
        v.bound = bound(v, n, W, arr)
        
        if v.bound > maxProfit:
            q.put(v)
            
    return maxProfit

if __name__ == '__main__':
	W = 35
	arr = [Item(5, 12), Item(14, 50), Item(
		15, 88), Item(15, 95), Item(1.5, 35)]
	n = len(arr)

	print ('Maximum possible profit =', knapsack_solution(W, arr, n))

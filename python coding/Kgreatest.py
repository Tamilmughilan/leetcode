import heapq

def Kgreatest(arr,k):
    
    min_heap = []

    for num in arr:

        heapq.heappush(min_heap,num)

        if len(min_heap) > k:
            heapq.heappop(min_heap)
    
    return min_heap[0]

nums = [3,2,1,5,6,4]
print(Kgreatest(nums,4))
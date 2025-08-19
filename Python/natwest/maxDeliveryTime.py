import math
def maxDelivery(points):
    n = len(points)
    maxTime = 0

    for i in range(n):
        for j in range(i+1,n):

            dist = math.sqrt((points[j][0] - points[i][0])**2 +
                             (points[j][1] - points[i][1]) ** 2)
            maxTime = max(maxTime,dist)
    
    print(range(1,n))
    return maxTime


points = [(0, 0), (3, 4), (7, 1), (9, 6)]

print(maxDelivery(points))
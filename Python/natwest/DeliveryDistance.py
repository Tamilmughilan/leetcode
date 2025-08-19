import math
def calcDist(locations,speeds):

    max_time = 0
    n = len(locations)

    for i in range(n):
        for j in range(i+1,n):

            x1,y1 = locations[i]
            x2,y2 = locations[j]

            dist = math.sqrt((x2-x1)**2 + (y2-y1)**2)

            time = dist / speeds[i]

            max_time = max(max_time,time)
            
    return max_time
        

 
locations = [(0, 0), (3, 4), (6, 8), (1, 1)]
speeds = [5, 10, 15, 20]

print(calcDist(locations,speeds))
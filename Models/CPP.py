import math
class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y


def distance(p1,p2):
    return math.sqrt((p1.x-p2.x)**2 + (p1.y-p2.y)**2)

def minimum(x,y):
    return x if x<y else y


def bruteforce(List,Length):
    min_dist = float("inf")
    for i in range(Length):
        for j in range(i+1,Length):
            if distance(List[i],List[j])<min_dist:
                min_dist = distance(List[i],List[j])
    return min_dist

def closest(List,Lenth):
    Lst = sorted(List,key=lambda point:point.x)
    return closestUtil(Lst,Lenth)

def closestUtil(List,Length):
    if Length<3:
        return bruteforce(List,Length)
    
    mid = Length//2
    left = closestUtil(List,mid)
    right = closestUtil(List[mid:],Length-mid)

    minn = minimum(left,right)

    strip = []
    for i in range(Length):
        if abs(List[i].x-List[mid].x)<minn:
            strip.append(List[i])

    return min(minn,closest_in_strip(strip,len(strip),minn))

def closest_in_strip(List,Length,mini):
    minimum = mini
    List = sorted(List,key=lambda point:point.y)
    for i in range(Length):
        for j in range(i+1,Length):
            if distance(List[i],List[j])<minimum:
                minimum = distance(List[i],List[j])

    return minimum

if __name__ == "__main__":
    P = [Point(x=2,y=3),Point(x=12,y=30),Point(x=40, y=50), Point(x=5, y=1), Point(x=12, y=10), Point(x=3, y=4)]

    n = len(P)

    print("The smallest distance is : ",closest(P,n))

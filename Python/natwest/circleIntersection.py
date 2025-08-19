import math
def circleIntersec(x1,y1,r1,x2,y2,r2):

    #calculate distance

    d = math.sqrt((x2-x1)**2 + (y2-y1)**2)

    if d >= r1 + r2:
        return 0.0

    if d <= abs(r1-r2):

        if r1 > r2:
            return math.pi * r1**2
        else:
            return math.pi * r2**2
    
    #formula for intersection

    part1 = r1**2 * math.acos((d**2 + r1**2 - r2**2) / (2*d*r1))
    part2 = r2**2 * math.acos((d**2 + r2**2 - r2**2) / (2*d*r2))
    part3 = 0.5 * math.sqrt((-d+r1+r2)*(d+r1-r2)*(d-r1+r2)*(d+r1+r2))

    return part1 + part2 + part3

x1,y1,r1 =0,0,3
x2,y2,r2 = 0,4,3

print(circleIntersec(x1,y1,r1,x2,y2,r2))
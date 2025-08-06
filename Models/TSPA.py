import math
def TspApprox(distances):
    num_cities = len(distances)
    visited = [False]*num_cities
    tour = []
    total_cost = 0

    current_city = 0
    tour.append(current_city)
    visited[current_city] = True

    while len(tour)<num_cities:
        nearest_city = None
        shortest_distance = math.inf

        for city in range(num_cities):
            if not visited[city]:
                distance = distances[current_city][city]
                if distance<shortest_distance:
                    
                    nearest_city = city
                    shortest_distance = distance
        
        current_city = nearest_city
        visited[current_city] = True
        tour.append(current_city)
        total_cost+=shortest_distance
    
    tour.append(0)
    total_cost+=distances[current_city][0]
    return tour,total_cost

if __name__ == "__main__":
    distance = [[0, 10, 15, 20],
	[10, 0, 35, 25],
	[15, 35, 0, 30],
	[20, 25, 30, 0]]

    tour,total_cost = TspApprox(distance)
    print("Tour : ",tour)
    print("Total cost : ",total_cost)

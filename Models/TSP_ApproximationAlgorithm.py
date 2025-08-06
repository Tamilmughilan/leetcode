import math

def solve_tsp_nearest(distances):
    num_cities = len(distances)
    visited = [False]*num_cities
    tour = []
    total_distance = 0

    current_city = 0
    tour.append(current_city)
    visited[current_city] = True

    while len(tour) < num_cities:
        nearest_city = None
        nearest_distance = math.inf

        for city in range(num_cities):
            if not visited[city]:
                distance = distances[current_city][city]
                if distance < nearest_distance:
                    nearest_city = city
                    nearest_distance = distance

        current_city = nearest_city
        tour.append(current_city)
        visited[current_city] = True
        total_distance += nearest_distance

    tour.append(0)
    total_distance += distances[current_city][0]
    return tour, total_distance

if __name__ == '__main__':
    distances = [[0, 10, 15, 20],
	[10, 0, 35, 25],
	[15, 35, 0, 30],
	[20, 25, 30, 0]]

    tour, total_distance = solve_tsp_nearest(distances)

    print("Tour:", tour)
    print("Total distance:", total_distance)    
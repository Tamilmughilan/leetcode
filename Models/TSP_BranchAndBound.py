import numpy as np

def tsp_branch_and_bound(distances):
    n = len(distances)  

    best_tour = None
    best_cost = np.inf

    def calculate_lower_bound(tour, visited):
        current_city = tour[-1]
        lower_bound = 0

        for i in range(n):
            if i not in visited:
                lower_bound += min(distances[current_city][j] for j in range(n) if j != current_city)

        return lower_bound

    def branch_and_bound(tour, visited, cost):
        nonlocal best_tour, best_cost

        if len(tour) == n:
            if cost + distances[tour[-1]][tour[0]] < best_cost:
                best_tour = tour + [tour[0]]  
                best_cost = cost + distances[tour[-1]][tour[0]]  
        else:
            lower_bound = calculate_lower_bound(tour, visited)

            if lower_bound < best_cost:
                for i in range(n):
                    if i not in visited:
                        new_tour = tour + [i]
                        new_visited = visited.copy()
                        new_visited.add(i)

                        branch_and_bound(new_tour, new_visited, cost + distances[tour[-1]][i])

    initial_tour = [0]
    initial_visited = {0}
    branch_and_bound(initial_tour, initial_visited, 0)
    return best_tour, best_cost

distances = np.array([[ 0, 25, 15, 20 ],
			[ 10, 0, 3, 65 ],
			[ 5, 35, 0, 35 ],
			[ 20, 64, 25, 0 ]])

best_tour, best_cost = tsp_branch_and_bound(distances)
print("Best tour:", best_tour)
print("Best cost:", best_cost)

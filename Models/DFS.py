
def DFS(initial_state,goal_state,get_neighbours):
    stack = [(initial_state,[])]
    visited = set()

    while stack:
        current_state,path = stack.pop()
        if current_state == goal_state:
            return path+[current_state]
        if current_state not in visited:
            visited.add(current_state)
            neighbours = get_neighbours(current_state)
            for neighbour in reversed(neighbours):
                stack.append((neighbour,path+[current_state]))
    return None

def get_neighbours(state):

    x,y = state

    neighbours = []

    for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
        new_x,new_y = x+dx,y+dy
        if 0<=new_x<5 and 0<=new_y<5:
            neighbours.append((new_x,new_y))

    return neighbours


initial_state = (0,0)
goal_state = (4,4)

path = DFS(initial_state,goal_state,get_neighbours)
print(path)
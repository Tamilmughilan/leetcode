from collections import deque

def matrix_reachability(matrix,k):

    if not matrix or not matrix[0]:
        return False
    
    rows = len(matrix)
    cols = len(matrix[0])

    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    q = deque([(0,0,0)])
    #row,col,steps
    visited = {}
    visited[(0,0)] = 0

    while q:
        row,col,steps = q.popleft()

        if row == rows-1 and col == cols-1:
            return True
        
        if steps >= k:
            continue

        for dr,dc in directions:
            new_r , new_c,  = row+dr, col+dr
            new_steps = steps+1

            if (0<= new_r < rows and 0<= new_c < cols):
                if ((new_r,new_c) not in visited or visited[(new_r,new_c)] > new_steps):
                    visited[(new_r,new_c)] = new_steps
                    q.append((new_r,new_c,new_steps))
    
    return (rows-1,cols-1) in visited and visited(rows-1,cols-1) <= k
matrix = [
    [0, 1, 2],
    [1, 1, 1], 
    [1, 1, 0]  # Target: (2,2)
]
k = 5

print(matrix_reachability(matrix,k))
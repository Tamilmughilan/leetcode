def printSolution(board):
    for i in range(N):
        for j in range(N):
            if board[i][j] == 1:
                print("Q",end=" ")
            else:
                print(".",end=" ")
        print()

def isSafe(board,row,col):
    for i in range(col):
        if board[row][i] == 1:
            return False
        
    for i , j in zip(range(row,-1,-1),range(col,-1,-1)):
        if board[i][j] == 1:
            return False
        
    for i , j in zip(range(row,N,1),range(col,-1,-1)):
        if board[i][j] == 1:
            return False
        
    return True

def solveNQUtil(board,col,N):
    if col >= N:
        return True
    
    for i in range(N):
        if isSafe(board,i,col):
            board[i][col] = 1

            if solveNQUtil(board,col+1,N) == True:
                return True
            board[i][col] = 0
    return False

def solveNQ(board,N):
    if solveNQUtil(board,0,N) == False:
        print("solution does not exist")
        return False
    
    printSolution(board)
    return True

if __name__ == '__main__':
	N = 4 
	board = [[0,0,0,0],
	  [0,0,0,0],
	  [0,0,0,0],
    [0,0,0,0]]
	solveNQ(board,N)
	

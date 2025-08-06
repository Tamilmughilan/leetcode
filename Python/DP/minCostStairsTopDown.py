dp = []

class Solution:

    def min_cost(self,pos,cost):
        global dp
        #base case
        if pos >= len(cost):
            return 0
        
        if dp[pos] != -1:
            return dp[pos]
        
        dp[pos] =   cost[pos] + min(self.min_cost(pos+1,cost),self.min_cost(pos+2,cost))      
        #either take 1step or 2 step

        return dp[pos]
        

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        global dp
        dp = [-1]*len(cost)
        return min(self.min_cost(0,cost), self.min_cost(1,cost))

        #TC = 2^n - calling recursion twice
        #Toal leaf nodes of recursion tree go to 2^n
        #Sc - O(N)

    def minCostClimbingBottomUp(self, cost: List[int]) -> int:
        global dp
        dp = [-1]*(len(cost)+2)
        dp[len(cost)] = 0
        dp[len(cost)+1] = 0

        for i in range(len(cost)-1,-1,-1):
            dp[i] = cost[i] + min(dp[i+1], dp[i+2])
        return min(dp[0],dp[1])
class Solution:

    def min_cost(self,pos,cost):

        #base case
        if pos >= len(cost):
            return 0
        
        #either take 1step or 2 step

        return cost[pos] + min(self.min_cost(pos+1,cost),self.min_cost(pos+2,cost))
        

    def minCostClimbingStairs(self, cost: List[int]) -> int:

        return min(self.min_cost(0,cost), self.min_cost(1,cost))

        
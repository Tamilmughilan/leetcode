dp  = []
class Solution:

    def climb(self,n):
        #base case
        #recursion equation
        #memoize
        #0th step = 1 way
        #1st step = 1 way
        #2nd step = 2 way
        #nt step = sum of ways to reach n-1th step and n-2th step

        #f(n) = f(n-1) + f(n-2)
        global dp
        if n<= 1:
            dp[n] = 1
            return dp[n]
        if dp[n] != -1:
            return dp[n]

        dp[n] = self.climb(n-1) + self.climb(n-2)
        return dp[n]
    
    def climb2(n):
        if n <= 1:
            return 1
        a,b  = 1,1

        for i in range(2,n+1):
            a,b = b, a+b
    
        return b


    def climbStairs(self, n: int) -> int:
        global dp
        #bottom up
        dp = [-1]*(n+1)
        
        self.climb(n)
        return dp[n]
    
    

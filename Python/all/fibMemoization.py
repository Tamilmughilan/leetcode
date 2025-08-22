#Top down solution
dp = []
class Solution:
    def fib_no(self,n):
        global dp
        if n <= 1:
            return n
        if dp[n] != -1:
            return dp[n]
        dp[n] = self.fib_no(n-1) + self.fib_no(n-2)
        return dp[n]
    def fib(self, n: int) -> int:
        global dp
        #dp array is an array of size n+1
        #dp i will give me the ith fibonacci number
        dp = [-1]*(n+1)
        return self.fib_no(n)

        
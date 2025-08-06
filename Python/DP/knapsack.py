class Solution:
    def knapsack(self, weights, values, W):
        n = len(weights)
        dp = [[0] * (W + 1) for _ in range(n + 1)]
        
        for i in range(1, n + 1):          # i: items 1 to n
            for w in range(1, W + 1):      # w: capacity 1 to W
                if weights[i-1] <= w:
                    dp[i][w] = max(
                        dp[i-1][w],                               # Don't pick item
                        dp[i-1][w - weights[i-1]] + values[i-1]  # Pick item
                    )
                else:
                    dp[i][w] = dp[i-1][w]  # Item too heavy, can't pick
        
        return dp[n][W]

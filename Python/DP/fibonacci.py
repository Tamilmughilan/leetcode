#bottom up approach
dp = []
def fib(n):
    if n <= 1:
        return n
    a,b  = 0,1

    for _ in range(2,n+1):
        a,b = b, a+b
    
    return b

def fib_2(n):
    global dp
    dp=[-1]*(n+1)

    if n <= 1:
        return n
    dp[0] = 0
    dp[1] = 1
    for i in range(2,n+1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n]

ans = fib(26)
ans2 = fib_2(26)
print(ans)
print(ans2)
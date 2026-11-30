n = int(input())

# Please write your code here.
dp = [0]*(n+1)

# dp[2] = 1
# dp[3] = 1
# dp[4] = 1

for i in range(2, n+1):
    if 2 <= i <= 4 :
        dp[i] = 1
    else:
        dp[i] = dp[i-2] + dp[i-3]

print(dp[n] % 10007)



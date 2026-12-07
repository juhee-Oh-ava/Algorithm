n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

dp = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        if i == 0 and j == 0:
            dp[i][j] = grid[i][j]
        elif i == 0:
            dp[i][j] = min(dp[i][j-1], grid[i][j])
        elif j == 0:
            dp[i][j] = min(dp[i-1][j], grid[i][j])
        else:
            from_top = min(dp[i-1][j], grid[i][j])
            from_left = min(dp[i][j-1], grid[i][j])
            dp[i][j] = max(from_top, from_left)

print(dp[n-1][n-1])
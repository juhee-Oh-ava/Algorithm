n = int(input())
x1, y1, x2, y2 = [], [], [], []
for _ in range(n):
    a, b, c, d = map(int, input().split())
    x1.append(a)
    y1.append(b)
    x2.append(c)
    y2.append(d)

# Please write your code here.

grid = [[0]*200 for _ in range(200)]

# for i in range(x1, x2):
#     for j in range(y1, y2):
#         if grid == 0:
#             grid[i][j] = 1
#         else:
#             continue

t = 0
while(True):
    if t == n:
        break

    for x in range(x1[t], x2[t]):
        for y in range(y1[t], y2[t]):
            if grid[y][x] == 0:
                grid[y][x] = 1
            else:
                continue
    t += 1

count = 0
for r in grid:
    for c in r:
        if c == 1:
            count += 1  

print(count)      
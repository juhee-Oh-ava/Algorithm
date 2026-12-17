x1 = [0] * 3
y1 = [0] * 3
x2 = [0] * 3
y2 = [0] * 3

x1[0], y1[0], x2[0], y2[0] = map(int, input().split())
x1[1], y1[1], x2[1], y2[1] = map(int, input().split())
x1[2], y1[2], x2[2], y2[2] = map(int, input().split())

# Please write your code here.
grid = [[0]*2000 for _ in range(2000)]

t = 0
while(True):
    if t == 2:
        break
    
    for x in range(x1[t], x2[t]):
        for y in range(y1[t], y2[t]):
            if grid[y][x] == 0:
                grid[y][x] = 1
    
    t += 1


for x in range(x1[2], x2[2]):
    for y in range(y1[2], y2[2]):
        if grid[y][x] == 1:
            grid[y][x] = 0
        else:
            continue

count = 0
for i in grid:
    for j in i:
        if j == 1:
            count += 1

print(count)

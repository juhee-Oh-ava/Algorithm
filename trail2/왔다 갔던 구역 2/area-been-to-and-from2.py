n = int(input())
x = []
dir = []

for _ in range(n):
    xi, di = input().split()
    x.append(int(xi))
    dir.append(di)

total_distance = sum(x)
answer = [0] * (2 * total_distance + 1)
current = total_distance  # 실제 좌표 0에 해당하는 인덱스

for i in range(len(dir)):
    if dir[i] == 'R':
        for c in range(current, current + x[i]):
            answer[c] += 1
        current += x[i]

    elif dir[i] == 'L':
        for c in range(current - x[i], current):
            answer[c] += 1
        current -= x[i]

count = 0
for i in answer:
    if i >= 2:
        count += 1

print(count)
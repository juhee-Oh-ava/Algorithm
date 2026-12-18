N = int(input())
arr = [int(input()) for _ in range(N)]

# Please write your code here.

answer = [1 if x > 0 else 0 for x in arr]

count = 1
result = []
for i in range(1, N):
    if answer[i] == answer[i-1]:
        count += 1
    else:
        result.append(count)
        count = 1
result.append(count)

print(max(result))

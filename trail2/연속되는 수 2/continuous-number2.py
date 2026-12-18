n = int(input())
arr = [int(input()) for _ in range(n)]

# Please write your code here.
count = 1
answer = []
for i in range(1, n):
    if arr[i] == arr[i-1]:
        count += 1
    else:
        answer.append(count)
        count = 1

answer.append(count)
print(max(answer))
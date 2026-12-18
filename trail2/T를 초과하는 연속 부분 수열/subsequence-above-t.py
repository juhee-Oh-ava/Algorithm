n, t = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.
answer = [1 if x > t else 0 for x in arr]
# print(answer)

result = []
count = 1
for i in range(1, n):
    if answer[i-1] == 1 and answer[i-1] == answer[i]:
        count += 1
    else:
        if answer[i-1] == 1:
            result.append(count)
        count = 1

if answer[-1] == 1:
    result.append(count)

print(max(result, default=0))
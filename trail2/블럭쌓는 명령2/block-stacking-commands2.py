n, k = map(int, input().split())
commands = [tuple(map(int, input().split())) for _ in range(k)]

# Please write your code here.
lst = [0]*n

for s, e in commands:
    for idx in range(s-1, e):
        lst[idx] += 1
# print(lst)
print(max(lst))
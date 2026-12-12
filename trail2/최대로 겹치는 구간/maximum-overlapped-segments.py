n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.
lst = [0]*201

for s,e in segments:
    for idx in range(s+1, e+1):
        lst[idx] += 1

# print(lst)
print(max(lst))
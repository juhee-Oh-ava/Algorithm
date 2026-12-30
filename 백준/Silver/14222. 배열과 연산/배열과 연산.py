N, K = map(int, input().split())
A = list(map(int, input().split()))

A.sort()
lst = [0]*(N)

for b in range(1, N+1):
    for i, a in enumerate(A):
        if b >= a and (b-a) % K == 0:
            if lst[i] == 0:
                lst[i] = 1
                break

count = 0
for i in range(len(lst)):
    if lst[i] == 1:
        count += 1
    else:
        count = 0

if count == N:
    print(1)
else:
    print(0)


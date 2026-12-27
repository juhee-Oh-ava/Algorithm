N, K = map(int, input().split())
lst = list(map(int, input().split()))

summ = 0
for e in lst:
    summ += e

t = 0
k = 0
if summ > K:
    for i in range(len(lst)):
        k += lst[i]
        if k > K:
            print(i+1)
            break
else:
    for i in range(N-1,-1,-1):
        t += lst[i]
        if t > (K - summ):
            print(i+1)
            break
        elif t == (K - summ):
            print(i)
            break



N = int(input())
NS = str(N)


lst = [0]*10

count = 0

for i in NS:
    n = int(i)
    if n == 6 or n == 9:
        count += 1
    else:
        lst[n] += 1

if count % 2 == 0:
    lst[6] = count // 2
else:
    lst[6] = (count // 2) + 1
print(max(lst))


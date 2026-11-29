N = int(input())

# Please write your code here.
memo = [-1]*(N+1)


def fibbo(n):
    if memo[n] != -1:
        return memo[n]
    
    if n <= 2:
        memo[n] = 1
        return 1
    else:
        memo[n] = fibbo(n-1) + fibbo(n-2)
        return memo[n]
        
# 1 1 2 3 5 8 13 21 
# f6 + f5 memo 7
# f5 + f4 memo 6
# f4 + f3 memo 5
# f3 + f2 1 memo 4
# f2 + f1 = memo 1, 2 == 1

print(fibbo(N))
# 1초 10^8
# O(N)
#
# 입력의 최대 범위 1000, 테스트 케이스의 수를 나타내는 T /
# 제한시간을 나타내는 L
#
# 1초에 10^8 이니깐 T * 1000 을 하면 그게 < 10^8 X L 이면 되는건가?
#
#
# 2^1000 * 10 < 10^8 x 10

C = int(input())
t = 0

def factorial(k, T, L):
    fac = 1
    for i in range(k, 0, -1):
        fac *= i

        if T * fac > (10**8) * L:
            break

    return fac

while(True):
    if t == C:
        break

    S, N, T, L = input().split()
    N, T, L = map(int, [N, T, L])

    if S == "O(N)":
        if T * N <= (10**8) * L:
            print("May Pass.")
        else:
            print("TLE!")
    elif S == "O(N^2)":
        if T * (N**2) <= (10**8) * L:
            print("May Pass.")
        else:
            print("TLE!")
    elif S == "O(N^3)":
        if T * (N**3) <= (10**8) * L:
            print("May Pass.")
        else:
            print("TLE!")
    elif S == "O(2^N)":

        result = 1

        for _ in range(N):
            result *= 2
            if T * result > (10**8) * L:
                break

        if T * result <= (10**8) * L:
            print("May Pass.")
        else:
            print("TLE!")
    else:
        if T * (factorial(N, T, L)) <= (10**8) * L:
            print("May Pass.")
        else:
            print("TLE!")

    t += 1
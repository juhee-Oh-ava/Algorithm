N = int(input())

alpha = {
    0: " ", 1: "A", 2: "B", 3: "C",
    4: "D", 5: "E", 6: "F", 7: "G",
    8: "H", 9: "I", 10: "J", 11: "K",
    12: "L", 13: "M", 14: "N", 15: "O",
    16: "P", 17: "Q", 18: "R", 19: "S",
    20: "T", 21: "U", 22: "V", 23: "W",
    24: "X", 25: "Y", 26: "Z"
}

dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]


def dir(i, j, k):
    nr = i + dr[k]
    nc = j + dc[k]
    return nr, nc


t = 0

while True:
    if t == N:
        break

    R, C, lst = input().split()
    R, C = map(int, (R, C))
    lst = list(map(int, lst))

    grid = [[0]*C for _ in range(R)]
    visited = [[0]*C for _ in range(R)]

    # 1. 행렬 생성
    for i in range(R):
        for j in range(C):
            grid[i][j] = lst[i*C + j]

    start_x = 0
    start_y = 0
    answer = []
    k = 0

    # 2. 달팽이 순회
    for i in range(R*C):
        answer.append(grid[start_y][start_x])
        visited[start_y][start_x] = 1

        if i == R*C - 1:
            break

        for _ in range(4):
            ny, nx = dir(start_y, start_x, k)

            if 0 <= ny < R and 0 <= nx < C:
                if visited[ny][nx] == 0:
                    start_y = ny
                    start_x = nx
                    break

            k = (k + 1) % 4

    # 3. 5자리씩 잘라서 문자로 변환
    result = ""

    for i in range(0, len(answer)-4, 5):
        binary = "".join(map(str, answer[i:i+5]))
        decimal = int(binary, 2)
        result += alpha[decimal]

    # 4. 마지막 공백 제거
    print(result.rstrip())

    t += 1
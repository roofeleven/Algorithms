import sys

input = sys.stdin.readline

R, C, K = map(int, input().split())

board = [list(input().strip()) for _ in range(R)]

dr = (1, -1, 0, 0)
dc = (0, 0, 1, -1)
visited = [[False] * C for _ in range(R)]
ans = 0


def dfs(r, c, dist):
    global ans

    if r == 0 and c == C - 1:
        if dist == K:
            ans += 1
        return

    if dist >= K:
        return

    for d_r, d_c in zip(dr, dc):
        nr = r + d_r
        nc = c + d_c

        if (
            0 <= nr
            and nr < R
            and 0 <= nc
            and nc < C
            and not visited[nr][nc]
            and board[nr][nc] != "T"
        ):
            visited[nr][nc] = True
            dfs(nr, nc, dist + 1)
            visited[nr][nc] = False


visited[R - 1][0] = True
dfs(R - 1, 0, 1)

print(ans)

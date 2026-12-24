import sys

# 칸이 많으면 재귀가 깊어지므로 한도를 늘린다
sys.setrecursionlimit(10**6)

# 네 방향으로 한 칸 움직일 때의 변화: 하, 우, 상, 좌
# x = 열(가로 위치), y = 행(세로 위치). y는 아래로 갈수록 커진다
dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]


# (x, y)와 이어진 땅을 모두 방문한다
def dfs(grid, x, y, visited):
    R, C = len(grid), len(grid[0])  # R = 행(세로) 개수, C = 열(가로) 개수
    # 들어오자마자 방문 표시
    visited[y][x] = True
    for d in range(4):
        # (nx, ny) = d번 방향으로 한 칸 옆
        nx, ny = x + dx[d], y + dy[d]
        # 지도 안이고, 땅이고, 아직 방문하지 않은 칸일 때만 들어간다
        if 0 <= nx < C and 0 <= ny < R and grid[ny][nx] == 1 and not visited[ny][nx]:
            dfs(grid, nx, ny, visited)


def count_islands(grid):
    R, C = len(grid), len(grid[0])
    # visited[y][x] = 그 칸을 방문했으면 True, 아직이면 False
    visited = [[False] * C for _ in range(R)]
    count = 0                       # 지금까지 찾은 덩어리 개수

    # 모든 칸을 차례로 확인한다
    for y in range(R):
        for x in range(C):
            # 아직 방문하지 않은 땅 = 새로운 덩어리를 찾았다
            if grid[y][x] == 1 and not visited[y][x]:
                # 이어진 땅을 모두 방문해 두면 같은 덩어리를 다시 세지 않는다
                dfs(grid, x, y, visited)
                count += 1
    return count


def main():
    # 1 = 땅, 0 = 물. 위아래좌우로 붙은 땅은 한 덩어리다 (대각선은 아니다)
    grid = [
        [1, 1, 0, 0, 1],
        [1, 0, 0, 1, 1],
        [0, 0, 1, 0, 0],
        [1, 0, 1, 1, 0],
    ]
    print("덩어리 개수:", count_islands(grid))


main()

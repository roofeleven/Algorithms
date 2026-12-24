from collections import deque

# 네 방향으로 한 칸 움직일 때의 변화: 하, 우, 상, 좌
# x = 열(가로 위치), y = 행(세로 위치). y는 아래로 갈수록 커진다
dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]


def bfs(maze):
    R, C = len(maze), len(maze[0])  # R = 행(세로) 개수, C = 열(가로) 개수
    # visited[y][x] = 그 칸을 방문했으면 True, 아직이면 False
    visited = [[False] * C for _ in range(R)]
    # dist[y][x] = 시작 칸에서 그 칸까지 이동한 횟수. -1은 가지 못한 칸
    dist = [[-1] * C for _ in range(R)]

    # 왼쪽 위 (0, 0)에서 출발한다
    visited[0][0] = True
    dist[0][0] = 0
    queue = deque([(0, 0)])

    while queue:
        # 가장 먼저 넣은 칸을 꺼낸다
        x, y = queue.popleft()
        for d in range(4):
            # (nx, ny) = d번 방향으로 한 칸 옆
            nx, ny = x + dx[d], y + dy[d]
            # 지도 안이고, 길이고, 아직 방문하지 않은 칸일 때만 간다
            # 지도 안인지를 가장 먼저 확인해야 없는 칸을 읽지 않는다
            if 0 <= nx < C and 0 <= ny < R and maze[ny][nx] == 1 and not visited[ny][nx]:
                visited[ny][nx] = True
                dist[ny][nx] = dist[y][x] + 1
                queue.append((nx, ny))
    return dist


def main():
    # 1 = 지나갈 수 있는 길, 0 = 벽
    maze = [
        [1, 0, 1, 1],
        [1, 1, 1, 0],
        [0, 1, 0, 1],
        [1, 1, 1, 1],
    ]
    dist = bfs(maze)
    for row in dist:
        print(" ".join(f"{v:2}" for v in row))  # 두 자리로 맞춰 출력
    print("오른쪽 아래까지:", dist[3][3])


main()

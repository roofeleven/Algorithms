import sys

input = sys.stdin.readline

N, M = map(int, input().split())

INF = float("inf")
dist = [[INF] * (N + 1) for _ in range(N + 1)]

for i in range(1, N + 1):
    dist[i][i] = 0
    dist[i][0] = 0

for _ in range(M):
    A, B = map(int, input().split())
    dist[A][B] = 1
    dist[B][A] = 1

for mid in range(1, N + 1):
    for start in range(1, N + 1):
        for end in range(1, N + 1):
            dist[start][end] = min(dist[start][end], dist[start][mid] + dist[mid][end])

ans = 1
min_val = INF

for i in range(1, N + 1):
    sum_val = sum(dist[i])
    if min_val > sum_val:
        ans = i
        min_val = sum_val

print(ans)

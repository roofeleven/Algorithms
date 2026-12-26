import sys

input = sys.stdin.readline

N, M = map(int, input().split())

edges = []

for _ in range(M):
    A, B, C = map(int, input().split())
    edges.append((A, B, C))

dist = [float("inf") for _ in range(N + 1)]
dist[1] = 0

for _ in range(N - 1):
    for a, b, c in edges:
        if dist[a] != float("inf") and dist[a] + c < dist[b]:
            dist[b] = dist[a] + c

hasMinusCicle = False

for a, b, c in edges:
    if dist[a] != float("inf") and dist[a] + c < dist[b]:
        hasMinusCicle = True
        break

if hasMinusCicle:
    print(-1)
else:
    for i in range(2, N + 1):
        print(dist[i] if dist[i] != float("inf") else -1)

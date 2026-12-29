import sys

input = sys.stdin.readline

n = int(input())
a, b = map(int, input().split())
m = int(input())

adj = [[] for _ in range(n + 1)]

for _ in range(m):
    x, y = map(int, input().split())
    adj[x].append(y)
    adj[y].append(x)

INF = float("inf")
dist = [INF] * (n + 1)
dist[a] = 0

queue = []
queue.append(a)

while queue:
    curr = queue.pop()

    for next in adj[curr]:
        if dist[next] == INF:
            dist[next] = dist[curr] + 1
            queue.append(next)

print(dist[b] if dist[b] != INF else -1)

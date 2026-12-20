import sys

input = sys.stdin.readline

N, M, R = map(int, input().split())

adj = [[] for _ in range(N + 1)]

for _ in range(M):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

for i in range(1, N + 1):
    adj[i].sort(reverse=True)

q = [R]
visited = [False for _ in range(N + 1)]

order = 1
ans = [0] * (N + 1)

while q:
    curr = q.pop()

    if visited[curr]:
        continue

    visited[curr] = True
    ans[curr] = order
    order += 1

    for n in adj[curr]:
        if not visited[n]:
            q.append(n)

for i in range(1, N + 1):
    print(ans[i])

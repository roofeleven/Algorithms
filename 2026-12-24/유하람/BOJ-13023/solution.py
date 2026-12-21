import sys

input = sys.stdin.readline

N, M = map(int, input().split())

adj = [[] for _ in range(N)]

for _ in range(M):
    u, v = map(int, input().split())
    adj[u].append(v)
    adj[v].append(u)

visited = [False for _ in range(N)]

ans = False


def dfs(curr, depth):
    global ans

    if ans:
        return

    if depth == 4:
        ans = True
        return

    for friend in adj[curr]:
        if visited[friend]:
            continue
        visited[friend] = True
        dfs(friend, depth + 1)
        visited[friend] = False


for i in range(N):
    visited[i] = True
    dfs(i, 0)
    visited[i] = False

    if ans:
        break

print(1 if ans else 0)

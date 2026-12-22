import sys
sys.setrecursionlimit(10 ** 6)
input = sys.stdin.readline

n, m, r = map(int, input().split())
graph = [[] for _ in range(n + 1)]

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for i in range(1, n + 1):
    graph[i].sort()

order = [0] * (n + 1)
count = 0

def visit(now):
    global count
    count += 1
    order[now] = count

    for neighbor in graph[now]:
        if order[neighbor] == 0:
            visit(neighbor)

visit(r)

for i in range(1, n + 1):
    print(order[i])

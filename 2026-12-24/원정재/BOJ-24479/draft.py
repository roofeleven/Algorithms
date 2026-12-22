import sys
input = sys.stdin.readline

n, m, r = map(int, input().split())
graph = [[] for _ in range(n)]
graph_answer=[[0] for _ in range(n)]
graph_answer[0]=1

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for i in range(1, n + 1):
    graph[i].sort()

visited=[1]
next=1

for i in range(n):
    if graph[next-1][0] not visited:
        next=graph[next-1][0]
        visited.append(next)
        graph[0].pop(0)
        graph_answer[next]=i+1

for i in graph_answer:
    print(i)

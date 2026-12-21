import sys
sys.setrecursionlimit(10**6)
input=sys.stdin.readline
N, M, R=map(int, input().split())
graph=[[] for _ in range(N+1)]
for i in range(M):
    u,v=map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)
visited=[0 for _ in range(N+1)]
for i in range(1,N+1):
    graph[i].sort()
cnt=0 
def dfs(current):
    global cnt
    cnt+=1
    visited[current]=cnt
    for n in graph[current]:
        if visited[n]==0:
            dfs(n)
dfs(R)
for i in range(1,N+1):
    print(visited[i])
    
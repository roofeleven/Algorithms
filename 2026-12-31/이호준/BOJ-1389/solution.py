from collections import deque
N,M=map(int,input().split())
graph=[[]for _ in range(N+1)]
for _ in range(M):
    a,b=map(int,input().split())
    graph[a].append(b)
    graph[b].append(a)

def bfs(start):
    dist=[-1]*(N+1)
    dist[start]=0
    queue=deque([start])
    while queue:
        cur=queue.popleft()
        for nxt in graph[cur]:
            if dist[nxt]==-1:
                dist[nxt]=dist[cur]+1
                queue.append(nxt)
    return sum(dist[1:])
answer=0
best=float("inf")
for i in range(1,N+1):
    s=bfs(i)
    if s<best:
        best=s
        answer=i
print(answer)
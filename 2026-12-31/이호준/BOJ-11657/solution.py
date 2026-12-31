from collections import deque
N,M=map(int, input().split())
city=[[False for _ in range(N+1)] for _ in range(N+1)]
edge=[]
for i in range(M):
    a,b,c=map(int, input().split())
    edge.append((a,b,c))
INF=float("inf")
dist=[INF]*(N+1)
dist[1]=0
cycle=False
for i in range(N):
    for a,b,c in edge:
        if dist[a]!=INF and dist[a]+c<dist[b]:
            dist[b]=dist[a]+c
            if i==N-1:
                cycle=True
if cycle:
    print(-1)
else:
    for i in range(2,N+1):
        if dist[i]==INF:
            print(-1)
        else:
            print(dist[i])
import sys
from collections import deque
input=sys.stdin.readline
N,M,K,X=map(int,input().split())
graph=[[] for _ in range(N+1)]
visited=[0 for _ in range(N+1)]
queue=deque()
queue.append((X,0))
for i in range(M):
    a,b=map(int,input().split())
    graph[a].append(b)
answer=[]
visited[X]=1
while queue:
    city,h=queue.popleft()
    if h==K:
        answer.append(city)
        continue
    elif h<K:
        visited[city]=1
        for i in graph[city]:
            if visited[i]==0:
                visited[i]=1
                queue.append((i,h+1))
    else:
        continue
if len(answer)==0:
    print(-1)
else:
    answer.sort()
    for j in answer:
        print(j)
from collections import deque
n=int(input())
first,second=map(int,input().split())
m=int(input())
chon=[[] for _ in range(n+1)]
visited=[False for _ in range(n+1)]
for i in range(m):
    x,y=map(int,input().split())
    chon[x].append(y)
    chon[y].append(x)
queue=deque()
answer=0
queue.append((first,answer))
while queue:
    now,c=queue.popleft()
    if now==second:
        answer=c
        break
    if visited[now]==False:
        c+=1
        visited[now]=True
        for i in chon[now]:
            queue.append((i,c))
if answer!=0:
    print(answer)
else:
    print(-1)
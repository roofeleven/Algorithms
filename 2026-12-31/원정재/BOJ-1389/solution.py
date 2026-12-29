import sys
input=sys.stdin.readline

n, m=map(int, input().split())
graph=[[] for _ in range(n+1)]
for _ in range(m):
    a, b=map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

def bfs(start):
    visited=[False]*(n+1)
    visited[start]=True
    current=[start]
    length=0
    total=0

    while current:
        length+=1
        go=[]
        for now in current:
            for neighbor in graph[now]:
                if not visited[neighbor]:
                    visited[neighbor]=True
                    total+=length
                    go.append(neighbor)
        current=go

    return total

best_total=10**9
best_person=0

for person in range(1, n+1):
    total=bfs(person)
    if total<best_total:
        best_total=total
        best_person=person

print(best_person)

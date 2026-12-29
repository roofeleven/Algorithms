import sys
input=sys.stdin.readline

n=int(input())
q1, q2=map(int, input().split())
m=int(input())

graph=[[] for _ in range(n+1)]
for _ in range(m):
    dad, son=map(int, input().split())
    graph[dad].append(son)
    graph[son].append(dad)

visited=[False]*(n+1)
answer=-1

def visit(now, length):
    global answer

    if q2==now:
        answer=length
        return

    visited[now]=True

    for neighbor in graph[now]:
        if not visited[neighbor]:
            visit(neighbor, length+1)

visit(q1, 0)
print(answer)

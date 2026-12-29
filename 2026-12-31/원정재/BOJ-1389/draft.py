import sys
input=sys.stdin.readline

n,m=map(int, input().split())
graph=[[] for _ in range(n)]
for _ in range(m):
  a,b=map(int, input().split())
  graph[a]=b
  graph[b]=a

visited=[False for _ in range(n)]

def visit(now, length)
  global answer
  
  go=[]
  for next in range(graph[now])
    if not visited[next]:
      answer+=length
      visited[next]=True
    else:
      go.append(next)
  
  for i in go:
    visit(i, length+1)

from collections import deque
import sys
input = sys.stdin.readline

n, m, k, x = map(int, input().split())
graph = [[] for _ in range(n+1)]

for _ in range(m):
    n1, n2 = map(int, input().split())
    graph[n1].append(n2)
    
def bfs(graph, start):
    visited = [-1] * (n + 1)
    
    queue = deque([start])
    visited[start] = 0
    
    while queue:
        v = queue.popleft()
        
        for i in graph[v]:
            if visited[i] == -1:
                visited[i] = visited[v] + 1
                queue.append(i)
                
    
    found = 0            
    for j in range(len(visited)):
        if visited[j] == k:
            print(j)
            found = 1
            
    if found == 0:
        print(-1)

bfs(graph,x)

from collections import deque
import sys
input = sys.stdin.readline

n, m = map(int, input().split())
score = []
graph = [[] for _ in range(n+1)]

for _ in range(m):
    n1, n2 = map(int, input().split())
    graph[n1].append(n2)
    graph[n2].append(n1)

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
                
    return (sum(visited))
        
            
for i in range(1, n + 1):
    score.append(bfs(graph, i))
    
answer = score.index(min(score)) + 1
print(answer)


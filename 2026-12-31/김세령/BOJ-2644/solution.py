from collections import deque
import sys
input = sys.stdin.readline

n = int(input())
p1, p2 = map(int, input().split())
m = int(input())


graph = [[] for _ in range(n + 1)] #초기화 꼭 해주기

for _ in range(m):
    n1, n2 = map(int, input().split())
    graph[n1].append(n2)
    graph[n2].append(n1) #촌수니까 양방향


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
                
    if visited[p2] == -1:
        print(-1)
    else:
        print(visited[p2])
        
            
        
bfs(graph, p1)


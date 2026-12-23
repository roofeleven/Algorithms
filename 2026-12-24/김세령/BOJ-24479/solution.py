import sys
sys.setrecursionlimit(10**6) #재귀 한도 재설정
input = sys.stdin.readline #백준 입력시 시간 초과 방지

n, m, r = map(int, input().split())

graph = [[] for _ in range(n + 1)]

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u) #무방향이라 반대 방향 넣어주기
    
#오름차순 정렬
for i in range(n + 1):
    graph[i].sort()

#방문 기록 및 순서 카운트
visited = [0] * (n + 1)
cnt = 1

#dfs 선언
def dfs(node):
    global cnt # 없으면 지역변수로 판단해서 unboundlocalerror 발생
    visited[node] = cnt
    cnt += 1
    
    for j in graph[node]:
        if visited[j] == 0:
            dfs(j)
            

dfs(r)
for i in range(n):
    print(visited[i + 1])



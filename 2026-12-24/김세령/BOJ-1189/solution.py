import sys
sys.setrecursionlimit(10**6)
input = sys.stdin.readline

r, c, k = map(int, input().split())
graph = [[] for _ in range(r)]
for i in range(r):
    graph[i] = list(input().strip()) #strip 안넣으면 \n까지 들어감
    
#visited 초기화
visited = [[0] * c for _ in range(r)]

#dx,dy,answer 선언
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
answer = 0
    
#dfs
def dfs(x, y, dist):
    global answer
    
    if(x == 0 and y == c - 1): #집 위치 고정
        if dist == k:
            answer += 1
        return
    
    for i in range(4):
        next_x = x + dx[i]
        next_y = y + dy[i]
        
        #범위 확인
        if 0 <= next_x < r and 0 <= next_y < c:
            if visited[next_x][next_y] == 0: #방문 여부 확인
                if graph[next_x][next_y] != 'T': #장애물 확인
                    visited[next_x][next_y] = 1
                    dfs(next_x, next_y, dist + 1)
                    visited[next_x][next_y] = 0 #백트래킹

visited[r - 1][0] = 1 #스타트 초기화
dfs(r -1, 0, 1)
print(answer)

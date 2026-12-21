R,C,K=map(int,input().split())
matrix=[]
for i in range(R):
    r=input()
    matrix.append(r)
answer=0
visited=[[0 for _ in range(C)]for _ in range(R)]
def dfs(x,y,k):
    global answer
    if x==C-1 and y==0:
        if k==K:
            answer+=1
        return
    if k>=K:
        return        
    else:
        visited[y][x]=1
        dx=[1,-1,0,0]
        dy=[0,0,1,-1]
        for i in range(4):
            if x+dx[i]>=0 and x+dx[i]<C and y+dy[i]>=0 and y+dy[i]<R and visited[y+dy[i]][x+dx[i]]==0:
                if matrix[y+dy[i]][x+dx[i]]=='T':
                    continue
                dfs(x+dx[i],y+dy[i],k+1)
    visited[y][x]=0
dfs(0,R-1,1)
print(answer)

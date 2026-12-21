N, M=map(int,input().split())
friends=[[] for _ in range(N)]
for i in range(M):
    a,b=map(int,input().split())
    friends[a].append(b)
    friends[b].append(a)
answer=0
def dfs(n,l):
    global answer
    if len(l)==5:
        answer=1
        return
    for j in range(len(friends[n])):
        if friends[n][j] in l:
            continue
        else:
            dfs(friends[n][j],l+[friends[n][j]])
for i in range(N):
    if answer==1: break
    dfs(i,[i])
                
print(answer)
N, D= map(int,input().split())
answer=0
fast={}
dp=[i for i in range(D+1)]
for _ in range(N):
    start,end,road=map(int,input().split())
    if end not in fast:
        fast[end]=[(start,road)]
    else:
        fast[end].append((start,road))
for j in range(1,D+1):
    dp[j]=dp[j-1]+1
    if j in fast:
        for start, road in fast[j]:
            if (dp[start]+road)<dp[j]:
                dp[j]=dp[start]+road
print(dp[D])

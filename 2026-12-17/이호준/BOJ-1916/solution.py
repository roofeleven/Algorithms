import sys
import heapq
input=sys.stdin.readline
N=int(input())
M=int(input())
bus=[[] for _ in range(N+1)]
dist=[float("inf")]*(N+1)
for _ in range(M):
    s,e,p=map(int, input().split())
    bus[s].append((e,p))
start,end=map(int, input().split())
heap=[(0,start)]
while heap:
    cost, current=heapq.heappop(heap)
    if dist[current]<cost:
        continue
    for n,c in bus[current]:
        if cost+c<dist[n]:
            dist[n]=cost+c
            heapq.heappush(heap,(cost+c,n))
print(dist[end])
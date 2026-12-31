import sys
from collections import deque
import heapq
INF = float("inf")
def main():
    input = sys.stdin.readline

    ## params init
    N, M = map(int, input().split())

    friends = dict()
    dist = dict()
    for n in range(1,N+1):
       friends[n] = list()
       dist[n] = [INF] * (N+1)
       dist[n][n] = 0

    for _ in range(M):
        A , B = map(int, input().split())
        friends[A].append(B)
        friends[B].append(A)

    answer = -1

    def distra(start):
        heap = list([(0,start)])
        visited = set([start])

        while heap:
            depth, now = heapq.heappop(heap)
            if depth > dist[start][now]:
                continue
            for nexts in friends[now]:
                if nexts not in visited:
                    visited.add(nexts)
                    heapq.heappush(heap,(depth+1,nexts))
                    dist[start][nexts] = depth+1
    result = list()
    for n in range(1, N+1):
        distra(n)
        heapq.heappush(result, (sum(dist[n][1:]), n))

    _, answer  = heapq.heappop(result)
    print(answer)

main()

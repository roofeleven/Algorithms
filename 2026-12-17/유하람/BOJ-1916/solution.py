import heapq
import sys

input = sys.stdin.readline

N = int(input())
M = int(input())

bus = [[] for _ in range(N + 1)]

for _ in range(M):
    s, e, l = map(int, input().split())
    bus[s].append((e, l))

start, end = map(int, input().split())

pq = []
dist = [float("inf") for _ in range(N + 1)]
dist[start] = 0
heapq.heappush(pq, (0, start))

while pq:
    cost, curr = heapq.heappop(pq)

    if dist[curr] < cost:
        continue

    for next, d in bus[curr]:
        if dist[next] > cost + d:
            dist[next] = cost + d
            heapq.heappush(pq, (dist[next], next))

print(dist[end])

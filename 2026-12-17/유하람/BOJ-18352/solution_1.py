import heapq as hq
import sys

input = sys.stdin.readline

N, M, K, X = list(map(int, input().split()))

adj = [[] for _ in range(N + 1)]

for _ in range(M):
    a, b = list(map(int, input().split()))
    adj[a].append(b)

dists = [float("inf") for _ in range(N + 1)]
dists[X] = 0

list = []

hq.heappush(list, (0, X))

while list:
    dist, c = hq.heappop(list)

    if dists[c] < dist:
        continue

    for n in adj[c]:
        if dists[n] > dist + 1:
            dists[n] = dist + 1
            hq.heappush(list, (dist + 1, n))

ans = []

for idx, d in enumerate(dists):
    if K == d:
        ans.append(idx)

if not ans:
    print(-1)
    sys.exit()

ans.sort()

for a in ans:
    print(a)

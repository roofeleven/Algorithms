import sys
from collections import deque

input = sys.stdin.readline

N, M, K, X = map(int, input().split())

adj = [[] for _ in range(N + 1)]

for _ in range(M):
    a, b = list(map(int, input().split()))
    adj[a].append(b)

dists = [-1] * (N + 1)
dists[X] = 0

dq = deque([X])

while dq:
    c = dq.popleft()

    if dists[c] == K:
        continue

    for n in adj[c]:
        if dists[n] == -1:
            dists[n] = dists[c] + 1
            dq.append(n)

ans = [str(idx) for idx, d in enumerate(dists) if d == K]

if ans:
    print("\n".join(ans))
else:
    print(-1)

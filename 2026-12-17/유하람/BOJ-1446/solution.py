import sys

input = sys.stdin.readline

N, D = map(int, input().split())

shortcut = []

for _ in range(N):
    s, e, l = map(int, input().split())
    if e <= D and l < e - s:
        shortcut.append((s, e, l))

dist = [i for i in range(D + 1)]

for i in range(1, D + 1):
    dist[i] = min(dist[i], dist[i - 1] + 1)

    for s, e, l in shortcut:
        if i == e:
            dist[i] = min(dist[i], dist[s] + l)

print(dist[D])

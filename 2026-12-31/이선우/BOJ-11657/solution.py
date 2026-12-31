"""
음수 사이클이 있다면 -1
없다면 최소경로
"""
import sys
INF = float("inf")
def main():
    input = sys.stdin.readline

    N, M = map(int, input().split())
    edges = list()
    dist = [INF]*(N+1)
    dist[1] = 0

    for m in range(M):
        A, B, C = map(int,input().split())
        edges.append((A,B,C))

    for _ in range(N-1):
        updated = False
        for a,b,c in edges:
            if dist[a] < INF and dist[a] + c < dist[b]:
                dist[b] = dist[a] + c
                updated = True
        if not updated:
            break

    for a, b, c in edges:
        if dist[a] != INF and dist[a] + c < dist[b]:
            print(-1)
            return

    for n in range(2, N+1):
        if dist[n] != INF:
            print(dist[n])
        else:
            print(-1)
    return

main()

# INF = 갈 수 없는 곳, -INF = 음수 사이클 때문에 끝없이 줄어드는 곳
INF = float("inf")


def bellman_ford(edges, start, N):
    # dist[i] = 지금까지 찾은, 시작점에서 i번 노드까지의 가장 짧은 거리
    dist = [INF] * (N + 1)
    dist[start] = 0

    # 1) 보통의 벨만-포드: 모든 간선 보기를 N-1번 반복한다
    for _ in range(N - 1):
        for a, b, cost in edges:
            if dist[a] != INF and dist[a] + cost < dist[b]:
                dist[b] = dist[a] + cost

    # 2) 아직도 줄어드는 노드는 음수 사이클의 영향을 받는 노드다
    # N번 반복해야 사이클 뒤에 이어진 노드까지 -INF가 모두 퍼진다
    for _ in range(N):
        for a, b, cost in edges:
            if dist[a] != INF and dist[a] + cost < dist[b]:
                dist[b] = -INF
    return dist


def main():
    # 3 → 2 → 4 → 3 이 음수 사이클이고, 5는 그 사이클 뒤에 이어져 있다
    # 6은 사이클과 상관없이 갈 수 있고, 7은 이어진 간선이 없다
    N = 7
    edges = [(1, 2, 4), (1, 3, 2), (2, 4, 2), (3, 2, -3),
             (3, 5, 6), (4, 5, -1), (4, 3, -1), (1, 6, 7)]
    dist = bellman_ford(edges, 1, N)
    for i in range(1, N + 1):
        if dist[i] == INF:
            print(f"{i}번: 갈 수 없음")
        elif dist[i] == -INF:
            print(f"{i}번: 끝없이 줄어듦")
        else:
            print(f"{i}번: {dist[i]}")


main()

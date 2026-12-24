# INF = 무한대. "아직 갈 수 없다"는 뜻으로 쓴다
INF = float("inf")


# 최단 거리 목록을 돌려준다. 시작점에서 갈 수 있는 음수 사이클이 있으면 None
def bellman_ford(edges, start, N):
    # dist[i] = 지금까지 찾은, 시작점에서 i번 노드까지의 가장 짧은 거리
    dist = [INF] * (N + 1)
    dist[start] = 0                 # 시작점까지의 거리는 0

    # 최단 경로의 간선은 많아야 N-1개이므로 N-1번 반복한다
    for _ in range(N - 1):
        updated = False             # 이번 라운드에서 줄어든 곳이 있었는지
        # 한 라운드 = 모든 간선을 한 번씩 보기
        for a, b, cost in edges:
            # a까지 갈 수 있고, a를 거쳐 b로 가는 길이 더 짧으면 갱신한다
            if dist[a] != INF and dist[a] + cost < dist[b]:
                dist[b] = dist[a] + cost
                updated = True
        # 줄어든 곳이 없으면 더 돌아도 똑같으므로 일찍 끝낸다
        if not updated:
            break

    # 한 번 더 모든 간선을 본다. 아직도 줄어드는 곳이 있으면 음수 사이클이다
    for a, b, cost in edges:
        if dist[a] != INF and dist[a] + cost < dist[b]:
            return None
    return dist


def main():
    # 노드 5개, 방향 간선 6개. (출발, 도착, 비용)이고 비용이 음수일 수 있다
    N = 5
    edges = [(1, 2, 4), (1, 3, 2), (2, 4, 2),
             (3, 2, -3), (3, 5, 6), (4, 5, -1)]
    print("최단 거리:", bellman_ford(edges, 1, N)[1:])

    # 4→3(-1)을 더하면 3 → 2 → 4 → 3을 돌 때마다 2씩 줄어든다
    cycle = edges + [(4, 3, -1)]
    print("음수 사이클이 있을 때:", bellman_ford(cycle, 1, N))


main()

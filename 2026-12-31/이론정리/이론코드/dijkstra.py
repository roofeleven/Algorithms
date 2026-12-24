import heapq

# INF = 무한대. "아직 가는 길을 모른다"는 뜻으로 쓴다
INF = float("inf")


def dijkstra(graph, start, N):
    # dist[i] = 지금까지 찾은, 시작점에서 i번 노드까지의 가장 짧은 거리
    dist = [INF] * (N + 1)
    # prev[i] = 가장 짧은 길에서 i번 노드 바로 앞에 있는 노드 (경로를 구할 때 쓴다)
    prev = [0] * (N + 1)

    dist[start] = 0                 # 시작점까지의 거리는 0
    # 힙에는 (거리, 노드)를 넣는다. 첫 값인 거리가 작은 것부터 나온다
    heap = [(0, start)]

    while heap:
        # 거리가 가장 작은 기록을 꺼낸다. cost = 시작점에서 now까지의 거리
        cost, now = heapq.heappop(heap)
        # 이미 더 짧은 길을 찾은 노드라면 예전에 넣은 낡은 기록이므로 버린다
        if cost > dist[now]:
            continue

        # 여기까지 왔으면 now의 최단 거리는 cost로 확정이다. 이웃을 하나씩 본다
        for nexts, next_cost in graph[now]:
            # now를 거쳐서 nexts로 갔을 때의 거리
            new_cost = cost + next_cost
            # 지금까지 알던 길보다 짧을 때만 갱신한다
            if new_cost < dist[nexts]:
                dist[nexts] = new_cost
                prev[nexts] = now   # nexts 바로 앞 노드는 now
                heapq.heappush(heap, (new_cost, nexts))
    return dist, prev


# start에서 end까지의 최단 경로를 노드 목록으로 돌려준다
def get_path(prev, start, end):
    path = [end]
    # 도착점에서 시작해 바로 앞 노드를 따라 시작점까지 거슬러 간다
    while path[-1] != start:
        path.append(prev[path[-1]])
    # 도착점 → 시작점 순서로 모았으므로 뒤집어서 돌려준다
    return path[::-1]


def main():
    # 노드 6개, 방향 간선 8개. (출발, 도착, 비용)
    N = 6
    edges = [(1, 2, 2), (1, 3, 5), (2, 3, 1), (2, 4, 2),
             (3, 5, 3), (4, 5, 1), (4, 6, 4), (5, 6, 1)]

    # 인접 리스트 만들기: graph[a]에 (이웃, 비용)을 넣는다
    graph = [[] for _ in range(N + 1)]
    for a, b, cost in edges:
        graph[a].append((b, cost))  # 무방향이면 graph[b].append((a, cost))도 넣는다

    # 1번에서 출발해 모든 노드까지의 최단 거리를 구한다
    dist, prev = dijkstra(graph, 1, N)
    print("최단 거리:", dist[1:])
    print("1 → 6 경로:", get_path(prev, 1, 6))


main()

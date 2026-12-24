from collections import deque


def bfs(graph, start, N):
    # visited[i] = i번 노드를 방문했으면 True, 아직이면 False
    visited = [False] * (N + 1)
    # dist[i] = 시작점에서 i번 노드까지의 거리. -1은 아직 가지 못했다는 뜻
    dist = [-1] * (N + 1)

    # 시작점은 이미 도착해 있으므로 방문 표시를 하고 거리를 0으로 둔다
    visited[start] = True
    dist[start] = 0
    # 큐에는 "방문했지만 아직 이웃을 살펴보지 않은 노드"가 들어 있다
    queue = deque([start])

    # 큐가 빌 때까지 = 더 살펴볼 노드가 없을 때까지
    while queue:
        # 가장 먼저 넣은 노드를 꺼낸다. 그래서 가까운 노드부터 처리된다
        now = queue.popleft()
        # 꺼낸 노드의 이웃을 하나씩 본다
        for nexts in graph[now]:
            # 이미 방문한 이웃은 더 짧은 길로 도착해 있으므로 건너뛴다
            if not visited[nexts]:
                # 큐에 넣을 때 바로 표시해야 같은 노드가 두 번 들어가지 않는다
                visited[nexts] = True
                # 이웃까지의 거리 = 지금 노드까지의 거리 + 1
                dist[nexts] = dist[now] + 1
                queue.append(nexts)
    return dist


def main():
    # 노드 6개, 무방향 간선 6개
    N = 6
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 6)]

    # 인접 리스트 만들기 (무방향이라 양쪽에 넣는다)
    graph = [[] for _ in range(N + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    # 1번에서 출발해 모든 노드까지의 거리를 구한다
    dist = bfs(graph, 1, N)
    for i in range(1, N + 1):
        print(f"1 → {i}: {dist[i]}")


main()

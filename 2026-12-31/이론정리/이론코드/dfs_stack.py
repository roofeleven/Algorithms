def dfs(graph, start, N):
    # visited[i] = i번 노드를 방문했으면 True, 아직이면 False
    visited = [False] * (N + 1)
    # order = 방문한 노드를 순서대로 담는 목록
    order = []
    # 스택에는 "앞으로 가 볼 노드"가 들어 있다. 파이썬 리스트를 그대로 쓴다
    stack = [start]

    # 스택이 빌 때까지 = 가 볼 노드가 없을 때까지
    while stack:
        # 가장 나중에 넣은 노드를 꺼낸다. 그래서 한 방향으로 깊이 들어간다
        now = stack.pop()
        # 같은 노드가 여러 번 들어갈 수 있으므로, 이미 방문했으면 버린다
        if visited[now]:
            continue
        # 꺼낸 지금이 실제로 방문하는 순간이다
        visited[now] = True
        order.append(now)

        # 나중에 넣은 것이 먼저 나오므로, 거꾸로 넣어야 앞쪽 이웃부터 방문한다
        for nexts in reversed(graph[now]):
            if not visited[nexts]:
                stack.append(nexts)
    return order


def main():
    # 노드 6개, 무방향 간선 6개
    N = 6
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 6)]

    # 인접 리스트 만들기 (무방향이라 양쪽에 넣는다)
    graph = [[] for _ in range(N + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    print("방문 순서:", dfs(graph, 1, N))   # 1번에서 출발


main()

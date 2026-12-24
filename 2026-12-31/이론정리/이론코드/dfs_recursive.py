import sys

# 파이썬은 기본으로 재귀를 1000번 정도까지만 허용하므로 한도를 늘린다
sys.setrecursionlimit(10**6)


# now에 들어가서, 갈 수 있는 곳을 끝까지 방문한다
def dfs(graph, now, visited, order):
    # 들어오자마자 방문 표시를 한다. 늦게 하면 두 노드를 끝없이 오갈 수 있다
    visited[now] = True
    # 방문한 순서를 기록한다
    order.append(now)

    # 이웃을 앞에서부터 하나씩 본다
    for nexts in graph[now]:
        # 아직 방문하지 않은 이웃이면 바로 그쪽으로 들어간다
        if not visited[nexts]:
            dfs(graph, nexts, visited, order)
            # 여기로 돌아왔다면 nexts 쪽은 모두 방문한 것이다. 다음 이웃을 본다
    # 반복문이 끝나면 더 갈 곳이 없으므로, 자신을 부른 노드로 되돌아간다


def main():
    # 노드 6개, 무방향 간선 6개
    N = 6
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 6)]

    # 인접 리스트 만들기 (무방향이라 양쪽에 넣는다)
    graph = [[] for _ in range(N + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)

    # visited[i] = i번 노드를 방문했으면 True, 아직이면 False
    visited = [False] * (N + 1)
    # order = 방문한 노드를 순서대로 담는 목록
    order = []
    dfs(graph, 1, visited, order)   # 1번에서 출발
    print("방문 순서:", order)


main()

# INF = 무한대. "간선이 없어서 갈 수 없다"는 뜻으로 쓴다
INF = float("inf")


# 인접 리스트 만들기: graph[a] = a와 이어진 이웃들의 목록
def build_list(edges, N):
    # 노드 번호가 1부터 N까지라서 N+1칸을 만든다 (0번 칸은 쓰지 않는다)
    graph = [[] for _ in range(N + 1)]
    for a, b in edges:
        graph[a].append(b)          # a에서 b로 갈 수 있다
        graph[b].append(a)          # b에서 a로도 갈 수 있다 (방향 그래프면 이 줄을 뺀다)
    return graph


# 인접 행렬 만들기: matrix[a][b] = 1이면 이어짐, 0이면 이어지지 않음
def build_matrix(edges, N):
    # (N+1) x (N+1) 표를 0으로 채운다. 처음에는 아무것도 이어지지 않은 상태
    matrix = [[0] * (N + 1) for _ in range(N + 1)]
    for a, b in edges:
        matrix[a][b] = 1            # a행 b열에 "이어짐" 표시
        matrix[b][a] = 1            # 반대쪽도 표시 (방향 그래프면 이 줄을 뺀다)
    return matrix


# 가중치가 있는 인접 리스트 (방향 그래프): 이웃과 비용을 함께 넣는다
def build_weighted_list(edges, N):
    graph = [[] for _ in range(N + 1)]
    for a, b, cost in edges:
        graph[a].append((b, cost))  # a에서 b로 가는 데 cost가 든다
    return graph


# 가중치가 있는 인접 행렬 (방향 그래프): 칸에 1 대신 비용을 넣는다
def build_weighted_matrix(edges, N):
    # 간선이 없는 칸은 0이 아니라 INF. 0으로 두면 "공짜로 갈 수 있다"는 뜻이 된다
    matrix = [[INF] * (N + 1) for _ in range(N + 1)]
    for i in range(1, N + 1):
        matrix[i][i] = 0            # 자기 자신까지의 비용은 0
    for a, b, cost in edges:
        # 같은 간선이 여러 번 들어오면 가장 싼 비용만 남긴다
        matrix[a][b] = min(matrix[a][b], cost)
    return matrix


def main():
    # 노드 6개, 무방향 간선 6개
    N = 6
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (5, 6)]

    print("인접 리스트")
    graph = build_list(edges, N)
    for i in range(1, N + 1):
        print(i, graph[i])

    print("인접 행렬")
    matrix = build_matrix(edges, N)
    for i in range(1, N + 1):
        print(i, matrix[i][1:])     # 쓰지 않는 0번 칸은 빼고 출력

    # 노드 3개, 방향 간선 3개. 1→2 간선이 비용 7과 3으로 두 번 들어온다
    weighted = [(1, 2, 7), (1, 2, 3), (2, 3, 1)]
    print("가중치 리스트:", build_weighted_list(weighted, 3)[1:])
    print("가중치 행렬:", [row[1:] for row in build_weighted_matrix(weighted, 3)[1:]])


main()

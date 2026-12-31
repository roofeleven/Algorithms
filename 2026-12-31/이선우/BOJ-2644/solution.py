import sys
from collections import deque
def main():
    input = sys.stdin.readline

    ## params init
    n = int(input().strip())
    a, b = map(int, input().split())
    m = int(input().strip())

    relationships = dict()
    for _ in range(1,n+1):
       relationships[_] = list()

    for _ in range(m):
        x , y = map(int, input().split())
        relationships[x].append(y)
        relationships[y].append(x)

    answer = -1
    queue = deque([(a, 0)])
    visited = set([a])

    while queue:
        now, chon = queue.popleft()
        if now == b:
            answer = chon
            break
        for nexts in relationships[now]:
            if nexts not in visited:
                queue.append((nexts, chon+1))
                visited.add(nexts)

    print(answer)

main()

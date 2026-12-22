import sys
input=sys.stdin.readline


r, c, k=map(int, input().split())
rcmap=[]
for _ in range(r):
    rcmap.append(input().strip())

#전 문제에서 같은 길 안에서 지나간 칸 또 가면 안되고,
#다른 길에서는 그 칸을 다시 쓸 수 있어야
#전 문제에서 visited를 지우는거 추가
visited=[[False]*c for _ in range(r)]
answer=0

def visit(row,col,length):
    global answer

    if row==0 and col==c-1:
        if length==k:
            answer+=1
        return

    visited[row][col]=True

    for move_row, move_col in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        next_row = row + move_row
        next_col = col + move_col
        if 0<=next_row<r and 0<=next_col<c:
            if rcmap[next_row][next_col] !="T":
                if visited[next_row][next_col]is False:
                    visit(next_row,next_col,length+1)

    visited[row][col]=False

visit(r-1,0,1)
print(answer)

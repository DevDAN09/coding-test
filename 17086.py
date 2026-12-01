from collections import deque
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(N)]
dist = [[-1] * M for _ in range(N)]
     # 좌  우 상 하  좌상 좌하 우상 우하
dr = [-1, 1, 0, 0, -1, -1, 1, 1]
dc = [0, 0, -1, 1, -1, 1, -1, 1]

q = deque()

for r in range(N):
    for c in range(M):
        if grid[r][c] == 1:
            q.append((r, c))
            dist[r][c] = 0

while q:
    r, c = q.popleft()
    for d in range(8):
        nr, nc = r + dr[d], c + dc[d]
        if 0 <= nr < N and 0 <= nc < M:
            if dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))

ans = 0

for i in range(N):
    for j in range(M):
        if ans < dist[i][j]:
            ans = dist[i][j]

print(ans)
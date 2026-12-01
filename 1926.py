from collections import deque

import sys
input = sys.stdin.readline

n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
visited = [[False] * m for _ in range(n)]

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

def bfs(sr, sc):
    q = deque([(sr, sc)])
    visited[sr][sc] = True
    area = 1

    while q:
        r, c = q.popleft()
        for d in range(4):
            nr, nc = r + dr[d], c + dc[d]
            if 0 <= nr < n and 0 <= nc < m:
                if grid[nr][nc] == 1 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    q.append((nr,nc))
                    area += 1
    return area

count = 0
max_area = 0

for r in range(n):
    for c in range(m):
        if grid[r][c] == 1 and not visited[r][c]:
            count += 1
            max_area = max(max_area, bfs(r,c))

print(count)
print(max_area)
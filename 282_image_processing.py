import sys
from collections import deque

input = sys.stdin.readline

H, W = map(int, input().split())
image = [list(map(int, input().split())) for _ in range(H)]
Q = int(input())

directions = ((1, 0), (-1, 0), (0, 1), (0, -1))


def flood_fill(sr: int, sc: int, new_color: int) -> None:
    original_color = image[sr][sc]
    if original_color == new_color:
        return

    visited = [[False] * W for _ in range(H)]
    queue = deque([(sr, sc)])
    visited[sr][sc] = True
    component = []

    while queue:
        r, c = queue.popleft()
        component.append((r, c))

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc
            if nr < 0 or nr >= H or nc < 0 or nc >= W:
                continue
            if visited[nr][nc]:
                continue
            if image[nr][nc] != original_color:
                continue
            visited[nr][nc] = True
            queue.append((nr, nc))

    for r, c in component:
        image[r][c] = new_color


for _ in range(Q):
    i, j, c = map(int, input().split())
    flood_fill(i - 1, j - 1, c)

for row in image:
    print(*row)

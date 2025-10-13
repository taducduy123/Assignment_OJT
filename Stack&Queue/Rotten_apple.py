from collections import deque

def min_days_to_rot(grid):
    if not grid or not grid[0]:
        return -1

    m, n = len(grid), len(grid[0])
    q = deque()
    fresh = 0

    # Collect all rotten apples (2) into the queue; count fresh apples (1)
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0  # no fresh apples, no days needed

    days = 0
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]

    # BFS by "days" (each while-iteration represents one day)
    while q and fresh > 0:
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2         # rot the fresh apple
                    fresh -= 1
                    q.append((nr, nc))
        days += 1  # increment only when spread occurs in this day

    return days if fresh == 0 else -1


# Usage
grid = [
    [2,1,0],
    [1,1,0],
    [0,1,1]
]
print(min_days_to_rot(grid))


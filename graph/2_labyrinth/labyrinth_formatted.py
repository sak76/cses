import sys
from collections import deque
from typing import Optional

MOVES = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
START_MARK = '*'


def find_cell(grid: list[str], target: str) -> tuple[int, int]:
    for r, row in enumerate(grid):
        c = row.find(target)
        if c != -1:
            return r, c
    raise ValueError(f"{target!r} not found in grid")


def shortest_path(grid: list[str]) -> Optional[str]:
    rows, cols = len(grid), len(grid[0])
    start = find_cell(grid, 'A')
    end = find_cell(grid, 'B')

    came_by = [[None] * cols for _ in range(rows)]
    came_by[start[0]][start[1]] = START_MARK
    queue = deque([start])

    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            break
        for move, (dr, dc) in MOVES.items():
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and grid[nr][nc] != '#' and came_by[nr][nc] is None):
                came_by[nr][nc] = move
                queue.append((nr, nc))

    if came_by[end[0]][end[1]] is None:
        return None

    path = []
    r, c = end
    while (r, c) != start:
        move = came_by[r][c]
        path.append(move)
        dr, dc = MOVES[move]
        r, c = r - dr, c - dc
    return ''.join(reversed(path))


def main() -> None:
    tokens = sys.stdin.read().split()
    n = int(tokens[0])
    grid = tokens[2:2 + n]

    path = shortest_path(grid)
    if path is None:
        print("NO")
    else:
        print("YES")
        print(len(path))
        print(path)


if __name__ == "__main__":
    main()

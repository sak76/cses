import sys
from collections import deque

DIRS = [(-1, 0, 'U'), (1, 0, 'D'), (0, -1, 'L'), (0, 1, 'R')]

def labyrinth(grid, rows, cols, start_r, start_c) :
    parent = [[None for cell in row] for row in grid]

    end_coordinates = bfs(grid, parent, start_r, start_c)

    if end_coordinates is not None:
        end_r, end_c = end_coordinates
        print("YES")
        path = []
        while end_r != start_r or end_c != start_c:
            end_r, end_c, d = parent[end_r][end_c]
            path.append(d)

        print(len(path))
        path.reverse()
        path_string = "".join(path)
        print(path_string)
    else :
        print("NO")

def bfs(grid, parent, start_r, start_c) :
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    queue.append((start_r, start_c))
    parent[start_r][start_c] = (start_r, start_c, None)

    while queue :
        curr_r, curr_c = queue.popleft()

        if grid[curr_r][curr_c] == 'B':
            return curr_r, curr_c

        for dr,dc, d in DIRS:
            new_r = curr_r + dr
            new_c = curr_c + dc
            if is_inside(new_r, new_c, rows, cols) and (grid[new_r][new_c] == '.' or grid[new_r][new_c] == 'B') and parent[new_r][new_c] is None:
                queue.append((new_r, new_c))
                parent[new_r][new_c] = (curr_r, curr_c, d)

    return None

def is_inside(r, c, rows, cols):
    return 0 <= r < rows and 0 <= c < cols

def main():
    tokens = sys.stdin.read().split()
    rows = int(tokens[0])
    cols = int(tokens[1])
    grid = tokens[2:2 + rows]
    start_r, start_c = None, None

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'A':
                start_r, start_c = r,c
                break

    labyrinth(grid, rows, cols, start_r, start_c)

if __name__ == "__main__":
    main()

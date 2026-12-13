"""Shortest route through ASCII mazes (Tiny Maze).

The grader drops one case file in the input folder; it holds a count
followed by that many grids of '#', '.', 'S' and 'E'. For each grid
we print the fewest 4-way steps from S to E (-1 if walled off) into
the matching .out file. Plain BFS: every step costs the same, so the
first arrival at E is optimal.
"""

import os


def locate_endpoints(grid):
    """Scan once for the start and exit squares."""
    start = exit_sq = None
    for r, line in enumerate(grid):
        for c, cell in enumerate(line):
            if cell == "S":
                start = (r, c)
            elif cell == "E":
                exit_sq = (r, c)
    return start, exit_sq


def fewest_steps(grid, h, w):
    """Breadth-first distance S -> E, or -1 when unreachable."""
    begin, goal = locate_endpoints(grid)
    seen = {begin: 0}
    frontier = [begin]
    head = 0
    while head < len(frontier):
        y, x = frontier[head]
        head += 1
        if (y, x) == goal:
            return seen[(y, x)]
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            ny, nx = y + dy, x + dx
            nxt = (ny, nx)
            if 0 <= ny < h and 0 <= nx < w and nxt not in seen:
                if grid[ny][nx] != "#":
                    seen[nxt] = seen[(y, x)] + 1
                    frontier.append(nxt)
    return -1


def answers_for(blob):
    """Split the case text into mazes and solve each one."""
    rows = blob.splitlines()
    total = int(rows[0])
    pos = 1
    out = []
    for _ in range(total):
        h, w = (int(v) for v in rows[pos].split())
        pos += 1
        out.append(str(fewest_steps(rows[pos:pos + h], h, w)))
        pos += h
    return out


def run():
    src = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    case = sorted(f for f in os.listdir(src) if f.endswith(".in"))[0]
    with open(os.path.join(src, case)) as fh:
        lines = answers_for(fh.read())
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, case[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    run()

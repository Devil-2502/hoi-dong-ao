import sys
import time

from astar import astar


def read_map(path):
    with open(path, encoding="utf-8") as f:
        grid = [line.rstrip("\n") for line in f if line.strip()]
    start = goal = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                start = (r, c)
            elif ch == "G":
                goal = (r, c)
    return grid, start, goal


if __name__ == "__main__":
    grid, start, goal = read_map(sys.argv[1])
    t0 = time.time()
    path, expanded = astar(grid, start, goal)
    print(f"length={len(path) - 1 if path else None} expanded={expanded} time={time.time() - t0:.4f}s")

import heapq

from heuristics import manhattan

MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]


def neighbors(grid, pos):
    rows, cols = len(grid), len(grid[0])
    for dr, dc in MOVES:
        r, c = pos[0] + dr, pos[1] + dc
        if 0 <= r < rows and 0 <= c < cols and grid[r][c] != "#":
            yield (r, c)


def astar(grid, start, goal):
    frontier = [(manhattan(start, goal), 0, start)]
    came_from = {start: None}
    cost = {start: 0}
    expanded = 0
    while frontier:
        _, g, current = heapq.heappop(frontier)
        expanded += 1
        if current == goal:
            break
        for nxt in neighbors(grid, current):
            new_cost = g + 1
            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                came_from[nxt] = current
                heapq.heappush(frontier, (new_cost + manhattan(nxt, goal), new_cost, nxt))
    if goal not in came_from:
        return None, expanded
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    return path[::-1], expanded

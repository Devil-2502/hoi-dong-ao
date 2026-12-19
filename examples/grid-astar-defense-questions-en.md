# Expected defense questions — Grid A*

**Project type:** capstone (graduation-level) · **Material read:** `astar.py`, `heuristics.py`, `main.py`, `test_astar.py`, `README.md`, `maps/`

---

## Committee Chair

### 1. What problem does the project solve, and what is your contribution beyond a textbook A*?  `Basic`
- **Why the committee asks:** a capstone must show a contribution; the code is a standard A* (`astar.py` lines 16–38).
- **Key points:** state the problem (8-direction grid pathfinding), what you added or evaluated, and be honest about the scope.

### 2. The README says the algorithm "always finds the shortest path". What is that claim based on?  `Hard`
- **Why:** `README.md` line 6 versus `heuristics.py` line 2 and `astar.py` line 5.
- **Key points:** optimality needs an admissible heuristic. With diagonal moves of cost 1 (line 27), Manhattan distance overestimates, so the claim does not hold. On `maps/map2.txt` the program returns length 8 while the true shortest is 7.

### 3. The README promises a comparison with BFS on 3 maps. Where is it?  `Applied`
- **Why:** `README.md` line 7; there is no BFS code in the project.
- **Key points:** admit it is missing or show where it lives; a capstone needs the evaluation it claims.

## Technical Reviewer

### 4. Walk us through lines 21–31 of `astar.py`.  `Basic`
- **Key points:** pop lowest f, count expansion, stop at goal, relax neighbors with cost g+1, push with f = g + h.

### 5. Which heuristic would be admissible for 8-direction unit-cost moves?  `Applied`
- **Key points:** Chebyshev distance `max(|dr|, |dc|)`; octile distance if diagonals cost √2.

### 6. A node can be pushed several times into `frontier` (line 31). Do you skip stale entries when popping?  `Hard`
- **Why:** line 22 pops without checking whether `g` is still the best cost.
- **Key points:** stale entries get expanded again; add `if g > cost[current]: continue`.

### 7. With an inconsistent heuristic, is stopping at line 24–25 the first time the goal is popped still safe?  `Hard`
- **Key points:** only guaranteed with admissible and consistent heuristics; here neither holds.

### 8. Diagonal moves at line 5 can cut corners between two walls. Is that intended?  `Applied`
- **Why:** `neighbors` (lines 8–13) checks only the target cell.
- **Key points:** explain the rule; many games forbid squeezing diagonally between two blocked cells.

### 9. What do your tests cover?  `Applied`
- **Why:** `test_astar.py` has two tests (straight line, blocked).
- **Key points:** no diagonal case, no optimality check against BFS; propose a test that would have caught map2.

### 10. `main.py` line 24 prints `time=0.0000s` or close to it on every map. Is that measurement meaningful?  `Applied`
- **Key points:** maps are tiny and `time.time()` is coarse; use `time.perf_counter()`, larger maps and repeated runs.

### 11. What happens if the map has no `S` or `G`?  `Applied`
- **Why:** `read_map` (lines 7–17) leaves `start`/`goal` as `None`, and `astar` is called anyway.
- **Key points:** the program crashes; validate input.

## Practitioner

### 12. How would the algorithm scale to a 1000 × 1000 map?  `Applied`
- **Key points:** memory for `cost` and `came_from`, heap size; mention JPS or hierarchical pathfinding.

### 13. Where would this be used in practice, and what would change?  `Basic`
- **Key points:** games, robots; non-uniform costs, dynamic obstacles.

### 14. If terrain had different costs (mud, road), what would you change?  `Applied`
- **Key points:** step cost per cell instead of `g + 1` at line 27; heuristic scaled by the minimum cost.

### 15. How would you prove to us, today, that your results are correct?  `Hard`
- **Key points:** compare against BFS/Dijkstra on many random maps; report any mismatch honestly.

---

## Weak points to prepare

1. **Inadmissible heuristic** makes the "always shortest" claim false (`heuristics.py` line 2, `README.md` line 6; map2 returns 8 vs. 7). Switch to Chebyshev and re-run.
2. **Missing BFS comparison** promised in `README.md` line 7.
3. **Stale heap entries** not skipped (`astar.py` line 22).
4. **Thin tests** with no optimality check.
5. **Timing at 0.0000s** is not evidence of speed.

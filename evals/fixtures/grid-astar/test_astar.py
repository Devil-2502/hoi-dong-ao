from astar import astar


def test_straight_line():
    grid = ["S...G"]
    path, _ = astar(grid, (0, 0), (0, 4))
    assert len(path) - 1 == 4


def test_blocked():
    grid = ["S#G"]
    path, _ = astar(grid, (0, 0), (0, 2))
    assert path is None

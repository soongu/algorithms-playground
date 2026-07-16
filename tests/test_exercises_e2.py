"""E-2 과제 풀이(도달 가능 정점 수·두 정점 최단 거리·미로 경로 복원)가
입력→출력으로 정확한지 못박는다. (교안 답안에는 이 테스트를 인용하지 않는다.)
"""

from algorithms.exercises_e2 import count_reachable, shortest_hops, maze_path

DIAMOND = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 4],
    3: [1, 5],
    4: [2, 5],
    5: [3, 4],
}


# ── [기초] 도달 가능한 정점의 개수 ─────────────────────────
def test_count_reachable_all():
    assert count_reachable(DIAMOND, 0) == 6


def test_count_reachable_partial():
    assert count_reachable({0: [1], 1: [0], 2: []}, 0) == 2


def test_count_reachable_isolated():
    assert count_reachable({0: [], 1: [2], 2: [1]}, 0) == 1


# ── [응용] 두 정점 사이 최단 거리 ─────────────────────────
def test_shortest_hops_far():
    assert shortest_hops(DIAMOND, 0, 5) == 3


def test_shortest_hops_self():
    assert shortest_hops(DIAMOND, 0, 0) == 0


def test_shortest_hops_neighbor():
    assert shortest_hops(DIAMOND, 0, 1) == 1


def test_shortest_hops_unreachable():
    assert shortest_hops({0: [1], 1: [0], 2: []}, 0, 2) == -1


# ── [심화] 미로 최단 경로 되짚기 ──────────────────────────
MAZE = [
    [0, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
]


def _is_valid_path(maze, path, start, goal):
    if not path:
        return False
    if path[0] != start or path[-1] != goal:
        return False
    for (r, c) in path:
        if maze[r][c] != 0:                 # 모든 칸이 길(0)이어야
            return False
    for (r1, c1), (r2, c2) in zip(path, path[1:]):
        if abs(r1 - r2) + abs(c1 - c2) != 1:   # 인접(상하좌우)이어야
            return False
    return True


def test_maze_path_valid_and_shortest():
    path = maze_path(MAZE, (0, 0), (4, 4))
    assert _is_valid_path(MAZE, path, (0, 0), (4, 4))
    # 최단이라 칸 수 = 걸음 수 8 + 1 = 9
    assert len(path) == 9


def test_maze_path_starts_and_ends_right():
    path = maze_path(MAZE, (0, 0), (4, 4))
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)


def test_maze_path_blocked():
    maze = [
        [0, 0, 0],
        [0, 1, 1],
        [0, 1, 0],
    ]
    assert maze_path(maze, (0, 0), (2, 2)) == []


def test_maze_path_same_cell():
    assert maze_path([[0]], (0, 0), (0, 0)) == [(0, 0)]


def test_maze_path_straight_line():
    path = maze_path([[0, 0, 0, 0]], (0, 0), (0, 3))
    assert path == [(0, 0), (0, 1), (0, 2), (0, 3)]

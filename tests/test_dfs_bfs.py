"""E-2 DFS·BFS·격자 탐색·최단 경로 구현이 입력→출력으로 정확한지 못박는다.

방문 체크(visited)·DFS(재귀/스택)·BFS(큐)·연결 요소·격자(섬의 개수)·가중치 없는
그래프의 최단 경로(BFS)·미로 최단거리를 경계까지 기계로 보증한다. DFS 스택 버전이
재귀 버전과 같은 방문 순서인지, BFS가 레벨 순인지, 사이클에서 무한 루프에 빠지지
않는지까지 확인한다. (교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.dfs_bfs import (
    dfs_recursive,
    dfs_stack,
    bfs,
    count_components,
    count_islands,
    bfs_distances,
    maze_shortest,
)


# DFS와 BFS의 순서가 확 다른 그림(사이클 0-1-3-5-4-2-0):
#        0
#       / \
#      1   2
#      |   |
#      3   4
#       \ /
#        5
DIAMOND = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 4],
    3: [1, 5],
    4: [2, 5],
    5: [3, 4],
}


# ── DFS: 재귀 ─────────────────────────────────────────────
def test_dfs_recursive_order():
    # 끝까지 파고들었다 되돌아온다: 0→1→3→5→4→2
    assert dfs_recursive(DIAMOND, 0) == [0, 1, 3, 5, 4, 2]


def test_dfs_recursive_visits_all_reachable():
    assert set(dfs_recursive(DIAMOND, 0)) == {0, 1, 2, 3, 4, 5}


def test_dfs_recursive_single_node():
    assert dfs_recursive({0: []}, 0) == [0]


def test_dfs_recursive_no_infinite_loop_on_cycle():
    # 사이클(0-1-2-0)에서 visited가 없으면 무한 루프. 여섯 원소가 아니라 딱 셋.
    cycle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
    assert dfs_recursive(cycle, 0) == [0, 1, 2]


# ── DFS: 스택(반복) ────────────────────────────────────────
def test_dfs_stack_matches_recursive():
    # 이웃을 역순으로 쌓아 재귀 DFS와 순서가 같다.
    assert dfs_stack(DIAMOND, 0) == dfs_recursive(DIAMOND, 0)


def test_dfs_stack_visits_all_reachable():
    assert set(dfs_stack(DIAMOND, 0)) == {0, 1, 2, 3, 4, 5}


def test_dfs_stack_no_duplicates():
    # 같은 정점이 스택에 여러 번 쌓여도 결과엔 한 번씩만.
    order = dfs_stack(DIAMOND, 0)
    assert len(order) == len(set(order))


# ── BFS: 큐 ───────────────────────────────────────────────
def test_bfs_level_order():
    # 가까운 곳부터 넓게: 레벨 0(0) → 레벨 1(1,2) → 레벨 2(3,4) → 레벨 3(5)
    assert bfs(DIAMOND, 0) == [0, 1, 2, 3, 4, 5]


def test_bfs_visits_all_reachable():
    assert set(bfs(DIAMOND, 0)) == {0, 1, 2, 3, 4, 5}


def test_bfs_no_duplicate_enqueue():
    order = bfs(DIAMOND, 0)
    assert len(order) == len(set(order))


# ── 연결 요소 ─────────────────────────────────────────────
def test_count_components_three():
    # {0,1,2}, {3,4}, {5(고립)} = 3덩어리
    assert count_components(6, [(0, 1), (1, 2), (3, 4)]) == 3


def test_count_components_one_connected():
    assert count_components(4, [(0, 1), (1, 2), (2, 3)]) == 1


def test_count_components_all_isolated():
    # 간선이 하나도 없으면 정점 수만큼의 덩어리
    assert count_components(5, []) == 5


def test_count_components_single_vertex():
    assert count_components(1, []) == 1


# ── 격자: 섬의 개수 ───────────────────────────────────────
def test_count_islands_five():
    grid = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1],
    ]
    assert count_islands(grid) == 5


def test_count_islands_none():
    assert count_islands([[0, 0], [0, 0]]) == 0


def test_count_islands_all_one_big():
    assert count_islands([[1, 1], [1, 1]]) == 1


def test_count_islands_diagonal_not_connected():
    # 대각선은 이어지지 않는다(상하좌우만). 2개 섬.
    assert count_islands([[1, 0], [0, 1]]) == 2


def test_count_islands_empty():
    assert count_islands([]) == 0


# ── 최단 경로(BFS 거리) ───────────────────────────────────
def test_bfs_distances_diamond():
    assert bfs_distances(DIAMOND, 0) == {0: 0, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3}


def test_bfs_distances_start_is_zero():
    assert bfs_distances(DIAMOND, 3)[3] == 0


def test_bfs_distances_unreachable_absent():
    # 2는 0에서 못 닿음 → dist에 키가 없다
    g = {0: [1], 1: [0], 2: []}
    dist = bfs_distances(g, 0)
    assert dist == {0: 0, 1: 1}
    assert 2 not in dist


# ── 미로 최단거리 ─────────────────────────────────────────
def test_maze_shortest_reachable():
    maze = [
        [0, 0, 1, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0],
    ]
    # 맨해튼 거리 8이 곧 최단(모든 길이 뚫려 있음)
    assert maze_shortest(maze, (0, 0), (4, 4)) == 8


def test_maze_shortest_blocked():
    # 도착이 벽으로 완전히 둘러싸여 못 닿음
    maze = [
        [0, 0, 0],
        [0, 1, 1],
        [0, 1, 0],
    ]
    assert maze_shortest(maze, (0, 0), (2, 2)) == -1


def test_maze_shortest_same_cell():
    assert maze_shortest([[0]], (0, 0), (0, 0)) == 0


def test_maze_shortest_straight_line():
    # 한 줄 복도: 0→끝은 걸음 수 = 칸 수 - 1
    assert maze_shortest([[0, 0, 0, 0]], (0, 0), (0, 3)) == 3

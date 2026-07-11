"""C-3 그래프 표현 과제 풀이가 입력→출력으로 정확한지 못박는다.

(교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""

from structures.exercises_c3 import most_connected, matrix_to_list, in_out_degree


# ── [기초] 가장 많이 연결된 정점 ────────────────────────────────────────────
def test_most_connected_basic():
    # 1번이 0,2,3 셋과 이어져 차수 3으로 최대
    edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4)]
    assert most_connected(5, edges) == 1


def test_most_connected_tie_returns_smaller():
    assert most_connected(3, [(0, 2), (1, 2)]) == 2    # 2가 차수 2로 최대
    assert most_connected(2, [(0, 1)]) == 0            # 동점이면 작은 번호


def test_most_connected_no_edges():
    assert most_connected(3, []) == 0                  # 간선 없으면 다 0 → 0번


# ── [응용] 인접 행렬 → 인접 리스트 ──────────────────────────────────────────
def test_matrix_to_list():
    matrix = [
        [0, 1, 1, 0],
        [1, 0, 0, 1],
        [1, 0, 0, 1],
        [0, 1, 1, 0],
    ]
    assert matrix_to_list(matrix) == [[1, 2], [0, 3], [0, 3], [1, 2]]


def test_matrix_to_list_empty_graph():
    assert matrix_to_list([[0, 0], [0, 0]]) == [[], []]


# ── [심화] 방향 그래프 진입/진출 차수 ───────────────────────────────────────
def test_in_out_degree():
    # 0→1, 0→2, 1→2, 2→3
    edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
    # 0: 진입0 진출2 / 1: 진입1 진출1 / 2: 진입2 진출1 / 3: 진입1 진출0
    assert in_out_degree(4, edges) == [(0, 2), (1, 1), (2, 1), (1, 0)]


def test_in_out_degree_no_edges():
    assert in_out_degree(3, []) == [(0, 0), (0, 0), (0, 0)]

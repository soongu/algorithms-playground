"""F-1 최단 경로 구현이 입력→출력으로 정확한지 못박는다.

다익스트라 두 트랙(선형 탐색 O(V²) / heapq O(E log V))이 '같은 답'을 내는지,
경로 복원이 실제로 지나간 정점을 돌려주는지, 벨만-포드가 음수 간선을 정상 처리하고
음의 사이클을 잡아내는지, 플로이드-워셜이 모든 쌍에서 다익스트라를 정점마다 돌린
것과 일치하며 입력 행렬을 건드리지 않는지까지 확인한다. 특히 '간선 수는 많지만
가중치 합이 더 작은 우회로'를 BFS의 걸음 수 최단과 대조해 못박는다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import copy

from algorithms.dfs_bfs import bfs_distances
from algorithms.dijkstra import (
    dijkstra_matrix,
    dijkstra_heap,
    dijkstra_with_path,
    bellman_ford,
    floyd_warshall,
)

INF = float("inf")


# 방향 그래프. 괄호 안이 가중치.
#
#          (4)
#     0 ---------> 1
#     |          ^ |
#  (1)|      (2)/  |(1)
#     v        /   v
#     2 ------+    3 ---(3)--> 4
#     |                 ^
#     +------(5)--------+
#
#  0→1(4)  0→2(1)  2→1(2)  2→3(5)  1→3(1)  3→4(3)
#  5번 정점은 들어오는 간선이 없어 0에서 못 닿는다.
WEIGHTED = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: [(4, 3)],
    4: [],
    5: [],
}

# 0에서의 정답 거리. 0→2→1→3→4 = 1+2+1+3 = 7
WEIGHTED_DIST = {0: 0, 1: 3, 2: 1, 3: 4, 4: 7, 5: INF}


# 걸음 수(BFS)와 가중치 합(다익스트라)이 정반대로 갈리는 그래프.
#
#   0 --------------(100)--------------> 1
#   |                                    ^
#   +--(1)--> 2 --(1)--> 3 --(1)---------+
#
#  간선 하나짜리 직행은 100, 간선 셋짜리 우회로는 3. BFS는 직행을 최단이라 본다.
DETOUR = {
    0: [(1, 100), (2, 1)],
    1: [],
    2: [(3, 1)],
    3: [(1, 1)],
}


# ── 다익스트라: 두 트랙이 같은 답을 낸다 ──────────────────────
def test_dijkstra_matrix_basic():
    assert dijkstra_matrix(WEIGHTED, 0) == WEIGHTED_DIST


def test_dijkstra_heap_basic():
    assert dijkstra_heap(WEIGHTED, 0) == WEIGHTED_DIST


def test_two_tracks_agree_on_every_start():
    # 어느 정점에서 출발해도 선형 탐색판과 힙판의 결과가 똑같아야 한다.
    for start in WEIGHTED:
        assert dijkstra_matrix(WEIGHTED, start) == dijkstra_heap(WEIGHTED, start)


def test_two_tracks_agree_on_detour_graph():
    assert dijkstra_matrix(DETOUR, 0) == dijkstra_heap(DETOUR, 0)


def test_start_distance_is_zero():
    assert dijkstra_matrix(WEIGHTED, 0)[0] == 0
    assert dijkstra_heap(WEIGHTED, 3)[3] == 0


def test_unreachable_is_infinity():
    # 5는 들어오는 간선이 없어 0에서 못 닿는다
    assert dijkstra_matrix(WEIGHTED, 0)[5] == INF
    assert dijkstra_heap(WEIGHTED, 0)[5] == INF


def test_all_vertices_present_in_result():
    # 못 닿는 정점도 키에는 있어야 한다(BFS 거리와 다른 점)
    assert set(dijkstra_heap(WEIGHTED, 0)) == set(WEIGHTED)


def test_single_vertex_graph():
    assert dijkstra_matrix({0: []}, 0) == {0: 0}
    assert dijkstra_heap({0: []}, 0) == {0: 0}


# ── BFS로는 못 푸는 그래프(교안 Step 1의 근거) ────────────────
def test_detour_with_more_edges_is_shorter():
    # 다익스트라: 우회로 0→2→3→1 = 3 이 직행 100보다 짧다
    assert dijkstra_heap(DETOUR, 0) == {0: 0, 1: 3, 2: 1, 3: 2}


def test_bfs_step_count_disagrees_with_weighted_shortest():
    # BFS는 '간선 수'로 재니 1을 1걸음(직행)으로 본다 — 가중치를 못 본다
    steps = bfs_distances({v: [n for n, _ in nbrs] for v, nbrs in DETOUR.items()}, 0)
    assert steps[1] == 1          # 걸음 수로는 직행이 최단
    assert dijkstra_heap(DETOUR, 0)[1] == 3   # 가중치 합으로는 우회로가 최단


# ── 경로 복원 ─────────────────────────────────────────────
def test_with_path_returns_distance_and_route():
    dist, path = dijkstra_with_path(WEIGHTED, 0, 4)
    assert dist == 7
    assert path == [0, 2, 1, 3, 4]


def test_with_path_route_weights_sum_to_distance():
    # 복원된 경로를 실제로 따라 걸으면 그 합이 반환된 거리와 같아야 한다
    dist, path = dijkstra_with_path(WEIGHTED, 0, 4)
    total = 0
    for u, v in zip(path, path[1:]):
        total += next(w for n, w in WEIGHTED[u] if n == v)
    assert total == dist


def test_with_path_detour():
    assert dijkstra_with_path(DETOUR, 0, 1) == (3, [0, 2, 3, 1])


def test_with_path_start_equals_end():
    assert dijkstra_with_path(WEIGHTED, 0, 0) == (0, [0])


def test_with_path_unreachable():
    assert dijkstra_with_path(WEIGHTED, 0, 5) == (INF, [])


def test_with_path_end_not_in_graph():
    # 그래프에 아예 없는 정점도 '못 닿는' 경우다 — 예외가 아니라 (inf, [])
    assert dijkstra_with_path(WEIGHTED, 0, 99) == (INF, [])


def test_with_path_distance_matches_dijkstra():
    table = dijkstra_heap(WEIGHTED, 0)
    for end in WEIGHTED:
        dist, _ = dijkstra_with_path(WEIGHTED, 0, end)
        assert dist == table[end]


# ── 벨만-포드 ─────────────────────────────────────────────
# 음수 간선 1→2(-3)이 있어 다익스트라의 그리디가 깨지는 그래프.
#   0→1(4)  0→2(5)  1→2(-3)  1→3(7)  2→3(4)  3→4(2)
NEGATIVE_EDGES = [(0, 1, 4), (0, 2, 5), (1, 2, -3), (1, 3, 7), (2, 3, 4), (3, 4, 2)]


def test_bellman_ford_handles_negative_edge():
    # 2까지는 직행 5가 아니라 0→1→2 = 4-3 = 1 이 최단
    assert bellman_ford(5, NEGATIVE_EDGES, 0) == {0: 0, 1: 4, 2: 1, 3: 5, 4: 7}


def test_bellman_ford_unreachable_is_infinity():
    assert bellman_ford(3, [(0, 1, 2)], 0) == {0: 0, 1: 2, 2: INF}


def test_bellman_ford_start_is_zero():
    assert bellman_ford(5, NEGATIVE_EDGES, 0)[0] == 0


def test_bellman_ford_detects_negative_cycle():
    # 1→2→3→1 의 합이 -3 이라 돌수록 거리가 줄어든다 = 최단 경로가 없다
    edges = [(0, 1, 1), (1, 2, -1), (2, 3, -1), (3, 1, -1)]
    assert bellman_ford(4, edges, 0) is None


def test_bellman_ford_negative_edge_without_cycle_is_fine():
    # 음수 간선이 있어도 사이클 합이 음수가 아니면 정상 반환
    assert bellman_ford(3, [(0, 1, 5), (1, 2, -2)], 0) == {0: 0, 1: 5, 2: 3}


def test_bellman_ford_unreachable_negative_cycle_not_flagged():
    # 시작에서 못 닿는 음의 사이클은 최단 거리에 영향이 없어 None 이 아니다
    edges = [(0, 1, 1), (2, 3, -1), (3, 2, -1)]
    result = bellman_ford(4, edges, 0)
    assert result == {0: 0, 1: 1, 2: INF, 3: INF}


def test_bellman_ford_matches_dijkstra_on_positive_graph():
    # 가중치가 모두 양수면 다익스트라와 답이 같아야 한다
    edges = [(u, v, w) for u, nbrs in WEIGHTED.items() for v, w in nbrs]
    assert bellman_ford(len(WEIGHTED), edges, 0) == dijkstra_heap(WEIGHTED, 0)


# ── 플로이드-워셜 ─────────────────────────────────────────
#   0→1(4)  0→3(5)  1→2(1)  2→3(3)
SMALL_MATRIX = [
    [0, 4, INF, 5],
    [INF, 0, 1, INF],
    [INF, INF, 0, 3],
    [INF, INF, INF, 0],
]


def test_floyd_warshall_all_pairs():
    assert floyd_warshall(SMALL_MATRIX) == [
        [0, 4, 5, 5],
        [INF, 0, 1, 4],
        [INF, INF, 0, 3],
        [INF, INF, INF, 0],
    ]


def test_floyd_warshall_does_not_mutate_input():
    before = copy.deepcopy(SMALL_MATRIX)
    floyd_warshall(SMALL_MATRIX)
    assert SMALL_MATRIX == before


def test_floyd_warshall_diagonal_is_zero():
    result = floyd_warshall(SMALL_MATRIX)
    for i in range(len(result)):
        assert result[i][i] == 0


def test_floyd_warshall_matches_dijkstra_from_every_vertex():
    # 인접 리스트를 행렬로 옮긴 뒤, 모든 정점에서 다익스트라를 돌린 것과 대조
    n = len(WEIGHTED)
    matrix = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for u, nbrs in WEIGHTED.items():
        for v, w in nbrs:
            matrix[u][v] = min(matrix[u][v], w)

    result = floyd_warshall(matrix)
    for start in range(n):
        table = dijkstra_heap(WEIGHTED, start)
        assert result[start] == [table[v] for v in range(n)]


def test_floyd_warshall_single_vertex():
    assert floyd_warshall([[0]]) == [[0]]


def test_floyd_warshall_no_edges():
    assert floyd_warshall([[0, INF], [INF, 0]]) == [[0, INF], [INF, 0]]

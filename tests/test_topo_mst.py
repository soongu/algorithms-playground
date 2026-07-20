"""위상 정렬·DAG 최장 경로·최소 신장 트리 검증. (F-2)

교안에는 이 파일이 아니라 algorithms/topo_mst.py 의 구현 발췌와 입력→출력
예시만 인용한다.
"""

import random

import pytest

from algorithms.topo_mst import (
    _strip_weights,
    has_cycle_directed,
    kruskal,
    longest_path_dag,
    naive_longest_path,
    prim,
    topological_sort_kahn,
    topological_sort_dfs,
)


def is_valid_topological_order(graph, order):
    """모든 간선 u→v에서 u가 v보다 앞에 있는지 검사한다.

    위상 정렬은 답이 여러 개일 수 있으므로 특정 리스트와 비교하는 대신 성질로
    확인한다.
    """
    position = {v: i for i, v in enumerate(order)}
    for u in graph:
        for v in graph[u]:
            if position[u] > position[v]:
                return False
    return True


# --- Step 4: 위상 정렬 카흔(BFS) ---------------------------------------

def test_kahn_orders_prerequisites_first():
    courses = {
        "자료구조": ["알고리즘", "파이썬"],
        "알고리즘": ["코딩테스트"],
        "파이썬": ["코딩테스트"],
        "코딩테스트": [],
    }
    order = topological_sort_kahn(courses)
    assert order == ["자료구조", "알고리즘", "파이썬", "코딩테스트"]
    assert is_valid_topological_order(courses, order)


def test_kahn_handles_edge_to_smaller_number():
    # 간선이 큰 번호에서 작은 번호로 가도 위상 순서를 제대로 세운다
    graph = {0: [3], 3: [1], 1: [2], 2: []}
    assert topological_sort_kahn(graph) == [0, 3, 1, 2]


def test_kahn_includes_isolated_vertices():
    graph = {0: [1], 1: [], 2: []}          # 2는 간선이 하나도 없다
    order = topological_sort_kahn(graph)
    assert sorted(order) == [0, 1, 2]
    assert is_valid_topological_order(graph, order)


def test_kahn_finds_vertices_only_in_neighbor_lists():
    graph = {0: [1]}                        # 1은 키로 등장하지 않는다
    assert topological_sort_kahn(graph) == [0, 1]


def test_kahn_returns_empty_on_cycle():
    assert topological_sort_kahn({0: [1], 1: [2], 2: [0]}) == []


def test_kahn_returns_empty_on_self_loop():
    assert topological_sort_kahn({0: [0]}) == []


def test_kahn_on_empty_graph():
    assert topological_sort_kahn({}) == []


# --- Step 5: DFS 위상 정렬 + 사이클 검출 --------------------------------

def test_dfs_topological_sort_is_valid():
    graph = {0: [3], 3: [1], 1: [2], 2: []}
    order = topological_sort_dfs(graph)
    assert is_valid_topological_order(graph, order)


def test_dfs_and_kahn_agree_on_random_dags():
    """무작위 DAG에서 두 구현이 모두 유효한 위상 순서를 내는지 교차 검증."""
    rng = random.Random(20260720)
    for _ in range(200):
        n = rng.randint(2, 8)
        labels = list(range(n))
        rng.shuffle(labels)                 # 임의의 위상 순서를 먼저 정하고
        graph = {v: [] for v in range(n)}
        for i in range(n):
            for j in range(i + 1, n):       # 그 순서를 어기지 않게만 간선을 놓는다
                if rng.random() < 0.4:
                    graph[labels[i]].append(labels[j])

        kahn_order = topological_sort_kahn(graph)
        dfs_order = topological_sort_dfs(graph)
        assert len(kahn_order) == n
        assert is_valid_topological_order(graph, kahn_order)
        assert is_valid_topological_order(graph, dfs_order)


def test_has_cycle_directed_detects_triangle():
    assert has_cycle_directed({0: [1], 1: [2], 2: [0]}) is True


def test_has_cycle_directed_on_acyclic_chain():
    assert has_cycle_directed({0: [1], 1: [2]}) is False


def test_has_cycle_directed_detects_self_loop():
    assert has_cycle_directed({0: [0]}) is True


def test_has_cycle_directed_ignores_diamond():
    """방향을 지키면 되돌아올 수 없는 마름모 — 2색칠로는 틀리게 잡는 자리."""
    assert has_cycle_directed({0: [1, 2], 1: [3], 2: [3], 3: []}) is False


def test_has_cycle_directed_finds_cycle_in_later_component():
    # 앞쪽 덩어리는 비순환이고 뒤쪽 덩어리에만 사이클이 있다
    graph = {0: [1], 1: [], 2: [3], 3: [4], 4: [2]}
    assert has_cycle_directed(graph) is True


def test_cycle_detection_agrees_with_kahn():
    """'카흔이 다 못 꺼냈다'와 3색칠 결과가 늘 일치하는지 교차 검증."""
    rng = random.Random(1225)
    for _ in range(300):
        n = rng.randint(2, 6)
        graph = {v: [] for v in range(n)}
        for u in range(n):
            for v in range(n):              # 방향·자기 루프 제한 없이 아무렇게나
                if rng.random() < 0.2:
                    graph[u].append(v)
        assert has_cycle_directed(graph) == (topological_sort_kahn(graph) == [])


# --- Step 6: DAG 최장 경로 + naive 반례 ---------------------------------

def test_longest_path_dag_basic():
    #   0 --(1)--> 3 --(10)--> 1 --(10)--> 2
    dag = {0: [(3, 1)], 3: [(1, 10)], 1: [(2, 10)], 2: []}
    assert longest_path_dag(dag, 4) == (21, [0, 3, 1, 2])


def test_longest_path_picks_longer_branch():
    # 0에서 두 갈래: 0→1→3 (2+2=4) vs 0→2→3 (5+5=10)
    dag = {0: [(1, 2), (2, 5)], 1: [(3, 2)], 2: [(3, 5)], 3: []}
    assert longest_path_dag(dag, 4) == (10, [0, 2, 3])


def test_longest_path_with_no_edges():
    assert longest_path_dag({0: [], 1: []}, 2) == (0, [0])


def test_longest_path_single_vertex():
    assert longest_path_dag({0: []}, 1) == (0, [0])


def test_longest_path_raises_on_cycle():
    with pytest.raises(ValueError):
        longest_path_dag({0: [(1, 1)], 1: [(0, 1)]}, 2)


def test_longest_path_returned_path_matches_length():
    """복원한 경로의 가중치 합이 반환된 길이와 정확히 같은지."""
    dag = {0: [(3, 1)], 3: [(1, 10)], 1: [(2, 10)], 2: []}
    length, path = longest_path_dag(dag, 4)
    walked = 0
    for a, b in zip(path, path[1:]):
        walked += next(w for v, w in dag[a] if v == b)
    assert walked == length


def test_naive_is_wrong_on_reversed_edge_graph():
    """교안 반례 — 번호 순서와 위상 순서가 어긋나면 naive가 틀린 답을 낸다."""
    dag = {0: [(3, 1)], 3: [(1, 10)], 1: [(2, 10)], 2: []}
    assert longest_path_dag(dag, 4) == (21, [0, 3, 1, 2])
    assert naive_longest_path(dag, 4) == (11, [0, 3, 1])


def test_naive_is_right_when_number_order_matches_topological_order():
    """반례가 '구현이 깨져서'가 아니라 '순서 때문'임을 못 박는다.

    간선이 전부 작은 번호에서 큰 번호로 가면 번호 순서가 곧 위상 순서라 naive도
    맞는 답을 낸다. 그래서 작은 예제로 대충 확인하면 멀쩡해 보인다.
    """
    dag = {0: [(1, 3)], 1: [(2, 4)], 2: [(3, 5)], 3: []}
    assert naive_longest_path(dag, 4) == longest_path_dag(dag, 4) == (12, [0, 1, 2, 3])


def test_naive_fails_on_a_meaningful_share_of_random_dags():
    """무작위 DAG에서 naive가 실제로 자주 틀리는지 비율로 확인."""
    rng = random.Random(20260720)
    wrong = 0
    trials = 500
    for _ in range(trials):
        n = 6
        labels = list(range(n))
        rng.shuffle(labels)
        graph = {v: [] for v in range(n)}
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.5:
                    graph[labels[i]].append((labels[j], rng.randint(1, 10)))
        if naive_longest_path(graph, n)[0] != longest_path_dag(graph, n)[0]:
            wrong += 1
    assert wrong > trials * 0.4         # 실측 약 65% — 우연이 아니라 알고리즘이 틀렸다


def test_naive_never_overestimates():
    """naive는 아직 확정 안 된 값을 읽으므로 정답보다 크게 나올 수는 없다."""
    rng = random.Random(99)
    for _ in range(300):
        n = rng.randint(2, 7)
        labels = list(range(n))
        rng.shuffle(labels)
        graph = {v: [] for v in range(n)}
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.5:
                    graph[labels[i]].append((labels[j], rng.randint(1, 10)))
        assert naive_longest_path(graph, n)[0] <= longest_path_dag(graph, n)[0]


def test_strip_weights_keeps_all_vertices():
    assert _strip_weights({0: [(3, 1)], 3: [(1, 10)]}, 4) == {0: [3], 1: [], 2: [], 3: [1]}


# --- Step 7: 크루스칼 ---------------------------------------------------

def square_with_diagonal():
    """정사각형 네 변(전부 1) + 대각선 하나(3). MST 총합은 3."""
    edges = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (0, 2, 3)]
    adj = {
        0: [(1, 1), (3, 1), (2, 3)],
        1: [(0, 1), (2, 1)],
        2: [(1, 1), (3, 1), (0, 3)],
        3: [(2, 1), (0, 1)],
    }
    return edges, adj


def test_kruskal_finds_minimum_total():
    edges, _ = square_with_diagonal()
    total, selected = kruskal(4, edges)
    assert total == 3
    assert len(selected) == 3               # 정점 4개짜리 트리는 간선 3개


def test_kruskal_skips_cycle_closing_edges():
    # 삼각형에서 가장 비싼 변은 사이클을 닫으므로 버려진다
    total, selected = kruskal(3, [(0, 1, 1), (1, 2, 2), (0, 2, 10)])
    assert total == 3
    assert (0, 2, 10) not in selected


def test_kruskal_returns_forest_on_disconnected_graph():
    total, selected = kruskal(4, [(0, 1, 1), (2, 3, 2)])
    assert total == 3
    assert len(selected) == 2                # V-1 = 3보다 적다 = 이어져 있지 않다
    assert len(selected) < 4 - 1


def test_kruskal_on_single_vertex():
    assert kruskal(1, []) == (0, [])


def test_kruskal_selected_edges_form_a_tree():
    """선택된 간선이 사이클 없이 모든 정점을 잇는지(신장 트리인지) 확인."""
    edges, _ = square_with_diagonal()
    _, selected = kruskal(4, edges)
    from algorithms.union_find import UnionFind
    uf = UnionFind(4)
    for u, v, _w in selected:
        assert uf.union(u, v) is True        # 사이클을 닫는 간선이 하나도 없다
    assert uf.count == 1                     # 전부 한 덩어리


# --- Step 8: 프림 + 크루스칼 교차 검증 ----------------------------------

def test_prim_finds_minimum_total():
    _, adj = square_with_diagonal()
    total, selected = prim(4, adj)
    assert total == 3
    assert len(selected) == 3


def test_prim_starts_anywhere_with_same_total():
    _, adj = square_with_diagonal()
    totals = {prim(4, adj, start=s)[0] for s in range(4)}
    assert totals == {3}                     # 어디서 시작해도 총합은 같다


def test_prim_only_covers_start_component():
    adj = {0: [(1, 1)], 1: [(0, 1)], 2: [(3, 2)], 3: [(2, 2)]}
    total, selected = prim(4, adj)
    assert total == 1                        # {0,1} 덩어리만 훑는다
    assert selected == [(0, 1, 1)]


def test_prim_on_single_vertex():
    assert prim(1, {0: []}) == (0, [])


def test_kruskal_and_prim_agree_on_square():
    edges, adj = square_with_diagonal()
    assert kruskal(4, edges)[0] == prim(4, adj)[0] == 3


def test_kruskal_and_prim_pick_different_edges_on_tie():
    """가중치가 동률이면 총합은 같아도 고른 간선은 갈릴 수 있다."""
    edges, adj = square_with_diagonal()
    _, k_edges = kruskal(4, edges)
    _, p_edges = prim(4, adj)
    k_set = {frozenset((u, v)) for u, v, _w in k_edges}
    p_set = {frozenset((u, v)) for u, v, _w in p_edges}
    assert k_set == {frozenset((0, 1)), frozenset((1, 2)), frozenset((2, 3))}
    assert p_set == {frozenset((0, 1)), frozenset((0, 3)), frozenset((1, 2))}
    assert k_set != p_set                    # 간선 구성은 다르고
    assert sum(w for *_e, w in k_edges) == sum(w for *_e, w in p_edges)   # 총합은 같다


def test_kruskal_and_prim_totals_match_on_random_graphs():
    """무작위 연결 그래프 여러 개로 두 알고리즘의 총 가중치가 늘 같은지 대조."""
    rng = random.Random(31415)
    for _ in range(300):
        n = rng.randint(2, 9)
        edges = []
        adj = {v: [] for v in range(n)}

        def add(u, v, w):
            edges.append((u, v, w))
            adj[u].append((v, w))
            adj[v].append((u, w))

        for v in range(1, n):               # 먼저 이어진 뼈대를 깔아 연결을 보장하고
            add(rng.randrange(v), v, rng.randint(1, 20))
        for _ in range(rng.randint(0, n * 2)):      # 그 위에 간선을 더 뿌린다
            u, v = rng.randrange(n), rng.randrange(n)
            if u != v:
                add(u, v, rng.randint(1, 20))

        k_total, k_edges = kruskal(n, edges)
        p_total, p_edges = prim(n, adj)
        assert k_total == p_total
        assert len(k_edges) == len(p_edges) == n - 1

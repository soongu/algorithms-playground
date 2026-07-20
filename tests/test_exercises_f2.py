"""F-2 과제 풀이(무리 개수·수강 순서·이미 깔린 도로가 있는 MST)가 입력→출력으로
정확한지 못박는다. 정답이 여럿인 문제는 값을 비교하는 대신 조건을 검사한다.
(교안 답안에는 이 테스트를 인용하지 않는다.)
"""

import random

import pytest

from algorithms.dfs_bfs import count_components
from algorithms.exercises_f2 import (
    count_groups,
    course_order,
    course_order_lexicographic,
    is_valid_mst,
    is_valid_order,
    remaining_cost,
    remaining_cost_zero_edges,
)
from algorithms.topo_mst import kruskal, prim


# ── [기초] 몇 개의 무리로 나뉘어 있나 ────────────────
def test_count_groups_example():
    # 교안 발제 예시 — {0,1,2} 와 {3,4} 두 무리
    assert count_groups(5, [(0, 1), (1, 2), (3, 4)]) == 2


def test_count_groups_no_friendship():
    # 아무도 안 이어져 있으면 저마다 혼자 = n개
    assert count_groups(4, []) == 4


def test_count_groups_all_connected():
    # 사슬로 전부 이어지면 한 무리
    assert count_groups(4, [(0, 1), (1, 2), (2, 3)]) == 1


def test_count_groups_friend_of_friend():
    # 0-2를 직접 이은 적 없어도 친구의 친구라 한 무리
    assert count_groups(3, [(0, 1), (1, 2)]) == 1


def test_count_groups_duplicate_edges_do_not_overcount():
    # 같은 관계가 여러 번 들어와도 두 번째 union은 False라 count가 잘못 줄지 않는다
    assert count_groups(3, [(0, 1), (0, 1), (1, 0)]) == 2


def test_count_groups_single_person():
    assert count_groups(1, []) == 1


def test_count_groups_matches_bfs_count_components():
    # E-2의 BFS 풀이와 답이 같아야 한다 (교차 검증)
    rng = random.Random(20260720)
    for _ in range(300):
        n = rng.randint(1, 8)
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        edges = rng.sample(pairs, rng.randint(0, len(pairs))) if pairs else []
        assert count_groups(n, edges) == count_components(n, edges)


# ── [응용] 들을 수 있는 순서를 내놓아라 ────────────────
def test_course_order_example():
    # 교안 발제 예시 — 조건을 만족하는 순서라면 무엇이든 정답이므로 조건으로 검사
    prereq = [(0, 1), (0, 2), (1, 3), (2, 3)]
    assert course_order(4, prereq) == [0, 1, 2, 3]
    assert is_valid_order(4, prereq, course_order(4, prereq))


def test_course_order_cycle_returns_empty():
    # 두 과목이 서로를 선수로 요구하면 어떤 순서로도 못 듣는다
    assert course_order(2, [(0, 1), (1, 0)]) == []


def test_course_order_self_loop_returns_empty():
    # 자기 자신이 선수 과목이면 영원히 못 듣는다
    assert course_order(3, [(1, 1)]) == []


def test_course_order_no_prerequisites():
    # 조건이 없으면 전부 자유 — 과목이 하나도 빠지지 않아야 한다
    assert course_order(3, []) == [0, 1, 2]


def test_course_order_includes_isolated_course():
    # 선수 관계에 한 번도 안 나오는 0, 2번도 결과에 들어가야 한다
    order = course_order(4, [(3, 1)])
    assert sorted(order) == [0, 1, 2, 3]
    assert order.index(3) < order.index(1)


def test_course_order_zero_courses():
    assert course_order(0, []) == []


def test_course_order_chain_is_forced():
    # 사슬이면 답이 하나뿐이다
    assert course_order(4, [(0, 1), (1, 2), (2, 3)]) == [0, 1, 2, 3]


def test_course_order_lexicographic_is_smallest():
    # 사전순 최소 — 2번이 자유롭지만 0을 먼저 꺼낸다
    assert course_order_lexicographic(4, [(3, 1)]) == [0, 2, 3, 1]
    assert course_order_lexicographic(3, []) == [0, 1, 2]


def test_course_order_lexicographic_cycle_returns_empty():
    assert course_order_lexicographic(2, [(0, 1), (1, 0)]) == []


def test_course_order_lexicographic_is_also_valid():
    # 사전순 최소도 어디까지나 정답 중 하나여야 한다
    rng = random.Random(4242)
    for _ in range(200):
        n = rng.randint(1, 7)
        # 작은 번호 → 큰 번호 간선만 뽑으면 반드시 DAG다
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        prereq = rng.sample(pairs, rng.randint(0, len(pairs))) if pairs else []
        assert is_valid_order(n, prereq, course_order(n, prereq))
        assert is_valid_order(n, prereq, course_order_lexicographic(n, prereq))


def test_course_order_random_cycle_detected():
    # 사이클을 일부러 끼워 넣으면 반드시 빈 리스트
    assert course_order(5, [(0, 1), (1, 2), (2, 0), (3, 4)]) == []


# ── [심화] 이미 깔린 도로가 있다면 ────────────────
ROADS = [(0, 1, 5), (1, 2, 3), (2, 3, 4), (0, 3, 10)]


def test_remaining_cost_example():
    # 교안 발제 예시 — 0-1이 이미 있으니 3과 4만 더 놓아 7
    assert remaining_cost(4, ROADS, [(0, 1)]) == 7


def test_remaining_cost_without_built_is_plain_mst():
    # 이미 깔린 도로가 없으면 그냥 MST — 3 + 4 + 5 = 12
    assert remaining_cost(4, ROADS, []) == 12
    assert remaining_cost(4, ROADS, []) == kruskal(4, ROADS)[0]


def test_remaining_cost_already_fully_connected():
    # 이미 전부 이어져 있으면 더 놓을 게 없어 0 — -1과 반드시 구분돼야 한다
    assert remaining_cost(4, ROADS, [(0, 1), (1, 2), (2, 3)]) == 0


def test_remaining_cost_impossible_returns_minus_one():
    # 후보 도로를 다 놓아도 2, 3번 마을이 따로 남는다
    assert remaining_cost(4, [(0, 1, 5)], []) == -1


def test_remaining_cost_built_only_still_needs_more():
    # 이미 깔린 도로만으로는 부족하고 후보 도로도 모자라면 -1
    assert remaining_cost(5, ROADS, [(0, 1)]) == -1


def test_remaining_cost_built_edge_not_in_roads():
    # built에만 있고 roads에는 없는 도로도 '이미 이어짐'으로 인정돼야 한다
    assert remaining_cost(3, [(1, 2, 7)], [(0, 1)]) == 7


def test_remaining_cost_single_village():
    assert remaining_cost(1, [], []) == 0


def test_remaining_cost_duplicate_built_edges():
    # 같은 도로가 built에 두 번 들어와도 답이 흔들리지 않는다
    assert remaining_cost(4, ROADS, [(0, 1), (0, 1)]) == 7


def test_remaining_cost_two_approaches_agree():
    # 미리 union하는 갈래와 비용 0짜리 간선 갈래가 늘 같은 답을 내는가
    rng = random.Random(777)
    for _ in range(500):
        n = rng.randint(1, 7)
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        chosen = rng.sample(pairs, rng.randint(0, len(pairs))) if pairs else []
        roads = [(a, b, rng.randint(1, 20)) for a, b in chosen]
        built = rng.sample(chosen, rng.randint(0, len(chosen))) if chosen else []
        assert remaining_cost(n, roads, built) == remaining_cost_zero_edges(n, roads, built)


def test_remaining_cost_never_exceeds_plain_mst():
    # 이미 깔린 도로가 있으면 비용이 줄면 줄었지 늘 수는 없다
    rng = random.Random(31337)
    for _ in range(300):
        n = rng.randint(2, 7)
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        chosen = rng.sample(pairs, rng.randint(1, len(pairs)))
        roads = [(a, b, rng.randint(1, 20)) for a, b in chosen]
        full = remaining_cost(n, roads, [])
        if full == -1:
            continue                        # 애초에 못 잇는 그래프는 비교 대상이 아니다
        built = rng.sample(chosen, rng.randint(0, len(chosen)))
        assert 0 <= remaining_cost(n, roads, built) <= full


# ── 정답이 여럿인 문제를 어떻게 채점하나 ────────────────
SQUARE_EDGES = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (0, 2, 3)]
SQUARE_ADJ = {
    0: [(1, 1), (3, 1), (2, 3)],
    1: [(0, 1), (2, 1)],
    2: [(1, 1), (3, 1), (0, 3)],
    3: [(2, 1), (0, 1)],
}


def test_is_valid_order_accepts_both_valid_orders():
    prereq = [(0, 1), (0, 2), (1, 3), (2, 3)]
    assert is_valid_order(4, prereq, [0, 1, 2, 3])
    assert is_valid_order(4, prereq, [0, 2, 1, 3])


def test_is_valid_order_rejects_violation():
    prereq = [(0, 1), (0, 2), (1, 3), (2, 3)]
    assert not is_valid_order(4, prereq, [1, 0, 2, 3])       # 0보다 1이 앞
    assert not is_valid_order(4, prereq, [0, 1, 2])          # 과목이 빠졌다
    assert not is_valid_order(4, prereq, [0, 1, 1, 3])       # 중복


def test_is_valid_mst_accepts_kruskal_and_prim():
    # 고른 간선은 갈리지만 둘 다 정답이어야 한다
    _, k_edges = kruskal(4, SQUARE_EDGES)
    _, p_edges = prim(4, SQUARE_ADJ)
    assert {frozenset((u, v)) for u, v, _ in k_edges} != {frozenset((u, v)) for u, v, _ in p_edges}
    assert is_valid_mst(4, SQUARE_EDGES, k_edges)
    assert is_valid_mst(4, SQUARE_EDGES, p_edges)


def test_is_valid_mst_rejects_expensive_choice():
    # 대각선(3)을 끼우면 총합이 최소가 아니고 사이클도 생긴다
    assert not is_valid_mst(4, SQUARE_EDGES, [(0, 1, 1), (1, 2, 1), (0, 2, 3)])


def test_is_valid_mst_rejects_wrong_edge_count():
    assert not is_valid_mst(4, SQUARE_EDGES, [(0, 1, 1), (1, 2, 1)])


def test_is_valid_mst_rejects_invented_edge():
    # 그래프에 없는 도로를 지어내면 총합이 맞아도 탈락
    assert not is_valid_mst(4, SQUARE_EDGES, [(0, 1, 1), (1, 2, 1), (1, 3, 1)])


def test_is_valid_mst_rejects_disconnected_forest():
    # 간선 수는 맞아도 정점 하나가 떨어져 있으면 신장 트리가 아니다
    edges = [(0, 1, 1), (1, 2, 1), (2, 0, 1), (2, 3, 5)]
    assert not is_valid_mst(4, edges, [(0, 1, 1), (1, 2, 1), (2, 0, 1)])


def test_kruskal_and_prim_totals_always_agree():
    # 교안 Step 8의 주장 — 간선은 갈려도 총 가중치는 반드시 같다
    rng = random.Random(20261231)
    for _ in range(300):
        n = rng.randint(2, 7)
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        chosen = rng.sample(pairs, rng.randint(n - 1, len(pairs)))
        edges = [(a, b, rng.randint(1, 6)) for a, b in chosen]
        k_total, k_edges = kruskal(n, edges)
        if len(k_edges) != n - 1:
            continue                        # 이어져 있지 않은 그래프는 건너뛴다
        adj = {v: [] for v in range(n)}
        for a, b, w in edges:
            adj[a].append((b, w))
            adj[b].append((a, w))
        p_total, p_edges = prim(n, adj)
        assert k_total == p_total
        assert is_valid_mst(n, edges, k_edges)
        assert is_valid_mst(n, edges, p_edges)


def test_longest_path_dag_raises_on_cycle():
    # 답이 없는 상황과 답이 0인 상황을 값으로 뭉개지 않는다 (교안 Step 6)
    from algorithms.topo_mst import longest_path_dag

    with pytest.raises(ValueError):
        longest_path_dag({0: [(1, 1)], 1: [(0, 1)]}, 2)

"""F-1 과제 풀이(신호 전파 시간·경유지 최단 경로·왕복 최장 시간)가 입력→출력으로
정확한지 못박는다. (교안 답안에는 이 테스트를 인용하지 않는다.)
"""

from algorithms.exercises_f1 import (
    network_delay,
    shortest_via,
    longest_round_trip,
)
from algorithms.dijkstra import INF, dijkstra_heap


# ── [기초] 신호가 모든 컴퓨터에 닿는 시간 ────────────────
def test_network_delay_all_reached():
    # 0→1(1) 0→1→2(3) 0→1→2→3(6). 가장 늦게 받는 3번이 기준 = 6 (교안 발제 예시)
    net = [(0, 1, 1), (0, 2, 4), (1, 2, 2), (2, 3, 3)]
    assert network_delay(4, net, 0) == 6


def test_network_delay_prefers_detour():
    # 0→2 직행 4보다 0→1→2 우회 3이 짧다 — 최단 거리를 쓰는지 확인
    net = [(0, 1, 1), (0, 2, 4), (1, 2, 2)]
    assert network_delay(3, net, 0) == 3


def test_network_delay_unreachable_returns_minus_one():
    # 1에서 출발하면 0으로 가는 간선이 없어 0번이 신호를 못 받는다
    net = [(0, 1, 1), (0, 2, 4), (1, 2, 2), (2, 3, 3)]
    assert network_delay(4, net, 1) == -1


def test_network_delay_isolated_vertex_counted():
    # 간선에 한 번도 등장하지 않는 3번도 n=4에 포함된다 — 0..n-1 전체를 봐야 -1이 나온다
    assert network_delay(4, [(0, 1, 1), (1, 2, 1)], 0) == -1
    # 같은 간선이라도 n=3이면 전부 닿으므로 2
    assert network_delay(3, [(0, 1, 1), (1, 2, 1)], 0) == 2


def test_network_delay_single_computer():
    # 자기 혼자면 보내는 즉시 끝 = 0
    assert network_delay(1, [], 0) == 0


def test_network_delay_matches_dijkstra_max():
    # 정의 그대로 — 다익스트라 거리표의 최댓값과 같아야 한다 (교차 검증)
    net = [(0, 1, 2), (0, 2, 1), (2, 1, 1), (1, 3, 4), (2, 3, 7)]
    graph = {v: [] for v in range(4)}
    for u, v, w in net:
        graph[u].append((v, w))
    assert network_delay(4, net, 0) == max(dijkstra_heap(graph, 0).values())


# ── [응용] 반드시 거쳐야 하는 경유지 ──────────────────────
GRAPH = {
    0: [(1, 1), (2, 5)],
    1: [(3, 10)],
    2: [(3, 1)],
    3: [],
    4: [],          # 들어오는 간선이 없어 0에서 못 닿는다
}


def test_shortest_via_forces_detour():
    # 0→3 최단은 0→2→3 = 6인데, 1을 반드시 거치면 0→1→3 = 1+10 = 11로 길어진다
    assert dijkstra_heap(GRAPH, 0)[3] == 6
    assert shortest_via(GRAPH, 0, 1, 3) == 11


def test_shortest_via_on_shortest_path():
    # 경유지가 이미 최단 경로 위에 있으면 최단 거리와 같다
    assert shortest_via(GRAPH, 0, 2, 3) == 6


def test_shortest_via_equals_start():
    # via == start면 앞 토막이 0이라 그냥 start→end 최단
    assert shortest_via(GRAPH, 0, 0, 3) == 6


def test_shortest_via_equals_end():
    # via == end면 뒤 토막이 0이라 그냥 start→end 최단
    assert shortest_via(GRAPH, 0, 3, 3) == 6


def test_shortest_via_unreachable_via():
    # 경유지 4에 닿을 수 없다 — 앞 토막이 inf
    assert shortest_via(GRAPH, 0, 4, 3) == INF


def test_shortest_via_unreachable_end():
    # 경유지까지는 가지만 거기서 end(4)로 갈 수 없다 — 뒤 토막이 inf
    assert shortest_via(GRAPH, 0, 1, 4) == INF


def test_shortest_via_missing_vertex():
    # 그래프에 아예 없는 정점을 경유지로 줘도 inf (KeyError가 나면 안 된다)
    assert shortest_via(GRAPH, 0, 99, 3) == INF


def test_shortest_via_never_shorter_than_direct():
    # 경유 조건은 제약이므로, 결과는 늘 제약 없는 최단 거리 이상이다 — 교차 검증
    direct = dijkstra_heap(GRAPH, 0)[3]
    for via in (0, 1, 2, 3):
        assert shortest_via(GRAPH, 0, via, 3) >= direct


# ── [심화] 잔치 왕복 최장 시간 ────────────────────────────
# 마을 1: 갈 때 1, 올 때 9 → 10 (가장 오래)
# 마을 2: 갈 때 2→3→0 = 6(우회), 올 때 3 → 9
# 마을 3: 갈 때 4, 올 때 4 → 8
# 마을 4: 0→4 도로가 없어 왕복 불가
ROADS = [
    (1, 0, 1), (0, 1, 9),
    (2, 3, 2), (0, 2, 3),
    (3, 0, 4), (0, 3, 4),
    (4, 0, 2),
]


def test_longest_round_trip_asymmetric():
    # 단방향이라 갈 때(1)와 올 때(9)가 다르다 — 이 비대칭이 답을 만든다
    assert longest_round_trip(5, ROADS, 0) == 10


def test_longest_round_trip_needs_reverse_graph():
    # 정방향만 두 배 하면 마을 1이 18로 나와 틀린다 — 역방향 그래프가 반드시 필요
    forward_only = {v: [] for v in range(5)}
    for u, v, w in ROADS:
        forward_only[u].append((v, w))
    doubled = 2 * dijkstra_heap(forward_only, 0)[1]
    assert doubled == 18
    assert longest_round_trip(5, ROADS, 0) != doubled


def test_longest_round_trip_go_route_uses_detour():
    # 마을 2는 2→0 직행이 없어 2→1→0 = 3으로 우회한다 — 갈 때도 최단 경로를 쓴다
    assert longest_round_trip(3, [(2, 1, 2), (1, 0, 1), (0, 2, 3)], 0) == 6


def test_longest_round_trip_excludes_unreachable_village():
    # 마을 4는 왕복 불가라 후보에서 빠진다. 4를 빼도(n=4) 답이 같아야 한다
    roads_without_4 = [r for r in ROADS if 4 not in (r[0], r[1])]
    assert longest_round_trip(4, roads_without_4, 0) == 10


def test_longest_round_trip_only_party_reachable():
    # 도로가 하나도 없으면 party 자신(0)만 왕복 가능 = 0
    assert longest_round_trip(3, [], 0) == 0


def test_longest_round_trip_single_village():
    # 마을이 party 하나뿐이면 아무도 움직이지 않는다 = 0
    assert longest_round_trip(1, [], 0) == 0


def test_longest_round_trip_no_village():
    # 마을이 아예 없으면 왕복할 사람도 없다 = -1
    assert longest_round_trip(0, [], 0) == -1


def test_longest_round_trip_symmetric_is_double():
    # 양방향 같은 가중치면 왕복은 편도의 두 배 — 정방향 다익스트라와 교차 검증
    sym = [(0, 1, 3), (1, 0, 3), (1, 2, 4), (2, 1, 4)]
    graph = {v: [] for v in range(3)}
    for u, v, w in sym:
        graph[u].append((v, w))
    assert longest_round_trip(3, sym, 0) == 2 * max(dijkstra_heap(graph, 0).values())

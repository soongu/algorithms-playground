"""F-1 과제 풀이 — 신호 전파 시간·경유지 최단 경로·왕복 최장 시간. (F-1)

[기초] network_delay      : 한 컴퓨터에서 보낸 신호가 모든 컴퓨터에 닿는 시간. 못 닿으면 -1.
[응용] shortest_via       : 반드시 경유지를 지나는 start→end 최단 거리. 없으면 inf.
[심화] longest_round_trip : 각 마을에서 잔치 마을을 왕복할 때 가장 오래 걸리는 사람의 시간.

[기초]는 '문제를 그래프로 옮기는' 첫 관문이다. 입력이 인접 리스트가 아니라 간선 목록
[(출발, 도착, 지연), ...]으로 오므로, 다익스트라가 먹을 수 있는 모양으로 먼저 바꿔야 한다.
그리고 '전체가 다 받는 시간'이 최단 거리들의 최댓값이라는 것, 하나라도 inf면 답이 없다는
것까지가 이 문제의 전부다. 다익스트라 자체는 손대지 않는다.

[응용]은 오늘 만든 함수를 부품으로 조립하는 연습이다. 경유지를 반드시 지나야 하는 경로는
경유지에서 두 토막(start→via, via→end)으로 정확히 쪼개지고, 각 토막의 최단이 곧 전체의
최단이다. 그래서 다익스트라를 출발점만 바꿔 두 번 돌리면 끝난다. 새 알고리즘을 만드는
대신 있는 알고리즘을 두 번 쓰는 것 — 코딩테스트에서 가장 자주 쓰이는 변형이다.

[심화]는 방향 그래프를 뒤집는 기법이다. 'party에서 각 마을로'는 다익스트라 한 번이면
나오지만, '각 마을에서 party로'는 출발점이 마을마다 달라 그대로는 V번을 돌려야 한다.
간선 방향을 전부 뒤집은 그래프에서 party를 출발점으로 삼으면 그 V번이 한 번으로 접힌다.
O(V·E log V)가 O(E log V)로 내려가는, 최단 경로 문제의 대표적인 뒤집기다.

(교안 답안에는 이 파일의 pytest가 아니라 함수 구현과 입력→출력 예시만 인용한다.)
"""

from algorithms.dijkstra import INF, dijkstra_heap


def network_delay(n, connections, start):
    """start에서 보낸 신호가 컴퓨터 n대 전부에 닿는 시간 — 다익스트라 1회. O(E log V) 시간·O(V+E) 공간.

    신호는 갈래마다 동시에 퍼지므로 각 컴퓨터는 자기에게 닿는 가장 빠른 경로의 시간에
    받는다 — 그게 곧 start로부터의 최단 거리다. 그러니 '전부 다 받는 시간'은 최단 거리
    중 가장 큰 값이 된다(가장 늦게 받는 컴퓨터를 기다려야 끝난다). 한 대라도 못 닿으면
    그 거리가 inf라 영원히 못 받는다는 뜻이니 -1을 돌려준다.

    할 일은 사실상 입력 변환 하나다. connections는 [(출발, 도착, 지연), ...] 간선 목록인데
    dijkstra_heap은 {정점: [(이웃, 가중치), ...]} 인접 리스트를 먹는다. 이때 0..n-1 전체를
    빈 리스트로 먼저 깔아 두는 게 중요하다 — 간선에 한 번도 등장하지 않는 고립된 컴퓨터도
    엄연히 n대 중 하나라, 깔아 두지 않으면 거리표에서 통째로 빠져 '못 닿는 컴퓨터'를
    놓치고 엉뚱한 답을 낸다.

    시간 O(E log V): 간선 목록 변환 O(E) + 다익스트라 1회 O(E log V).
    공간 O(V+E): 인접 리스트 O(V+E) + 거리표 O(V).
    반환: 전부 받는 데 걸리는 시간. 한 대라도 못 받으면 -1.
    예) network_delay(4, [(0,1,1),(0,2,4),(1,2,2),(2,3,3)], 0) = 6,
        고립된 컴퓨터가 있으면 -1, network_delay(1, [], 0) = 0.
    """
    graph = {v: [] for v in range(n)}       # 고립 정점도 빠지지 않게 0..n-1을 먼저 깐다
    for u, v, delay in connections:         # 간선 목록 → 인접 리스트
        graph[u].append((v, delay))

    dist = dijkstra_heap(graph, start)      # 오늘 만든 함수를 그대로 재사용
    slowest = max((dist[v] for v in range(n)), default=0)   # 가장 늦게 받는 컴퓨터가 기준
    return -1 if slowest == INF else slowest


def shortest_via(graph, start, via, end):
    """via를 반드시 거치는 start→end 최단 거리 — 다익스트라 2회. O(E log V) 시간·O(V) 공간.

    경유지를 반드시 지나야 한다는 조건은 경로를 via에서 두 토막으로 정확히 쪼갠다.
        (start → ... → via) + (via → ... → end)
    앞 토막의 최단과 뒤 토막의 최단을 따로 구해 더한 것이 전체의 최단이다. 앞 토막을
    일부러 돌아가서 뒤 토막이 짧아지는 일은 없다 — 두 토막이 via에서 완전히 끊겨 서로에게
    아무 영향을 주지 않기 때문이다. 그러니 각각을 독립적으로 최소화하면 된다.

    남은 건 두 토막을 어떻게 구하느냐인데, 둘 다 '한 점에서 출발하는 최단 거리'라
    dijkstra_heap을 출발점만 바꿔 두 번 돌리면 끝난다. start에서 한 번(d1), via에서 한
    번(d2). 답은 d1[via] + d2[end]다. 새 알고리즘이 아니라 있는 부품의 조립이다.

    도달 불가는 저절로 처리된다. via에 못 닿으면 d1[via]가 inf고, inf + 무엇이든 inf라
    그대로 흘러 나간다(end에 못 닿아도 마찬가지). 그래프에 아예 없는 정점은 .get으로
    inf를 채워 같은 길로 보낸다. via == start면 d1[via]가 0이라 자연히 start→end 최단이 되고,
    via == end면 뒤 토막이 0이 된다.

    시간 O(E log V): 다익스트라 2회 — 상수배만 늘 뿐 복잡도는 그대로다.
    공간 O(V): 거리표 두 개.
    반환: 최단 거리. 그런 경로가 없으면 float('inf').
    예) 직행 6인 그래프에서 우회를 강제하는 경유지를 끼우면 11처럼 더 커진다.
    """
    to_via = dijkstra_heap(graph, start)    # d1: start에서 모든 정점까지
    from_via = dijkstra_heap(graph, via)    # d2: via에서 모든 정점까지
    # inf + 무엇이든 inf라, 어느 토막이 끊겨도 결과가 저절로 inf가 된다
    return to_via.get(via, INF) + from_via.get(end, INF)


def longest_round_trip(n, roads, party):
    """각 마을 → party → 각 마을 왕복 중 가장 오래 걸리는 시간 — 다익스트라 2회. O(E log V) 시간·O(V+E) 공간.

    왕복은 두 토막이다 — 갈 때(마을 → party)와 올 때(party → 마을). 올 때는 쉽다.
    출발점이 party 하나로 고정이니 다익스트라 한 번이면 모든 마을까지의 거리가 한꺼번에
    나온다. 문제는 갈 때다. 출발점이 마을마다 달라 그대로 두면 마을 수만큼 돌려야 하고,
    그러면 O(V · E log V)로 뛴다.

    여기서 방향을 뒤집는다. 모든 간선 (u → v, w)를 (v → u, w)로 바꾼 역방향 그래프를
    만들면, 그 그래프에서 'party → 마을 x'의 최단 거리가 원래 그래프의 '마을 x → party'
    최단 거리와 정확히 같다. 경로를 통째로 거꾸로 읽은 것뿐이라 거치는 간선도 합도 그대로다.
    출발점이 제각각이던 V개의 문제가 party 출발 하나로 접히면서 V번이 1번이 된다.

    도로가 단방향이라 갈 때와 올 때의 거리가 다른 게 이 문제의 함정이다. 정방향 거리만
    두 배 하면 틀린다 — 반드시 두 그래프를 따로 봐야 한다.

    왕복이 안 되는 마을(가는 길이나 오는 길 중 하나라도 끊긴 마을)은 후보에서 제외한다.
    아무도 왕복하지 못하면(마을이 아예 없는 경우 등) -1을 돌려준다. 잔치가 열리는 party
    마을 사람도 후보에 들어가며 왕복 시간은 0이다.

    시간 O(E log V): 두 그래프 만들기 O(E) + 다익스트라 2회. 마을마다 돌리는 O(V·E log V)와
    대조되는 자리다. 공간 O(V+E): 정방향·역방향 인접 리스트 두 벌.
    반환: 가장 오래 걸리는 왕복 시간. 아무도 왕복 못 하면 -1.
    """
    forward = {v: [] for v in range(n)}     # 원래 방향: party → 마을 (올 때)
    backward = {v: [] for v in range(n)}    # 뒤집은 방향: 마을 → party 를 한 번에 (갈 때)
    for u, v, time in roads:
        forward[u].append((v, time))
        backward[v].append((u, time))       # 간선을 거꾸로 달아 둔다

    go_home = dijkstra_heap(forward, party)     # party → 각 마을 (올 때)
    to_party = dijkstra_heap(backward, party)   # 역방향에서 party 출발 = 각 마을 → party (갈 때)

    longest = -1
    for v in range(n):
        if to_party[v] == INF or go_home[v] == INF:
            continue                        # 한쪽이라도 끊기면 왕복 불가 — 후보에서 뺀다
        longest = max(longest, to_party[v] + go_home[v])
    return longest


if __name__ == "__main__":
    # uv run python -m algorithms.exercises_f1  (dijkstra를 패키지로 임포트하므로 -m)

    # [기초] 신호 전파 — 최단 거리들의 최댓값. 하나라도 못 닿으면 -1.
    net = [(0, 1, 1), (0, 2, 4), (1, 2, 2), (2, 3, 3)]
    print("network_delay(4, net, 0)      →", network_delay(4, net, 0))       # 6 — 0→1→2→3
    print("network_delay(4, net, 1)      →", network_delay(4, net, 1))       # -1 — 0에 못 닿는다
    print("network_delay(1, [], 0)       →", network_delay(1, [], 0))        # 0 — 자기 혼자
    isolated = [(0, 1, 1), (1, 2, 1)]
    print("network_delay(4, isolated, 0) →", network_delay(4, isolated, 0))  # -1 — 마을 3이 고립

    # [응용] 경유지 강제 — 다익스트라 2회를 이어 붙인다.
    graph = {
        0: [(1, 1), (2, 5)],
        1: [(3, 10)],
        2: [(3, 1)],
        3: [],
        4: [],          # 들어오는 간선이 없어 0에서 못 닿는다
    }
    print("via 없이 0→3(참고)            →", dijkstra_heap(graph, 0)[3])          # 6 — 0→2→3
    print("shortest_via(g, 0, 1, 3)      →", shortest_via(graph, 0, 1, 3))        # 11 — 우회 강제
    print("shortest_via(g, 0, 2, 3)      →", shortest_via(graph, 0, 2, 3))        # 6 — 최단과 같은 길
    print("shortest_via(g, 0, 0, 3)      →", shortest_via(graph, 0, 0, 3))        # 6 — via == start
    print("shortest_via(g, 0, 4, 3)      →", shortest_via(graph, 0, 4, 3))        # inf — via에 못 닿음
    print("shortest_via(g, 0, 1, 4)      →", shortest_via(graph, 0, 1, 4))        # inf — end에 못 닿음

    # [심화] 왕복 — 갈 때(역방향 그래프)와 올 때(정방향)의 거리가 다르다.
    #   마을 1: 갈 때 1, 올 때 9 → 10 (가장 오래)
    #   마을 2: 갈 때 2→3→0 = 6(우회), 올 때 3 → 9
    #   마을 3: 갈 때 4, 올 때 4 → 8
    #   마을 4: 0→4 도로가 없어 왕복 불가 — 후보에서 제외
    roads = [
        (1, 0, 1), (0, 1, 9),
        (2, 3, 2), (0, 2, 3),
        (3, 0, 4), (0, 3, 4),
        (4, 0, 2),
    ]
    print("longest_round_trip(5, roads, 0) →", longest_round_trip(5, roads, 0))   # 10 — 마을 1
    print("longest_round_trip(1, [], 0)    →", longest_round_trip(1, [], 0))      # 0 — 혼자뿐
    print("longest_round_trip(0, [], 0)    →", longest_round_trip(0, [], 0))      # -1 — 마을이 없다

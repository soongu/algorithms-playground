"""최단 경로 — 다익스트라·벨만-포드·플로이드-워셜. (F-1)

E-2에서 가중치 없는 그래프의 최단 경로는 BFS로 끝났다. 한 걸음씩 물결처럼 넓혀
가니, 어떤 정점에 처음 닿은 순간이 곧 최단이었다. 그런데 그건 '걸음값이 다 같을
때'만 성립하는 이야기다. 간선마다 값이 다르면(거리·요금·소요 시간) 걸음 수와
비용이 따로 논다.

    0 --------------(100)--------------> 1      간선 1개, 비용 100
    |                                    ^
    +--(1)--> 2 --(1)--> 3 --(1)---------+      간선 3개, 비용 3

BFS는 1을 '한 걸음'이라 최단이라 답한다. 하지만 실제로 싼 길은 간선 셋을 거치는
우회로(1+1+1=3)다. 걸음 수를 세는 자로는 비용을 잴 수 없다 — 여기서 BFS가 깨진다.

  다익스트라(Dijkstra)
    : BFS의 큐를 우선순위 큐로 갈아 끼운다. '큐에 들어온 순서'가 아니라 '지금까지
      알아낸 거리가 가장 짧은 정점'부터 꺼내 확정한다. C-2의 힙이 그 우선순위 큐다.

왜 그렇게 꺼내면 맞을까. 이게 E-3 그리디의 정당성 논증이다. 미확정 정점 중 거리가
가장 작은 정점 u를 꺼냈다고 하자. u에 더 짧게 닿는 다른 길이 있다면, 그 길은 아직
확정 안 된 어떤 정점을 반드시 거쳐야 하는데, 그 정점의 거리는 이미 u의 거리보다
크거나 같다. 간선 가중치가 음수가 아닌 한 거기서 더 걸어도 거리는 줄지 않는다.
그러니 u의 거리는 더 짧아질 수 없다 — 꺼내는 순간 확정이다. 매 순간 가장 가까운
것을 집는 그리디 선택이 전체 최적으로 이어지는, 교환 논법이 통하는 자리다.

이 논증은 '가중치가 음수가 아니다'에 통째로 기대고 있다. 음수 간선이 하나라도
있으면 '나중에 지나갈 먼 길에서 값이 깎여 되돌아올' 수 있어, 확정했던 거리가
뒤집힌다. 그래서 음수 간선이 끼면 다익스트라를 버리고 벨만-포드로 간다.

  벨만-포드(Bellman-Ford)
    : 확정 순서를 따지지 않고, 모든 간선을 V-1번 훑으며 거리를 줄일 수 있으면
      줄인다(이완, relaxation). 느린 대신 음수 간선을 정면으로 다루고, 한 번 더
      훑어서 또 줄어들면 '음의 사이클'이 있다는 신호로 잡아낸다.
  플로이드-워셜(Floyd-Warshall)
    : 한 시작점이 아니라 모든 쌍의 최단 거리를 한꺼번에 구한다. '경유지 k를
      거치면 더 짧아지나'를 삼중 루프로 전부 따지는 2차원 DP(E-5)다.

셋의 쓰임을 한 줄로 갈라 두면 이렇다 — 한 점에서 출발하고 가중치가 양수면
다익스트라, 음수 간선이 끼면 벨만-포드, 정점이 적고 모든 쌍이 필요하면 플로이드-
워셜이다.

(교안에는 이 모듈의 pytest 코드가 아니라, 아래 구현의 발췌와 입력→출력 예시만
인용한다.)
"""

import heapq

# 아직 닿지 못한 거리. 어떤 실제 거리보다도 크므로 비교에서 늘 지고,
# inf + 가중치도 inf라 '못 닿는 곳을 거쳐 가는 길'이 저절로 걸러진다.
INF = float("inf")


def _vertices(graph):
    """그래프에 등장하는 모든 정점을 모은다.

    키로만 있고 이웃 목록엔 없는 정점, 반대로 이웃으로만 등장하고 키가 없는 정점이
    섞여 있어도 빠뜨리지 않도록 양쪽을 모두 훑는다.
    """
    seen = set(graph)
    for nbrs in graph.values():
        for nxt, _ in nbrs:
            seen.add(nxt)
    return seen


def dijkstra_matrix(graph, start):
    """다익스트라 — 우선순위 큐 없이 매번 선형 탐색으로 최소를 고른다. O(V²) 시간·O(V) 공간.

    직접 구현 트랙이다. 알고리즘의 뼈대는 두 줄로 끝난다.
      ① 아직 확정 안 된 정점 중 거리가 가장 작은 것을 고른다 → 그 거리를 확정한다
      ② 그 정점의 이웃으로 가는 거리를 '더 짧아지면' 갱신한다(이완)
    ①을 어떻게 고르느냐가 곧 성능이다. 여기선 아무 자료구조도 안 쓰고 정점을 전부
    훑어 최소를 찾는다 — 그래서 한 번 고르는 데 O(V), 정점 V개를 다 확정하니 O(V²).

    이름이 matrix인 건 인접 행렬로 그래프를 담을 때 자연스럽게 나오는 형태여서다
    (행렬은 이웃을 훑는 것도 O(V)라 어차피 전체가 O(V²)). 여기선 표현만 인접
    리스트를 쓰고 '최소 고르기'를 선형 탐색으로 두었다.

    시간 O(V²): 정점 V번 확정 × 매번 최소 찾기 O(V).
    공간 O(V): 거리표 + 확정 집합.
    1초 1억 연산 잣대로 V ≤ 약 10,000. 정점이 1만을 넘으면 아래 힙 버전으로 간다.

    반환: {정점: 최단 거리}. 못 닿는 정점은 float('inf').
    """
    vertices = _vertices(graph)
    dist = {v: INF for v in vertices}
    dist[start] = 0
    visited = set()

    for _ in range(len(vertices)):
        # ① 미확정 정점 중 거리가 가장 작은 것을 선형 탐색으로 고른다 — 여기가 O(V)
        current = None
        smallest = INF
        for v in vertices:
            if v not in visited and dist[v] < smallest:
                smallest = dist[v]
                current = v
        if current is None:
            break                       # 남은 건 전부 못 닿는 정점 — 더 볼 게 없다
        visited.add(current)            # 꺼낸 순간 확정(그리디 선택)

        # ② 이웃으로 가는 거리를 더 짧게 만들 수 있으면 갱신한다(이완)
        for nxt, weight in graph.get(current, []):
            if dist[current] + weight < dist[nxt]:
                dist[nxt] = dist[current] + weight
    return dist


def dijkstra_heap(graph, start):
    """다익스트라 — C-2의 힙(heapq)을 우선순위 큐로. O(E log V) 시간·O(V) 공간.

    실전 트랙이다. 위 버전이 매번 V개를 훑어 최소를 찾던 자리를, 최소를 O(log V)에
    꺼내 주는 힙으로 갈아 끼운다. E-2의 BFS와 골격이 똑같고 collections.deque가
    heapq로 바뀐 것뿐이다 — BFS가 '먼저 들어온 것'을 꺼냈다면 여기선 '거리가 가장
    짧은 것'을 꺼낸다. (거리, 정점) 튜플로 넣으면 힙이 거리 기준으로 정렬해 준다.

    한 가지 관용구가 붙는다. 거리가 갱신될 때마다 새로 push하고 힙 안에 남은 낡은
    항목은 지우지 않는다(heapq엔 임의 원소 삭제가 없다). 대신 꺼낼 때 '지금 기록된
    거리보다 큰 값이면 철 지난 항목'이니 건너뛴다 — 게으른 삭제(lazy deletion)다.

    두 트랙 대조: 선형 탐색판은 O(V²), 힙판은 O(E log V)다. 간선이 빽빽하면
    (E ≈ V²) 힙판은 O(V² log V)로 오히려 로그만큼 손해라 선형 탐색판이 유리하고,
    간선이 성긴 실제 문제(E ≈ V ~ 몇 V)에선 힙판이 압도적이다. 코딩테스트 그래프는
    거의 항상 성기므로 기본값은 힙판이다.

    시간 O(E log V): 간선마다 최대 한 번 push, 힙 연산이 각 O(log V).
    공간 O(V): 거리표 + 힙(낡은 항목까지 세면 O(E)).
    1초 1억 연산 잣대로 E 수십만~100만까지 넉넉하다.

    반환: dijkstra_matrix와 완전히 같은 {정점: 최단 거리}.
    """
    dist = {v: INF for v in _vertices(graph)}
    dist[start] = 0
    heap = [(0, start)]                 # (거리, 정점) — 힙이 거리 기준으로 정렬한다

    while heap:
        current_dist, node = heapq.heappop(heap)    # 가장 가까운 정점을 O(log V)에
        if current_dist > dist[node]:
            continue                    # 게으른 삭제: 이미 더 짧은 길을 찾은 철 지난 항목
        for nxt, weight in graph.get(node, []):
            new_dist = current_dist + weight
            if new_dist < dist[nxt]:    # 더 짧아질 때만 갱신하고 힙에 넣는다
                dist[nxt] = new_dist
                heapq.heappush(heap, (new_dist, nxt))
    return dist


def dijkstra_with_path(graph, start, end):
    """최단 거리와 '실제로 지나간 정점들'까지. O(E log V) 시간·O(V) 공간.

    거리만으로는 "몇 원이 드나"는 알아도 "어디를 거치나"는 모른다. 방법은 한 줄
    덧붙이는 것으로 끝난다 — 어떤 정점의 거리를 갱신할 때 '누구를 거쳐서 짧아졌나'를
    previous에 적어 둔다. 다 돌고 나서 end부터 previous를 거꾸로 타고 올라가면
    start까지 이어지고, 뒤집으면 그게 최단 경로다.

    이 되짚어 올라가기(역추적)는 E-5의 DP 경로 복원과 같은 기법이다. 답을 만든
    '직전 선택'을 남겨 두면 답 자체를 복원할 수 있다.

    시간·공간은 dijkstra_heap과 같다 — previous 딕셔너리 O(V)가 더 붙을 뿐이다.

    반환: (최단 거리, [경로 정점 리스트]). 못 닿으면 (inf, []), start==end면 (0, [start]).
    """
    dist = {v: INF for v in _vertices(graph)}
    dist[start] = 0
    previous = {start: None}            # 각 정점에 '어디서 왔는지'를 적어 둔다
    heap = [(0, start)]

    while heap:
        current_dist, node = heapq.heappop(heap)
        if current_dist > dist[node]:
            continue                    # 게으른 삭제
        if node == end:
            break                       # 목적지를 확정했으면 더 볼 필요가 없다
        for nxt, weight in graph.get(node, []):
            new_dist = current_dist + weight
            if new_dist < dist[nxt]:
                dist[nxt] = new_dist
                previous[nxt] = node    # 이 정점으로 오는 최단 길의 직전 정점
                heapq.heappush(heap, (new_dist, nxt))

    if dist.get(end, INF) == INF:
        return INF, []                  # 끝내 못 닿았다(그래프에 없는 정점도 여기로)

    path = []                           # end에서 previous를 거꾸로 타고 start까지
    node = end
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()                      # 거꾸로 모았으니 뒤집으면 start→end
    return dist[end], path


def bellman_ford(num_vertices, edges, start):
    """벨만-포드 — 음수 간선을 다루고 음의 사이클을 잡아낸다. O(V·E) 시간·O(V) 공간.

    다익스트라의 그리디는 '한 번 확정한 거리는 뒤집히지 않는다'에 기대는데, 음수
    간선이 있으면 그게 깨진다. 나중에 만나는 -10짜리 간선이 이미 확정한 거리를
    뒤엎을 수 있기 때문이다. 벨만-포드는 확정이라는 개념을 아예 버린다. 대신 모든
    간선을 훑으며 '이 간선을 타면 더 짧아지나'를 묻고, 짧아지면 줄인다(이완).

    왜 V-1번인가. 사이클이 없는 최단 경로는 정점을 최대 V개 지나므로 간선이 최대
    V-1개다. 간선을 전부 훑는 한 회차마다 최단 경로가 최소 한 간선씩은 확정되니,
    V-1회차면 어떤 최단 경로든 완성된다.

    그러고도 한 번 더 훑었는데 또 줄어든다면? 돌면 돌수록 거리가 줄어드는 음의
    사이클이 있다는 뜻이고, 그런 그래프엔 '최단'이 존재하지 않는다(무한히 줄일 수
    있다). 이때 None을 돌려준다. 단 시작점에서 닿을 수 없는 음의 사이클은 최단
    거리에 영향을 주지 않으므로 잡지 않는다.

    edges는 [(u, v, w), ...] 간선 목록이다(인접 리스트가 아니라 간선을 통째로 훑는
    알고리즘이라 이 형태가 자연스럽다).

    시간 O(V·E): V-1회차 × 매 회차 간선 E개 훑기.
    공간 O(V): 거리표.
    1초 1억 연산 잣대로 V·E ≤ 약 1억 — 정점 수천 × 간선 수만 정도까지.

    반환: {정점: 최단 거리}. 음의 사이클이 있으면 None.
    """
    dist = {v: INF for v in range(num_vertices)}
    dist[start] = 0

    for _ in range(num_vertices - 1):           # V-1회차
        updated = False
        for u, v, weight in edges:
            # 아직 못 닿은 정점(inf)에서는 출발할 수 없다
            if dist[u] != INF and dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight      # 이완: 더 짧은 길을 찾았다
                updated = True
        if not updated:
            break                               # 한 회차 동안 아무것도 안 줄면 이미 끝난 것

    # V-1회차로 끝났어야 하는데 또 줄어든다면 음의 사이클이다
    for u, v, weight in edges:
        if dist[u] != INF and dist[u] + weight < dist[v]:
            return None
    return dist


def floyd_warshall(matrix):
    """플로이드-워셜 — 모든 쌍의 최단 거리를 한꺼번에. O(V³) 시간·O(V²) 공간.

    다익스트라를 모든 정점에서 V번 돌려도 모든 쌍을 구할 수는 있다. 플로이드-워셜은
    그걸 삼중 루프 세 줄로 끝낸다. 던지는 질문은 하나뿐이다 —
    "i에서 j로 갈 때, k를 경유하면 더 짧아지나?"

        dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    핵심은 루프 순서다. k가 가장 바깥이어야 한다. 'k번째 정점까지만 경유지로
    허용했을 때의 최단 거리'를 k를 하나씩 늘려 가며 채우는 2차원 DP(E-5)라, 안쪽
    i·j를 볼 시점엔 k-1까지의 답이 이미 완성돼 있어야 하기 때문이다. i·j·k 순서로
    잘못 쓰면 틀린 답이 나오는 게 이 알고리즘의 단골 실수다.

    입력은 인접 행렬이다 — matrix[i][j]가 i→j 가중치, 간선이 없으면 inf, 자기
    자신은 0. 입력을 건드리지 않도록 복사해서 작업한다.

    시간 O(V³): 삼중 루프. 공간 O(V²): 거리 행렬.
    1초 1억 연산 잣대로 V ≤ 약 460 (파이썬은 상수가 커서 실전에선 V 200~300쯤이
    현실적인 선이다). 정점이 적고 모든 쌍이 필요할 때 코드가 가장 짧아 유리하다.

    반환: 모든 쌍 최단 거리 행렬(새 리스트).
    """
    n = len(matrix)
    dist = [row[:] for row in matrix]           # 입력 비파괴 — 복사본에서 작업

    for k in range(n):                          # 경유지 k가 반드시 가장 바깥
        for i in range(n):
            if dist[i][k] == INF:
                continue                        # i에서 k에 못 닿으면 경유 자체가 불가
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


if __name__ == "__main__":
    # 가중치 방향 그래프. 0에서 1로 가는 직행(4)보다 2를 거치는 우회로(1+2=3)가 짧다.
    #
    #          (4)
    #     0 ---------> 1
    #     |          ^ |
    #  (1)|      (2)/  |(1)
    #     v        /   v
    #     2 ------+    3 ---(3)--> 4
    #     |                 ^
    #     +------(5)--------+
    graph = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [(4, 3)],
        4: [],
        5: [],          # 들어오는 간선이 없어 0에서 못 닿는다
    }
    print("다익스트라(O(V²)):  ", dijkstra_matrix(graph, 0))
    print("다익스트라(힙):     ", dijkstra_heap(graph, 0))
    # 둘 다 {0: 0, 1: 3, 2: 1, 3: 4, 4: 7, 5: inf}
    print("0→4 거리와 경로:    ", dijkstra_with_path(graph, 0, 4))   # (7, [0, 2, 1, 3, 4])
    print("0→5(못 닿음):       ", dijkstra_with_path(graph, 0, 5))   # (inf, [])

    # 걸음 수와 비용이 정반대로 갈리는 그래프 — BFS로는 못 푸는 자리
    detour = {0: [(1, 100), (2, 1)], 1: [], 2: [(3, 1)], 3: [(1, 1)]}
    print("우회로가 더 싼 그래프:", dijkstra_heap(detour, 0))    # {0:0, 1:3, 2:1, 3:2}

    # 음수 간선 1→2(-3)이 있어 다익스트라를 못 쓰는 그래프
    edges = [(0, 1, 4), (0, 2, 5), (1, 2, -3), (1, 3, 7), (2, 3, 4), (3, 4, 2)]
    print("벨만-포드(음수 간선):", bellman_ford(5, edges, 0))
    # {0: 0, 1: 4, 2: 1, 3: 5, 4: 7} — 2까지는 직행 5가 아니라 4-3=1이 최단

    # 1→2→3→1 의 합이 -3인 음의 사이클 — 최단 경로가 존재하지 않는다
    negative_cycle = [(0, 1, 1), (1, 2, -1), (2, 3, -1), (3, 1, -1)]
    print("음의 사이클 검출:    ", bellman_ford(4, negative_cycle, 0))   # None

    # 인접 행렬로 모든 쌍 최단 거리. 0→1(4) 0→3(5) 1→2(1) 2→3(3)
    matrix = [
        [0, 4, INF, 5],
        [INF, 0, 1, INF],
        [INF, INF, 0, 3],
        [INF, INF, INF, 0],
    ]
    for row in floyd_warshall(matrix):
        print("플로이드-워셜:       ", row)
    # [0, 4, 5, 5] / [inf, 0, 1, 4] / [inf, inf, 0, 3] / [inf, inf, inf, 0]

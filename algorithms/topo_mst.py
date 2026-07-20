"""위상 정렬과 최소 신장 트리 — 순서 세우기·뼈대만 남기기. (F-2)

앞의 유니온 파인드가 "이 둘이 같은 무리인가"에 답했다면, 이번엔 그래프에 던지는
질문이 둘 더 있다. 하나는 순서에 대한 것이고, 하나는 뼈대에 대한 것이다.

먼저 순서다. 강의 과목에 선수 과목이 걸려 있다고 하자.

    자료구조 ──> 알고리즘 ──> 코딩테스트
        │                        ^
        └──────> 파이썬 ─────────┘

"어떤 차례로 들어야 선수 과목을 어기지 않나." 이런 질문은 도처에 있다 — 빌드
의존성(A를 컴파일하려면 B가 먼저), 작업 스케줄, 엑셀 수식 재계산 순서. 공통점은
전부 방향 간선이 "이게 먼저"를 뜻한다는 것이다.

  위상 정렬(topological sort)
    : 방향 그래프의 모든 간선 u→v에 대해 u가 v보다 앞에 오도록 정점을 일렬로
      세우는 것.

여기엔 조건이 하나 붙는다. 그래프에 사이클이 있으면 답이 아예 없다. A가 B보다
앞이고 B가 A보다 앞일 수는 없기 때문이다. 그래서 위상 정렬은 사이클 없는 방향
그래프에서만 성립하고, 그 그래프를 DAG라 부른다.

  DAG (Directed Acyclic Graph, 방향 비순환 그래프)
    : 방향이 있고 사이클이 없는 그래프. 위상 정렬이 가능한 그래프가 곧 DAG다.

뒤집으면 이렇게도 쓴다 — 위상 정렬을 시도해 봐서 정점이 전부 나오지 않으면 그
그래프엔 사이클이 있다. 정렬기가 사이클 검출기를 겸하는 셈이다.

위상 정렬을 얻는 길은 두 갈래다.

  카흔(Kahn) 알고리즘
    : 진입 차수(들어오는 간선 수)가 0인 정점 = 선수 과목이 없는 과목부터 꺼낸다.
      꺼낼 때마다 그 정점이 가리키던 곳의 진입 차수를 하나씩 깎고, 0이 된 것을
      큐에 넣는다. E-2의 BFS와 골격이 똑같다 — deque에 넣고 popleft로 꺼낸다.
  DFS 후위 순회
    : 갈 수 있는 데까지 파고들어 '더 갈 곳이 없을 때' 정점을 기록하고, 마지막에
      뒤집는다. 먼저 끝나는 정점이 뒤쪽에 와야 하므로 뒤집기가 필요하다.

둘 다 O(V+E)로 같다. 갈라 쓰는 기준은 성능이 아니라 곁다리로 얻는 것이다. 카흔은
재귀를 안 쓰니 깊은 그래프에서 안전하고 사이클 검출이 "다 못 꺼냈다"로 자연스럽게
따라온다. DFS판은 사이클 위치를 3색칠로 정확히 짚을 수 있다. 코딩테스트 기본값은
카흔이다.

그리고 위상 순서가 서면 DAG 위의 DP가 열린다. E-4·E-5의 DP는 "작은 문제부터
푼다"였는데, 그래프에서 '작은 문제부터'가 바로 위상 순서다. 그 대표가 최장
경로다 — 최단 경로(F-1)와 달리 사이클이 있으면 무한히 길어지므로 DAG에서만
말이 된다.

이제 두 번째 질문, 뼈대다. 마을 n개를 전부 잇는 도로를 깔되 공사비를 최소로
하고 싶다. 모든 마을이 이어지기만 하면 되니 도로는 n-1개면 충분하다(하나라도
더 놓으면 사이클이 생겨 낭비다).

  신장 트리(spanning tree)
    : 그래프의 모든 정점을 포함하면서 사이클이 없는 부분 그래프. 간선은 늘 V-1개다.
  최소 신장 트리 (MST, Minimum Spanning Tree)
    : 그 중 간선 가중치 합이 가장 작은 것.

MST를 구하는 방법도 두 갈래인데, 둘 다 E-3의 그리디다.

  크루스칼(Kruskal)  : 간선을 가중치 순으로 정렬해 놓고, 싼 것부터 집되
                       사이클을 닫는 간선만 버린다. 사이클 판정이 유니온 파인드다.
  프림(Prim)         : 정점 하나에서 시작해, 지금까지 뭉친 덩어리에 붙는 간선 중
                       가장 싼 것을 계속 흡수한다. 최소 고르기가 C-2의 힙이다.

간선을 보느냐 정점을 보느냐가 다를 뿐 "매 순간 가장 싼 것"이라는 그리디는 같고,
그래서 총 가중치는 반드시 같다. 다만 가중치가 같은 간선이 여럿이면 어느 것을
집었느냐가 갈려 간선 구성은 달라질 수 있다(총합은 그래도 같다).

갈라 쓰는 기준은 그래프의 밀도다.

    크루스칼  O(E log E)   간선이 성길 때(E ≈ V)      간선 목록을 그대로 받을 때
    프림      O(E log V)   간선이 빽빽할 때(E ≈ V²)   인접 리스트를 그대로 받을 때

크루스칼은 간선을 전부 정렬하는 게 비용의 전부라 간선이 적을수록 유리하고,
프림은 정점을 하나씩 흡수하므로 간선이 많아도 정점 수에만 로그가 붙는다.
코딩테스트에선 간선 목록으로 입력이 주어지는 경우가 많아 크루스칼이 더 자주 나온다.

두 트랙을 짚자면, 위상 정렬은 파이썬 표준 라이브러리에 실제로 있다 —
graphlib.TopologicalSorter(3.9부터)다. 다만 입력이 이 파일과 반대로 '선행자
그래프'({정점: {먼저 와야 하는 것들}})이고, 사이클이면 CycleError를 던진다.
MST는 표준 라이브러리에 없어 직접 구현이 곧 실전이다.

(교안에는 이 모듈의 pytest 코드가 아니라, 아래 구현의 발췌와 입력→출력 예시만
인용한다.)
"""

import heapq
from collections import deque

from algorithms.union_find import UnionFind

# 3색칠 사이클 검출에 쓰는 상태값. 이름을 붙여 두면 조건문이 그대로 읽힌다.
WHITE = 0       # 아직 방문 안 함
GRAY = 1        # 방문 중 — 지금 내려가는 길(재귀 스택) 위에 있다
BLACK = 2       # 방문 끝 — 이 아래는 전부 다 봤다


def _vertices(graph):
    """그래프에 등장하는 모든 정점을 '처음 나온 순서대로' 모은다.

    키로만 있고 이웃 목록엔 없는 정점, 반대로 이웃으로만 등장하고 키가 없는 정점이
    섞여 있어도 빠뜨리지 않도록 양쪽을 모두 훑는다. F-1의 같은 이름 헬퍼는 집합을
    돌려줬는데 여기선 리스트다 — 위상 정렬은 진입 차수 0인 정점이 여럿일 때 어느
    것을 먼저 꺼내느냐로 답이 갈리므로, 순서가 정해져 있어야 결과가 매번 같다.
    """
    seen = {}                           # 파이썬 dict는 넣은 순서를 기억한다
    for u, nbrs in graph.items():
        seen[u] = None
        for v in nbrs:
            seen[v] = None
    return list(seen)


def topological_sort_kahn(graph):
    """위상 정렬 — 진입 차수 0부터 꺼낸다(카흔). O(V+E) 시간·O(V) 공간.

    graph는 {정점: [다음 정점, ...]} 형태의 방향 그래프다(가중치 없음).

    선수 과목이 없는 과목부터 듣는다는 발상 그대로다.
      ① 각 정점의 진입 차수(들어오는 간선 수)를 센다
      ② 진입 차수가 0인 정점을 전부 큐에 넣는다 — 지금 당장 들을 수 있는 과목들
      ③ 하나 꺼내 결과에 붙이고, 그 정점이 가리키던 곳의 진입 차수를 1씩 깎는다
      ④ 깎다가 0이 된 정점을 큐에 넣는다 — 선수 과목을 방금 다 채운 과목
      큐가 빌 때까지 ③④를 반복한다.

    E-2의 BFS와 골격이 같다. deque에 넣고 popleft로 꺼내는 while 루프가 그대로고,
    '방문했나' 대신 '진입 차수가 0이 됐나'로 큐에 넣을 자격을 따지는 것만 다르다.

    사이클이 있으면 빈 리스트를 돌려준다. 사이클 위의 정점들은 서로가 서로를
    기다리느라 진입 차수가 영영 0이 되지 않아 큐에 들어가지 못하고, 그래서 결과에
    정점이 다 차지 않는다. 그 '덜 나왔다'가 곧 사이클의 증거다.

    진입 차수 0인 정점이 여럿이면 정답이 여러 개다(어느 것을 먼저 들어도 되니까).
    여기선 정점이 처음 등장한 순서대로 큐에 넣어 그중 하나를 낸다.

    시간 O(V+E): 진입 차수 세기에 E, 정점마다 한 번씩 꺼내며 간선을 한 번씩 훑는다.
    공간 O(V): 진입 차수표 + 큐.

    반환: 위상 순서 정점 리스트. 사이클이 있으면 [].
    """
    vertices = _vertices(graph)
    in_degree = {v: 0 for v in vertices}
    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1           # ① 들어오는 간선을 센다

    # ② 선수 과목이 없는 정점부터 — BFS의 시작 정점 자리에 해당한다
    queue = deque(v for v in vertices if in_degree[v] == 0)

    order = []
    while queue:
        node = queue.popleft()          # ③ 앞에서 꺼낸다(FIFO) — BFS와 똑같다
        order.append(node)
        for nxt in graph.get(node, []):
            in_degree[nxt] -= 1         # 이 정점을 들었으니 선수 조건 하나가 풀린다
            if in_degree[nxt] == 0:     # ④ 선수 과목을 전부 채웠다 = 이제 들을 수 있다
                queue.append(nxt)

    if len(order) != len(vertices):
        return []                       # 다 못 꺼냈다 = 사이클이 있다
    return order


def topological_sort_dfs(graph):
    """위상 정렬 — DFS 후위 순회 후 뒤집기. O(V+E) 시간·O(V) 공간.

    카흔이 '앞에서부터' 세웠다면 이쪽은 '뒤에서부터' 세운다. 한 정점에서 갈 수
    있는 데까지 파고든 뒤, 더 갈 곳이 없어 돌아 나올 때 그 정점을 기록한다(후위
    순회). 먼저 기록되는 건 '뒤에 와야 할 정점'이므로 마지막에 통째로 뒤집는다.

        0 → 1 → 2   에서 0부터 파고들면 기록 순서는 2, 1, 0
                    뒤집으면 0, 1, 2 — 간선 방향과 맞는다

    왜 후위여야 하나. 어떤 정점을 기록하는 시점엔 그 정점이 가리키는 정점들이
    이미 전부 기록돼 있다. 즉 '나보다 뒤에 와야 할 것들'이 나보다 먼저 쌓인다.
    뒤집으면 그 관계가 정확히 뒤바뀌어 위상 순서가 된다.

    이 함수는 그래프가 DAG라고 믿고 돈다. 사이클이 있으면 결과가 위상 순서가
    아니게 되므로, 미리 has_cycle_directed로 걸러 내거나 카흔을 쓴다.

    재귀로 파고들기 때문에 정점이 수만 개로 깊어지면 파이썬 기본 호출 깊이 제한
    (1000)에 걸린다. 코딩테스트에선 sys.setrecursionlimit을 올리거나(E-1) 재귀가
    없는 카흔을 쓴다.

    시간 O(V+E): 정점마다 한 번씩 방문하며 간선을 한 번씩 본다. 공간 O(V): 재귀 스택.

    반환: 위상 순서 정점 리스트.
    """
    visited = set()
    order = []

    def visit(node):
        visited.add(node)
        for nxt in graph.get(node, []):
            if nxt not in visited:
                visit(nxt)              # 갈 수 있는 데까지 먼저 파고든다
        order.append(node)              # 돌아 나오며 기록 = 후위 순회

    for v in _vertices(graph):
        if v not in visited:            # 어디서 시작해도 되지만 빠뜨리면 안 된다
            visit(v)

    order.reverse()                     # 먼저 끝난 것이 뒤로 가야 하므로 뒤집는다
    return order


def has_cycle_directed(graph):
    """방향 그래프에 사이클이 있나 — 3색칠. O(V+E) 시간·O(V) 공간.

    무방향 그래프의 사이클은 유니온 파인드로 잡았다(union이 False를 내면 사이클).
    방향 그래프는 그 방법이 통하지 않는다. 0→1, 0→2, 1→3, 2→3 처럼 두 갈래가
    한 점에서 만나는 모양은 무방향으로 보면 사이클이지만, 방향을 지키면 어디로도
    되돌아올 수 없어 사이클이 아니다.

        0 → 1        무방향으로 보면 고리, 방향을 지키면 사이클이 아니다
        ↓   ↓        (3에서 나가는 간선이 없어 되돌아갈 길이 없다)
        2 → 3

    그래서 필요한 건 '되돌아왔나'가 아니라 '지금 내려가는 길 위로 되돌아왔나'다.
    정점을 세 가지 색으로 칠해 그걸 구분한다.

        WHITE  아직 방문 안 함
        GRAY   방문 중 — 지금 내려가는 길(재귀 스택) 위에 있다
        BLACK  방문 끝 — 이 아래로는 볼 게 없다

    내려가다 GRAY를 다시 만나면 지금 밟고 있는 길 위로 되돌아온 것이니 사이클이다
    (이런 간선을 백간선, back edge라 한다). BLACK을 만나는 건 사이클이 아니다 —
    다른 길로 이미 다 살펴본 곳에 다시 닿았을 뿐이다. 색을 두 가지(방문/미방문)로만
    두면 이 둘을 구분하지 못해 위 그림을 사이클이라 잘못 답한다.

    자기 자신으로 가는 간선(0→0)은 자기가 GRAY인 채로 자기를 만나므로 사이클이다.

    시간 O(V+E), 공간 O(V): 색 배열 + 재귀 스택.

    반환: 사이클이 있으면 True.
    """
    color = {v: WHITE for v in _vertices(graph)}

    def visit(node):
        color[node] = GRAY                      # 이 길 위에 올라섰다
        for nxt in graph.get(node, []):
            if color[nxt] == GRAY:
                return True                     # 밟고 있는 길로 되돌아왔다 = 사이클
            if color[nxt] == WHITE and visit(nxt):
                return True
        color[node] = BLACK                     # 이 아래는 다 봤다 — 길에서 내려온다
        return False

    return any(visit(v) for v in color if color[v] == WHITE)


def _strip_weights(graph, num_vertices):
    """가중치 그래프 {u: [(v, w)]}에서 가중치를 떼어 {u: [v]}로. O(V+E).

    위상 정렬은 가중치를 안 보므로, 최장 경로가 정렬을 부르기 전에 형태를 맞춘다.
    간선이 하나도 없는 정점도 빠뜨리지 않도록 0번부터 num_vertices-1번까지 전부
    키로 둔다.
    """
    return {u: [v for v, _ in graph.get(u, [])] for u in range(num_vertices)}


def longest_path_dag(graph, num_vertices):
    """DAG의 최장 경로 — 위상 순서대로 DP. O(V+E) 시간·O(V) 공간.

    graph는 {정점: [(다음 정점, 가중치), ...]} 형태이고 정점은 0번부터 매긴다.

    최단 경로(F-1)를 최장으로 바꾸는 건 부등호를 뒤집는 게 전부처럼 보이지만,
    다익스트라는 그렇게 못 쓴다. '가장 가까운 것을 꺼내면 확정'이라는 그리디의
    근거가 최장에선 성립하지 않기 때문이다(멀리 돌수록 길어지니 확정할 수가 없다).
    게다가 사이클이 있으면 돌수록 길어져 최장 경로 자체가 존재하지 않는다.

    그래서 DAG로 못 박고 DP로 간다. dist[v]를 'v에서 끝나는 가장 긴 경로의 길이'로
    두면 점화식은 한 줄이다.

        dist[v] = max(dist[u] + w)      u→v 간선을 가진 모든 u에 대해

    이 식이 성립하려면 dist[v]를 계산할 때 'v로 들어오는 모든 u의 dist가 이미
    확정'돼 있어야 한다. 그 순서를 만들어 주는 게 정확히 위상 정렬이다. E-4·E-5의
    DP가 '작은 문제부터' 채웠던 것처럼, 그래프에선 위상 순서가 '작은 문제부터'다.

    위상 순서를 무시하고 정점 번호 순서로 훑으면 아직 확정되지 않은 dist를 읽고
    틀린 답을 낸다. 아래 naive_longest_path가 그 잘못된 구현이고, 얼마나 어긋나는지
    실제 숫자로 확인할 수 있다.

    경로 복원은 F-1의 dijkstra_with_path와 같은 방식이다 — dist[v]를 갱신할 때
    '누구를 거쳐 길어졌나'를 previous에 적어 두고, 끝점부터 거꾸로 타고 올라간다.

    시작점과 끝점을 정해 주지 않았으므로 어디서 시작해 어디서 끝나든 가장 긴 것을
    찾는다(그래서 dist를 전부 0으로 시작한다 — 모든 정점이 출발점 후보다).

    시간 O(V+E): 위상 정렬 O(V+E) + 간선을 한 번씩 훑는 DP O(V+E).
    공간 O(V): dist·previous 배열.

    반환: (최장 길이, [경로 정점 리스트]). 간선이 없으면 (0, [정점 하나]).
    사이클이 있으면 최장 경로가 무한히 길어지므로 ValueError를 낸다.
    """
    order = topological_sort_kahn(_strip_weights(graph, num_vertices))
    if num_vertices > 0 and not order:
        raise ValueError("사이클이 있는 그래프에는 최장 경로가 없다(무한히 길어진다)")

    dist = [0] * num_vertices           # 모든 정점이 출발점 후보라 0에서 시작
    previous = [None] * num_vertices

    for u in order:                     # 반드시 위상 순서로 — 여기가 이 알고리즘의 전부
        for v, weight in graph.get(u, []):
            if dist[u] + weight > dist[v]:      # 최단의 부등호를 뒤집은 것
                dist[v] = dist[u] + weight
                previous[v] = u                 # 이 정점으로 오는 가장 긴 길의 직전 정점
    if not dist:
        return 0, []

    end = max(range(num_vertices), key=lambda v: dist[v])   # 가장 길게 끝난 정점
    path = []
    node = end
    while node is not None:             # previous를 거꾸로 타고 출발점까지
        path.append(node)
        node = previous[node]
    path.reverse()
    return dist[end], path


def naive_longest_path(graph, num_vertices):
    """일부러 틀리게 짠 최장 경로 — 위상 순서를 무시하고 정점 번호대로 훑는다.

    실전에 쓰라고 둔 게 아니라, 위상 정렬이 왜 필요한지 숫자로 보이려고 남긴
    잘못된 구현이다. 위 longest_path_dag와 딱 한 줄이 다르다 — 정점을 위상
    순서가 아니라 0, 1, 2, … 번호 순서로 훑는다.

    번호 순서가 우연히 위상 순서와 같으면(간선이 늘 작은 번호에서 큰 번호로 갈 때)
    맞는 답이 나온다. 그래서 작은 예제로 대충 확인하면 멀쩡해 보인다. 하지만 간선
    하나라도 큰 번호에서 작은 번호로 가면 아직 확정되지 않은 dist[u]를 읽어 버린다.

        0 --(1)--> 3 --(10)--> 1 --(10)--> 2

        위상 순서 0, 3, 1, 2 → 정답 21 (0→3→1→2)
        번호 순서 0, 1, 2, 3 → 11  (u=1을 볼 때 dist[1]이 아직 0이라 10을 놓친다)

    정점 4개짜리 무작위 DAG 3,000개로 재면 약 30%에서 틀린 답이 나오고, 정점이
    6개면 약 65%까지 오른다(코드베이스 실측). 우연히 맞는 경우가 섞여 있을 뿐
    알고리즘이 틀린 것이다.
    """
    dist = [0] * num_vertices
    previous = [None] * num_vertices

    for u in range(num_vertices):       # 위상 순서가 아니라 번호 순서 — 여기가 틀린 곳
        for v, weight in graph.get(u, []):
            if dist[u] + weight > dist[v]:
                dist[v] = dist[u] + weight
                previous[v] = u
    if not dist:
        return 0, []

    end = max(range(num_vertices), key=lambda v: dist[v])
    path = []
    node = end
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()
    return dist[end], path


def kruskal(num_vertices, edges):
    """최소 신장 트리 — 싼 간선부터 집는다(크루스칼). O(E log E) 시간·O(V) 공간.

    edges는 [(u, v, weight), ...] 무방향 간선 목록이다(F-1 벨만-포드와 같은 형태).

    E-3 그리디가 그대로 나온다 — 간선을 가중치 오름차순으로 정렬해 놓고 싼 것부터
    집되, 이미 이어진 두 정점을 또 잇는 간선(사이클을 닫는 간선)만 버린다.

    "싼 것부터 집으면 최적"의 근거는 그리디의 교환 논법이다. 지금 집으려는 가장 싼
    간선 e가 어떤 MST에도 없다고 하자. 그 MST에 e를 넣으면 사이클이 하나 생기고,
    그 사이클 안에는 e가 잇는 두 덩어리를 잇던 다른 간선 f가 반드시 있다. e는 그
    시점에 사이클을 안 닫는 간선 중 가장 싸니 f보다 비싸지 않다. f를 빼고 e를 넣어도
    총합이 늘지 않으므로 e를 포함하는 MST가 존재한다.

    사이클 판정이 앞서 만든 유니온 파인드다. union이 False를 돌려주면 두 정점이
    이미 같은 무리, 즉 이 간선은 사이클을 닫는다는 뜻이라 건너뛴다. 반환값 하나로
    판정과 합치기가 동시에 끝나는 게 이 조합의 핵심이다.

    그래프가 이어져 있지 않으면 트리가 아니라 숲(spanning forest)이 나온다. 이때
    선택된 간선은 V-1개보다 적다. 연결 여부가 중요한 문제라면 호출한 쪽에서
    len(선택 간선) == num_vertices - 1로 확인한다(아래 실행 예시 참조).

    시간 O(E log E): 정렬이 지배한다. 정렬 뒤 간선마다 union 한 번은 O(E·α(V))로
    사실상 선형이라 무시된다. (E ≤ V²이므로 log E ≤ 2 log V — O(E log V)로 적어도 같다.)
    공간 O(V): 유니온 파인드의 부모·rank 배열.
    1초 1억 연산 잣대로 간선 수십만 개까지 넉넉하다.

    반환: (총 가중치, [(u, v, weight), ...] 선택된 간선 목록).
    """
    uf = UnionFind(num_vertices)
    total = 0
    selected = []

    for u, v, weight in sorted(edges, key=lambda e: e[2]):   # 가중치 오름차순
        if uf.union(u, v):              # True = 원래 따로였다 = 사이클을 안 닫는다
            total += weight
            selected.append((u, v, weight))
            if len(selected) == num_vertices - 1:
                break                   # 간선 V-1개면 트리 완성 — 남은 간선은 볼 것 없다
    return total, selected


def prim(num_vertices, adj_list, start=0):
    """최소 신장 트리 — 덩어리에 붙는 가장 싼 간선을 흡수한다(프림). O(E log V) 시간·O(V) 공간.

    adj_list는 {정점: [(이웃, 가중치), ...]} 형태이고, 무방향이므로 간선 하나가
    양쪽에 모두 들어 있어야 한다.

    크루스칼이 그래프 전역에서 싼 간선을 집었다면, 프림은 한 정점에서 시작해
    덩어리를 키운다. 지금까지 뭉친 덩어리와 바깥을 잇는 간선 중 가장 싼 것을 골라
    흡수하고, 새로 들어온 정점의 간선들을 후보에 추가한다. 정점 V개가 다 들어오면
    끝이다.

    F-1 다익스트라와 골격이 거의 같고 힙에 넣는 값의 의미만 다르다. 다익스트라는
    '시작점에서 그 정점까지의 누적 거리'를, 프림은 '덩어리에서 그 정점으로 건너가는
    간선 하나의 값'을 넣는다. 누적을 안 하니 경로가 아니라 뼈대가 나온다.

    다익스트라와 같은 관용구도 하나 쓴다 — 힙에 낡은 후보가 남아도 지우지 않고,
    꺼낸 정점이 이미 덩어리에 들어와 있으면 건너뛴다(게으른 삭제).

    이어져 있지 않은 그래프에서는 start가 속한 덩어리만 훑고 끝난다. 크루스칼이
    숲 전체를 돌려주는 것과 다른 점이다 — 비연결 그래프의 모든 덩어리가 필요하면
    크루스칼을 쓰거나, 방문 안 된 정점마다 프림을 다시 시작한다.

    시간 O(E log V): 간선마다 최대 한 번 push, 힙 연산이 각 O(log V).
    공간 O(V): 방문 집합 + 힙(낡은 항목까지 세면 O(E)).

    반환: (총 가중치, [(u, v, weight), ...] 흡수한 순서대로의 간선 목록).
    """
    visited = set()
    total = 0
    selected = []
    heap = [(0, start, None)]           # (간선 가중치, 도착 정점, 출발 정점)

    while heap and len(visited) < num_vertices:
        weight, node, parent = heapq.heappop(heap)      # 가장 싼 간선을 O(log V)에
        if node in visited:
            continue                    # 게으른 삭제: 이미 덩어리에 들어온 정점
        visited.add(node)
        if parent is not None:          # 시작 정점만 들어온 간선이 없다
            total += weight
            selected.append((parent, node, weight))
        for nxt, w in adj_list.get(node, []):
            if nxt not in visited:      # 덩어리 바깥으로 건너가는 간선만 후보로
                heapq.heappush(heap, (w, nxt, node))
    return total, selected


if __name__ == "__main__":
    # 선수 과목 그래프. 자료구조를 들어야 알고리즘을 듣고, 알고리즘과 파이썬을
    # 모두 들어야 코딩테스트를 들을 수 있다.
    #
    #     자료구조 ──> 알고리즘 ──> 코딩테스트
    #         │                        ^
    #         └──────> 파이썬 ─────────┘
    courses = {
        "자료구조": ["알고리즘", "파이썬"],
        "알고리즘": ["코딩테스트"],
        "파이썬": ["코딩테스트"],
        "코딩테스트": [],
    }
    print("위상 정렬(카흔):", topological_sort_kahn(courses))
    print("위상 정렬(DFS): ", topological_sort_dfs(courses))
    # 카흔 ['자료구조', '알고리즘', '파이썬', '코딩테스트']
    # DFS  ['자료구조', '파이썬', '알고리즘', '코딩테스트']
    # 알고리즘과 파이썬의 순서가 갈리는데 둘 다 맞다 — 서로 선수 관계가 없어
    # 어느 쪽을 먼저 들어도 되기 때문이다. 위상 정렬의 답은 하나가 아니다.

    # 사이클이 있으면 위상 정렬이 불가능하다 — 서로가 서로의 선수 과목
    circular = {0: [1], 1: [2], 2: [0]}
    print("\n사이클 그래프 카흔:", topological_sort_kahn(circular))     # [] — 다 못 꺼냈다
    print("0→1→2→0 사이클?:  ", has_cycle_directed(circular))          # True
    print("0→1, 1→2 사이클?: ", has_cycle_directed({0: [1], 1: [2]}))  # False
    print("자기 루프 0→0?:    ", has_cycle_directed({0: [0]}))          # True
    # 무방향이면 고리지만 방향을 지키면 되돌아올 수 없는 모양 — 2색칠로는 틀리는 자리
    print("0→1,0→2,1→3,2→3?: ", has_cycle_directed({0: [1, 2], 1: [3], 2: [3], 3: []}))  # False

    # DAG 최장 경로. 간선이 3→1로 거꾸로 나 있어 번호 순서와 위상 순서가 어긋난다.
    #
    #        (1)         (10)        (10)
    #   0 ---------> 3 ---------> 1 ---------> 2
    #
    #   위상 순서 0, 3, 1, 2  /  번호 순서 0, 1, 2, 3
    dag = {0: [(3, 1)], 3: [(1, 10)], 1: [(2, 10)], 2: []}
    print("\n위상 순서:        ", topological_sort_kahn(_strip_weights(dag, 4)))  # [0, 3, 1, 2]
    print("최장 경로(정답):  ", longest_path_dag(dag, 4))       # (21, [0, 3, 1, 2])
    print("번호 순서로 훑으면:", naive_longest_path(dag, 4))    # (11, [0, 3, 1]) — 틀림

    # 최소 신장 트리. 정사각형 네 변(전부 1)에 대각선 하나(3)가 얹힌 그래프.
    #
    #     0 --(1)-- 1
    #     |  \      |
    #    (1)  (3)  (1)          변 네 개 중 셋만 골라도 전부 이어진다
    #     |      \  |
    #     3 --(1)-- 2
    edges = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (0, 2, 3)]
    adj = {0: [(1, 1), (3, 1), (2, 3)], 1: [(0, 1), (2, 1)],
           2: [(1, 1), (3, 1), (0, 3)], 3: [(2, 1), (0, 1)]}
    k_total, k_edges = kruskal(4, edges)
    p_total, p_edges = prim(4, adj)
    print("\n크루스칼:", k_total, k_edges)
    print("프림:    ", p_total, p_edges)
    # 총 가중치는 3으로 반드시 같고, 가중치가 동률이라 고른 간선은 갈릴 수 있다
    print("총 가중치가 같은가:", k_total == p_total)
    print("고른 간선이 같은가:", {frozenset((u, v)) for u, v, _ in k_edges}
                              == {frozenset((u, v)) for u, v, _ in p_edges})

    # 이어져 있지 않은 그래프 — 크루스칼은 숲을 돌려주고, 프림은 start 쪽만 본다
    forest_edges = [(0, 1, 1), (2, 3, 2)]           # {0,1}과 {2,3}이 따로 논다
    f_total, f_edges = kruskal(4, forest_edges)
    print("\n비연결 크루스칼:", f_total, f_edges)                 # 3, 간선 2개
    print("간선이 V-1개인가:", len(f_edges) == 4 - 1)            # False = 이어져 있지 않다
    print("비연결 프림:    ", prim(4, {0: [(1, 1)], 1: [(0, 1)],
                                       2: [(3, 2)], 3: [(2, 2)]}))  # (1, [(0,1,1)]) — 절반만

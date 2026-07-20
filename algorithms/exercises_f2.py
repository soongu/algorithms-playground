"""F-2 과제 풀이 — 무리 개수·수강 순서·이미 깔린 도로가 있는 MST. (F-2)

[기초] count_groups   : 친구 관계로 묶인 무리가 모두 몇 개인가.
[응용] course_order   : 선수 관계를 어기지 않는 수강 순서. 불가능하면 빈 리스트.
[심화] remaining_cost : 일부 도로가 이미 깔린 상태에서 전부 잇는 추가 최소 비용. 불가능하면 -1.

세 문제 모두 새 알고리즘을 만들지 않는다. union_find.py의 UnionFind와 topo_mst.py의
topological_sort_kahn·kruskal을 그대로 부품으로 쓰고, 달라지는 건 입력을 어떻게 빚어
넣고 시작 상태를 어떻게 잡느냐뿐이다.

[기초]는 UnionFind가 이미 들고 있는 count를 꺼내 쓰는 게 전부다. 간선을 전부 union한
뒤 남은 집합 개수가 곧 연결 요소 개수다. E-2의 count_components(BFS)와 답은 같지만,
관계가 하나씩 도착하며 그때그때 답을 물어 오는 상황에서는 이쪽만 살아남는다.

[응용]은 간선 목록을 인접 리스트로 바꾸는 것이 절반이다. 0..n-1 전체를 키로 먼저
깔아 두어야 선수 관계에 한 번도 등장하지 않는 과목이 결과에서 빠지지 않는다. 사이클
판정은 카흔이 빈 리스트로 알려 주므로 따로 짤 게 없다.

[심화]가 오늘의 핵심 통찰이다. 이미 건설된 도로를 크루스칼을 돌리기 전에 미리 union해
두면, 그 뒤로는 평소의 크루스칼과 글자 하나 다르지 않다. 이미 이어진 두 마을을 잇는
도로는 union이 False를 돌려주며 저절로 걸러진다. 같은 답을 비용 0짜리 간선으로도
얻을 수 있어 두 갈래를 모두 남겨 두고 서로 대조한다.

마지막 두 함수(is_valid_order·is_valid_mst)는 과제 풀이가 아니라 '정답이 여럿인 문제를
어떻게 채점하나'에 대한 답이다. 기대 출력과 글자 단위로 비교하는 대신 조건을 검사한다.

(교안 답안에는 이 파일의 pytest가 아니라 함수 구현과 입력→출력 예시만 인용한다.)
"""

import heapq

from algorithms.topo_mst import kruskal, topological_sort_kahn
from algorithms.union_find import UnionFind


def count_groups(n, friendships):
    """친구 관계로 묶인 무리의 개수 — 유니온 파인드. O(E·α(V)) 시간·O(V) 공간.

    처음엔 저마다 혼자라 무리가 n개다. 간선 하나가 서로 다른 두 무리를 이을 때마다
    개수가 하나씩 줄고, 이미 같은 무리면 아무 일도 일어나지 않는다. UnionFind가
    그 계산을 count에 이미 해 두고 있으므로 꺼내 쓰기만 하면 된다.

    친구가 한 명도 없는 사람은 처음 상태 그대로 남아 혼자 하나의 무리로 세어진다.
    같은 관계가 두 번 들어와도 두 번째 union이 False라 count가 잘못 줄지 않는다.

    E-2의 count_components(BFS)로도 같은 답이 나오고 복잡도도 O(V+E)로 사실상 같다.
    갈리는 건 관계가 하나씩 도착하며 그때그때 무리 개수를 물어 오는 상황이다. BFS는
    질의마다 그래프를 처음부터 다시 훑어 O(q(V+E))가 되고, 유니온 파인드는 도착한
    간선 하나만 union하고 count를 읽으면 끝나 질의 하나가 사실상 상수다.

    시간 O(E·α(V)): 간선마다 union 한 번. 공간 O(V): 부모·rank 배열.
    반환: 무리의 개수.
    예) count_groups(5, [(0,1),(1,2),(3,4)]) = 2, count_groups(4, []) = 4.
    """
    uf = UnionFind(n)
    for a, b in friendships:
        uf.union(a, b)              # 서로 다른 두 무리를 이을 때만 count가 준다
    return uf.count


def course_order(n, prerequisites):
    """선수 관계를 어기지 않는 수강 순서 — 카흔 위상 정렬. O(V+E) 시간·O(V) 공간.

    prerequisites는 [(먼저, 나중), ...]이고 (0, 1)은 "0번을 들어야 1번을 들을 수
    있다"는 뜻이다. 그대로 방향 간선 0→1이 되므로 간선 목록을 인접 리스트로 옮기는
    것이 이 문제의 절반이다.

    0..n-1 전체를 빈 리스트로 먼저 깔아 두는 게 결정적이다. 선수 관계에 한 번도
    등장하지 않는 과목은 아무 조건 없이 들을 수 있는 과목인데, 간선만 보고 그래프를
    만들면 통째로 빠져 결과에서 사라진다.

    사이클 판정은 따로 짤 게 없다. 정점이 다 나오지 않으면 카흔이 빈 리스트를
    돌려주는데, 그게 곧 "어떤 순서로도 전부 들을 수 없다"는 뜻이다.

    답은 대개 여러 개다(선수 관계가 없는 두 과목은 어느 쪽을 먼저 들어도 되니까).
    이 구현은 그중 늘 같은 하나를 낸다 — 진입 차수가 0인 정점을 번호 순서대로 큐에
    넣기 때문이다. 사전순 최소를 요구하는 문제라면 아래 course_order_lexicographic처럼
    큐를 힙으로 갈아 끼운다.

    시간 O(V+E): 인접 리스트 만들기 O(V+E) + 카흔 O(V+E).
    공간 O(V+E): 인접 리스트 + 진입 차수표 + 큐.
    반환: 수강 순서 리스트. 전부 들을 수 없으면 [].
    예) course_order(4, [(0,1),(0,2),(1,3),(2,3)]) = [0, 1, 2, 3],
        course_order(2, [(0,1),(1,0)]) = [].
    """
    graph = {v: [] for v in range(n)}       # 선수 관계에 안 나오는 과목도 빠지지 않게
    for before, after in prerequisites:
        graph[before].append(after)         # "먼저 → 나중" 방향 간선

    return topological_sort_kahn(graph)     # 사이클이면 알아서 []를 돌려준다


def course_order_lexicographic(n, prerequisites):
    """사전순으로 가장 앞서는 수강 순서 — 큐를 힙으로 갈아 끼운 카흔. O((V+E) log V) 시간·O(V) 공간.

    카흔의 골격은 그대로 두고 deque를 heapq로 바꾼 것이 전부다. 지금 들을 수 있는
    과목이 여럿일 때 늘 번호가 가장 작은 것을 먼저 꺼내므로, 여러 정답 중 사전순으로
    가장 앞서는 하나가 결정적으로 정해진다.

    대가는 로그 하나다. 꺼내고 넣는 데 O(log V)가 붙어 전체가 O((V+E) log V)가 된다.
    조건이 없으면 굳이 힙을 쓸 이유가 없다.

    주의할 점 — '사전순으로 가장 앞선다'가 '더 나은 순서'라는 뜻은 아니다. 답 여럿
    중 하나를 못 박아 주는 규칙일 뿐, 수강 편의나 병렬 처리 효율과는 아무 관계가 없다.

    시간 O((V+E) log V), 공간 O(V+E).
    반환: 사전순 최소 수강 순서. 전부 들을 수 없으면 [].
    """
    graph = {v: [] for v in range(n)}
    in_degree = [0] * n
    for before, after in prerequisites:
        graph[before].append(after)
        in_degree[after] += 1

    heap = [v for v in range(n) if in_degree[v] == 0]
    heapq.heapify(heap)                     # O(V)에 힙을 만든다

    order = []
    while heap:
        node = heapq.heappop(heap)          # 늘 번호가 가장 작은 것부터 — 여기가 다른 곳
        order.append(node)
        for nxt in graph[node]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                heapq.heappush(heap, nxt)

    return order if len(order) == n else []


def remaining_cost(n, roads, built):
    """이미 깔린 도로를 빼고 전부 잇는 추가 최소 비용 — 크루스칼 변형. O(E log E) 시간·O(V) 공간.

    roads는 [(마을A, 마을B, 비용), ...] 후보 도로 목록이고, built는 [(마을A, 마을B), ...]
    이미 건설이 끝나 비용이 들지 않는 도로 목록이다.

    핵심은 크루스칼을 고치는 게 아니라 시작 상태만 바꾸는 것이다. 이미 깔린 도로들로
    유니온 파인드를 먼저 union해 두면, 그 뒤는 평소의 크루스칼과 글자 하나 다르지 않다.
    이미 이어진 두 마을을 잇는 후보 도로는 union이 False를 돌려주며 저절로 걸러지므로
    "이미 있는 도로를 또 세는" 실수가 원천적으로 생기지 않는다.

    연결 판정은 남은 집합 개수로 한다. 후보 도로를 다 훑었는데 count가 1이 아니면
    어떤 마을 무리가 끝내 따로 남았다는 뜻이라 -1이다. 도로를 하나도 더 놓지 않아도
    되는 경우(이미 전부 이어져 있음)는 count가 1이고 total이 0이라 자연히 0이 나와,
    '전부 이을 수 없음(-1)'과 구분된다.

    시간 O(E log E): 정렬이 지배한다. built를 미리 union하는 데 O(B·α(V))가 붙지만
    정렬에 묻힌다. 공간 O(V): 부모·rank 배열.
    반환: 추가로 드는 최소 비용. 전부 이을 수 없으면 -1. (마을은 최소 1개로 본다.)
    예) remaining_cost(4, [(0,1,5),(1,2,3),(2,3,4),(0,3,10)], [(0,1)]) = 7.
    """
    uf = UnionFind(n)
    for a, b in built:
        uf.union(a, b)              # 이미 깔린 도로 — 비용을 안 내고 먼저 이어 둔다

    total = 0
    for u, v, cost in sorted(roads, key=lambda r: r[2]):     # 가중치 오름차순
        if uf.union(u, v):          # True = 아직 따로였다 = 이 도로가 실제로 쓰인다
            total += cost

    if uf.count != 1:
        return -1                   # 무리가 여럿 남았다 = 어떻게 해도 전부 못 잇는다
    return total


def remaining_cost_zero_edges(n, roads, built):
    """같은 문제를 비용 0짜리 간선으로 푸는 갈래 — 크루스칼을 그대로 호출한다. O(E log E)·O(V).

    이미 깔린 도로를 "비용이 0인 후보 도로"로 바꿔 목록에 얹으면, 정렬이 그것들을 맨
    앞으로 보내 주므로 크루스칼이 알아서 먼저 집는다. 결과적으로 위 remaining_cost가
    손으로 미리 union하던 일을 정렬이 대신 해 주는 셈이다. 총합에는 0만 더해지니
    답도 같다.

    연결 판정은 선택된 간선 수로 한다 — 신장 트리는 간선이 정확히 V-1개이므로,
    그보다 적으면 숲이라는 뜻이다.

    두 갈래는 늘 같은 답을 낸다(코드베이스에서 무작위 입력으로 대조해 둔다). 어느
    쪽을 쓸지는 취향이다. 미리 union하는 쪽이 의도가 더 선명하고, 0짜리 간선 쪽은
    이미 있는 kruskal을 한 줄도 안 고치고 쓴다는 장점이 있다.

    시간 O(E log E), 공간 O(V+E): 간선 목록을 한 벌 더 만든다.
    반환: 추가로 드는 최소 비용. 전부 이을 수 없으면 -1.
    """
    edges = list(roads) + [(a, b, 0) for a, b in built]      # 이미 깔린 도로 = 공짜 간선
    total, selected = kruskal(n, edges)
    if len(selected) != n - 1:
        return -1                   # 간선이 V-1개가 안 된다 = 이어지지 않는다
    return total


def is_valid_order(n, prerequisites, order):
    """제출된 수강 순서가 조건을 만족하는가 — 채점기의 검사 방식. O(V+E) 시간·O(V) 공간.

    위상 정렬의 답은 여러 개라, 기대 출력과 글자 단위로 비교하면 맞는 답을 틀렸다고
    한다. 대신 정답의 '조건'을 그대로 검사한다.
      ① 0..n-1 과목이 빠짐도 중복도 없이 정확히 한 번씩 나오는가
      ② 모든 선수 관계 (먼저, 나중)에서 먼저가 나중보다 앞 위치에 있는가

    ②를 위해 정점 → 위치 딕셔너리를 만들면 관계 하나를 O(1)에 확인할 수 있다.
    순서를 매번 index()로 찾으면 O(V·E)로 뛴다.

    시간 O(V+E), 공간 O(V).
    반환: 조건을 전부 만족하면 True.
    """
    if sorted(order) != list(range(n)):
        return False                # 과목이 빠졌거나 중복됐다

    position = {course: i for i, course in enumerate(order)}
    return all(position[before] < position[after] for before, after in prerequisites)


def is_valid_mst(n, edges, candidate):
    """제출된 간선 집합이 최소 신장 트리인가 — 네 조건을 검사한다. O(E log E) 시간·O(V) 공간.

    MST도 정답이 여럿이라 간선 목록을 그대로 비교하면 안 된다. 검사할 조건은 넷이다.
      ① 간선이 정확히 V-1개인가            (신장 트리의 정의)
      ② 실제로 존재하는 도로만 썼는가       (없는 간선을 지어내지 않았는가)
      ③ 사이클 없이 모든 정점을 잇는가      (union이 한 번도 False를 내지 않고 count가 1)
      ④ 총 가중치가 최소와 같은가           (기준값은 크루스칼로 구한다)

    ③이 유니온 파인드로 두 줄에 끝나는 게 오늘 배운 것의 응용이다. 후보 간선을
    차례로 union하다가 False가 나오면 사이클이고, 다 넣고도 count가 1이 아니면
    닿지 않는 정점이 남았다는 뜻이다.

    ④에서 비교하는 건 총합 하나뿐이다. 크루스칼이 고른 간선과 프림이 고른 간선이
    갈릴 수 있어도 총 가중치는 반드시 같기 때문에, 총합만이 채점 기준이 될 수 있다.

    시간 O(E log E): 기준값을 얻는 크루스칼이 지배한다. 공간 O(V+E).
    반환: 네 조건을 전부 만족하면 True.
    """
    if len(candidate) != n - 1:
        return False                # ① 간선 수가 V-1이 아니다

    available = {(frozenset((u, v)), w) for u, v, w in edges}
    if any((frozenset((u, v)), w) not in available for u, v, w in candidate):
        return False                # ② 존재하지 않는 도로를 지어냈다

    uf = UnionFind(n)
    for u, v, _ in candidate:
        if not uf.union(u, v):
            return False            # ③-1 사이클을 닫았다 = 트리가 아니다
    if uf.count != 1:
        return False                # ③-2 닿지 않는 정점이 남았다

    best, _ = kruskal(n, edges)
    return sum(w for _, _, w in candidate) == best      # ④ 총합이 최소와 같은가


if __name__ == "__main__":
    # uv run python -m algorithms.exercises_f2  (패키지로 임포트하므로 -m)

    # [기초] 무리 개수 — 간선을 전부 union한 뒤 남은 집합 개수
    print("count_groups(5, [(0,1),(1,2),(3,4)]) →", count_groups(5, [(0, 1), (1, 2), (3, 4)]))   # 2
    print("count_groups(4, [])                  →", count_groups(4, []))                        # 4
    print("count_groups(3, [(0,1),(0,1),(1,0)]) →", count_groups(3, [(0, 1), (0, 1), (1, 0)]))   # 2
    print("count_groups(1, [])                  →", count_groups(1, []))                        # 1

    # [응용] 수강 순서 — 사이클이면 빈 리스트
    print("\ncourse_order(4, [(0,1),(0,2),(1,3),(2,3)]) →",
          course_order(4, [(0, 1), (0, 2), (1, 3), (2, 3)]))        # [0, 1, 2, 3]
    print("course_order(2, [(0,1),(1,0)])             →",
          course_order(2, [(0, 1), (1, 0)]))                        # [] — 서로가 서로의 선수
    print("course_order(3, [])                        →",
          course_order(3, []))                                      # [0, 1, 2] — 전부 자유
    print("course_order(4, [(3,1)])                   →",
          course_order(4, [(3, 1)]))                                # [0, 2, 3, 1] — 고립 과목 포함
    print("사전순 최소 course_order_lexicographic(4, [(3,1)]) →",
          course_order_lexicographic(4, [(3, 1)]))                  # [0, 2, 3, 1]

    # [심화] 이미 깔린 도로가 있는 MST
    #
    #   0 --(5)-- 1 --(3)-- 2 --(4)-- 3        0-1 은 이미 건설 완료
    #   └──────────(10)─────────────┘          → 3 과 4 만 더 놓으면 된다
    roads = [(0, 1, 5), (1, 2, 3), (2, 3, 4), (0, 3, 10)]
    print("\nremaining_cost(4, roads, [(0,1)])  →", remaining_cost(4, roads, [(0, 1)]))      # 7
    print("remaining_cost(4, roads, [])       →", remaining_cost(4, roads, []))             # 12
    print("이미 전부 이어진 경우              →",
          remaining_cost(4, roads, [(0, 1), (1, 2), (2, 3)]))                                # 0
    print("애초에 이을 방법이 없는 경우       →", remaining_cost(4, [(0, 1, 5)], []))        # -1
    print("0짜리 간선 갈래도 같은 답인가      →",
          remaining_cost(4, roads, [(0, 1)]) == remaining_cost_zero_edges(4, roads, [(0, 1)]))  # True

    # 정답이 여럿인 문제를 어떻게 채점하나 — 조건 검사
    prereq = [(0, 1), (0, 2), (1, 3), (2, 3)]
    print("\n[0,1,2,3] 은 올바른 순서인가 →", is_valid_order(4, prereq, [0, 1, 2, 3]))   # True
    print("[0,2,1,3] 은 올바른 순서인가 →", is_valid_order(4, prereq, [0, 2, 1, 3]))     # True
    print("[1,0,2,3] 은 올바른 순서인가 →", is_valid_order(4, prereq, [1, 0, 2, 3]))     # False
    print("[0,1,2]   은 올바른 순서인가 →", is_valid_order(4, prereq, [0, 1, 2]))        # False

    square = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (0, 2, 3)]
    print("\n크루스칼이 고른 간선은 MST인가 →",
          is_valid_mst(4, square, [(0, 1, 1), (1, 2, 1), (2, 3, 1)]))     # True
    print("프림이 고른 간선은 MST인가     →",
          is_valid_mst(4, square, [(0, 1, 1), (1, 2, 1), (3, 0, 1)]))     # True — 간선은 다른데 둘 다 정답
    print("대각선을 낀 간선 집합은        →",
          is_valid_mst(4, square, [(0, 1, 1), (1, 2, 1), (0, 2, 3)]))     # False — 총합 5, 사이클

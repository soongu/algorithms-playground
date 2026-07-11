"""그래프(graph) — 정점을 간선으로 자유롭게 이어 관계를 담는 비선형 자료구조. (C-3)

C-1의 트리는 "사이클 없이 연결된 특수한 그래프"였다. 부모→자식이라는 위아래
방향이 정해져 있고, 어느 노드로 가는 길도 하나뿐이었다. 그 제약을 풀면 그래프다.
정점(vertex)들을 간선(edge)으로 자유롭게 잇는다 — 친구 관계처럼 서로를 가리키고,
도시 간 도로처럼 얽히고, 되돌아오는 사이클도 생긴다.

  정점(vertex) : 데이터 하나(사람·도시·웹페이지). 노드(node)라고도 한다
  간선(edge)   : 두 정점을 잇는 선(친구 관계·도로·링크)
  차수(degree) : 한 정점에 붙은 간선의 수(친구가 몇 명인가)

이 얽힘을 컴퓨터에 담는 두 방법이 있다.
  인접 행렬(adjacency matrix) : V×V 표. matrix[u][v]=1이면 u-v 간선.
                                간선 확인 O(1)·공간 O(V²). 간선이 조밀할 때.
  인접 리스트(adjacency list) : 정점마다 이웃 목록만. 공간 O(V+E)·이웃 순회 효율.
                                간선이 적은 희소 그래프에. 코테의 기본.

직접 두 방식으로 짜 트레이드오프를 본 뒤, 실전 코테에선 collections.defaultdict(list)로
인접 리스트를 만든다. 이 그래프 위를 걷는 DFS·BFS(E-2), 힙과 만나는 다익스트라(F-1)가
뒤따른다.
"""

from collections import defaultdict


class AdjacencyMatrixGraph:
    """인접 행렬 그래프 — V×V 표 한 장에 간선을 담아 O(1)에 확인한다.

    정점을 0..V-1 번호로 두고, matrix[u][v]에 간선 유무(또는 가중치)를 적는다.
    두 정점이 이어졌는지 한 칸만 보면 되니 O(1)이지만, 간선이 없어도 V×V 칸을
    늘 차지해 공간이 O(V²)다. 정점 수에 비해 간선이 조밀할 때 어울린다.
    """

    def __init__(self, num_vertices):
        self.n = num_vertices
        # V×V 표를 0으로 채운다. 0 = 간선 없음, 그 외 값 = 간선(가중치)
        self.matrix = [[0] * num_vertices for _ in range(num_vertices)]

    def add_edge(self, u, v, weight=1, directed=False):
        """u-v 간선을 놓는다. 한 칸만 채우니 O(1). 무방향이면 양쪽을 대칭으로."""
        self.matrix[u][v] = weight
        if not directed:
            self.matrix[v][u] = weight      # 무방향: u→v와 v→u가 같다(대칭)

    def has_edge(self, u, v):
        """u에서 v로 가는 간선이 있나. 표의 한 칸만 보면 되니 O(1)."""
        return self.matrix[u][v] != 0

    def neighbors(self, u):
        """u의 이웃(이어진 정점)을 번호 순으로 모은다. 한 행을 다 훑어 O(V)."""
        return [v for v in range(self.n) if self.matrix[u][v] != 0]

    def degree(self, u):
        """u의 차수(붙은 간선 수). 한 행을 세어 O(V)."""
        return sum(1 for v in range(self.n) if self.matrix[u][v] != 0)


class AdjacencyListGraph:
    """인접 리스트 그래프 — 정점마다 '이웃 목록'만 들고 있어 공간이 O(V+E).

    간선이 없는 정점 쌍은 아예 저장하지 않는다. 그래서 간선이 적은 희소
    그래프에서 인접 행렬(O(V²))보다 훨씬 알뜰하다. 이웃을 순회할 땐 그 정점의
    목록만 훑으니 차수만큼(O(degree))이라 낭비가 없다. 대신 'u-v가 이어졌나'는
    목록을 뒤져야 해 O(degree)로, 행렬의 O(1)보다 느린 게 맞바꾼 대가다.
    """

    def __init__(self, num_vertices):
        self.n = num_vertices
        self.adj = [[] for _ in range(num_vertices)]    # 정점마다 이웃 목록 하나

    def add_edge(self, u, v, directed=False):
        """u-v 간선을 놓는다. 목록 맨 뒤에 붙이니 O(1). 무방향이면 양쪽에 넣는다."""
        self.adj[u].append(v)
        if not directed:
            self.adj[v].append(u)           # 무방향: v의 목록에도 u를 넣는다

    def neighbors(self, u):
        """u의 이웃 목록을 그대로 돌려준다. 이미 모여 있어 O(1)."""
        return self.adj[u]

    def has_edge(self, u, v):
        """u에서 v로 가는 간선이 있나. 이웃 목록을 뒤져 O(degree)."""
        return v in self.adj[u]

    def degree(self, u):
        """u의 차수. 이웃 목록 길이라 O(1)."""
        return len(self.adj[u])


def build_adjacency_list(edges, directed=False):
    """간선 목록을 collections.defaultdict(list) 인접 리스트로 만든다. O(E).

    실전 코테에서 그래프는 보통 '간선 목록'([(u, v), ...])으로 주어진다. 정점
    번호를 미리 몰라도, defaultdict(list)는 처음 보는 키에 빈 목록을 자동으로
    만들어 주니 그냥 append하면 된다. 무방향이면 양쪽에 서로를 넣는다. 이게
    AdjacencyListGraph를 직접 짜는 대신 실전에서 쓰는 한 줄짜리 표준 패턴이다.
    """
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    return adj


if __name__ == "__main__":
    # 무방향 그래프(친구 관계). 0~4번 다섯 사람이 이렇게 이어져 있다.
    #   0 ─ 1          무방향 간선 6개:
    #   │ ╱ │          0-1, 0-2, 1-2, 1-3, 2-3, 3-4
    #   2 ─ 3 ─ 4
    edges = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4)]

    # ① 인접 행렬 — 간선 확인은 O(1), 대신 5×5 칸을 늘 차지한다
    mg = AdjacencyMatrixGraph(5)
    for u, v in edges:
        mg.add_edge(u, v)
    print("행렬: 1-3 이어졌나:", mg.has_edge(1, 3))     # True
    print("행렬: 0-4 이어졌나:", mg.has_edge(0, 4))     # False
    print("행렬: 1의 이웃:", mg.neighbors(1))           # [0, 2, 3]

    # ② 인접 리스트 — 이웃만 담아 공간 O(V+E), 이웃 순회가 알뜰하다
    lg = AdjacencyListGraph(5)
    for u, v in edges:
        lg.add_edge(u, v)
    print("리스트: 1의 이웃:", lg.neighbors(1))         # [0, 2, 3]
    print("리스트: 1의 차수:", lg.degree(1))            # 3

    # ③ 실전 트랙 — 간선 목록에서 defaultdict(list)로 한 번에
    adj = build_adjacency_list(edges)
    print("defaultdict: 3의 이웃:", adj[3])             # [1, 2, 4]

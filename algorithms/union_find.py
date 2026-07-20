"""분리 집합(Disjoint Set) — 유니온 파인드. (F-2)

E-2에서 "이 두 정점이 이어져 있나"는 DFS/BFS로 답했다. 한 번 훑으면 O(V+E)에
연결 요소가 전부 나오니 그걸로 충분해 보인다. 그런데 문제가 이렇게 물어오면
사정이 달라진다 — "친구 관계가 하나씩 새로 맺어지는데, 그때마다 두 사람이 같은
무리인지 답하라."

    친구 신청 (0,1)  →  0과 2는 같은 무리?  →  친구 신청 (1,2)  →  0과 2는?
                              아니오                                    예

간선이 하나 늘 때마다 그래프를 처음부터 다시 훑으면 질의 q개에 O(q(V+E))다.
방금 알아낸 무리를 버리고 매번 새로 세는 게 아깝다. 필요한 건 무리를 계속 들고
있으면서 합치고 묻는 자료구조다.

  분리 집합(Disjoint Set)
    : 겹치지 않는 여러 집합으로 원소를 나눠 갖는 구조. 지원하는 연산이 딱 둘이라
      그 이름을 따 유니온 파인드(Union-Find)라고도 부른다.
        find(x)     : x가 속한 집합의 대표(루트)를 알려준다
        union(a, b) : a의 집합과 b의 집합을 하나로 합친다

발상은 "집합마다 대표 한 명을 정해 둔다"다. 같은 집합인지 묻는 건 두 원소의
대표가 같은지 보면 끝나고, 합치는 건 한쪽 대표를 다른 쪽 대표 밑에 매달면 끝난다.
원소를 통째로 옮기는 게 아니라 대표 하나만 바꾸므로 합치기가 싸다. 대표를 부모
포인터로 이어 두면 집합 하나가 트리 하나가 된다.

문제는 이 트리가 어떤 모양으로 커지느냐다. 아무 생각 없이 매달면 이렇게 된다.

    parent[0]=1, parent[1]=2, parent[2]=3, parent[3]=4

      0 → 1 → 2 → 3 → 4        find(0)은 부모를 4번 밟아야 대표에 닿는다

한 줄로 늘어선 막대 트리다. 원소가 n개면 find 한 번에 O(n) — 연결 리스트를 훑는
것과 다를 게 없어진다. 반대로 이렇게 눌러 두면,

      0 ← 대표
      ↑ ↑ ↑ ↑
      1 2 3 4              find(어느 것이든)은 부모를 한 번만 밟는다

find가 한 걸음에 끝난다. 그래서 이 자료구조의 전부는 "트리를 납작하게 유지하는
법"이고, 그 방법이 아래 두 가지다.

  경로 압축(path compression)
    : find로 루트까지 올라간 김에, 지나온 원소들을 전부 루트에 직접 매단다.
      한 번 훑은 길은 다음부터 한 걸음이 된다.
  union by rank / size
    : 합칠 때 낮은(작은) 트리를 높은(큰) 트리 밑에 매단다. 그래야 높이가 안 는다.
      애초에 막대 트리가 만들어지지 않게 막는 쪽이다.

아래 네 클래스가 그 단계다. 앞의 둘은 원리를 눈으로 보려고 남긴 학습용이고,
실전에서 쓰는 건 UnionFind다.

  NaiveUnionFind          최적화 없음                  최악 find O(n)
  PathCompressedUnionFind 경로 압축만                  평균적으로 O(log n)
  UnionFind               경로 압축 + union by rank    사실상 O(α(n)) ≈ 상수
  UnionFindBySize         경로 압축 + union by size    위와 같고 집합 크기를 덤으로

α(n)은 역아커만 함수인데, n이 우주의 원자 수쯤 되어도 5를 넘지 않는다. 그래서
"사실상 상수"라고 말한다.

두 트랙 이야기를 하자면 이 자료구조는 대조할 내장이 없다. 힙은 heapq, 정렬 위치는
bisect가 표준 라이브러리에 있지만 파이썬 표준 라이브러리에 분리 집합은 없다.
그래서 여기선 직접 구현이 곧 실전이다 — 코딩테스트에서 유니온 파인드가 필요하면
아래 20줄을 손으로 적는 게 표준 풀이다.

(교안에는 이 모듈의 pytest 코드가 아니라, 아래 구현의 발췌와 입력→출력 예시만
인용한다.)
"""


class NaiveUnionFind:
    """최적화를 하나도 안 얹은 원형. find 최악 O(n)·union 최악 O(n)·공간 O(n).

    두 연산의 뼈대만 담았다.
      find(x)     : 부모를 계속 따라 올라가 자기 자신이 부모인 원소(루트)를 찾는다
      union(a, b) : a의 루트를 b의 루트 밑에 그냥 매단다

    union이 "그냥 매단다"는 게 이 버전의 약점이다. 어느 쪽이 높은지 안 보고 붙이니
    union(0,1), union(1,2), union(2,3) … 순으로 부르면 부모 포인터가 한 줄로 이어져
    높이 n-1짜리 막대 트리가 된다. 그 뒤로는 find 한 번에 n-1걸음이다.

    실제로 원소 1,000개를 그 순서로 합치면 트리 높이가 999가 되고 find(0)은 매번
    999걸음을 밟는다(코드베이스 실측). 최적화 두 가지는 바로 이 숫자를 없애려고
    붙인다.

    steps는 학습용 계측기다. find가 부모 포인터를 몇 번 밟았는지 누적해서, 최적화
    전후를 '느려 보인다'가 아니라 숫자로 비교할 수 있게 한다.

    시간 find O(n)·union O(n)(= find 두 번)·최선 O(1). 공간 O(n): 부모 배열.
    """

    def __init__(self, n):
        self.parent = list(range(n))    # 처음엔 저마다 자기 자신이 대표 = 집합 n개
        self.count = n                  # 현재 집합 개수(연결 요소 개수)
        self.steps = 0                  # 학습용 — find가 밟은 부모 포인터 수 누적

    def find(self, x):
        """x가 속한 집합의 대표를 찾는다. 최악 O(n)(트리 높이만큼).

        재귀 대신 반복문으로 올라간다. 원소가 수십만 개인 코딩테스트에서 재귀로
        짜면 막대 트리를 만났을 때 호출 깊이 제한에 걸리기 때문이다.
        """
        while self.parent[x] != x:      # 자기 자신이 부모인 원소가 대표다
            x = self.parent[x]
            self.steps += 1
        return x

    def union(self, a, b):
        """a의 집합과 b의 집합을 합친다. 이미 같은 집합이면 False. 최악 O(n).

        반환값이 그냥 안내문이 아니다. False는 "이 둘은 원래 이어져 있었다"는
        뜻이라, 무방향 그래프에서 간선 하나가 사이클을 닫았다는 신호가 된다.
        아래 has_cycle이 이 신호만으로 사이클을 잡아낸다.
        """
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False                # 이미 한 집합 — 합칠 게 없다
        self.parent[root_a] = root_b    # 높이를 안 보고 그냥 매단다 = 막대 트리의 씨앗
        self.count -= 1
        return True

    def connected(self, a, b):
        """두 원소가 같은 집합인가. find 두 번이므로 find와 같은 복잡도."""
        return self.find(a) == self.find(b)


class PathCompressedUnionFind(NaiveUnionFind):
    """경로 압축만 얹은 버전. find는 사실상 평균 O(log n)·공간 O(n).

    union은 위와 똑같이 두고 find만 바꾼다. 어차피 루트까지 올라갔으니, 올라가며
    지나친 원소들을 전부 루트에 직접 매달아 두는 것이다. 길을 한 번 훑을 때마다
    그 길이 사라진다.

        압축 전                     find(0) 호출 후
          0 → 1 → 2 → 3 → 4         0 → 4,  1 → 4,  2 → 4,  3 → 4

    비용을 미리 치르는 구조라 첫 호출은 이득이 없다. 원소 1,000개짜리 막대 트리에서
    첫 find(0)은 최적화 없는 버전과 똑같이 999걸음이고, 두 번째 호출부터 1걸음이
    된다. find(0)을 열 번 부르면 9,990걸음 대 1,008걸음이다(코드베이스 실측).

    다만 이것만으로는 union이 여전히 막대 트리를 만든다 — 압축은 이미 만들어진
    긴 길을 사후에 없앨 뿐이다. 만들어지는 것 자체를 막는 건 아래 union by rank다.
    """

    def find(self, x):
        """대표를 찾고, 지나온 원소를 전부 대표 밑으로 옮긴다. 분할 상환 O(log n)."""
        root = x
        while self.parent[root] != root:        # ① 먼저 루트를 찾고
            root = self.parent[root]
            self.steps += 1
        while self.parent[x] != root:           # ② 지나온 길을 루트에 직접 매단다
            self.parent[x], x = root, self.parent[x]
        return root


class UnionFind:
    """경로 압축 + union by rank. 두 연산 모두 사실상 O(α(n)) ≈ 상수·공간 O(n).

    실전에서 쓰는 버전이다. 코딩테스트에서 유니온 파인드가 필요하면 이 클래스를
    그대로 적는다.

    union by rank는 "낮은 트리를 높은 트리 밑에 매단다"는 규칙이다. rank는 그
    트리의 높이 상한을 대충 적어 둔 값으로, 높이가 다른 둘을 합치면 높은 쪽이
    그대로 루트가 되니 높이가 안 늘고, 높이가 같은 둘을 합칠 때만 1 올라간다.
    높이가 1 오르려면 같은 높이의 트리 둘이 필요하니 원소 수가 배로 뛰어야 하고,
    그래서 높이는 log₂ n을 넘지 못한다.

    실측하면 이렇다. NaiveUnionFind가 높이 999짜리 막대 트리를 만들던 바로 그
    순서(union(i, i+1)를 1,000번)를 그대로 먹여도 이 버전의 트리 높이는 1이다.
    rank를 최대로 밀어 올리는 순서(같은 높이끼리만 짝지어 합치기)로 원소 1,024개를
    몰아붙여도 높이는 10 = log₂1024이다(코드베이스 실측).

    여기에 경로 압축까지 겹치면 find 한 번의 분할 상환 비용이 O(α(n))으로 떨어진다.
    α는 역아커만 함수라 현실의 어떤 n에서도 5 이하다 — 사실상 상수로 봐도 된다.

    1초 1억 연산 잣대로는 사실상 제한이 없다. 간선 수십만~100만 개를 훑으며 매번
    union/find를 불러도 넉넉하다.
    """

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n             # 트리 높이의 상한. 처음엔 전부 0
        self.count = n
        self.steps = 0                  # 학습용 계측기

    def find(self, x):
        """대표를 찾고 지나온 길을 압축한다. 분할 상환 O(α(n))."""
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
            self.steps += 1
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """낮은 트리를 높은 트리 밑에 매단다. 이미 같은 집합이면 False. O(α(n))."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a         # root_a가 늘 높은(같은) 쪽이 되게
        self.parent[root_b] = root_a                # 낮은 쪽을 높은 쪽 밑으로
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1                  # 높이가 같을 때만 1 올라간다
        self.count -= 1
        return True

    def connected(self, a, b):
        """두 원소가 같은 집합인가. O(α(n))."""
        return self.find(a) == self.find(b)


class UnionFindBySize(UnionFind):
    """경로 압축 + union by size. 복잡도는 UnionFind와 같고, 집합 크기를 덤으로 준다.

    find는 UnionFind와 완전히 같아서 물려받고 union만 바꾼다. 기준을 '높이(rank)'
    대신 '원소 개수(size)'로 두고, 작은 트리를 큰 트리 밑에 매단다. 큰 쪽에 붙이면
    자리를 옮기는 원소가 적은 쪽뿐이라는 논리도 같아서, 높이는 마찬가지로 log₂ n에
    묶인다. 성능은 사실상 구분이 안 된다.

    갈라 쓰는 기준은 성능이 아니라 "집합 크기가 답에 필요한가"다. size는 합칠 때
    더해 두면 언제든 O(α(n))에 꺼내 쓸 수 있는데, rank는 압축 때문에 실제 높이와
    어긋나는 근삿값이라 그런 용도로 못 쓴다. "가장 큰 무리의 인원", "친구 네트워크
    크기" 처럼 크기를 묻는 문제라면 이쪽을 고른다.
    """

    def __init__(self, n):
        super().__init__(n)
        self.size = [1] * n             # 각 집합의 원소 개수. 처음엔 전부 혼자

    def union(self, a, b):
        """작은 트리를 큰 트리 밑에 매단다. 이미 같은 집합이면 False. O(α(n))."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a         # root_a가 늘 큰 쪽이 되게
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]      # 흡수한 만큼 크기를 더한다
        self.count -= 1
        return True

    def size_of(self, x):
        """x가 속한 집합의 원소 개수. O(α(n)).

        크기는 대표에만 정확하게 적혀 있으므로 find로 대표를 찾아 꺼낸다.
        """
        return self.size[self.find(x)]


def has_cycle(num_vertices, edges):
    """무방향 그래프에 사이클이 있나. O(E·α(V)) 시간·O(V) 공간.

    간선을 하나씩 집어 양 끝을 union해 보는 게 전부다. union이 False를 돌려주면
    그 두 정점은 이 간선 없이도 이미 이어져 있었다는 뜻이고, 그러면 기존 길과 이
    간선이 고리를 이룬다 — 사이클이다.

        (0,1) 합침  (1,2) 합침  (2,0) → 0과 2는 이미 한 집합 → 사이클

    E-2의 DFS로도 사이클은 잡을 수 있다. 유니온 파인드 쪽이 나은 자리는 간선이
    하나씩 도착하는 상황이다 — 간선이 올 때마다 그래프 전체를 다시 훑을 필요 없이
    union 한 번으로 판정이 끝난다.

    이 판정이 다음 시간 크루스칼의 심장이기도 하다. 가중치가 작은 간선부터 집으면서
    "사이클을 닫지 않는 간선만" 채택하면 그게 최소 신장 트리가 된다.

    edges는 [(u, v), ...] 무방향 간선 목록이다. 자기 자신으로 가는 간선 (u, u)와
    같은 간선이 두 번 들어오는 경우도 고리로 보고 True를 돌려준다.

    시간 O(E·α(V)): 간선마다 union 한 번. 공간 O(V): 부모·rank 배열.
    """
    uf = UnionFind(num_vertices)
    for u, v in edges:
        if not uf.union(u, v):          # 합칠 게 없다 = 이미 이어져 있었다 = 사이클
            return True
    return False


def tree_height(uf):
    """유니온 파인드 내부 트리의 최대 높이. O(n·h) 시간·O(1) 공간.

    최적화의 효과를 눈이 아니라 숫자로 확인하려고 둔 학습용 계측 도구다. 실전
    풀이에는 필요 없다. find를 쓰지 않고 부모 포인터를 직접 따라가는데, find를
    부르면 경로 압축이 일어나 재려던 높이가 재는 도중에 바뀌기 때문이다.
    """
    highest = 0
    for x in range(len(uf.parent)):
        depth = 0
        node = x
        while uf.parent[node] != node:
            node = uf.parent[node]
            depth += 1
        highest = max(highest, depth)
    return highest


if __name__ == "__main__":
    # 원소 5개를 세 무리로 나눠 본다: {0,1,2} {3,4} 는 아직 따로
    uf = UnionFind(5)
    print("처음 집합 개수:      ", uf.count)                  # 5
    print("0-1 합치기:          ", uf.union(0, 1))            # True
    print("1-2 합치기:          ", uf.union(1, 2))            # True
    print("0과 2는 같은 무리?:  ", uf.connected(0, 2))        # True (직접 합친 적 없다)
    print("0과 3은 같은 무리?:  ", uf.connected(0, 3))        # False
    print("0-2 다시 합치기:     ", uf.union(0, 2))            # False (이미 한 집합)
    print("남은 집합 개수:      ", uf.count)                  # 3 = {0,1,2} {3} {4}

    # 집합 크기를 묻는 문제라면 size 버전
    sized = UnionFindBySize(5)
    sized.union(0, 1)
    sized.union(1, 2)
    print("0이 속한 무리 크기:  ", sized.size_of(0))          # 3
    print("4가 속한 무리 크기:  ", sized.size_of(4))          # 1

    # 최적화 전후를 숫자로 — 원소 1,000개를 한 줄로 이어 붙인 최악의 트리
    N = 1000
    naive = NaiveUnionFind(N)
    compressed = PathCompressedUnionFind(N)
    ranked = UnionFind(N)
    for uf_ in (naive, compressed, ranked):
        for i in range(N - 1):
            uf_.union(i, i + 1)

    print("\n[트리 높이] 최적화 없음:", tree_height(naive))       # 999 — 한 줄 막대
    print("[트리 높이] 경로 압축만:", tree_height(compressed))    # 999 — 아직 그대로
    print("[트리 높이] union by rank:", tree_height(ranked))     # 1   — 애초에 안 늘어남

    naive.steps = compressed.steps = 0
    naive.find(0)
    compressed.find(0)
    print("[find(0) 1회] 최적화 없음:", naive.steps, "걸음")       # 999
    print("[find(0) 1회] 경로 압축:  ", compressed.steps, "걸음")  # 999 (첫 호출은 같다)
    print("[압축 후 높이]           ", tree_height(compressed))   # 1

    naive.steps = compressed.steps = 0
    naive.find(0)
    compressed.find(0)
    print("[find(0) 2회째] 최적화 없음:", naive.steps, "걸음")     # 999 (매번 처음부터)
    print("[find(0) 2회째] 경로 압축:  ", compressed.steps, "걸음")  # 1

    # 사이클 검사 — 삼각형에는 있고, 트리에는 없다
    print("\n삼각형 (0,1)(1,2)(2,0):", has_cycle(3, [(0, 1), (1, 2), (2, 0)]))   # True
    print("트리   (0,1)(0,2)(1,3):", has_cycle(4, [(0, 1), (0, 2), (1, 3)]))    # False

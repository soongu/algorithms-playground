"""F-2 유니온 파인드 구현이 입력→출력으로 정확한지 못박는다.

세 단계(최적화 없음 → 경로 압축 → 경로 압축 + union by rank)가 모두 같은 답을
내는지 교차 검증하고, 최적화의 효과를 '느려 보인다'가 아니라 실제로 밟은 부모
포인터 수와 트리 높이로 재서 확인한다. 특히 최적화 없는 버전이 정말로 한 줄짜리
막대 트리를 만드는지(높이 == n-1)를 먼저 못박은 뒤에 걸음 수를 센다 — 체인이
만들어지지도 않았는데 '느리다'고 적으면 측정 자체가 거짓이 된다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.union_find import (
    NaiveUnionFind,
    PathCompressedUnionFind,
    UnionFind,
    UnionFindBySize,
    has_cycle,
    tree_height,
)

CHAIN_N = 1000          # 체인 실측에 쓰는 원소 수. 최악 find 는 999 걸음이 된다.


def _build_chain(uf, n):
    """union(i, i+1) 을 순서대로 호출해 한 줄짜리 막대 트리를 만든다.

    최적화가 없으면 union(i, i+1) 은 '지금까지 만든 트리의 루트 i' 를 '새 원소
    i+1' 밑에 매단다. 그래서 0 → 1 → 2 → ... → n-1 로 부모 포인터가 한 줄로
    이어지고, 가장 깊은 원소는 0 이 된다.
    """
    for i in range(n - 1):
        uf.union(i, i + 1)


def _merge_pairwise(uf, n):
    """같은 높이의 두 트리를 계속 짝지어 합친다 — union by rank 의 최악 시나리오."""
    step = 1
    while step < n:
        for i in range(0, n - step, 2 * step):
            uf.union(i, i + step)
        step *= 2


# ── 기본 동작: 세 버전 모두 같은 계약을 지킨다 ──────────────────
def test_starts_all_separate():
    for cls in (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize):
        uf = cls(5)
        assert uf.count == 5
        assert not uf.connected(0, 1)
        assert not uf.connected(3, 4)


def test_find_is_its_own_root_initially():
    for cls in (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize):
        uf = cls(5)
        assert [uf.find(x) for x in range(5)] == [0, 1, 2, 3, 4]


def test_union_connects_two():
    for cls in (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize):
        uf = cls(5)
        assert uf.union(0, 1) is True
        assert uf.connected(0, 1)
        assert uf.find(0) == uf.find(1)
        assert not uf.connected(0, 2)


def test_connected_is_transitive():
    for cls in (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize):
        uf = cls(5)
        uf.union(0, 1)
        uf.union(1, 2)
        assert uf.connected(0, 2)       # 직접 합친 적 없어도 같은 무리


def test_connected_with_itself():
    for cls in (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize):
        assert cls(5).connected(2, 2)


def test_union_returns_false_when_already_connected():
    for cls in (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize):
        uf = cls(5)
        assert uf.union(0, 1) is True
        assert uf.union(1, 0) is False  # 이미 한 집합이라 합칠 게 없다
        assert uf.union(0, 0) is False


def test_count_drops_on_each_successful_union():
    for cls in (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize):
        uf = cls(5)
        uf.union(0, 1)
        assert uf.count == 4
        uf.union(2, 3)
        assert uf.count == 3
        uf.union(0, 1)                  # 실패한 union 은 개수를 건드리지 않는다
        assert uf.count == 3


def test_every_version_agrees_on_connectivity():
    # 같은 간선을 같은 순서로 먹였을 때 네 버전의 연결 관계가 완전히 같아야 한다.
    edges = [(0, 1), (2, 3), (1, 2), (5, 6), (7, 7), (4, 4), (6, 5)]
    ufs = [cls(8) for cls in
           (NaiveUnionFind, PathCompressedUnionFind, UnionFind, UnionFindBySize)]
    for a, b in edges:
        for uf in ufs:
            uf.union(a, b)
    for a in range(8):
        for b in range(8):
            answers = {uf.connected(a, b) for uf in ufs}
            assert len(answers) == 1
    assert len({uf.count for uf in ufs}) == 1


# ── Step 1: 최적화 없는 버전은 정말로 막대 트리를 만든다 ─────────
def test_naive_union_builds_a_real_chain():
    # '느릴 것 같다' 가 아니라 실제로 높이가 n-1 인 한 줄 트리인지 먼저 못박는다.
    uf = NaiveUnionFind(CHAIN_N)
    _build_chain(uf, CHAIN_N)
    assert tree_height(uf) == CHAIN_N - 1       # 999
    assert uf.count == 1                        # 전부 한 집합


def test_tree_height_of_fresh_uf_is_zero():
    assert tree_height(NaiveUnionFind(10)) == 0


def test_naive_find_walks_the_whole_chain_every_call():
    uf = NaiveUnionFind(CHAIN_N)
    _build_chain(uf, CHAIN_N)
    for _ in range(3):                          # 몇 번을 불러도 매번 처음부터 올라간다
        uf.steps = 0
        assert uf.find(0) == CHAIN_N - 1
        assert uf.steps == CHAIN_N - 1          # 999 걸음


# ── Step 2: 경로 압축 ────────────────────────────────────────
def test_path_compression_flattens_the_chain():
    uf = PathCompressedUnionFind(CHAIN_N)
    _build_chain(uf, CHAIN_N)
    assert tree_height(uf) == CHAIN_N - 1       # 만들어질 때는 똑같이 막대 트리

    uf.steps = 0
    assert uf.find(0) == CHAIN_N - 1
    assert uf.steps == CHAIN_N - 1              # 첫 호출은 999 걸음으로 똑같다

    assert tree_height(uf) == 1                 # 지나온 길이 전부 루트에 직접 붙었다

    uf.steps = 0
    assert uf.find(0) == CHAIN_N - 1
    assert uf.steps == 1                        # 두 번째부터는 한 걸음


def test_path_compression_total_steps_far_below_naive():
    naive = NaiveUnionFind(CHAIN_N)
    fast = PathCompressedUnionFind(CHAIN_N)
    _build_chain(naive, CHAIN_N)
    _build_chain(fast, CHAIN_N)

    naive.steps = fast.steps = 0
    for _ in range(10):
        naive.find(0)
        fast.find(0)
    assert naive.steps == 9990                  # 999 × 10
    assert fast.steps == 1008                   # 999(첫 호출) + 1 × 9


def test_path_compression_points_every_visited_node_at_the_root():
    uf = PathCompressedUnionFind(10)
    _build_chain(uf, 10)
    root = uf.find(0)
    assert all(uf.parent[x] == root for x in range(9))


# ── Step 3: union by rank / size ─────────────────────────────
def test_union_by_rank_never_builds_the_chain():
    # 최적화 없는 버전이 높이 999 를 만들던 바로 그 순서인데 높이가 1 로 눌린다.
    uf = UnionFind(CHAIN_N)
    _build_chain(uf, CHAIN_N)
    assert tree_height(uf) == 1
    assert uf.count == 1


def test_union_by_size_never_builds_the_chain():
    uf = UnionFindBySize(CHAIN_N)
    _build_chain(uf, CHAIN_N)
    assert tree_height(uf) == 1


def test_union_by_rank_worst_case_height_is_log_n():
    # rank 를 최대로 밀어 올리는 순서(같은 높이끼리만 합치기)로도 높이가 log2(1024)=10.
    n = 1024
    uf = UnionFind(n)
    _merge_pairwise(uf, n)
    assert uf.count == 1
    assert tree_height(uf) == 10
    assert max(uf.rank) == 10           # rank 는 높이의 상한이다


def test_naive_worst_case_height_is_linear_not_log():
    # 같은 짝짓기 순서에서는 최적화 없는 버전도 10 이다. 최적화 없는 버전의 문제는
    # '평균' 이 아니라 '한 줄로 늘어서는 순서를 막지 못한다' 는 것이다.
    n = 1024
    balanced = NaiveUnionFind(n)
    _merge_pairwise(balanced, n)
    assert tree_height(balanced) == 10

    chained = NaiveUnionFind(n)
    _build_chain(chained, n)
    assert tree_height(chained) == n - 1        # 1023


def test_size_version_tracks_component_size():
    uf = UnionFindBySize(6)
    assert uf.size_of(0) == 1
    uf.union(0, 1)
    uf.union(2, 3)
    assert uf.size_of(0) == 2
    assert uf.size_of(3) == 2
    uf.union(1, 2)
    assert uf.size_of(0) == 4                   # 어느 원소로 물어도 같은 답
    assert uf.size_of(3) == 4
    assert uf.size_of(5) == 1


def test_size_version_total_size_is_preserved():
    uf = UnionFindBySize(6)
    for a, b in [(0, 1), (1, 2), (3, 4)]:
        uf.union(a, b)
    roots = {uf.find(x) for x in range(6)}
    assert sum(uf.size_of(r) for r in roots) == 6


# ── 사이클 검사(크루스칼의 핵심) ──────────────────────────────
def test_has_cycle_true_on_triangle():
    #  0 --- 1
    #   \   /
    #     2        간선 3개로 삼각형 — 사이클이 있다
    assert has_cycle(3, [(0, 1), (1, 2), (2, 0)]) is True


def test_has_cycle_false_on_tree():
    #  0 --- 1 --- 3
    #  |
    #  2             정점 4개 간선 3개짜리 트리 — 사이클이 없다
    assert has_cycle(4, [(0, 1), (0, 2), (1, 3)]) is False


def test_has_cycle_false_on_forest():
    # 두 덩어리로 갈라진 숲도 사이클은 없다
    assert has_cycle(6, [(0, 1), (1, 2), (3, 4)]) is False


def test_has_cycle_true_when_forest_gets_one_extra_edge():
    edges = [(0, 1), (1, 2), (3, 4)]
    assert has_cycle(6, edges) is False
    assert has_cycle(6, edges + [(2, 0)]) is True   # 0-1-2 가 닫혔다


def test_has_cycle_on_self_loop():
    assert has_cycle(3, [(1, 1)]) is True


def test_has_cycle_on_duplicate_edge():
    # 같은 간선이 두 번 들어오면 두 정점 사이에 길이 둘 — 사이클로 본다
    assert has_cycle(3, [(0, 1), (0, 1)]) is True


def test_has_cycle_with_no_edges():
    assert has_cycle(5, []) is False


def test_has_cycle_stops_at_the_first_closing_edge():
    # 사이클을 닫는 간선이 앞에 있으면 뒤를 더 보지 않고 True
    assert has_cycle(4, [(0, 1), (1, 0), (2, 3)]) is True

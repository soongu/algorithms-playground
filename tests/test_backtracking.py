"""E-1 재귀·완전탐색·백트래킹 구현이 입력→출력으로 정확한지 못박는다.

재귀(종료 조건·자기 호출)·재귀 vs 반복·완전탐색(2ⁿ 부분집합)·순열/조합
(직접 구현 vs itertools)·백트래킹(가지치기: 부분집합 합·N-Queen)을 경계까지
기계로 보증한다. (교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from itertools import permutations as it_permutations
from itertools import combinations as it_combinations

from algorithms.backtracking import (
    factorial,
    factorial_iter,
    all_subsets,
    permutations,
    combinations,
    subset_sum,
    solve_n_queens,
)


# ── 재귀의 두 기둥: 종료 조건 + 자기 호출 (factorial) ────────────
def test_factorial():
    assert factorial(0) == 1        # 종료 조건: 0! = 1
    assert factorial(1) == 1
    assert factorial(4) == 24       # 4 * 3 * 2 * 1
    assert factorial(5) == 120


def test_factorial_iter_matches_recursive():
    # 재귀와 반복은 같은 값을 낸다 — 뼈대만 다르다.
    for n in range(0, 11):
        assert factorial_iter(n) == factorial(n)


# ── 완전탐색: 2ⁿ개 부분집합 전부 만들기 (all_subsets) ────────────
def test_all_subsets_count_is_two_to_n():
    assert all_subsets([]) == [[]]                 # 공집합 하나(2^0 = 1)
    assert len(all_subsets([1])) == 2
    assert len(all_subsets([1, 2, 3])) == 8        # 2^3
    assert len(all_subsets([1, 2, 3, 4])) == 16    # 2^4


def test_all_subsets_contains_all():
    # 순서와 무관하게 2^n개 부분집합 전체가 나온다.
    result = all_subsets([1, 2, 3])
    as_sorted = sorted(sorted(s) for s in result)
    expected = sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]])
    assert as_sorted == expected


# ── 순열: 순서가 있는 나열 (직접 구현 == itertools) ──────────────
def test_permutations_full():
    # 전체 순열(길이 n) — itertools.permutations와 순서까지 일치
    assert [tuple(p) for p in permutations([1, 2, 3])] == list(it_permutations([1, 2, 3]))
    assert len(permutations([1, 2, 3, 4])) == 24   # 4!


def test_permutations_r():
    # 길이 r 순열(N과 M 유형) — n개에서 r개를 순서 있게
    assert [tuple(p) for p in permutations([1, 2, 3], 2)] == list(it_permutations([1, 2, 3], 2))
    assert len(permutations([1, 2, 3, 4], 2)) == 12   # 4P2


# ── 조합: 순서가 없는 선택 (직접 구현 == itertools) ─────────────
def test_combinations():
    assert [tuple(c) for c in combinations([1, 2, 3, 4], 2)] == list(it_combinations([1, 2, 3, 4], 2))
    assert len(combinations([1, 2, 3, 4], 2)) == 6    # 4C2
    assert combinations([1, 2, 3], 3) == [[1, 2, 3]]  # nCn = 1
    assert combinations([1, 2, 3], 0) == [[]]         # nC0 = 1(공집합)


# ── 백트래킹 ①: 부분집합 합 존재 여부 (가지치기) ────────────────
def test_subset_sum_found():
    assert subset_sum([3, 34, 4, 12, 5, 2], 9) is True      # 4 + 5
    assert subset_sum([1, 2, 3], 0) is True                 # 공집합 합 0
    assert subset_sum([2, 4, 6], 6) is True                 # 6 또는 2+4
    assert subset_sum([1, 5, 11, 5], 11) is True


def test_subset_sum_not_found():
    assert subset_sum([3, 34, 4, 12, 5, 2], 30) is False
    assert subset_sum([2, 4, 6], 5) is False                # 홀수 못 만듦
    assert subset_sum([], 7) is False
    assert subset_sum([], 0) is True                        # 공집합 합 0


# ── 백트래킹 ②: N-Queen (열·대각선 가지치기) ───────────────────
def test_n_queens_counts():
    assert solve_n_queens(1) == [[0]]      # 1×1은 해 하나
    assert solve_n_queens(2) == []         # 해 없음
    assert solve_n_queens(3) == []         # 해 없음
    assert len(solve_n_queens(4)) == 2     # 유명한 4-Queen 두 해
    assert len(solve_n_queens(6)) == 4
    assert len(solve_n_queens(8)) == 92    # 8-Queen 92해


def test_n_queens_solution_valid():
    # 반환된 해가 실제로 서로 공격하지 않는지 검증
    for sol in solve_n_queens(6):
        n = len(sol)
        for r1 in range(n):
            for r2 in range(r1 + 1, n):
                assert sol[r1] != sol[r2]                        # 같은 열 금지
                assert abs(r1 - r2) != abs(sol[r1] - sol[r2])    # 대각선 금지

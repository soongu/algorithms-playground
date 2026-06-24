"""A-1 복잡도 데모의 카운팅·어림 함수가 빅오 공식과 정확히 맞는지 못박는다.

측정 데모(uv run python)는 '눈으로 보는' 용도이고, 이 테스트는 각 함수가
이론값과 일치함을 기계로 보증한다. (교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import math

from complexity.growth_demo import has_duplicate_pairs, has_duplicate_seen
from complexity.big_o_shapes import (
    constant,
    logarithmic,
    linear,
    linearithmic,
    quadratic,
    exponential,
    factorial,
)
from complexity.search_cases import linear_search, average_comparisons
from complexity.space_demo import reverse_in_place, reverse_copy
from complexity.tle_estimator import (
    estimate_ops,
    fits_in_time,
    feasible_complexities,
    max_n,
)


# ── growth_demo: 연산 횟수가 빅오 공식과 정확히 일치 ────────────────────────────
def test_pairs_is_quadratic_count():
    # 중복 없는 입력은 모든 쌍 n*(n-1)/2 번을 끝까지 비교한다 → O(n^2)
    for n in [0, 1, 5, 50]:
        found, ops = has_duplicate_pairs(list(range(n)))
        assert found is False
        assert ops == n * (n - 1) // 2


def test_seen_is_linear_count():
    for n in [0, 1, 5, 50]:
        found, ops = has_duplicate_seen(list(range(n)))
        assert found is False
        assert ops == n


def test_pairs_finds_duplicate_early():
    found, ops = has_duplicate_pairs([7, 7, 1, 2])
    assert found is True
    assert ops == 1                  # 첫 쌍 (0,1)에서 바로 발견


# ── big_o_shapes: 코드 모양이 내는 연산 수 = 계급 공식 ──────────────────────────
def test_constant_does_not_grow():
    assert constant(1) == 1
    assert constant(10_000) == 1


def test_linear_counts_n():
    assert linear(0) == 0
    assert linear(1234) == 1234


def test_quadratic_counts_n_squared():
    assert quadratic(30) == 900


def test_logarithmic_halving():
    assert logarithmic(8) == 3       # 8 → 4 → 2 → 1
    assert logarithmic(1024) == 10


def test_linearithmic_n_times_logn():
    assert linearithmic(8) == 8 * 3  # n번을 log2(8)=3 단계


def test_exponential_is_full_binary_tree():
    # branch(n)은 깊이 n 꽉 찬 이진트리 → 노드 수 2^(n+1)-1
    assert exponential(3) == 2 ** 4 - 1


def test_factorial_counts_permutations():
    assert factorial(4) == math.factorial(4)


# ── search_cases: 최선·최악·평균 ──────────────────────────────────────────────
def test_search_best_and_worst():
    nums = list(range(100))
    assert linear_search(nums, 0) == (0, 1)         # 최선 O(1)
    assert linear_search(nums, 99) == (99, 100)     # 최악 O(n)
    assert linear_search(nums, -1) == (-1, 100)     # 없음 → 끝까지 O(n)


def test_search_average_is_half():
    assert average_comparisons(100) == (100 + 1) / 2   # 평균 (n+1)/2 → O(n)


# ── space_demo: 시간은 같아도 추가 공간이 다르다 ──────────────────────────────
def test_reverse_in_place_reuses_same_object():
    data = [1, 2, 3, 4, 5]
    out = reverse_in_place(data)
    assert out is data               # 새 배열을 안 만든다 (추가 O(1))
    assert out == [5, 4, 3, 2, 1]


def test_reverse_copy_allocates_new_object():
    data = [1, 2, 3, 4, 5]
    out = reverse_copy(data)
    assert out is not data           # 크기 n짜리 새 배열 (추가 O(n))
    assert out == [5, 4, 3, 2, 1]
    assert data == [1, 2, 3, 4, 5]   # 원본은 그대로


# ── tle_estimator: '1초 1억 연산' 잣대 ────────────────────────────────────────
def test_estimate_ops():
    assert estimate_ops("O(n)", 1000) == 1000
    assert estimate_ops("O(n^2)", 1000) == 1_000_000


def test_fits_in_time_quadratic_boundary():
    assert fits_in_time("O(n^2)", 10_000) is True       # 10^8 == 한도
    assert fits_in_time("O(n^2)", 100_000) is False     # 10^10 > 한도


def test_feasible_at_100k_drops_quadratic():
    feasible = feasible_complexities(100_000)
    assert "O(n log n)" in feasible
    assert "O(n^2)" not in feasible


def test_max_n_matches_reference_table():
    assert max_n("O(n^2)") == 10_000
    assert max_n("O(2^n)") == 26
    assert max_n("O(n!)") == 11
    assert max_n("O(1)") is None     # 사실상 무제한

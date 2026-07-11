"""C-2 힙·우선순위 큐 과제 풀이가 입력→출력으로 정확한지 못박는다.

(교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""

import pytest

from structures.exercises_c2 import spicier, kth_largest, MedianFinder


# ── [기초] 더 맵게: 최소 힙으로 두 개씩 섞어 모두 K 이상으로 ──────────────────
def test_spicier_basic():
    assert spicier([1, 2, 3, 9, 10, 12], 7) == 2


def test_spicier_already_ok():
    assert spicier([10, 20, 30], 5) == 0            # 이미 다 K 이상 → 0회


def test_spicier_impossible():
    # 다 섞어도 K에 못 미치면 -1
    assert spicier([1, 2], 100) == -1


def test_spicier_single_below_k():
    assert spicier([1], 7) == -1                     # 하나뿐이라 섞을 수 없음


# ── [응용] K번째 큰 수: 크기 K 최소 힙 유지 ──────────────────────────────────
def test_kth_largest_basic():
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5   # 2번째 큰 수


def test_kth_largest_k1_is_max():
    assert kth_largest([3, 2, 1, 5, 6, 4], 1) == 6


def test_kth_largest_with_duplicates():
    assert kth_largest([3, 3, 3, 3], 2) == 3


def test_kth_largest_kn_is_min():
    nums = [7, 10, 4, 3, 20, 15]
    assert kth_largest(nums, len(nums)) == 3         # n번째 큰 수 = 최솟값


# ── [심화] 스트림 중앙값: 최대 힙 + 최소 힙 두 개 ────────────────────────────
def test_median_finder_odd_and_even():
    mf = MedianFinder()
    mf.add(1)
    assert mf.median() == 1                          # [1]
    mf.add(2)
    assert mf.median() == 1.5                        # [1, 2]
    mf.add(3)
    assert mf.median() == 2                          # [1, 2, 3]


def test_median_finder_unsorted_stream():
    mf = MedianFinder()
    for x in [5, 15, 1, 3]:
        mf.add(x)
    assert mf.median() == 4.0                         # 정렬하면 [1, 3, 5, 15] → (3+5)/2


def test_median_finder_empty_raises():
    with pytest.raises(ValueError):
        MedianFinder().median()

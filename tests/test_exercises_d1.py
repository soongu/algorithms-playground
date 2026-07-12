"""D-1 과제 풀이(kth_smallest·quick_sort_mo3·count_inversions)가 정확한지 못박는다.

교안 D1-answers 예시답안이 인용하는 코드다. 입력→출력이 맞는지 기계로 보증한다.
"""

import random

import pytest

from algorithms.exercises_d1 import (
    kth_smallest,
    quick_sort_mo3,
    partition_mo3,
    count_inversions,
)


# ── [기초] kth_smallest ──────────────────────────────────────────
def test_kth_smallest_basic():
    assert kth_smallest([5, 2, 9, 1, 6], 2) == 2      # 두 번째로 작은 값
    assert kth_smallest([5, 2, 9, 1, 6], 1) == 1      # 최솟값
    assert kth_smallest([5, 2, 9, 1, 6], 5) == 9      # 최댓값


def test_kth_smallest_with_duplicates():
    assert kth_smallest([3, 1, 3, 1, 2], 1) == 1
    assert kth_smallest([3, 1, 3, 1, 2], 3) == 2
    assert kth_smallest([3, 1, 3, 1, 2], 5) == 3


# ── [응용] quick_sort_mo3 (중앙값 피벗) ───────────────────────────
@pytest.mark.parametrize("data", [
    [],
    [1],
    [5, 2, 9, 1, 5, 6],
    list(range(50)),            # 이미 정렬 — 원래 퀵의 최악 케이스
    list(range(50, 0, -1)),     # 역순
    [7, 7, 7, 7, 7],            # 전부 같은 값
])
def test_quick_sort_mo3_sorts(data):
    assert quick_sort_mo3(data) == sorted(data)


def test_quick_sort_mo3_random():
    rng = random.Random(1)
    for _ in range(30):
        data = [rng.randint(-30, 30) for _ in range(rng.randint(0, 40))]
        assert quick_sort_mo3(data) == sorted(data)


def test_quick_sort_mo3_does_not_mutate_input():
    data = [5, 2, 9, 1]
    quick_sort_mo3(data)
    assert data == [5, 2, 9, 1]


def test_partition_mo3_uses_median_pivot():
    # 이미 정렬된 구간에서 중앙값(가운데 원소)이 피벗으로 뽑혀 균형 있게 갈린다
    a = [1, 2, 3, 4, 5]
    p = partition_mo3(a, 0, 4)
    assert a[p] == 3                        # 중앙값 3이 정렬된 제자리로
    assert all(x <= a[p] for x in a[:p])
    assert all(x > a[p] for x in a[p + 1:])


# ── [심화] count_inversions ──────────────────────────────────────
def test_count_inversions_basic():
    assert count_inversions([3, 1, 2]) == 2         # (3,1), (3,2)
    assert count_inversions([1, 2, 3]) == 0         # 이미 정렬 → 0
    assert count_inversions([3, 2, 1]) == 3         # 완전 역순 → 3개 전부


def test_count_inversions_edge():
    assert count_inversions([]) == 0
    assert count_inversions([42]) == 0
    assert count_inversions([2, 2, 2]) == 0         # 같은 값은 역순 아님(> 만 카운트)


def test_count_inversions_matches_bruteforce():
    """O(n²) 완전탐색으로 센 값과 O(n log n) 결과가 일치한다."""
    rng = random.Random(7)
    for _ in range(30):
        data = [rng.randint(0, 20) for _ in range(rng.randint(0, 30))]
        brute = sum(
            1
            for i in range(len(data))
            for j in range(i + 1, len(data))
            if data[i] > data[j]
        )
        assert count_inversions(data) == brute

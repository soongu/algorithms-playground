"""D-1 비교 기반 정렬 구현이 입력→출력으로 정확한지 못박는다.

각 정렬의 빅오·안정성은 코드 docstring에 적혀 있고, 이 테스트는 '결과가 맞는지'와
'안정 정렬은 정말 안정적인지', '원본을 건드리지 않는지'를 기계로 보증한다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import functools
import random

import pytest

from algorithms.sorting import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    merge,
    quick_sort,
    partition,
    heap_sort,
    counting_sort,
    radix_sort,
)

ALL_SORTS = [bubble_sort, selection_sort, insertion_sort,
             merge_sort, quick_sort, heap_sort]
STABLE_SORTS = [bubble_sort, insertion_sort, merge_sort]

CASES = [
    [],
    [42],
    [1, 2, 3, 4, 5],           # 이미 정렬
    [5, 4, 3, 2, 1],           # 역순
    [5, 2, 9, 1, 5, 6],        # 중복 포함
    [3, 3, 3, 3],              # 전부 같은 값
    [-2, 0, -5, 7, 3, -1],     # 음수 포함
]


@functools.total_ordering
class Rec:
    """key 로만 크기를 비교하는 레코드. tag 로 원래 순서를 추적해 안정성을 검증한다."""

    def __init__(self, key, tag):
        self.key = key
        self.tag = tag

    def __eq__(self, other):
        return self.key == other.key

    def __lt__(self, other):
        return self.key < other.key

    def __repr__(self):
        return f"Rec({self.key},{self.tag})"


@pytest.mark.parametrize("sort_fn", ALL_SORTS)
@pytest.mark.parametrize("data", CASES)
def test_sorts_match_builtin(sort_fn, data):
    """여섯 정렬 모두 파이썬 내장 sorted() 와 같은 결과를 낸다."""
    assert sort_fn(data) == sorted(data)


@pytest.mark.parametrize("sort_fn", ALL_SORTS)
def test_sorts_random_inputs(sort_fn):
    """무작위 입력 여러 개에서도 sorted() 와 일치한다."""
    rng = random.Random(42)                  # 시드 고정 → 재현 가능
    for _ in range(30):
        data = [rng.randint(-50, 50) for _ in range(rng.randint(0, 40))]
        assert sort_fn(data) == sorted(data)


@pytest.mark.parametrize("sort_fn", ALL_SORTS)
def test_input_is_not_mutated(sort_fn):
    """정렬 함수는 원본 리스트를 바꾸지 않고 새 리스트를 돌려준다."""
    data = [5, 2, 9, 1, 5, 6]
    original = data.copy()
    sort_fn(data)
    assert data == original


@pytest.mark.parametrize("sort_fn", STABLE_SORTS)
def test_stable_sorts_preserve_order(sort_fn):
    """안정 정렬(버블·삽입·병합)은 key 가 같은 원소의 원래 순서를 지킨다."""
    data = [Rec(2, "a"), Rec(1, "b"), Rec(2, "c"), Rec(1, "d"), Rec(2, "e")]
    out = sort_fn(data)
    assert [(r.key, r.tag) for r in out] == [
        (1, "b"), (1, "d"), (2, "a"), (2, "c"), (2, "e"),
    ]


def test_bubble_early_exit_on_sorted():
    """이미 정렬된 입력은 버블 정렬이 한 바퀴만 돌고 멈춰도 결과가 맞다(최선 O(n))."""
    data = list(range(20))
    assert bubble_sort(data) == data


def test_insertion_nearly_sorted():
    """거의 정렬된 입력도 삽입 정렬이 올바르게 마무리한다."""
    data = [1, 2, 4, 3, 5, 7, 6, 8]
    assert insertion_sort(data) == [1, 2, 3, 4, 5, 6, 7, 8]


def test_merge_two_sorted_lists():
    """merge() 는 정렬된 두 리스트를 정렬된 하나로 합친다."""
    assert merge([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert merge([], [2, 4]) == [2, 4]
    assert merge([1, 2], []) == [1, 2]


def test_merge_keeps_left_first_on_tie():
    """merge() 는 값이 같을 때 왼쪽을 먼저 담아 안정성을 지킨다."""
    left = [Rec(1, "L")]
    right = [Rec(1, "R")]
    out = merge(left, right)
    assert [r.tag for r in out] == ["L", "R"]


def test_partition_places_pivot():
    """partition() 뒤 피벗 왼쪽은 모두 피벗 이하, 오른쪽은 모두 피벗 초과다."""
    a = [5, 2, 9, 1, 6, 3]                   # 피벗 = 마지막 원소 3
    p = partition(a, 0, len(a) - 1)
    assert a[p] == 3
    assert all(x <= a[p] for x in a[:p])
    assert all(x > a[p] for x in a[p + 1:])


def test_quick_sort_worst_case_still_correct():
    """이미 정렬된 입력(퀵 정렬 최악 O(n²))에서도 결과는 정확하다."""
    data = list(range(50))
    assert quick_sort(data) == data


def test_heap_sort_uses_heap_property():
    """힙 정렬은 '다 넣고 하나씩 빼면 오름차순'을 그대로 보인다."""
    assert heap_sort([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]


# ── D-2: 선형 정렬 (계수·기수) ────────────────────────────────────────────────

NONNEG_CASES = [
    [],
    [0],
    [7],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [5, 2, 9, 1, 5, 6],
    [3, 3, 3, 3],
    [0, 0, 1, 0, 1],
    [170, 45, 75, 90, 802, 24, 2, 66],   # 여러 자릿수 — 기수 정렬용
]


@pytest.mark.parametrize("data", CASES)
def test_counting_sort_matches_builtin(data):
    """계수 정렬은 음수를 포함한 모든 정수 케이스에서 sorted() 와 일치한다."""
    assert counting_sort(data) == sorted(data)


def test_counting_sort_random_inputs():
    """무작위 정수 입력에서도 계수 정렬이 sorted() 와 일치한다."""
    rng = random.Random(7)
    for _ in range(30):
        data = [rng.randint(-30, 30) for _ in range(rng.randint(0, 40))]
        assert counting_sort(data) == sorted(data)


@pytest.mark.parametrize("data", NONNEG_CASES)
def test_radix_sort_matches_builtin(data):
    """기수 정렬은 음이 아닌 정수 케이스에서 sorted() 와 일치한다."""
    assert radix_sort(data) == sorted(data)


def test_radix_sort_random_nonnegative():
    """무작위 음이 아닌 정수 입력에서도 기수 정렬이 sorted() 와 일치한다."""
    rng = random.Random(11)
    for _ in range(30):
        data = [rng.randint(0, 9999) for _ in range(rng.randint(0, 50))]
        assert radix_sort(data) == sorted(data)


def test_radix_sort_rejects_negatives():
    """기수 정렬은 음수를 만나면 명확히 거부한다(이 구현의 범위 밖)."""
    with pytest.raises(ValueError):
        radix_sort([3, -1, 2])


@pytest.mark.parametrize("sort_fn", [counting_sort, radix_sort])
def test_linear_sorts_do_not_mutate(sort_fn):
    """계수·기수 정렬도 원본 리스트를 바꾸지 않고 새 리스트를 돌려준다."""
    data = [5, 2, 9, 1, 5, 6]
    original = data.copy()
    sort_fn(data)
    assert data == original

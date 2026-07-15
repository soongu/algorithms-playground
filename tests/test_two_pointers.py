"""D-4 투 포인터·슬라이딩 윈도우·누적합 구현이 입력→출력으로 정확한지 못박는다.

마주 보는 투 포인터(두 수의 합)·정렬+투 포인터(세 수의 합)·같은 방향 투 포인터
(제자리 중복 제거)·슬라이딩 윈도우(고정/가변)·누적합(prefix sum)·누적합+해시
(구간 합 K 세기)를 경계까지 정확한지 기계로 보증한다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from itertools import accumulate

from algorithms.two_pointers import (
    two_sum_sorted,
    three_sum,
    remove_duplicates,
    prefix_sum,
    range_sum,
    count_subarrays_with_sum,
)
from patterns.sliding_window import (
    max_sum_window,
    min_len_subarray,
    longest_unique,
)


# ── 마주 보는 투 포인터: 두 수의 합(정렬된 배열) ─────────────────
def test_two_sum_sorted_found():
    assert two_sum_sorted([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_sorted([1, 2, 3, 4, 6], 6) == (1, 3)     # 2 + 4
    assert two_sum_sorted([1, 2, 3, 4, 4], 8) == (3, 4)     # 4 + 4
    assert two_sum_sorted([-3, -1, 0, 2, 5], 2) == (0, 4)   # -3 + 5


def test_two_sum_sorted_not_found():
    assert two_sum_sorted([1, 3, 5, 7], 100) is None
    assert two_sum_sorted([1, 2], 100) is None
    assert two_sum_sorted([], 5) is None


# ── 정렬 + 투 포인터: 세 수의 합(합이 0인 유일 삼중항) ───────────
def test_three_sum_basic():
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]


def test_three_sum_dedup():
    assert three_sum([0, 0, 0, 0]) == [[0, 0, 0]]
    assert three_sum([-2, 0, 1, 1, 2]) == [[-2, 0, 2], [-2, 1, 1]]


def test_three_sum_none():
    assert three_sum([1, 2, 3]) == []
    assert three_sum([]) == []


# ── 같은 방향 투 포인터: 정렬 배열 제자리 중복 제거(slow/fast) ───
def test_remove_duplicates():
    arr = [1, 1, 2]
    assert remove_duplicates(arr) == 2
    assert arr[:2] == [1, 2]

    arr2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    assert remove_duplicates(arr2) == 5
    assert arr2[:5] == [0, 1, 2, 3, 4]


def test_remove_duplicates_edges():
    assert remove_duplicates([]) == 0
    assert remove_duplicates([7]) == 1
    arr = [1, 2, 3]
    assert remove_duplicates(arr) == 3
    assert arr[:3] == [1, 2, 3]


# ── 슬라이딩 윈도우 ① 고정 길이: 길이 k 최대 부분합 ─────────────
def test_max_sum_window():
    assert max_sum_window([1, 4, 2, 10, 2, 3, 1, 0, 20], 4) == 24
    assert max_sum_window([1, 2, 3], 2) == 5
    assert max_sum_window([5], 1) == 5
    assert max_sum_window([-1, -2, -3], 2) == -3   # 음수도 정확히


def test_max_sum_window_guard():
    assert max_sum_window([1, 2, 3], 5) == 0        # k가 길이보다 큼
    assert max_sum_window([], 1) == 0
    assert max_sum_window([1, 2, 3], 0) == 0


# ── 슬라이딩 윈도우 ② 가변 길이: 합 target 이상 최소 길이 ───────
def test_min_len_subarray():
    assert min_len_subarray([2, 3, 1, 2, 4, 3], 7) == 2    # [4, 3]
    assert min_len_subarray([1, 4, 4], 8) == 2             # [4, 4]
    assert min_len_subarray([10], 3) == 1
    assert min_len_subarray([1, 1, 1, 1], 11) == 0         # 불가능


# ── 슬라이딩 윈도우 ② 가변 길이: 중복 없는 최장 부분 문자열 ─────
def test_longest_unique():
    assert longest_unique("abcabcbb") == 3     # "abc"
    assert longest_unique("bbbbb") == 1        # "b"
    assert longest_unique("pwwkew") == 3       # "wke"
    assert longest_unique("abba") == 2         # "ab" 또는 "ba"
    assert longest_unique("") == 0


# ── 누적합(prefix sum): 구간 합을 O(1)에 ────────────────────────
def test_prefix_sum():
    assert prefix_sum([1, 2, 3, 4]) == [0, 1, 3, 6, 10]
    assert prefix_sum([]) == [0]
    assert prefix_sum([5]) == [0, 5]
    # 내장 accumulate와 뜻이 같다(앞에 0을 덧댄 형태).
    arr = [3, 1, 4, 1, 5]
    assert prefix_sum(arr) == [0] + list(accumulate(arr))


def test_range_sum():
    p = prefix_sum([1, 2, 3, 4])           # [0, 1, 3, 6, 10]
    assert range_sum(p, 1, 3) == 5          # arr[1:3] = 2 + 3
    assert range_sum(p, 0, 4) == 10         # 전체
    assert range_sum(p, 2, 2) == 0          # 빈 구간


# ── 누적합 + 해시: 구간 합이 정확히 k인 부분 배열 개수 ──────────
def test_count_subarrays_with_sum():
    assert count_subarrays_with_sum([1, 1, 1], 2) == 2
    assert count_subarrays_with_sum([1, 2, 3], 3) == 2       # [1,2], [3]
    assert count_subarrays_with_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4
    assert count_subarrays_with_sum([1, -1, 0], 0) == 3      # 음수·0 포함
    assert count_subarrays_with_sum([1, 2, 3], 100) == 0

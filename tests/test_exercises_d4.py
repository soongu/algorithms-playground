"""D-4 투 포인터·슬라이딩 윈도우·누적합 과제 풀이가 정확한지 못박는다.

[기초] is_palindrome          — 마주 보는 투 포인터로 회문 검사
[응용] subarray_sum_positive  — 가변 슬라이딩 윈도우로 합이 정확히 target인 구간
[심화] longest_equal_binary   — 0→-1 치환 후 누적합+해시로 합이 0인 최장 구간
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.exercises_d4 import (
    is_palindrome,
    subarray_sum_positive,
    longest_equal_binary,
)


# ── [기초] 회문 검사 ────────────────────────────────────────────
def test_is_palindrome():
    assert is_palindrome("level") is True
    assert is_palindrome("abba") is True
    assert is_palindrome("a") is True
    assert is_palindrome("") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("abca") is False


# ── [응용] 합이 정확히 target인 연속 구간 ───────────────────────
def test_subarray_sum_positive_found():
    assert subarray_sum_positive([1, 2, 3, 7, 5], 12) == (1, 3)   # 2+3+7
    assert subarray_sum_positive([1, 2, 3, 7, 5], 5) == (1, 2)    # 2+3
    assert subarray_sum_positive([1, 2, 3], 3) == (0, 1)          # 1+2 (가장 앞)
    assert subarray_sum_positive([5], 5) == (0, 0)


def test_subarray_sum_positive_none():
    assert subarray_sum_positive([1, 2, 3, 7, 5], 100) is None
    assert subarray_sum_positive([2, 4], 3) is None
    assert subarray_sum_positive([], 5) is None


# ── [심화] 0과 1의 개수가 같은 최장 구간 ────────────────────────
def test_longest_equal_binary():
    assert longest_equal_binary([0, 1, 0]) == 2
    assert longest_equal_binary([0, 1, 1, 0, 1, 1, 1, 0]) == 4
    assert longest_equal_binary([0, 0, 1, 1]) == 4
    assert longest_equal_binary([1, 0]) == 2


def test_longest_equal_binary_none():
    assert longest_equal_binary([1, 1, 1]) == 0
    assert longest_equal_binary([0]) == 0
    assert longest_equal_binary([]) == 0

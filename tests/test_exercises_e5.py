"""E-5 과제 풀이(격자 최소 경로 합·최장 공통 부분 문자열·최장 바이토닉 부분 수열)가
입력→출력으로 정확한지 못박는다. (교안 답안에는 이 테스트를 인용하지 않는다.)
"""

from algorithms.exercises_e5 import (
    grid_min_path_sum,
    longest_common_substring,
    longest_bitonic_subsequence,
)
from algorithms.dp import lcs_length, lis_n2


# ── [기초] 격자 최소 경로 합 ──────────────────────────────
def test_grid_min_path_sum_classic():
    # 1→3→1→1→1 = 7 (오른쪽·아래로만) (교안 발제 예시)
    assert grid_min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7


def test_grid_min_path_sum_single_cell():
    # 칸 하나면 그 값 자체
    assert grid_min_path_sum([[5]]) == 5


def test_grid_min_path_sum_single_row():
    # 첫 행뿐이면 전부 더한다(왼쪽으로만 온다)
    assert grid_min_path_sum([[1, 2, 3]]) == 6


def test_grid_min_path_sum_single_column():
    # 첫 열뿐이면 전부 더한다(위로만 온다)
    assert grid_min_path_sum([[1], [2], [3]]) == 6


def test_grid_min_path_sum_two_by_two():
    # 1→2→4 = 7 (1→3→4=8보다 작다)
    assert grid_min_path_sum([[1, 3], [2, 4]]) == 7


def test_grid_min_path_sum_uniform():
    # 2×3 모두 1이면 경로 길이는 늘 (m-1)+(n-1)+1 = 4칸
    assert grid_min_path_sum([[1, 1, 1], [1, 1, 1]]) == 4


# ── [응용] 최장 공통 부분 문자열(연속) ────────────────────
def test_longest_common_substring_babc():
    # "ABABC"·"BABCA"의 최장 공통 연속은 "BABC" 길이 4 (교안 발제 예시)
    assert longest_common_substring("ABABC", "BABCA") == 4


def test_longest_common_substring_abc():
    # "abcdef"·"zabcf"의 최장 공통 연속은 "abc" 길이 3
    assert longest_common_substring("abcdef", "zabcf") == 3


def test_longest_common_substring_none():
    # 겹치는 글자가 없으면 0
    assert longest_common_substring("xyz", "abc") == 0


def test_longest_common_substring_empty():
    # 한쪽이 빈 문자열이면 0
    assert longest_common_substring("", "abc") == 0
    assert longest_common_substring("abc", "") == 0


def test_longest_common_substring_identical():
    # 두 문자열이 같으면 전체 길이
    assert longest_common_substring("hello", "hello") == 5


def test_longest_common_substring_reset_breaks_run():
    # "abcXabc"·"abc" — 연속이 끊겨 리셋되므로 붙은 "abc" 3이 최대(6이 아니다)
    assert longest_common_substring("abcXabc", "abc") == 3


def test_longest_common_substring_at_most_lcs():
    # 부분 문자열(연속)은 부분 수열(떨어져도 됨) 길이를 넘을 수 없다 — 교차 검증
    pairs = [("ABABC", "BABCA"), ("abcdef", "zabcf"),
             ("AGGTAB", "GXTXAYB"), ("abcXabc", "abc")]
    for a, b in pairs:
        assert longest_common_substring(a, b) <= lcs_length(a, b)


# ── [심화] 최장 바이토닉 부분 수열 ────────────────────────
def test_longest_bitonic_all_bitonic():
    # [1,2,5,3,2] 전체가 증가하다 감소 = 5 (교안 발제 예시)
    assert longest_bitonic_subsequence([1, 2, 5, 3, 2]) == 5


def test_longest_bitonic_classic():
    # 정점 11에서 (1,2,10,4,2,1) 등 길이 6 (표준 예제)
    assert longest_bitonic_subsequence([1, 11, 2, 10, 4, 5, 2, 1]) == 6


def test_longest_bitonic_increasing_only():
    # 감소 구간이 없으면 그냥 LIS 길이 = 4
    assert longest_bitonic_subsequence([1, 2, 3, 4]) == 4


def test_longest_bitonic_single():
    assert longest_bitonic_subsequence([5]) == 1


def test_longest_bitonic_empty():
    assert longest_bitonic_subsequence([]) == 0


def test_longest_bitonic_decreasing_only():
    # 감소만이어도 바이토닉(한쪽만 있어도 됨) = 4
    assert longest_bitonic_subsequence([4, 3, 2, 1]) == 4


def test_longest_bitonic_at_least_lis():
    # 바이토닉은 '증가만'도 허용하니 늘 LIS 길이 이상이다 — 교차 검증
    cases = [[1, 2, 5, 3, 2], [1, 11, 2, 10, 4, 5, 2, 1], [1, 2, 3, 4], [5, 4, 3, 2, 1]]
    for arr in cases:
        assert longest_bitonic_subsequence(arr) >= lis_n2(arr)

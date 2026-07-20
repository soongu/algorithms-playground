"""자주 틀리는 함정 — '틀린 판이 실제로 틀린다'를 못박고, '고친 판이 맞는다'를 보증.

이 과목의 원칙: 반례로 싣는 입력은 반드시 실행해 정말로 오답/예외가 나는지 확인한다.
그래서 각 _wrong 함수마다 '이 입력에서 실제로 틀린다'를 단언으로 고정하고, 같은
입력에서 _fixed가 정답을 내는지 나란히 확인한다. (교안에는 이 테스트를 인용하지 않는다.)
"""

import pytest

from patterns.pitfalls import (
    binary_search_fixed,
    binary_search_wrong,
    dfs_iterative,
    dfs_recursive,
    divide_toward_zero_fixed,
    divide_toward_zero_wrong,
    estimate_recursion_depth,
    iterative_sum_to,
    make_chain_graph,
    max_gap_fixed,
    max_gap_wrong,
    max_subarray_sum_fixed,
    max_subarray_sum_wrong,
    recursion_limit,
    recursion_strategy,
    recursive_sum_to,
    second_largest_fixed,
    second_largest_wrong,
)


# ── ① 깊이 함정 ────────────────────────────────────────────────────────────
def test_recursive_sum_blows_up_on_deep_input():
    # 논리는 맞지만 깊이가 곧 n이라, 기본 한도(약 1000)에서 큰 n은 터진다.
    with pytest.raises(RecursionError):
        recursive_sum_to(10_000)


def test_iterative_sum_handles_deep_input():
    assert iterative_sum_to(10_000) == 10_000 * 10_001 // 2


def test_recursion_limit_restores_after_block():
    import sys

    before = sys.getrecursionlimit()
    with recursion_limit(before + 5_000):
        assert sys.getrecursionlimit() == before + 5_000
    assert sys.getrecursionlimit() == before


def test_recursion_limit_restores_even_on_error():
    import sys

    before = sys.getrecursionlimit()
    with pytest.raises(ValueError):
        with recursion_limit(before + 1_000):
            raise ValueError("중간에 터져도")
    assert sys.getrecursionlimit() == before


def test_dfs_recursive_and_iterative_agree():
    graph = make_chain_graph(6)
    assert dfs_recursive(graph, 0) == dfs_iterative(graph, 0) == [0, 1, 2, 3, 4, 5]


def test_dfs_iterative_branching_order():
    graph = {0: [1, 2], 1: [3], 2: [], 3: []}
    assert dfs_recursive(graph, 0) == dfs_iterative(graph, 0) == [0, 1, 3, 2]


def test_estimate_recursion_depth_by_shape():
    assert estimate_recursion_depth("chain", 1000) == 1000
    assert estimate_recursion_depth("grid", 1000) == 1000
    assert estimate_recursion_depth("balanced_tree", 1000) == 10
    assert estimate_recursion_depth("binary_split", 1000) == 10
    assert estimate_recursion_depth("chain", 0) == 0


def test_recursion_strategy_three_verdicts():
    assert recursion_strategy("chain", 500, limit=1000) == "as-is"
    assert recursion_strategy("chain", 100_000, limit=1000) == "raise-limit"
    assert recursion_strategy("chain", 5_000_000, limit=1000) == "switch-to-iteration"
    # 균형 트리는 깊이가 log이라 아무리 커도 재귀 그대로 안전하다.
    assert recursion_strategy("balanced_tree", 10_000_000, limit=1000) == "as-is"


# ── ② 경계 함정 (off-by-one) ───────────────────────────────────────────────
def test_binary_search_wrong_crashes_on_missing_large_target():
    # 배열 안 값은 멀쩡히 찾지만, 모든 원소보다 큰 값을 찾으면 범위를 넘어 터진다.
    assert binary_search_wrong([1, 2, 3], 2) == 1        # 있는 값은 통과
    with pytest.raises(IndexError):
        binary_search_wrong([1, 2, 3], 5)               # 없는 큰 값에서 붕괴


def test_binary_search_fixed_returns_minus_one_for_missing():
    assert binary_search_fixed([1, 2, 3], 2) == 1
    assert binary_search_fixed([1, 2, 3], 5) == -1
    assert binary_search_fixed([1, 2, 3], 0) == -1


# ── ③ 빈 입력 / n=1 함정 ───────────────────────────────────────────────────
def test_max_gap_wrong_crashes_on_single_element():
    assert max_gap_wrong([1, 5, 6]) == 4                 # n≥2는 통과
    with pytest.raises(ValueError):
        max_gap_wrong([5])                              # 원소 하나에서 붕괴


def test_max_gap_fixed_handles_short_input():
    assert max_gap_fixed([1, 5, 6]) == 4
    assert max_gap_fixed([5]) == 0
    assert max_gap_fixed([]) == 0


# ── ④ 초깃값 함정 (전부 음수) ──────────────────────────────────────────────
def test_max_subarray_wrong_hides_answer_when_all_negative():
    assert max_subarray_sum_wrong([1, -2, 3]) == 3       # 양수 있으면 통과
    # 전부 음수면 '아무것도 안 고른 합' 0을 뱉는다 — 정답 -1을 가린다.
    assert max_subarray_sum_wrong([-2, -3, -1]) == 0
    assert max_subarray_sum_fixed([-2, -3, -1]) == -1


def test_max_subarray_fixed_matches_when_positive_exists():
    assert max_subarray_sum_fixed([1, -2, 3]) == 3
    assert max_subarray_sum_fixed([-1]) == -1
    assert max_subarray_sum_fixed([]) == 0


# ── ⑤ 중복 값 함정 ─────────────────────────────────────────────────────────
def test_second_largest_wrong_fails_on_duplicate_max():
    assert second_largest_wrong([1, 2, 3]) == 2          # 값이 다 다르면 통과
    # 최댓값이 중복이면 '두 번째로 큰 값'이 아니라 최댓값을 돌려준다.
    assert second_largest_wrong([5, 5, 3]) == 5
    assert second_largest_fixed([5, 5, 3]) == 3


def test_second_largest_fixed_dedups_first():
    assert second_largest_fixed([1, 2, 3]) == 2
    assert second_largest_fixed([5, 5, 5]) is None       # 서로 다른 값 2개 미만
    assert second_largest_fixed([7]) is None


# ── ⑥ 음수 나눗셈 함정 ─────────────────────────────────────────────────────
def test_divide_wrong_floors_instead_of_truncating():
    assert divide_toward_zero_wrong(7, 2) == 3           # 양수끼리는 같다
    # 음수 + 나머지가 남을 때만 1 어긋난다: //는 아래로(-4), 0방향은 -3.
    assert divide_toward_zero_wrong(-7, 2) == -4
    assert divide_toward_zero_fixed(-7, 2) == -3


def test_divide_fixed_truncates_toward_zero():
    assert divide_toward_zero_fixed(7, 2) == 3
    assert divide_toward_zero_fixed(-7, 2) == -3
    assert divide_toward_zero_fixed(7, -2) == -3
    assert divide_toward_zero_fixed(-8, 2) == -4         # 나누어떨어지면 차이 없음
    assert divide_toward_zero_fixed(-6, -4) == 1

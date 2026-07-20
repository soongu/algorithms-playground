"""F-3 과제 풀이 검증 — 풀이가 맞는지, 그리고 응용의 버그 예제가 실제로 틀리는지.

응용 과제의 top_gap(버그 판)은 '실제로 무너지는' 입력을 넣어 확인한다. 그럴듯한
반례가 아니라 실행해서 오답·예외가 나는 입력만 교안·답안에 싣는다.
(교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""

import io

import pytest

from algorithms.exercises_f3 import solve_squares, top_gap_fixed, will_pass


# ── [기초] will_pass ────────────────────────────────────────────────────────
def test_will_pass_n_1000():
    assert will_pass(1000, "n") is True
    assert will_pass(1000, "n log n") is True
    assert will_pass(1000, "n^2") is True          # 100만, 통과
    assert will_pass(1000, "2^n") is False         # 2^1000, 폭발


def test_will_pass_n_million():
    assert will_pass(1_000_000, "n") is True
    assert will_pass(1_000_000, "n log n") is True  # 약 2천만
    assert will_pass(1_000_000, "n^2") is False     # 10^12, 초과


def test_will_pass_two_power_threshold():
    assert will_pass(26, "2^n") is True             # 2^26 ≈ 6700만
    assert will_pass(27, "2^n") is False            # 2^27 ≈ 1억 3천만


def test_will_pass_unknown_complexity():
    with pytest.raises(ValueError):
        will_pass(100, "n^3")


# ── [응용] 버그 예제가 실제로 무너지는가 + 고친 판이 맞는가 ─────────────────────
def _top_gap_buggy(arr):
    # 과제 지문의 버그 판 그대로. 실제로 틀리는지 확인하기 위해서만 둔다.
    biggest = max(arr)
    arr.remove(biggest)
    second = max(arr)
    return biggest - second


def test_buggy_top_gap_crashes_on_single_element():
    with pytest.raises(ValueError):
        _top_gap_buggy([5])                         # 제거 후 빈 리스트 → max() 붕괴


def test_buggy_top_gap_wrong_on_duplicate_max():
    # 최댓값이 중복이면 두 번째도 최댓값이라 차이가 0으로 잘못 나온다.
    assert _top_gap_buggy([5, 5, 3]) == 0           # 정답은 2여야
    assert top_gap_fixed([5, 5, 3]) == 2


def test_buggy_top_gap_mutates_input():
    data = [7, 3, 9]
    _top_gap_buggy(data)
    assert data == [7, 3]                           # 원본이 바뀌어 버렸다


def test_top_gap_fixed_handles_edges():
    assert top_gap_fixed([]) == 0
    assert top_gap_fixed([5]) == 0
    assert top_gap_fixed([5, 5, 5]) == 0            # 서로 다른 값이 1개뿐
    assert top_gap_fixed([1, 5, 6]) == 1
    assert top_gap_fixed([10, 3, 7, 3]) == 3        # 10과 7의 차이


def test_top_gap_fixed_does_not_mutate():
    data = [7, 3, 9]
    top_gap_fixed(data)
    assert data == [7, 3, 9]                        # 원본 보존


# ── [심화] solve_squares (대량 입출력 골격) ──────────────────────────────────
def test_solve_squares_basic():
    out = io.StringIO()
    solve_squares(io.StringIO("3\n1 2 3\n").read, out.write)
    assert out.getvalue() == "1\n4\n9\n"


def test_solve_squares_spread_over_lines():
    out = io.StringIO()
    solve_squares(io.StringIO("4\n2\n3\n4\n5\n").read, out.write)
    assert out.getvalue() == "4\n9\n16\n25\n"


def test_solve_squares_handles_negatives_and_extra_tokens():
    out = io.StringIO()
    solve_squares(io.StringIO("2\n-3 4 99 99\n").read, out.write)
    assert out.getvalue() == "9\n16\n"              # 앞 2개만, 음수 제곱도 정확


def test_solve_squares_writes_once():
    calls = []
    solve_squares(io.StringIO("3\n1 2 3\n").read, calls.append)
    assert len(calls) == 1                          # 모아서 한 번만 출력

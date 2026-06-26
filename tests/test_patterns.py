"""A-2 배열·문자열·격자 패턴 함수가 입력→출력으로 정확한지 못박는다.

각 함수의 빅오는 코드 docstring에 적혀 있고, 이 테스트는 '결과가 맞는지'를
기계로 보증한다. (교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import io

from patterns.array_basics import rotate_left, running_max
from patterns.grid_simulation import (
    make_grid,
    in_bounds,
    count_adjacent,
    simulate_walk,
)
from patterns.string_ops import (
    reverse,
    is_palindrome,
    parse_ints,
    caesar,
    char_count,
)
from patterns.idioms_demo import evens_squared, find_positions, dot_product
from patterns.fast_io import sum_of_line


# ── array_basics: 인덱싱·슬라이싱 ────────────────────────────────────────────
def test_rotate_left():
    assert rotate_left([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]
    assert rotate_left([1, 2, 3], 0) == [1, 2, 3]
    assert rotate_left([1, 2, 3], 5) == [3, 1, 2]    # k가 길이보다 커도 접힌다
    assert rotate_left([], 3) == []


def test_running_max():
    assert running_max([3, 1, 4, 1, 5]) == [3, 3, 4, 4, 5]
    assert running_max([5, 4, 3]) == [5, 5, 5]
    assert running_max([]) == []


# ── grid_simulation: 격자 생성·순회·시뮬레이션 ──────────────────────────────
def test_make_grid_rows_are_independent():
    grid = make_grid(2, 3, fill=0)
    assert grid == [[0, 0, 0], [0, 0, 0]]
    grid[0][0] = 9                       # 한 칸만 바꿨는데
    assert grid[1][0] == 0               # 다른 행은 그대로여야 한다 (참조 함정 회피)


def test_in_bounds():
    assert in_bounds(0, 0, 3, 3) is True
    assert in_bounds(2, 2, 3, 3) is True
    assert in_bounds(-1, 0, 3, 3) is False
    assert in_bounds(0, 3, 3, 3) is False


def test_count_adjacent():
    grid = [
        [0, 1, 0],
        [1, 0, 1],
        [0, 1, 0],
    ]
    assert count_adjacent(grid, 1, 1, 1) == 4     # 가운데 상하좌우 모두 1
    assert count_adjacent(grid, 0, 0, 1) == 2     # 모서리: 오른쪽·아래
    assert count_adjacent(grid, 0, 0, 0) == 0


def test_simulate_walk_ignores_out_of_bounds():
    assert simulate_walk(3, 4, (0, 0), "DDRR") == (2, 2)
    assert simulate_walk(3, 3, (0, 0), "UULL") == (0, 0)   # 밖으로 못 나간다
    assert simulate_walk(3, 3, (1, 1), "DD") == (2, 1)     # 한 번은 막힌다


# ── string_ops: 뒤집기·파싱·아스키 ──────────────────────────────────────────
def test_reverse_and_palindrome():
    assert reverse("hello") == "olleh"
    assert is_palindrome("level") is True
    assert is_palindrome("hello") is False


def test_parse_ints():
    assert parse_ints("10 20 30") == [10, 20, 30]
    assert parse_ints("  3   1  4 ") == [3, 1, 4]
    assert parse_ints("") == []


def test_caesar_wraps_around():
    assert caesar("abc", 2) == "cde"
    assert caesar("xyz", 3) == "abc"     # z를 넘어 a로 돌아온다
    assert caesar("a b!", 1) == "b c!"   # 소문자가 아니면 그대로


def test_char_count_uses_26_slots():
    counts = char_count("banana")
    assert len(counts) == 26
    assert counts[ord("a") - ord("a")] == 3
    assert counts[ord("b") - ord("a")] == 1
    assert counts[ord("n") - ord("a")] == 2
    assert counts[ord("z") - ord("a")] == 0


# ── idioms_demo: 컴프리헨션·enumerate·zip ───────────────────────────────────
def test_evens_squared():
    assert evens_squared([1, 2, 3, 4]) == [4, 16]
    assert evens_squared([1, 3, 5]) == []


def test_find_positions():
    assert find_positions([5, 3, 5, 1, 5], 5) == [0, 2, 4]
    assert find_positions([1, 2, 3], 9) == []


def test_dot_product():
    assert dot_product([1, 2, 3], [4, 5, 6]) == 32
    assert dot_product([], []) == 0


# ── fast_io: read_line 주입으로 파싱 로직 검증 ──────────────────────────────
def test_sum_of_line_with_injected_input():
    fake_input = io.StringIO("3\n10 20 30\n")
    assert sum_of_line(fake_input.readline) == 60

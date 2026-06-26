"""A-2 과제 풀이가 입력→출력으로 정확한지 못박는다. (교안엔 풀이 함수만 인용)"""

import io

from patterns.exercises_a2 import (
    count_one_neighbors,
    is_anagram,
    fill_minesweeper,
    read_grid,
)


# ── [기초] 격자에서 이웃 세기 ────────────────────────────────────────────────
def test_count_one_neighbors():
    grid = [
        [1, 1, 0],
        [0, 1, 0],
        [0, 0, 1],
    ]
    # (0,0):1 / (0,1):2 / (1,1):1 / (2,2):0  -> 합 4
    assert count_one_neighbors(grid) == 4


def test_count_one_neighbors_all_zero():
    assert count_one_neighbors([[0, 0], [0, 0]]) == 0


# ── [응용] 애너그램 판별 ────────────────────────────────────────────────────
def test_is_anagram_true():
    assert is_anagram("listen", "silent") is True
    assert is_anagram("banana", "nabana") is True


def test_is_anagram_false():
    assert is_anagram("hello", "world") is False
    assert is_anagram("abc", "ab") is False        # 길이 다름


# ── [심화] 지뢰찾기 숫자 채우기 + 빠른 입력 ────────────────────────────────
def test_fill_minesweeper():
    grid = ["*..", "...", "..*"]
    assert fill_minesweeper(grid) == ["*10", "121", "01*"]


def test_fill_minesweeper_no_mines():
    assert fill_minesweeper([".."]) == ["00"]


def test_read_grid_with_injected_input():
    fake_input = io.StringIO("*..\n...\n..*\n")
    assert read_grid(fake_input.readline, 3) == ["*..", "...", "..*"]

"""D-3 이진 탐색·매개변수 탐색 구현이 입력→출력으로 정확한지 못박는다.

기본 이진 탐색·경계 탐색(lower/upper bound)·매개변수 탐색(랜선/나무 자르기)이
경계(off-by-one)까지 정확한지를 기계로 보증한다. bisect 내장과의 일치도 함께 본다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import bisect

import pytest

from algorithms.binary_search import (
    binary_search,
    lower_bound,
    upper_bound,
    count_occurrences,
    max_cut_length,
    max_tree_cut_height,
)


# ── 기본 이진 탐색 ──────────────────────────────────────────────
def test_binary_search_found():
    arr = [1, 3, 5, 7, 9, 11]
    assert binary_search(arr, 1) == 0        # 맨 앞
    assert binary_search(arr, 11) == 5       # 맨 뒤
    assert binary_search(arr, 7) == 3        # 가운데
    assert binary_search(arr, 5) == 2


def test_binary_search_not_found():
    arr = [1, 3, 5, 7, 9, 11]
    assert binary_search(arr, 0) == -1       # 최솟값보다 작음
    assert binary_search(arr, 12) == -1      # 최댓값보다 큼
    assert binary_search(arr, 6) == -1       # 사이에 없음


def test_binary_search_empty_and_single():
    assert binary_search([], 5) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1


# ── 경계 탐색(lower/upper bound) ───────────────────────────────
def test_lower_bound_matches_bisect_left():
    arr = [1, 2, 2, 2, 5, 7]
    for target in range(-1, 9):
        assert lower_bound(arr, target) == bisect.bisect_left(arr, target)


def test_upper_bound_matches_bisect_right():
    arr = [1, 2, 2, 2, 5, 7]
    for target in range(-1, 9):
        assert upper_bound(arr, target) == bisect.bisect_right(arr, target)


def test_lower_upper_bound_on_duplicates():
    arr = [1, 2, 2, 2, 5, 7]
    assert lower_bound(arr, 2) == 1          # 2가 처음 나오는 위치
    assert upper_bound(arr, 2) == 4          # 2 다음(초과)이 처음 나오는 위치
    assert lower_bound(arr, 6) == 5          # 없으면 삽입될 위치
    assert upper_bound(arr, 6) == 5


def test_count_occurrences():
    arr = [1, 2, 2, 2, 5, 7]
    assert count_occurrences(arr, 2) == 3    # upper - lower = 4 - 1
    assert count_occurrences(arr, 5) == 1
    assert count_occurrences(arr, 6) == 0    # 없는 값


# ── 매개변수 탐색: 랜선 자르기(최댓값) ─────────────────────────
def test_max_cut_length_baekjoon_1654():
    # 랜선 4개를 잘라 11개를 만들 때 최대 길이 → 200
    assert max_cut_length([802, 743, 457, 539], 11) == 200


def test_max_cut_length_basic():
    # [10, 20]에서 3개를 만들 최대 길이 → 10 (10//10=1, 20//10=2, 합 3)
    assert max_cut_length([10, 20], 3) == 10
    # 4개면 → 7 (10//7=1, 20//7=2, 합 3)이 아니라 6 (10//6=1, 20//6=3, 합 4)
    assert max_cut_length([10, 20], 4) == 6


# ── 매개변수 탐색: 나무 자르기(최댓값) ─────────────────────────
def test_max_tree_cut_height_baekjoon_2805():
    # 높이 [20,15,10,17]에서 7미터를 얻을 절단기 최대 높이 → 15
    assert max_tree_cut_height([20, 15, 10, 17], 7) == 15


def test_max_tree_cut_height_basic():
    # 딱 필요한 만큼만 얻는 경계
    assert max_tree_cut_height([4, 42, 40, 26, 46], 20) == 36

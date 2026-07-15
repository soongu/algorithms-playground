"""D-3 이진 탐색·매개변수 탐색 과제 풀이가 입력→출력으로 정확한지 못박는다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.exercises_d3 import (
    search_insert_position,
    count_in_range,
    max_budget_cap,
)


def test_search_insert_position_found():
    assert search_insert_position([1, 3, 5, 6], 5) == 2


def test_search_insert_position_not_found():
    assert search_insert_position([1, 3, 5, 6], 2) == 1   # 1과 3 사이
    assert search_insert_position([1, 3, 5, 6], 7) == 4   # 맨 뒤
    assert search_insert_position([1, 3, 5, 6], 0) == 0   # 맨 앞


def test_count_in_range():
    arr = [1, 2, 2, 3, 5, 7]
    assert count_in_range(arr, 2, 5) == 4    # 2, 2, 3, 5
    assert count_in_range(arr, 0, 1) == 1    # 1
    assert count_in_range(arr, 8, 9) == 0    # 범위 밖
    assert count_in_range(arr, 1, 7) == 6    # 전부


def test_max_budget_cap_baekjoon_2512():
    # 요청 [120,110,140,150], 총예산 485 → 상한 127
    assert max_budget_cap([120, 110, 140, 150], 485) == 127


def test_max_budget_cap_all_fit():
    # 요청 합이 예산 이내면 상한이 필요 없다 → 최대 요청액
    assert max_budget_cap([70, 80, 30, 40, 100], 450) == 100

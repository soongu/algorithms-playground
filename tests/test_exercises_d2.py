"""D-2 선형·내장 정렬 과제 풀이가 입력→출력으로 정확한지 못박는다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.exercises_d2 import most_frequent, sort_people, sort_by_frequency


def test_most_frequent_basic():
    assert most_frequent([1, 3, 1, 3, 1]) == 1
    assert most_frequent([2, 2, 5, 5, 5]) == 5


def test_most_frequent_tie_returns_smaller():
    """빈도가 같으면 작은 값을 돌려준다."""
    assert most_frequent([4, 4, 1, 1]) == 1
    assert most_frequent([0, 2, 0, 2]) == 0


def test_most_frequent_edge():
    assert most_frequent([]) is None
    assert most_frequent([9]) == 9


def test_sort_people_age_then_name():
    people = [("minji", 30), ("jaehoon", 25), ("seungwoo", 30), ("aeri", 25)]
    assert sort_people(people) == [
        ("aeri", 25), ("jaehoon", 25), ("minji", 30), ("seungwoo", 30),
    ]


def test_sort_people_stable_on_full_tie():
    """나이·이름이 모두 같으면 원래 순서가 유지된다(안정 정렬)."""
    people = [("kim", 20), ("kim", 20)]
    assert sort_people(people) == [("kim", 20), ("kim", 20)]


def test_sort_by_frequency_desc_then_value_asc():
    """빈도 내림차순, 같은 빈도면 값 오름차순으로 펼친다."""
    # 2→2회, 3→2회, 1→1회 → 빈도 큰 2·3 먼저(값 오름차순), 그다음 1
    assert sort_by_frequency([2, 3, 1, 3, 2]) == [2, 2, 3, 3, 1]


def test_sort_by_frequency_single_group():
    assert sort_by_frequency([5, 5, 5]) == [5, 5, 5]
    assert sort_by_frequency([]) == []

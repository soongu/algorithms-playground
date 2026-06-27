"""B-3 해시 테이블 과제 풀이가 입력→출력으로 정확한지 못박는다."""

from structures.exercises_b3 import (
    not_completed,
    common_elements,
    group_anagrams,
)


def test_not_completed():
    assert not_completed(["leo", "kiki", "eden"], ["eden", "kiki"]) == "leo"
    # 동명이인: mislav 둘 중 하나만 완주 → 남은 한 명도 mislav
    assert not_completed(
        ["mislav", "stanko", "mislav", "ana"],
        ["stanko", "ana", "mislav"],
    ) == "mislav"
    assert not_completed(["a"], []) == "a"


def test_common_elements():
    assert common_elements([1, 2, 2, 3], [2, 3, 4]) == {2, 3}
    assert common_elements([1, 2], [3, 4]) == set()        # 공통 없음
    assert common_elements([], [1, 2]) == set()            # 한쪽 비어 있음


def test_group_anagrams():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert result == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    assert group_anagrams([]) == []
    assert group_anagrams(["abc"]) == [["abc"]]

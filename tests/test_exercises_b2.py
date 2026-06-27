"""B-2 과제 풀이가 입력→출력으로 정확한지 못박는다. (교안 답안에 인용)"""

from structures.linked_list import from_list, to_pylist
from structures.exercises_b2 import (
    remove_elements,
    merge_two_sorted,
    cycle_start,
)


# ── [기초] 특정 값 노드 모두 삭제 ──────────────────────────────────────────────
def test_remove_elements():
    assert to_pylist(remove_elements(from_list([1, 2, 1, 3, 1]), 1)) == [2, 3]
    assert to_pylist(remove_elements(from_list([7, 7, 7]), 7)) == []      # 전부 삭제
    assert to_pylist(remove_elements(from_list([1, 2, 3]), 9)) == [1, 2, 3]  # 없는 값
    assert to_pylist(remove_elements(from_list([]), 1)) == []             # 빈 리스트


# ── [응용] 정렬된 두 리스트 병합 ──────────────────────────────────────────────
def test_merge_two_sorted():
    assert to_pylist(merge_two_sorted(from_list([1, 3, 5]), from_list([2, 4]))) == [1, 2, 3, 4, 5]
    assert to_pylist(merge_two_sorted(from_list([]), from_list([1, 2]))) == [1, 2]   # 한쪽 빈 리스트
    assert to_pylist(merge_two_sorted(from_list([1, 2]), from_list([]))) == [1, 2]
    assert to_pylist(merge_two_sorted(from_list([1, 1]), from_list([1, 1]))) == [1, 1, 1, 1]  # 같은 값


# ── [심화] 사이클 시작 노드 (플로이드 2단계) ─────────────────────────────────
def test_cycle_start():
    assert cycle_start(from_list([1, 2, 3])) is None     # 사이클 없음
    assert cycle_start(from_list([])) is None
    # 1->2->3->4->2 : 시작은 값 2 노드
    head = from_list([1, 2, 3, 4])
    start = head.next                  # 값 2
    head.next.next.next.next = start   # 4 -> 2
    assert cycle_start(head) is start
    assert cycle_start(head).val == 2
    # head 자체가 시작: 1->2->3->1
    head2 = from_list([1, 2, 3])
    head2.next.next.next = head2       # 3 -> 1
    assert cycle_start(head2) is head2

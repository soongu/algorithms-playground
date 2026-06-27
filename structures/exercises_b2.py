"""B-2 과제 풀이 — 연결 리스트. (기초·응용·심화)

교안 과제의 예시 답안 코드. 각 함수의 빅오는 docstring에 적혀 있고,
tests/test_exercises_b2.py 가 입력→출력으로 정확함을 못박는다.
"""

from structures.linked_list import Node


# ── [기초] 특정 값 노드 모두 삭제 (더미 헤드) ──────────────────────────────────
def remove_elements(head, target):
    """값이 target인 노드를 모두 삭제하고 새 head를 돌려준다. 더미 헤드로 맨 앞 예외 제거.

    진짜 head 앞에 더미 노드를 세우면, 맨 앞 노드도 가운데와 똑같이 'curr.next를
    지운다' 한 가지 로직으로 처리된다. head부터 끝까지 한 번 훑어 시간 O(n)·공간 O(1).
    예: [1, 2, 1, 3, 1], target=1 -> [2, 3]
    """
    dummy = Node(0, head)
    curr = dummy
    while curr.next is not None:
        if curr.next.val == target:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return dummy.next


# ── [응용] 정렬된 두 연결 리스트 병합 (더미 헤드) ─────────────────────────────
def merge_two_sorted(a, b):
    """오름차순으로 정렬된 두 단일 연결 리스트를 하나의 정렬된 리스트로 합친다.

    두 머리를 비교해 작은 쪽을 결과 꼬리에 붙이고 그 리스트를 한 칸 전진시킨다.
    더미 헤드를 결과의 시작점으로 두면 '결과의 첫 노드' 예외가 사라진다. 한쪽이
    끝나면 남은 쪽을 통째로 잇는다. 길이 n, m에 시간 O(n+m)·공간 O(1)(노드 재사용).
    예: [1, 3, 5] + [2, 4] -> [1, 2, 3, 4, 5]
    """
    dummy = Node(0)
    tail = dummy
    while a is not None and b is not None:
        if a.val <= b.val:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a if a is not None else b    # 남은 쪽을 통째로 잇기
    return dummy.next


# ── [심화] 사이클의 시작 노드 찾기 (플로이드 2단계) ──────────────────────────
def cycle_start(head):
    """사이클이 있으면 고리가 시작되는 노드를, 없으면 None을 돌려준다. 시간 O(n)·공간 O(1).

    1단계: 토끼(2칸)·거북이(1칸)가 만나는지로 사이클 검출. 못 만나면 None.
    2단계: 만난 지점에서 포인터 하나를 head로 되돌리고, 둘을 '같은 한 칸 속도'로
    움직이면 다시 만나는 곳이 사이클의 시작이다. (head~시작까지 거리 = 만난 곳~시작
    까지 거리, 라는 거리 관계에서 나온다.)
    """
    slow = fast = head
    # 1단계: 만남 지점 찾기 (break 없이 끝나면 사이클 없음)
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None
    # 2단계: 하나를 head로 되돌려 같은 속도로 전진 → 다시 만나는 곳이 시작
    finder = head
    while finder is not slow:
        finder = finder.next
        slow = slow.next
    return slow


if __name__ == "__main__":
    from structures.linked_list import from_list, to_pylist

    print("값 1 모두 삭제 [1,2,1,3,1]:", to_pylist(remove_elements(from_list([1, 2, 1, 3, 1]), 1)))  # [2, 3]
    print("병합 [1,3,5]+[2,4]:", to_pylist(merge_two_sorted(from_list([1, 3, 5]), from_list([2, 4]))))  # [1,2,3,4,5]

    # 1->2->3->4->2 고리 만들기 (시작은 값 2)
    head = from_list([1, 2, 3, 4])
    head.next.next.next.next = head.next        # 4 -> 2
    print("사이클 시작 노드 값:", cycle_start(head).val)   # 2
    print("사이클 없음:", cycle_start(from_list([1, 2, 3])))  # None

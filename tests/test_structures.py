"""B-1 스택·큐·덱 구현이 입력→출력으로 정확한지 못박는다.

각 함수·메서드의 빅오는 코드 docstring에 적혀 있고, 이 테스트는 '결과가
맞는지'를 기계로 보증한다. (교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import pytest

from structures.stack_queue import (
    Stack,
    Queue,
    is_balanced,
    eval_postfix,
    next_greater,
    is_palindrome_deque,
)
from structures.linked_list import (
    Node,
    SinglyLinkedList,
    DoublyLinkedList,
    remove_all_naive,
    remove_all_dummy,
    from_list,
    to_pylist,
    reverse_list,
    has_cycle,
    find_middle,
)


# ── Stack: LIFO ─────────────────────────────────────────────────────────────
def test_stack_is_lifo():
    st = Stack()
    for x in [1, 2, 3]:
        st.push(x)
    assert len(st) == 3
    assert st.peek() == 3                       # 들여다봐도 그대로
    assert [st.pop() for _ in range(3)] == [3, 2, 1]    # 거꾸로 나온다
    assert st.is_empty() is True


def test_stack_pop_empty_raises():
    st = Stack()
    with pytest.raises(IndexError):
        st.pop()
    with pytest.raises(IndexError):
        st.peek()


# ── Queue: FIFO ─────────────────────────────────────────────────────────────
def test_queue_is_fifo():
    q = Queue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    assert len(q) == 3
    assert q.peek() == 1                        # 맨 앞은 처음 넣은 것
    assert [q.dequeue() for _ in range(3)] == [1, 2, 3]   # 넣은 순서 그대로
    assert q.is_empty() is True


def test_queue_dequeue_empty_raises():
    q = Queue()
    with pytest.raises(IndexError):
        q.dequeue()
    with pytest.raises(IndexError):
        q.peek()


# ── 괄호 검사 ───────────────────────────────────────────────────────────────
def test_is_balanced():
    assert is_balanced("()") is True
    assert is_balanced("({[]})") is True
    assert is_balanced("([)]") is False         # 짝은 맞지만 순서가 엇갈림
    assert is_balanced("(((") is False          # 닫히지 않음
    assert is_balanced(")(") is False           # 닫는 게 먼저 옴
    assert is_balanced("") is True              # 빈 문자열은 균형


# ── 후위 표기법 ─────────────────────────────────────────────────────────────
def test_eval_postfix():
    assert eval_postfix(["3", "4", "+", "2", "*"]) == 14     # (3 + 4) * 2
    assert eval_postfix(["5", "1", "2", "+", "4", "*", "+", "3", "-"]) == 14
    assert eval_postfix(["10", "2", "/"]) == 5               # 정수 나눗셈
    assert eval_postfix(["7"]) == 7                          # 숫자 하나


# ── 모노토닉 스택: 다음 큰 수 ───────────────────────────────────────────────
def test_next_greater():
    assert next_greater([2, 1, 3, 1]) == [3, 3, -1, -1]
    assert next_greater([1, 2, 3, 4]) == [2, 3, 4, -1]      # 계속 커지면 바로 다음
    assert next_greater([4, 3, 2, 1]) == [-1, -1, -1, -1]   # 계속 작아지면 없음
    assert next_greater([]) == []


# ── 회문 (덱 양끝) ──────────────────────────────────────────────────────────
def test_is_palindrome_deque():
    assert is_palindrome_deque("level") is True
    assert is_palindrome_deque("noon") is True              # 길이 짝수
    assert is_palindrome_deque("hello") is False
    assert is_palindrome_deque("a") is True                 # 한 글자
    assert is_palindrome_deque("") is True                  # 빈 문자열


# ── B-2 단일 연결 리스트 ────────────────────────────────────────────────────
def test_singly_append_and_push_front():
    sll = SinglyLinkedList()
    for x in [1, 2, 3]:
        sll.append(x)
    sll.push_front(0)                                       # 맨 앞 O(1)
    assert sll.to_list() == [0, 1, 2, 3]
    assert len(sll) == 4


def test_singly_empty():
    sll = SinglyLinkedList()
    assert sll.to_list() == []
    assert len(sll) == 0
    assert sll.find(1) is None


def test_singly_insert_after_o1():
    sll = SinglyLinkedList()
    for x in [1, 2, 3]:
        sll.append(x)
    node2 = sll.find(2)
    sll.insert_after(node2, 99)                             # 2 뒤에 끼우기
    assert sll.to_list() == [1, 2, 99, 3]
    assert len(sll) == 4


def test_singly_delete_after():
    sll = SinglyLinkedList()
    for x in [1, 2, 3, 4]:
        sll.append(x)
    node2 = sll.find(2)
    sll.delete_after(node2)                                 # 2 다음(3) 제거
    assert sll.to_list() == [1, 2, 4]
    assert len(sll) == 3
    tail = sll.find(4)
    sll.delete_after(tail)                                  # 꼬리 다음은 없음 → 무변화
    assert sll.to_list() == [1, 2, 4]
    assert len(sll) == 3


# ── 더미 헤드: naive와 dummy가 같은 결과 ────────────────────────────────────
def test_remove_all_naive_and_dummy_agree():
    # 맨 앞·가운데·꼬리에 target이 섞여 있어도 둘이 같은 결과
    assert to_pylist(remove_all_naive(from_list([3, 3, 1, 3, 2]), 3)) == [1, 2]
    assert to_pylist(remove_all_dummy(from_list([3, 3, 1, 3, 2]), 3)) == [1, 2]


def test_remove_all_head_and_all_targets():
    assert to_pylist(remove_all_naive(from_list([7, 7, 7]), 7)) == []   # 전부 제거
    assert to_pylist(remove_all_dummy(from_list([7, 7, 7]), 7)) == []
    assert to_pylist(remove_all_naive(from_list([1, 2, 3]), 9)) == [1, 2, 3]  # 없는 값
    assert to_pylist(remove_all_dummy(from_list([1, 2, 3]), 9)) == [1, 2, 3]


# ── B-2 이중 연결 리스트 (deque의 속) ───────────────────────────────────────
def test_doubly_both_ends_o1():
    dll = DoublyLinkedList()
    dll.append(2)
    dll.append(3)
    dll.appendleft(1)
    assert dll.to_list() == [1, 2, 3]
    assert len(dll) == 3
    assert dll.popleft() == 1
    assert dll.pop() == 3
    assert dll.to_list() == [2]


def test_doubly_pop_empty_raises():
    dll = DoublyLinkedList()
    with pytest.raises(IndexError):
        dll.pop()
    with pytest.raises(IndexError):
        dll.popleft()


def test_doubly_delete_node_o1():
    dll = DoublyLinkedList()
    for x in [1, 2, 3]:
        dll.append(x)
    mid = dll.head.next                                     # 값 2 노드
    dll.delete(mid)
    assert dll.to_list() == [1, 3]
    assert len(dll) == 2
    dll.delete(dll.head)                                    # 머리 제거
    assert dll.to_list() == [3]


# ── 뒤집기 ──────────────────────────────────────────────────────────────────
def test_reverse_list():
    assert to_pylist(reverse_list(from_list([1, 2, 3]))) == [3, 2, 1]
    assert to_pylist(reverse_list(from_list([1]))) == [1]   # 한 노드
    assert to_pylist(reverse_list(from_list([]))) == []     # 빈 리스트


# ── 사이클 검출 (플로이드) ──────────────────────────────────────────────────
def test_has_cycle():
    assert has_cycle(from_list([1, 2, 3])) is False
    assert has_cycle(from_list([])) is False
    # 꼬리를 가운데로 이어 고리를 만든다
    head = from_list([1, 2, 3, 4])
    tail = head.next.next.next                              # 값 4 노드
    tail.next = head.next                                   # 4 -> 2 로 잇기 (고리)
    assert has_cycle(head) is True


# ── 가운데 찾기 (빠른/느린 포인터) ──────────────────────────────────────────
def test_find_middle():
    assert find_middle(from_list([1, 2, 3, 4, 5])).val == 3    # 홀수: 진짜 가운데
    assert find_middle(from_list([1, 2, 3, 4])).val == 3       # 짝수: 뒤쪽 가운데
    assert find_middle(from_list([1])).val == 1

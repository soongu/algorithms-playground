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

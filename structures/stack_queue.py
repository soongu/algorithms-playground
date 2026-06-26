"""스택·큐·덱 — 한 줄로 늘어선 데이터를 넣고 빼는 세 그릇. (B-1)

스택(stack)은 LIFO(Last In First Out, 마지막에 넣은 게 먼저 나온다) — 접시 쌓기.
큐(queue)는 FIFO(First In First Out, 먼저 넣은 게 먼저 나온다) — 줄 서기.
덱(deque, double-ended queue)은 양쪽 끝에서 다 넣고 뺄 수 있는 그릇.

핵심은 '어느 끝에서 넣고 빼느냐'와 '그 연산이 O(1)이냐'다. 파이썬 리스트는
맨 끝(append/pop)이 O(1)이지만, 맨 앞(pop(0)/insert(0))은 뒤 원소를 전부
한 칸씩 당기느라 O(n)이다. 그래서 큐를 리스트로 짜면 함정에 빠지고,
실전에선 collections.deque로 양끝을 O(1)에 처리한다.
"""

from collections import deque


class Stack:
    """LIFO 스택. 파이썬 리스트의 끝(append/pop)을 그대로 쓴다.

    끝에서만 넣고 빼니 push·pop·peek 모두 O(1). 공간은 담은 원소 수만큼 O(n).
    """

    def __init__(self):
        self._items = []

    def push(self, value):
        """맨 위에 쌓는다. O(1)."""
        self._items.append(value)

    def pop(self):
        """맨 위를 꺼내 돌려준다. 비었으면 IndexError. O(1)."""
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """맨 위를 꺼내지 않고 들여다본다. O(1)."""
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        """비었는지. O(1)."""
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


class Queue:
    """FIFO 큐 — 리스트로 '순진하게' 짠 버전. 함정을 보여주려고 일부러 이렇게 둔다.

    enqueue(맨 끝 append)는 O(1)이지만, dequeue(맨 앞 pop(0))는 뒤 원소를
    전부 한 칸씩 당겨서 O(n)이다. 원소가 많으면 이 O(n)이 쌓여 시간 초과로 간다.
    실전 큐는 이 클래스 대신 collections.deque(popleft가 O(1))를 쓴다.
    """

    def __init__(self):
        self._items = []

    def enqueue(self, value):
        """맨 뒤에 줄 세운다. O(1)."""
        self._items.append(value)

    def dequeue(self):
        """맨 앞을 내보낸다. pop(0)이라 O(n) — 바로 이게 함정이다."""
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.pop(0)

    def peek(self):
        """맨 앞을 들여다본다. O(1)."""
        if not self._items:
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self):
        """비었는지. O(1)."""
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


# ── 스택 활용 ① 괄호 검사 ───────────────────────────────────────────────────
def is_balanced(s):
    """괄호 문자열의 짝이 맞는지. 여는 괄호는 쌓고, 닫는 괄호에서 짝을 맞춘다.

    여는 괄호를 만나면 push, 닫는 괄호를 만나면 맨 위와 짝이 맞는지 pop해 본다.
    끝에 스택이 비어 있어야 모든 짝이 맞은 것. 한 글자당 push/pop 한 번이라
    문자열 길이 n에 시간 O(n)·공간 O(n).
    예: is_balanced("({[]})") -> True, is_balanced("([)]") -> False
    """
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


# ── 스택 활용 ② 후위 표기법 계산 ────────────────────────────────────────────
def eval_postfix(tokens):
    """후위 표기법(postfix) 수식을 계산한다. 피연산자는 쌓고, 연산자에서 둘을 꺼낸다.

    숫자는 push, 연산자(+, -, *, /)를 만나면 위의 두 수를 꺼내(나중에 쌓인 게 b,
    그 아래가 a) a op b를 계산해 다시 push한다. 토큰 수 n에 시간 O(n)·공간 O(n).
    예: eval_postfix(["3", "4", "+", "2", "*"]) -> 14   # (3 + 4) * 2
    """
    stack = []
    for token in tokens:
        if token in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))   # 0 쪽으로 자르는 정수 나눗셈
        else:
            stack.append(int(token))
    return stack.pop()


# ── 스택 활용 ③ 모노토닉 스택: 다음 큰 수 ────────────────────────────────────
def next_greater(nums):
    """각 원소의 '오른쪽에서 처음 나오는 더 큰 수'를 구한다. 없으면 -1.

    순진하게는 원소마다 오른쪽을 전부 훑어 O(n²). 모노토닉 스택은 '아직 답을
    못 찾은 인덱스'를 값이 내림차순이 되도록 쌓아 두고, 더 큰 수가 나타나는
    순간 한꺼번에 답을 채운다. 각 인덱스가 스택에 한 번 들어가고 한 번 나오니
    시간 O(n)·공간 O(n).
    예: next_greater([2, 1, 3, 1]) -> [3, 3, -1, -1]
    """
    n = len(nums)
    answer = [-1] * n
    stack = []                       # 아직 '다음 큰 수'를 못 찾은 인덱스들 (값 내림차순)
    for i in range(n):
        # 지금 값이 스택 맨 위 인덱스의 값보다 크면, 그 인덱스의 답이 바로 nums[i]
        while stack and nums[stack[-1]] < nums[i]:
            answer[stack.pop()] = nums[i]
        stack.append(i)
    return answer


# ── 큐·덱 활용: 회문 검사 (덱 양끝) ──────────────────────────────────────────
def is_palindrome_deque(s):
    """덱의 양끝을 동시에 좁혀 가며 회문(앞뒤가 같은 문자열)인지 본다.

    A-2에선 슬라이싱(s[::-1])으로 봤다면, 여기선 deque로 양끝을 O(1)에 꺼내
    맞춰 본다. 양끝에서 popleft·pop을 번갈아 약 n/2번 → 시간 O(n)·공간 O(n).
    예: is_palindrome_deque("level") -> True, is_palindrome_deque("hello") -> False
    """
    dq = deque(s)
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True


if __name__ == "__main__":
    # 스택: 쌓은 순서의 거꾸로 나온다 (LIFO)
    st = Stack()
    for x in [1, 2, 3]:
        st.push(x)
    print("스택 pop 순서:", [st.pop() for _ in range(3)])      # [3, 2, 1]

    # 큐: 넣은 순서 그대로 나온다 (FIFO)
    q = Queue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    print("큐 dequeue 순서:", [q.dequeue() for _ in range(3)])  # [1, 2, 3]

    # 덱: 양쪽 끝을 다 쓴다 (collections.deque)
    dq = deque([2, 3])
    dq.appendleft(1)     # 왼쪽 끝에 넣기 O(1)
    dq.append(4)         # 오른쪽 끝에 넣기 O(1)
    print("덱:", list(dq), "/ 왼쪽 pop:", dq.popleft(), "/ 오른쪽 pop:", dq.pop())

    # 활용
    print("괄호 검사 ({[]}):", is_balanced("({[]})"))           # True
    print("괄호 검사 ([)]:", is_balanced("([)]"))               # False
    print("후위 (3 4 + 2 *):", eval_postfix(["3", "4", "+", "2", "*"]))  # 14
    print("다음 큰 수 [2,1,3,1]:", next_greater([2, 1, 3, 1]))  # [3, 3, -1, -1]
    print("회문 level:", is_palindrome_deque("level"))          # True

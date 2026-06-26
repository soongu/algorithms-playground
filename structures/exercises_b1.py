"""B-1 과제 풀이 — 스택·큐·덱 활용. (기초·응용·심화)

교안 과제의 예시 답안 코드. 각 함수의 빅오는 docstring에 적혀 있고,
tests/test_exercises_b1.py 가 입력→출력으로 정확함을 못박는다.
"""

from collections import deque


# ── [기초] 한 종류 괄호의 짝 맞추기 ─────────────────────────────────────────
def is_valid_parens(s):
    """'(' 와 ')' 한 종류만 있는 문자열이 올바른 괄호인지. 카운터 하나로 푼다.

    여는 괄호에 +1, 닫는 괄호에 -1. 도중에 음수가 되면(닫는 게 여는 것보다
    많아짐) 실패, 끝에 0이어야 짝이 맞다. 스택을 안 쓰니 시간 O(n)·공간 O(1).
    예: is_valid_parens("(())") -> True, is_valid_parens("())(") -> False
    """
    depth = 0
    for ch in s:
        if ch == "(":
            depth += 1
        else:
            depth -= 1
            if depth < 0:       # 닫는 괄호가 여는 괄호보다 먼저 많아짐
                return False
    return depth == 0


# ── [응용] 원형 큐로 카드 버리기 ────────────────────────────────────────────
def last_card(n):
    """1..n 카드(맨 위가 1)를 한 장 남을 때까지 '맨 위 버리고 다음을 맨 아래로'.

    deque로 popleft(버리기)·popleft+append(맨 아래로 옮기기)를 쓰면 모두 O(1).
    리스트의 pop(0) 함정을 피한다. 카드 수 n에 시간 O(n)·공간 O(n).
    예: last_card(4) -> 4, last_card(6) -> 4
    """
    dq = deque(range(1, n + 1))
    while len(dq) > 1:
        dq.popleft()                 # 맨 위 카드 버리기
        dq.append(dq.popleft())      # 다음 맨 위 카드를 맨 아래로
    return dq[0]


# ── [심화] 며칠을 기다려야 더 따뜻해지나 (모노토닉 스택) ─────────────────────
def days_until_warmer(temps):
    """각 날에 대해 '며칠 뒤에 처음으로 더 따뜻한 날이 오는가'. 없으면 0.

    모노토닉 스택에 '아직 더 따뜻한 날을 못 만난 날의 인덱스'를 쌓는다. 더 높은
    기온이 나타나면 그 인덱스들의 답을 거리(i - 그 인덱스)로 채운다. 값이 아니라
    인덱스를 담아야 '며칠 뒤'를 뺄셈으로 구한다. 각 인덱스가 한 번 push·pop 되니
    시간 O(n)·공간 O(n). (순진한 풀이는 O(n²))
    예: days_until_warmer([3, 1, 4, 2]) -> [2, 1, 0, 0]
    """
    n = len(temps)
    answer = [0] * n
    stack = []                       # 아직 더 따뜻한 날을 못 만난 날의 인덱스
    for i in range(n):
        while stack and temps[stack[-1]] < temps[i]:
            j = stack.pop()
            answer[j] = i - j        # '며칠 뒤'는 인덱스 차이
        stack.append(i)
    return answer


if __name__ == "__main__":
    print("올바른 괄호 (()):", is_valid_parens("(())"))     # True
    print("올바른 괄호 ())( :", is_valid_parens("())("))     # False
    print("마지막 카드 n=4:", last_card(4))                  # 4
    print("마지막 카드 n=6:", last_card(6))                  # 4
    print("며칠 뒤 따뜻 [3,1,4,2]:", days_until_warmer([3, 1, 4, 2]))  # [2, 1, 0, 0]

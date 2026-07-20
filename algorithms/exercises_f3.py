"""F-3 과제 풀이 — 코딩테스트 실전. (기초·응용·심화)

[기초]  will_pass       입력 크기로 '1초 안에 통과하나'를 판정한다.
[응용]  top_gap_fixed   빈 입력·원소 1개·중복 최댓값을 견디는 최대 차이.
[심화]  solve_squares   대량 입출력 골격 — 토막 일괄 읽기 + 모아서 출력.

교안에는 이 풀이의 핵심 발췌만 인용하고, 검증은 tests/test_exercises_f3.py가 맡는다.
"""

from math import log2


# ── [기초] 이 풀이, 통과할까? ────────────────────────────────────────────────


def will_pass(n, complexity):
    """입력 크기 n에서 주어진 복잡도가 1초(약 1억 연산) 안에 드는지 판정한다.

    complexity는 "n", "n log n", "n^2", "2^n" 중 하나. "1초 ≈ 1억" 잣대를 쓴다.
    시간 O(1) · 공간 O(1) (2^n은 큰 정수 연산이지만 판정 규모는 상수로 본다).
    """
    limit = 10 ** 8
    if complexity == "n":
        ops = n
    elif complexity == "n log n":
        ops = n * max(1, int(log2(n)))
    elif complexity == "n^2":
        ops = n * n
    elif complexity == "2^n":
        ops = 2 ** n
    else:
        raise ValueError(f"모르는 복잡도: {complexity}")
    return ops <= limit


# ── [응용] 빈틈을 찾아라 ─────────────────────────────────────────────────────


def top_gap_fixed(arr):
    """가장 큰 값과 두 번째로 큰 '서로 다른' 값의 차이. 없으면 0.

    빈 입력·원소 1개·최댓값 중복을 모두 견딘다. 원본 리스트를 건드리지 않는다.
    시간 O(n log n) · 공간 O(n) (중복 제거 + 정렬).

    원래의 top_gap은 세 가지에서 무너진다.
      1. max()에 빈 것이 넘어가 ValueError (원소 0개·1개)
      2. arr.remove(biggest)로 원본을 바꿔 버린다 (부작용)
      3. 최댓값이 중복이면 두 번째도 최댓값이라 차이가 0으로 잘못 나온다
    set으로 중복을 없애고 크기를 먼저 확인하면 셋을 한꺼번에 막는다.
    """
    uniq = sorted(set(arr))
    if len(uniq) < 2:
        return 0
    return uniq[-1] - uniq[-2]


# ── [심화] 백만 줄을 처리하라 ────────────────────────────────────────────────


def solve_squares(read_all, write):
    """첫 토막 n, 이어지는 n개 정수를 읽어 각 제곱을 한 줄에 하나씩 출력한다.

    입력은 토막 일괄 읽기(줄 구조 무관), 출력은 '\\n'.join으로 한 번에.
    input()과 줄마다 print()의 상수배 부담을 양쪽에서 피한다.
    시간 O(n) · 공간 O(n). 실전: solve_squares(sys.stdin.read, sys.stdout.write).
    """
    tokens = iter(read_all().split())
    n = int(next(tokens))
    squares = (str(int(next(tokens)) ** 2) for _ in range(n))
    write("\n".join(squares) + "\n")

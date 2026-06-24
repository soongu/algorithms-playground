"""A-1 과제 풀이 코드. (교안 과제의 정답 코드를 코드베이스에서 검증)

[기초] ex_a ~ ex_e : 코드 모양을 보고 빅오를 판정하는 연습용 함수들.
                     각 함수는 자신이 수행한 연산 횟수를 돌려준다.
[응용] has_common_* : 두 배열의 공통 원소 존재 여부를 O(n*m) / O(n+m)으로.
"""


# ── [기초] 빅오 판정 연습 ──────────────────────────────────────────────────────
def ex_a(n):
    """한 번 훑는다 → O(n)."""
    ops = 0
    for _ in range(n):
        ops += 1
    return ops


def ex_b(n):
    """삼각형 중첩 — 안쪽이 i까지지만 합이 n(n-1)/2 → 여전히 O(n^2)."""
    ops = 0
    for i in range(n):
        for _ in range(i):
            ops += 1
    return ops


def ex_c(n):
    """남은 값을 매번 반으로 → O(log n)."""
    ops = 0
    i = n
    while i >= 1:
        ops += 1
        i //= 2
    return ops


def ex_d(n):
    """반복문이 둘이지만 '순차'라 합 → 2n → O(n) (n^2 아님)."""
    ops = 0
    for _ in range(n):
        ops += 1
    for _ in range(n):
        ops += 1
    return ops


def ex_e(n):
    """중첩이지만 안쪽이 상수 100번 → n*100 → O(n) (n^2 아님)."""
    ops = 0
    for _ in range(n):
        for _ in range(100):
            ops += 1
    return ops


# ── [응용] 두 배열의 공통 원소 존재 여부 ───────────────────────────────────────
def has_common_pairs(a, b):
    """모든 쌍을 비교한다. 시간 O(n*m) · 공간 O(1).

    (찾았는지, 비교 횟수)를 돌려준다.
    """
    ops = 0
    for x in a:
        for y in b:
            ops += 1
            if x == y:
                return True, ops
    return False, ops


def has_common_seen(a, b):
    """a를 집합에 담아 두고 b를 한 번 훑는다. 시간 O(n+m) · 공간 O(n).

    (찾았는지, b를 훑은 횟수)를 돌려준다.
    집합 만들기 set(a)도 O(n)이라, 전체는 O(n+m)이다.
    """
    ops = 0
    seen = set(a)
    for y in b:
        ops += 1
        if y in seen:
            return True, ops
    return False, ops

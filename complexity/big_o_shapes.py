"""대표 복잡도 7계급을 '코드 모양'으로 보여주는 최소 예제. (A-1)

각 함수는 입력 n에 대해 자신이 수행한 핵심 연산 횟수를 돌려준다.
'어떤 코드 모양이 어떤 빅오를 내는가'를 숫자로 확인하기 위함이다.

  constant     O(1)       n과 무관하게 정해진 횟수
  logarithmic  O(log n)   매번 절반으로 줄인다 (이진 탐색의 뼈대)
  linear       O(n)       한 번 훑는다
  linearithmic O(n log n) n번을 log n 단계만큼 (좋은 정렬의 꼴)
  quadratic    O(n^2)     모든 쌍을 본다 (이중 반복문)
  exponential  O(2^n)     매 단계 경우의 수가 두 배
  factorial    O(n!)      모든 순서(순열)를 만든다
"""


def constant(n):
    """O(1) — n이 아무리 커도 연산 수가 변하지 않는다."""
    ops = 0
    ops += 1                         # 첫 원소 하나만 본다
    return ops


def logarithmic(n):
    """O(log n) — 남은 범위를 매번 반으로 줄인다."""
    ops = 0
    while n > 1:
        n //= 2                      # 절반으로
        ops += 1
    return ops


def linear(n):
    """O(n) — 처음부터 끝까지 한 번 훑는다."""
    ops = 0
    for _ in range(n):
        ops += 1
    return ops


def linearithmic(n):
    """O(n log n) — n번 훑기를 log n 단계만큼 반복한다."""
    ops = 0
    step = n
    while step > 1:
        for _ in range(n):           # 각 단계마다 n번
            ops += 1
        step //= 2                   # 단계 수는 log n
    return ops


def quadratic(n):
    """O(n^2) — 모든 쌍을 본다 (반복문 안에 반복문)."""
    ops = 0
    for _ in range(n):
        for _ in range(n):
            ops += 1
    return ops


def exponential(n):
    """O(2^n) — 매 단계 두 갈래로 갈라진다 (가지치기 없는 부분집합 탐색)."""
    ops = 0

    def branch(k):
        nonlocal ops
        ops += 1                     # 이 갈림길도 연산 하나
        if k == 0:
            return
        branch(k - 1)
        branch(k - 1)

    branch(n)
    return ops


def factorial(n):
    """O(n!) — 가능한 모든 순서(순열)를 하나씩 만든다."""
    ops = 0

    def permute(remaining):
        nonlocal ops
        if not remaining:
            ops += 1                 # 완성된 순열 하나
            return
        for i in range(len(remaining)):
            permute(remaining[:i] + remaining[i + 1:])

    permute(list(range(n)))
    return ops


if __name__ == "__main__":
    n = 16
    print(f"입력 n = {n} 일 때, 각 계급이 수행하는 연산 횟수")
    print(f"  O(1)         {constant(n):>8,}")
    print(f"  O(log n)     {logarithmic(n):>8,}")
    print(f"  O(n)         {linear(n):>8,}")
    print(f"  O(n log n)   {linearithmic(n):>8,}")
    print(f"  O(n^2)       {quadratic(n):>8,}")
    print(f"  O(2^n)       {exponential(n):>8,}")
    print(f"  O(n!)  (n=8) {factorial(8):>8,}")    # 16!은 너무 커서 8로 줄여 본다

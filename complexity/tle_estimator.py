"""'1초 ≈ 1억(10^8) 연산' 잣대로 입력 크기를 보고 복잡도를 고른다. (A-1)

코딩테스트의 첫 판단은 늘 "입력 크기 n을 보고 어떤 복잡도까지 허용되나"이다.
이 모듈은 복잡도와 n을 받아 '대략의 연산 횟수'를 어림하고, 1초 안에 드는지 판정한다.
(CPython 기준 보수적 어림 — 정확한 초가 아니라 '자릿수 감각'이 목적이다.)
"""

from math import log2, factorial as fac

OPS_PER_SECOND = 10 ** 8             # 대략적인 1초 처리량


def estimate_ops(complexity, n):
    """복잡도 이름과 n으로 '대략의 연산 횟수'를 어림한다.

    2^n·n!은 n이 조금만 커도 폭발하므로, 비교가 무의미해지는 지점에서 상한을 둔다.
    """
    if complexity == "O(1)":
        return 1
    if complexity == "O(log n)":
        return max(1, int(log2(n)))
    if complexity == "O(n)":
        return n
    if complexity == "O(n log n)":
        return n * max(1, int(log2(n)))
    if complexity == "O(n^2)":
        return n * n
    if complexity == "O(2^n)":
        return 2 ** n if n <= 60 else 2 ** 60
    if complexity == "O(n!)":
        return fac(n) if n <= 20 else fac(20)
    raise ValueError(f"모르는 복잡도: {complexity}")


def fits_in_time(complexity, n, seconds=1):
    """그 복잡도가 n에서 제한 시간 안에 드는지 판정한다."""
    return estimate_ops(complexity, n) <= OPS_PER_SECOND * seconds


def feasible_complexities(n, seconds=1):
    """주어진 n에서 제한 시간 안에 드는 복잡도 계급만 추려 돌려준다.

    예) n = 100,000 이면 O(n^2)은 빠지고 O(n log n) 이하만 남는다.
    """
    classes = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)", "O(n!)"]
    return [c for c in classes if fits_in_time(c, n, seconds)]


def max_n(complexity, seconds=1):
    """그 복잡도가 제한 시간 안에 감당하는 n의 상한을 이분 탐색으로 찾는다.

    O(1)·O(log n)처럼 사실상 무제한이면 None을 돌려준다.
    """
    budget = OPS_PER_SECOND * seconds
    if estimate_ops(complexity, 10 ** 9) <= budget:
        return None                  # 10억까지 봐도 한도 안 → 사실상 제한 없음
    lo, hi = 1, 10 ** 9
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if estimate_ops(complexity, mid) <= budget:
            lo = mid
        else:
            hi = mid - 1
    return lo


if __name__ == "__main__":
    print("복잡도별 '1초(≈1억 연산) 안에 드는' 입력 크기 n의 상한")
    for c in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)", "O(n!)"]:
        limit = max_n(c)
        shown = "사실상 제한 없음" if limit is None else f"n ≈ {limit:,}"
        print(f"  {c:<11} {shown}")
    print()
    for n in [1_000, 100_000, 10_000_000]:
        print(f"입력 n = {n:>12,} → 1초 안에 가능한 복잡도: {feasible_complexities(n)}")

"""알고리즘을 간결하게 푸는 파이썬 관용구 — 컴프리헨션·enumerate·zip. (A-2)

문법 강의가 아니라 '알고리즘 풀이를 짧고 또렷하게 쓰는 도구'로 본다.
세 관용구 모두 한 번 훑는 O(n)이라 빅오를 바꾸지는 않는다. 다만 의도가
한눈에 보이고 파이썬에선 보통 손으로 푼 반복문보다 약간 빠르다.
"""


def evens_squared(nums):
    """짝수만 골라 제곱한 리스트. 컴프리헨션 = 필터 + 변환 한 줄. 시간 O(n).

    예: evens_squared([1, 2, 3, 4]) -> [4, 16]
    """
    return [x * x for x in nums if x % 2 == 0]


def find_positions(nums, target):
    """target이 있는 모든 인덱스. enumerate로 (인덱스, 값)을 함께 본다. 시간 O(n).

    예: find_positions([5, 3, 5, 1, 5], 5) -> [0, 2, 4]
    """
    return [i for i, x in enumerate(nums) if x == target]


def dot_product(a, b):
    """같은 길이 두 벡터의 내적. zip으로 두 리스트의 짝을 맞춰 동시에 훑는다.

    예: dot_product([1, 2, 3], [4, 5, 6]) -> 32   (1*4 + 2*5 + 3*6)
    시간 O(n).
    """
    return sum(x * y for x, y in zip(a, b))


if __name__ == "__main__":
    print("evens_squared([1,2,3,4,5,6]):", evens_squared([1, 2, 3, 4, 5, 6]))
    print("find_positions('aXbXc' 속 X):", find_positions(list("aXbXc"), "X"))
    print("dot_product([1,2,3],[4,5,6]):", dot_product([1, 2, 3], [4, 5, 6]))

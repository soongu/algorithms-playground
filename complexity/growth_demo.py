"""입력 크기 n이 커질 때 '연산 횟수'가 어떻게 자라는지 직접 세어 보는 데모. (A-1)

같은 질문 — "이 배열에 중복된 값이 있나?" — 을 두 가지로 푼다.
  has_duplicate_pairs : 모든 (i, j) 쌍을 비교        → 시간 O(n^2) · 공간 O(1)
  has_duplicate_seen  : 한 번 훑으며 '본 값'을 기록    → 시간 O(n)  · 공간 O(n)

시간(초)은 컴퓨터마다 다르지만, '연산 횟수'는 알고리즘 자체의 성질이다.
그래서 각 함수는 (정답, 연산_횟수)를 함께 돌려줘서 n이 커질 때
연산이 몇 배로 자라는지 숫자로 보게 한다.

집합(set)이 평균 한 번에 조회되는 원리는 B-3(해시 테이블)에서 직접 구현한다.
여기서는 "한 번만 훑는 더 빠른 길이 있다"는 사실만 본다.
"""


def has_duplicate_pairs(nums):
    """모든 쌍을 비교해 중복을 찾는다. 시간 O(n^2) · 공간 O(1).

    (찾았는지, 비교한 횟수)를 돌려준다.
    중복이 전혀 없으면 n*(n-1)/2 번을 끝까지 비교한다 — 이게 최악의 경우다.
    """
    ops = 0
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            ops += 1                 # 비교 한 번 = 연산 한 번
            if nums[i] == nums[j]:
                return True, ops
    return False, ops


def has_duplicate_seen(nums):
    """한 번 훑으며 '이미 본 값' 집합에 있는지 확인한다. 시간 O(n) · 공간 O(n).

    (찾았는지, 처리한 원소 수)를 돌려준다.
    원소 하나당 한 번씩만 보므로, 중복이 없어도 딱 n번이면 끝난다.
    """
    ops = 0
    seen = set()
    for x in nums:
        ops += 1                     # 원소 하나당 처리 한 번
        if x in seen:
            return True, ops
        seen.add(x)
    return False, ops


if __name__ == "__main__":
    print(f"{'n':>8} | {'O(n^2) 비교 횟수':>16} | {'O(n) 처리 횟수':>14}")
    print("-" * 46)
    for n in [10, 100, 1000, 5000]:
        nums = list(range(n))              # 중복 없음 → 끝까지 다 보는 최악의 경우
        _, ops_quad = has_duplicate_pairs(nums)
        _, ops_lin = has_duplicate_seen(nums)
        print(f"{n:>8} | {ops_quad:>16,} | {ops_lin:>14,}")

"""선형 탐색의 최선·최악·평균을 '비교 횟수'로 본다. (A-1)

같은 알고리즘이라도 입력에 따라 빠를 때와 느릴 때가 있다.
빅오는 보통 '최악의 경우'를 기준으로 잡는다 — 입력이 가장 나쁠 때도
시간 안에 끝나야 안심할 수 있기 때문이다.
"""


def linear_search(nums, target):
    """앞에서부터 target을 찾는다. (찾은 위치, 비교 횟수)를 돌려준다.

    시간: 최선 O(1)  — 맨 앞에서 바로 발견
          최악 O(n)  — 맨 끝이거나 아예 없어서 끝까지 비교
          평균 O(n)  — 평균적으로도 n에 비례
    """
    ops = 0
    for i, x in enumerate(nums):
        ops += 1                     # 비교 한 번
        if x == target:
            return i, ops
    return -1, ops                   # 끝까지 못 찾음


def average_comparisons(n):
    """길이 n 배열에서 값이 무작위 위치에 있을 때의 평균 비교 횟수.

    위치 i(0-based)에 있으면 i+1번 비교 → 평균 (1+2+...+n)/n = (n+1)/2.
    상수배(1/2)를 떼고 보면 여전히 O(n)이다.
    """
    if n == 0:
        return 0
    total = n * (n + 1) // 2         # 1 + 2 + ... + n
    return total / n


if __name__ == "__main__":
    n = 100
    nums = list(range(n))
    print(f"길이 {n} 배열에서 선형 탐색 비교 횟수")
    print(f"  최선 (맨 앞):  {linear_search(nums, 0)[1]:>5} 번   → O(1)")
    print(f"  최악 (맨 끝):  {linear_search(nums, n - 1)[1]:>5} 번   → O(n)")
    print(f"  없음 (전부):   {linear_search(nums, -1)[1]:>5} 번   → O(n)")
    print(f"  평균:          {average_comparisons(n):>7} 번 → O(n)")

"""배열(리스트) 인덱싱·슬라이싱의 기본기. (A-2)

리스트는 코딩테스트의 가장 기본 그릇이다. 인덱스로 한 칸을 꺼내는 건
O(1)이지만, 슬라이싱은 잘라낸 길이만큼 '새' 리스트를 만든다는 걸 빅오로 본다.
"""


def rotate_left(nums, k):
    """리스트를 왼쪽으로 k칸 회전한다. 슬라이싱 두 조각을 이어 붙인다.

    예: rotate_left([1, 2, 3, 4, 5], 2) -> [3, 4, 5, 1, 2]
    시간 O(n) · 공간 O(n)  — 길이 n짜리 새 리스트가 만들어진다.
    """
    if not nums:
        return []
    k %= len(nums)                       # k가 길이보다 커도 한 바퀴로 접는다
    return nums[k:] + nums[:k]


def running_max(nums):
    """앞에서부터 '지금까지의 최댓값'을 차례로 기록한다.

    예: running_max([3, 1, 4, 1, 5]) -> [3, 3, 4, 4, 5]
    한 번만 훑으니 시간 O(n) · 공간 O(n).
    """
    result = []
    best = None
    for x in nums:
        best = x if best is None else max(best, x)
        result.append(best)
    return result

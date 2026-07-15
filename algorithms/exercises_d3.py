"""D-3 이진 탐색·매개변수 탐색 과제 풀이. (교안 D3-answers 예시답안의 정답 코드)

[기초] search_insert_position — 정렬 배열에서 값의 위치, 없으면 삽입될 위치 (lower_bound)
[응용] count_in_range        — 정렬 배열에서 [lo, hi] 범위에 든 원소 개수 (경계 두 번)
[심화] max_budget_cap        — 예산 배정 상한을 이분한다 (매개변수 탐색)
"""

from algorithms.binary_search import lower_bound, upper_bound


def search_insert_position(arr, target):
    """정렬된 arr에서 target의 위치를, 없으면 끼워 넣을 위치를 O(log n)에 반환한다.

    'target 이상이 처음 나오는 위치'가 곧 답이다 — 있으면 그 자리, 없으면 삽입될 자리다.
    그래서 lower_bound 하나로 끝난다(LeetCode 35 Search Insert Position).
    """
    return lower_bound(arr, target)


def count_in_range(arr, lo_val, hi_val):
    """정렬된 arr에서 lo_val 이상 hi_val 이하인 원소의 개수를 O(log n)에 센다.

    경계 두 번 — [lo_val 이상이 처음인 위치, hi_val 초과가 처음인 위치)의 폭이 곧 개수다.
    하나씩 세면 O(n)이지만 upper_bound - lower_bound면 O(log n)이다.
    """
    return upper_bound(arr, hi_val) - lower_bound(arr, lo_val)


def max_budget_cap(requests, total):
    """지방 요청 requests를 총예산 total 안에서 배정할 때, 최대 상한액을 반환한다(백준 2512).

    각 지방엔 min(요청액, 상한)만큼 배정한다. 요청 합이 예산 이내면 상한이 필요 없으니
    가장 큰 요청액이 답이다. 아니면 매개변수 탐색 — '상한을 cap으로 두면 총배정이 예산
    이내인가?'로 바꾼다. feasible(cap) = sum(min(r, cap)) <= total이고, cap이 커지면
    총배정도 커지니(단조) '되는 최대 cap'을 [0, max(requests)]에서 이분한다. O(log(max) × N).
    """
    if sum(requests) <= total:
        return max(requests)
    lo, hi = 0, max(requests)
    best = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        allocated = sum(min(r, mid) for r in requests)
        if allocated <= total:                   # 예산 안에 든다 → 상한을 더 올려 본다
            best = mid
            lo = mid + 1
        else:                                    # 넘는다 → 상한을 낮춘다
            hi = mid - 1
    return best

"""D-1 비교 기반 정렬 과제 풀이. (교안 D1-answers 예시답안의 정답 코드)

[기초] kth_smallest        — 정렬하면 순위 문제가 O(n log n)에 풀린다
[응용] quick_sort_mo3      — 중앙값 피벗(median-of-three)으로 퀵 정렬 최악 회피
[심화] count_inversions    — 병합 정렬의 merge 단계로 역순 쌍을 O(n log n)에 센다
"""

from algorithms.sorting import partition


def kth_smallest(nums, k):
    """nums에서 k번째(1부터)로 작은 값을 반환한다. 정렬 O(n log n) + 인덱싱 O(1).

    정렬해 두면 k번째로 작은 값은 그냥 인덱스 k-1이다. "순위 문제는 정렬로"의 표본.
    """
    return sorted(nums)[k - 1]


def quick_sort_mo3(arr):
    """중앙값 피벗 퀵 정렬 — 이미 정렬된 입력에서도 분할이 치우치지 않는다. 평균 O(n log n)."""
    a = list(arr)
    _quick_sort_mo3(a, 0, len(a) - 1)
    return a


def _quick_sort_mo3(a, lo, hi):
    if lo < hi:
        p = partition_mo3(a, lo, hi)
        _quick_sort_mo3(a, lo, p - 1)
        _quick_sort_mo3(a, p + 1, hi)


def partition_mo3(a, lo, hi):
    """처음·중간·끝 세 값의 중앙값을 피벗으로 골라 맨 끝으로 보낸 뒤 Lomuto 분할. O(n).

    피벗을 맨 끝으로 옮기고 나면, 나머지는 sorting.py의 partition을 그대로 쓴다.
    """
    mid = (lo + hi) // 2
    # 세 인덱스를 그 값 기준으로 정렬했을 때 가운데가 중앙값의 위치
    median_idx = sorted((lo, mid, hi), key=lambda idx: a[idx])[1]
    a[median_idx], a[hi] = a[hi], a[median_idx]   # 중앙값을 맨 끝(피벗 자리)으로
    return partition(a, lo, hi)


def count_inversions(nums):
    """i < j 인데 nums[i] > nums[j] 인 역순 쌍의 개수를 O(n log n)에 센다.

    병합 정렬을 돌리되, 합칠 때 오른쪽 값이 왼쪽 값보다 먼저 나오면 그 순간 왼쪽에
    남아 있던 원소 전부가 그 오른쪽 값과 역순 쌍을 이룬다 — 이걸 한 번에 더한다.
    """
    _, count = _sort_and_count(list(nums))
    return count


def _sort_and_count(a):
    if len(a) <= 1:
        return a, 0
    mid = len(a) // 2
    left, left_inv = _sort_and_count(a[:mid])
    right, right_inv = _sort_and_count(a[mid:])
    merged, split_inv = _merge_and_count(left, right)
    return merged, left_inv + right_inv + split_inv


def _merge_and_count(left, right):
    merged = []
    i = j = 0
    count = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
            count += len(left) - i          # 남은 왼쪽 원소들이 전부 역순 쌍
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, count

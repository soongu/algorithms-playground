"""공간 복잡도 — 입력 외에 '추가로' 쓰는 메모리를 잰다. (A-1)

같은 '뒤집기'를 두 가지로 푼다. 둘 다 시간은 O(n)이지만,
추가로 차지하는 메모리가 다르다 (시간↔공간 트레이드오프의 첫 맛).

  reverse_in_place : 입력 배열 안에서 양 끝을 맞바꾼다 → 추가 공간 O(1)
  reverse_copy     : 크기 n짜리 새 배열을 따로 만든다   → 추가 공간 O(n)
"""

import tracemalloc


def reverse_in_place(nums):
    """제자리 뒤집기 — 새 배열 없이 입력 안에서 양 끝을 맞바꾼다. 추가 공간 O(1).

    입력 리스트 자체를 고쳐서 그대로 돌려준다 (같은 객체).
    쓰는 추가 변수는 i, j 두 개뿐 — n과 무관하다.
    """
    i, j = 0, len(nums) - 1
    while i < j:
        nums[i], nums[j] = nums[j], nums[i]   # 임시 변수 없이 교환
        i, j = i + 1, j - 1
    return nums


def reverse_copy(nums):
    """복사 뒤집기 — 크기 n짜리 새 배열을 만들어 채운다. 추가 공간 O(n).

    원본은 건드리지 않고, 새 리스트를 만들어 돌려준다 (다른 객체).
    """
    result = []
    for x in reversed(nums):
        result.append(x)             # 원소 n개를 새 배열에 쌓는다
    return result


def peak_extra_bytes(fn, nums):
    """fn(데이터) 실행 중 '새로 할당된' 메모리의 정점(바이트)을 잰다.

    입력은 측정 시작 전에 미리 만들어 두고, 함수가 추가로 잡는 메모리만 본다.
    """
    data = list(nums)                # 입력 준비는 측정 밖에서
    tracemalloc.start()
    fn(data)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


if __name__ == "__main__":
    print(f"{'n':>9} | {'제자리 O(1)':>13} | {'복사 O(n)':>13}   (추가 메모리 정점, bytes)")
    print("-" * 56)
    for n in [1_000, 10_000, 100_000]:
        base = list(range(n))
        kept = peak_extra_bytes(reverse_in_place, base)
        made = peak_extra_bytes(reverse_copy, base)
        print(f"{n:>9,} | {kept:>13,} | {made:>13,}")

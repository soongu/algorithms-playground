"""투 포인터·누적합 — O(n²)로 훑던 구간 처리를 O(n)으로 끌어내린다. (D-4)

이진 탐색(D-3)이 '정렬된 배열을 절반씩 버려' O(log n)에 값을 찾았다면, 투 포인터는
'정렬된 배열의 양 끝에서 안쪽으로 조여' 두 수의 관계를 O(n)에 훑는다. 두 기법 모두
정렬을 발판으로 삼는다는 점이 같다.

  '1초 ≈ 1억 연산' 잣대로 보면, 두 수의 합을 이중 반복문으로 풀면 O(n²)이라 n=10만에서
  100억 번 → 시간 초과. 양 끝 투 포인터로 O(n)이면 10만 번, 순식간이다.

이 파일은 투 포인터의 세 결과 누적합을 담는다.

  ① 마주 보는 투 포인터   : 양 끝 → 안쪽. 정렬된 배열의 두 수의 합 (two_sum_sorted)
  ② 정렬 + 투 포인터      : 한 수를 고정하고 나머지 둘을 조인다. 세 수의 합 (three_sum)
  ③ 같은 방향 투 포인터   : slow/fast가 같은 쪽으로. 제자리 중복 제거 (remove_duplicates)
  ④ 누적합(prefix sum)   : 미리 더해 두고 빼서 구간 합을 O(1)에 (prefix_sum·range_sum)
                            + 해시와 만나면 구간 합 K 세기도 O(n) (count_subarrays_with_sum)

슬라이딩 윈도우(고정/가변)는 '같은 방향 투 포인터'의 한 갈래라, 실전 틀은
patterns/sliding_window.py에 따로 모았다.
"""

from collections import defaultdict


def two_sum_sorted(arr, target):
    """정렬된 arr에서 두 수의 합이 target인 인덱스 쌍 (i, j)를 반환한다(없으면 None).

    마주 보는 투 포인터 — lo를 맨 앞, hi를 맨 뒤에 두고 합을 본다. 정렬돼 있으니:
    - arr[lo] + arr[hi] == target : 찾았다.
    - 합이 target보다 작다 : 더 키워야 하니 lo를 오른쪽으로 (lo += 1)
    - 합이 target보다 크다 : 더 줄여야 하니 hi를 왼쪽으로  (hi -= 1)
    한 번 비교에 한 칸씩 좁히니 최대 n번, O(n) 시간·O(1) 공간. 이중 반복문 O(n²)를
    '정렬돼 있다'는 전제 하나로 O(n)까지 내린 게 투 포인터의 핵심이다.
    """
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        total = arr[lo] + arr[hi]
        if total == target:
            return (lo, hi)
        elif total < target:
            lo += 1
        else:
            hi -= 1
    return None


def three_sum(nums):
    """합이 0인 서로 다른 세 수의 조합을 모두 찾아 정렬해 반환한다(중복 삼중항 제거).

    정렬 + 투 포인터의 대표 문제(LeetCode 15). 먼저 정렬(O(n log n))해 두고, 한 수
    nums[i]를 고정한 뒤 그 오른쪽 구간에서 '합이 -nums[i]인 두 수'를 마주 보는 투 포인터로
    찾는다. 세 수를 삼중 반복문으로 다 뒤지면 O(n³)이지만, 정렬 덕에 안쪽 두 수를 O(n)에
    훑어 전체가 O(n²)로 준다.

    중복 제거가 까다로운 자리다. 고정 수(i)와 두 포인터(lo·hi) 모두, 같은 값이 이어지면
    건너뛴다. 시간 O(n²), 공간은 정렬본과 결과를 빼면 O(1)~O(log n).
    """
    nums = sorted(nums)
    n = len(nums)
    result = []
    for i in range(n - 2):
        if nums[i] > 0:                       # 가장 작은 수가 이미 양수면 합이 0일 수 없다
            break
        if i > 0 and nums[i] == nums[i - 1]:  # 고정 수 중복 건너뛰기
            continue
        lo, hi = i + 1, n - 1
        while lo < hi:
            total = nums[i] + nums[lo] + nums[hi]
            if total < 0:
                lo += 1
            elif total > 0:
                hi -= 1
            else:
                result.append([nums[i], nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:   # 두 포인터 중복 건너뛰기
                    lo += 1
                while lo < hi and nums[hi] == nums[hi + 1]:
                    hi -= 1
    return result


def remove_duplicates(arr):
    """정렬된 arr에서 중복을 제자리로 제거하고, 남은 유일값의 개수를 반환한다.

    같은 방향 투 포인터 — slow는 '유일값이 채워진 마지막 자리', fast는 '살펴보는 자리'.
    둘 다 왼쪽에서 오른쪽으로 나아간다. fast가 slow와 다른 값을 만나면 slow를 한 칸
    늘려 그 값을 옮겨 적는다. 배열을 한 번만 훑으니 O(n) 시간·O(1) 공간(새 배열 없이
    앞쪽 slot을 덮어쓴다). arr[:반환값]이 유일값 구간이다.
    """
    if not arr:
        return 0
    slow = 0
    for fast in range(1, len(arr)):
        if arr[fast] != arr[slow]:
            slow += 1
            arr[slow] = arr[fast]
    return slow + 1


def prefix_sum(arr):
    """누적합 배열을 만들어 반환한다. prefix[i] = arr[:i]의 합, 길이는 len(arr)+1.

    맨 앞에 0을 덧대(prefix[0] = 0) '앞에서부터 i개를 더한 값'을 미리 쌓아 둔다. 한 번
    훑으며 만드니 O(n). 이렇게 미리 더해 두면 어떤 구간 합이든 뺄셈 한 번(range_sum)으로
    끝난다. 내장으로는 itertools.accumulate가 같은 뜻이다(맨 앞 0만 직접 덧댄다).
    """
    prefix = [0]
    for x in arr:
        prefix.append(prefix[-1] + x)
    return prefix


def range_sum(prefix, i, j):
    """누적합 prefix로 arr[i:j](i 이상 j 미만) 구간의 합을 O(1)에 구한다.

    prefix[j] - prefix[i] = (앞에서 j개 합) - (앞에서 i개 합) = arr[i:j]의 합. 매번
    구간을 훑으면 질의마다 O(구간 길이)지만, 누적합을 한 번 O(n)에 만들어 두면 이후
    질의는 모두 O(1)이다. 구간 합을 여러 번 물어볼 때 결정적으로 빨라진다.
    """
    return prefix[j] - prefix[i]


def count_subarrays_with_sum(arr, k):
    """연속 부분 배열 중 합이 정확히 k인 것의 개수를 O(n)에 센다(음수·0 포함).

    누적합 + 해시(B-3에서 배운 dict)의 만남. 구간 arr[i:j]의 합은 prefix[j] - prefix[i]라,
    '합이 k' == 'prefix[j] - prefix[i] == k' == '앞선 어떤 prefix[i] == prefix[j] - k'다.
    그래서 왼쪽에서 오른쪽으로 누적합(running)을 굴리며, 지금까지 본 누적합의 빈도를
    dict에 쌓아 두고 (running - k)가 몇 번 나왔는지 즉시 더한다. 누적합을 두 번 반복문으로
    빼 보면 O(n²)이지만, 해시로 '필요한 값이 몇 번 나왔나'를 O(1)에 물어 전체가 O(n).

    seen[0] = 1로 시작하는 건, '앞에서부터 통째로'가 답이 되는 경우(prefix 자체가 k)를
    세기 위한 빈 접두(prefix[0] = 0) 한 개다. 시간 O(n), 공간 O(n).
    """
    seen = defaultdict(int)
    seen[0] = 1
    running = 0
    count = 0
    for x in arr:
        running += x
        count += seen[running - k]      # 합이 k인 구간의 왼쪽 끝 후보 수
        seen[running] += 1
    return count

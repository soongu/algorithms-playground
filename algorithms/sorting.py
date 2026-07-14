"""정렬(sorting) — 뒤죽박죽인 데이터를 규칙에 맞게 줄 세우는 알고리즘. (D-1 비교 정렬 · D-2 선형 정렬)

지금까지(A~C)는 데이터를 담는 '그릇'(자료구조)을 만들었다. 이제 그 위에서 도는
'알고리즘'으로 넘어온다. 그 첫걸음이 정렬이다. 정렬은 그 자체로 끝나지 않고,
정렬된 배열을 절반씩 좁히는 이진 탐색(D-3)과 양 끝에서 조여 오는 투 포인터(D-4)의
발판이 된다.

정렬을 볼 때는 늘 세 가지 잣대로 견준다.

  ① 안정성(stable) : 값이 같은 원소들의 원래 순서가 정렬 뒤에도 지켜지는가
  ② 제자리(in-place): 입력 배열 말고 추가로 쓰는 공간이 O(1)인가
  ③ 비교(comparison): 원소끼리 크기를 '비교'해서 자리를 정하는가

이 파일은 비교 기반 정렬(D-1)에 더해, 비교를 아예 하지 않아 O(n)까지 내려가는
계수·기수 정렬(D-2)도 함께 담는다. 두 선형 정렬의 빅오는 아래 각 함수 docstring에 있고,
실전에서 쓰는 내장 sorted()·list.sort()·key 는 교안(D-2)에서 본격적으로 다룬다.

  ┌──────────────┬──────────────┬──────────────┬────────┬────────┐
  │ 정렬          │ 평균 시간     │ 최악 시간     │ 공간    │ 안정성  │
  ├──────────────┼──────────────┼──────────────┼────────┼────────┤
  │ 버블 정렬      │ O(n²)        │ O(n²)        │ O(1)   │ 안정    │
  │ 선택 정렬      │ O(n²)        │ O(n²)        │ O(1)   │ 불안정  │
  │ 삽입 정렬      │ O(n²)        │ O(n²)        │ O(1)   │ 안정    │  (최선 O(n))
  │ 병합 정렬      │ O(n log n)   │ O(n log n)   │ O(n)   │ 안정    │
  │ 퀵 정렬        │ O(n log n)   │ O(n²)        │ O(log n)│ 불안정 │
  │ 힙 정렬        │ O(n log n)   │ O(n log n)   │ O(n)   │ 불안정  │
  └──────────────┴──────────────┴──────────────┴────────┴────────┘

'1초 ≈ 1억 연산' 잣대로 보면, n=100,000일 때 O(n²)는 100억 연산(약 100초)으로 시간
초과지만 O(n log n)은 약 170만 연산으로 순식간이다. 그래서 실전 정렬은 늘 O(n log n)이다.

아래 함수는 모두 입력을 바꾸지 않고 '정렬된 새 리스트'를 돌려준다(원본 보존을 위해
사본 한 장을 뜬다). 각 정렬의 '제자리' 여부는 그 사본을 어떻게 다루는지를 가리킨다.
원리를 직접 짜서 본 뒤, 실전 코테에선 C로 구현돼 더 빠르고 버그가 없는 내장
정렬(sorted()/list.sort())을 쓴다(D-2).
"""


def bubble_sort(arr):
    """버블 정렬 — 인접한 두 원소를 비교해 큰 것을 뒤로 밀어 올린다. O(n²)·안정·제자리 O(1).

    한 바퀴 돌 때마다 가장 큰 값이 물거품처럼 맨 뒤로 떠오른다(bubble up). 다음 바퀴는
    이미 제자리를 찾은 맨 뒤 하나를 빼고 돈다. 'swapped' 플래그로 한 바퀴 동안 교환이
    한 번도 없으면 이미 정렬된 것이라 곧장 멈춘다 — 그래서 이미 정렬된 입력은 O(n).
    """
    a = list(arr)
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):          # 이미 뒤로 간 i개는 건드리지 않는다
            if a[j] > a[j + 1]:             # 왼쪽이 더 크면 자리를 바꿔 뒤로 민다
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:                     # 한 바퀴 동안 교환 0회 → 이미 정렬됨
            break
    return a


def selection_sort(arr):
    """선택 정렬 — 남은 부분에서 최솟값을 골라 맨 앞으로 보낸다. 항상 O(n²)·불안정·제자리 O(1).

    교환은 한 바퀴에 딱 한 번(최대 n-1회)뿐이라 '쓰기'가 비싼 환경에 유리하지만,
    최솟값을 찾으려 매번 남은 전부를 훑으니 비교는 늘 n²/2회 — 입력이 이미 정렬돼
    있어도 최선이 O(n²)다. 멀리 있는 값과 통째로 자리를 바꾸므로 안정적이지 않다.
    """
    a = list(arr)
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):           # i 뒤에서 가장 작은 값의 위치를 찾는다
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]  # 찾은 최솟값을 i 자리로 (한 번만 교환)
    return a


def insertion_sort(arr):
    """삽입 정렬 — 정렬된 앞부분에 새 원소를 제자리에 끼워 넣는다. 최선 O(n)·최악 O(n²)·안정·제자리 O(1).

    카드를 손에 정렬하듯, 왼쪽은 늘 정렬된 상태로 두고 새 원소(key)를 그 안 알맞은
    자리에 밀어 넣는다. key보다 큰 값들만 오른쪽으로 한 칸씩 밀면 되니, 거의 정렬된
    입력에선 미는 횟수가 적어 O(n)에 가깝다. 이 성질 덕에 파이썬 내장 정렬(Timsort)도
    작은 조각은 삽입 정렬로 처리한다. 같은 값은 앞뒤가 안 바뀌어 안정 정렬이다.
    """
    a = list(arr)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:        # key보다 큰 값들을 오른쪽으로 한 칸씩 민다
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key                      # 큰 값들이 비켜준 자리에 key를 놓는다
    return a


def merge_sort(arr):
    """병합 정렬 — 반으로 쪼개 각각 정렬한 뒤 합친다(분할정복). O(n log n)·안정·공간 O(n).

    '더 못 쪼갤 때까지 나누고(divide), 정렬하며 되돌아온다(conquer)'는 분할정복의
    대표 주자다(이 사고법은 E-3에서 본격적으로 다룬다). 쪼개는 깊이가 log n, 각 깊이에서
    합치는 데 O(n)이라 O(n log n)이 늘 보장된다(최악에도 흔들리지 않는다). 대신 합칠 때
    임시 리스트가 필요해 추가 공간 O(n)을 쓴다.
    """
    a = list(arr)
    if len(a) <= 1:                         # 원소 0~1개는 이미 정렬된 상태 (종료 조건)
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])              # 왼쪽 절반을 정렬
    right = merge_sort(a[mid:])             # 오른쪽 절반을 정렬
    return merge(left, right)               # 정렬된 두 조각을 하나로 합친다


def merge(left, right):
    """정렬된 두 리스트를 정렬된 하나로 합친다. O(n).

    양쪽 맨 앞을 견줘 작은 쪽을 먼저 담는다. 값이 같으면 왼쪽을 먼저 담아(<=)
    원래 순서를 지키므로 병합 정렬이 안정 정렬이 된다.
    """
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:            # 같을 때 왼쪽 먼저 → 안정성 보장
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])                # 한쪽이 남으면 통째로 이어 붙인다
    merged.extend(right[j:])
    return merged


def quick_sort(arr):
    """퀵 정렬 — 피벗을 기준으로 작은 것/큰 것으로 가른 뒤 각각 정렬. 평균 O(n log n)·최악 O(n²)·불안정.

    피벗 하나를 정해 그보다 작은 값은 왼쪽, 큰 값은 오른쪽으로 모으면(partition) 피벗은
    정렬된 제자리에 놓인다. 그 좌우를 같은 방식으로 재귀 정렬한다. 임시 배열 없이 배열
    안에서 자리를 바꿔 가며(제자리) 정렬해 병합 정렬보다 상수 계수가 작고 빠르다. 추가
    공간은 재귀 스택 O(log n)뿐. 다만 피벗이 매번 한쪽 끝값이면(이미 정렬된 입력 등)
    분할이 1:(n-1)로 치우쳐 최악 O(n²)로 무너진다.
    """
    a = list(arr)
    _quick_sort(a, 0, len(a) - 1)
    return a


def _quick_sort(a, lo, hi):
    """a[lo..hi] 구간을 제자리에서 퀵 정렬한다(재귀 헬퍼)."""
    if lo < hi:
        p = partition(a, lo, hi)           # 피벗을 제자리에 놓고 그 위치를 받는다
        _quick_sort(a, lo, p - 1)          # 피벗 왼쪽(작은 값들)
        _quick_sort(a, p + 1, hi)          # 피벗 오른쪽(큰 값들)


def partition(a, lo, hi):
    """맨 끝 원소를 피벗 삼아 작은 값을 왼쪽으로 모으고 피벗을 제자리에 놓는다(Lomuto). O(n).

    i는 '피벗보다 작은 값들의 마지막 자리'를 가리킨다. j로 훑다가 피벗 이하를 만나면
    i를 한 칸 늘려 그 자리로 당겨 온다. 끝나면 피벗을 i+1로 보내 좌(작음)/우(큼)를 가른다.
    """
    pivot = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]       # 피벗을 작은/큰 무리의 경계로 옮긴다
    return i + 1


def heap_sort(arr):
    """힙 정렬 — 다 넣고 하나씩 빼면 정렬된다. O(n log n)·공간 O(n)·불안정.

    C-2에서 본 힙의 성질을 그대로 쓴다 — 최소 힙은 늘 가장 작은 값이 맨 위라, 전부
    넣은(heapify: O(n)) 뒤 하나씩 빼면(heappop: O(log n)) 오름차순으로 나온다. 완전
    이진트리라 높이가 늘 log n으로 균형이 보장돼, 퀵 정렬과 달리 최악에도 O(n log n)이다.
    여기선 직접 짠 MinHeap 대신 실전용 표준 라이브러리 heapq를 그대로 쓴다.
    """
    import heapq
    a = list(arr)
    heapq.heapify(a)                        # 리스트를 최소 힙으로 O(n)
    return [heapq.heappop(a) for _ in range(len(a))]   # 하나씩 빼면 오름차순 O(n log n)


# ── D-2: 비교를 하지 않는 선형 정렬 (계수·기수) ──────────────────────────────
# 비교 정렬은 아무리 잘해도 O(n log n)이 한계다('비교의 벽'). 원소끼리 비교하는 대신
# 값 자체를 열쇠로 쓰면 이 벽을 넘어 O(n)에 정렬할 수 있다. 대신 값이 '정수'이고 그
# 범위가 좁아야 한다는 조건이 붙는다.


def counting_sort(arr):
    """계수 정렬 — 각 값이 몇 번 나오는지 세어 O(n+k)에 줄 세운다. 비교 0회·안정·공간 O(n+k).

    원소끼리 크기를 비교하지 않는다. 대신 '개수 배열(count)'에 값마다 등장 횟수를 세고,
    작은 값부터 그 횟수만큼 다시 펼치면 정렬이 끝난다. k = (최댓값 - 최솟값 + 1)이 값의
    범위이고, 시간·공간이 모두 O(n+k)라 범위가 좁을 때만 빠르다 — 값이 10억까지 벌어지면
    개수 배열이 10억 칸이라 O(n)이 무너진다. 정수 전용(실수·문자열엔 못 쓴다).
    """
    a = list(arr)
    if not a:
        return a
    lo, hi = min(a), max(a)
    k = hi - lo + 1                         # 값의 범위: 개수 배열의 칸 수
    count = [0] * k
    for x in a:
        count[x - lo] += 1                  # 최솟값을 0번 칸으로 당겨 값을 칸에 센다
    out = []
    for i in range(k):                      # 작은 값(0번 칸)부터 개수만큼 펼친다
        out.extend([i + lo] * count[i])
    return out


def radix_sort(arr):
    """기수 정렬 — 낮은 자릿수부터 자릿수별로 안정 정렬을 반복한다. O(d·(n+k))·안정·공간 O(n).

    음이 아닌 정수 전용. 1의 자리, 10의 자리, 100의 자리… 순으로(LSD, 최하위 자리부터)
    각 자릿수를 기준으로 안정 계수 정렬을 d번(가장 긴 수의 자릿수) 돌린다. 각 단계가
    '안정'이어야 앞서 맞춰 둔 아랫자리 순서가 흐트러지지 않는다. 자릿값은 늘 0~9라
    k=10 상수여서, 자릿수 d가 작으면 사실상 O(n)처럼 동작한다.
    """
    a = list(arr)
    if not a:
        return a
    if min(a) < 0:                          # 음수는 자릿값 개념이 흔들려 이 구현 밖이다
        raise ValueError("radix_sort는 음이 아닌 정수만 지원한다")
    max_val = max(a)
    exp = 1                                 # 지금 보는 자릿수의 자릿값(1·10·100…)
    while max_val // exp > 0:               # 가장 긴 수의 자릿수만큼 반복
        a = _counting_sort_by_digit(a, exp)
        exp *= 10
    return a


def _counting_sort_by_digit(a, exp):
    """exp 자릿수(1·10·100…)를 기준으로 안정 계수 정렬한다(기수 정렬의 한 단계). O(n+10).

    누적 개수(cumulative count)로 각 원소가 놓일 '끝 위치'를 정하고, 입력을 뒤에서부터
    훑어 그 자리에 놓는다. 뒤에서부터 놓아야 같은 자릿값끼리 원래 순서가 지켜진다(안정).
    """
    n = len(a)
    out = [0] * n
    count = [0] * 10                        # 자릿값은 0~9 열 칸
    for x in a:
        count[(x // exp) % 10] += 1         # 이 자릿수의 값이 몇 번 나오나
    for d in range(1, 10):
        count[d] += count[d - 1]            # 누적합 → 각 자릿값이 끝나는 위치
    for x in reversed(a):                   # 뒤에서부터 놓아 안정성을 지킨다
        d = (x // exp) % 10
        count[d] -= 1
        out[count[d]] = x
    return out


if __name__ == "__main__":
    # uv run python algorithms/sorting.py — 여덟 정렬이 같은 답을 내는지 눈으로 확인
    sample = [5, 2, 9, 1, 5, 6]
    for name, fn in [
        ("bubble", bubble_sort), ("selection", selection_sort),
        ("insertion", insertion_sort), ("merge", merge_sort),
        ("quick", quick_sort), ("heap", heap_sort),
        ("counting", counting_sort), ("radix", radix_sort),   # D-2 선형 정렬
    ]:
        print(f"{name:10s} {sample} -> {fn(sample)}")
    print("원본 보존:", sample)              # 입력은 그대로여야 한다

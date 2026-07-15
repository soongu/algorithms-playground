"""이진 탐색(binary search) — 정렬된 공간을 절반씩 버려 O(log n)에 찾는다. (D-3)

정렬(D-1·D-2)은 그 자체가 목적이 아니라 '다음 알고리즘의 발판'이라고 했다. 그 발판
위에 올리는 첫 무기가 이진 탐색이다. 정렬된 배열이라면, 가운데를 하나 찍어 보고 찾는
값과 견주면 '왼쪽 절반' 아니면 '오른쪽 절반'을 통째로 버릴 수 있다. 한 번 비교에 후보가
반으로 줄어드니, n개를 훑어도 약 log₂n번이면 끝난다.

  '1초 ≈ 1억 연산' 잣대로 보면, 선형 탐색 O(n)은 n=10억일 때 10초(시간 초과)지만,
  이진 탐색 O(log n)은 log₂(10억) ≈ 30번. 순식간이다. 대신 '정렬돼 있어야 한다'가 값이다.

이 파일은 세 결의 이진 탐색을 담는다.

  ① 기본 이진 탐색      : 값이 '있나/없나'를 O(log n)에 (binary_search)
  ② 경계 탐색           : 그 값이 '처음 나오는 위치/초과가 처음인 위치'를 (lower/upper_bound)
  ③ 매개변수 탐색       : '답 자체'를 이분한다 — 최적화 문제를 결정 문제로 바꿔서
                          (max_cut_length·max_tree_cut_height)

경계 탐색은 파이썬 내장 bisect(bisect_left=lower_bound, bisect_right=upper_bound)와
결과가 같다. 원리를 직접 짜서 off-by-one(경계 하나 차이)의 정체를 본 뒤, 실전 코테에선
C로 구현돼 더 빠르고 버그가 없는 bisect를 쓴다.

매개변수 탐색(parametric search)의 핵심은 발상의 전환이다. "가장 길게 자르면 몇일까?"
같은 최적화 문제를 곧장 풀기는 어렵지만, "길이 L로 자르면 N개가 나오나?"라는 예/아니오
결정 문제로 바꾸면, 그 답(L)을 두고 이분 탐색을 돌릴 수 있다. 판정이 단조롭기(L이 커지면
개수는 줄기만) 때문에 '되는 최댓값'을 O(log(범위) × 판정비용)에 찾는다.
"""


def binary_search(arr, target):
    """정렬된 arr에서 target의 인덱스를 반환한다(없으면 -1). O(log n) 시간·O(1) 공간.

    lo와 hi로 '아직 후보인 구간'을 잡고, 가운데 mid를 target과 견줘 절반을 버린다.
    - arr[mid] == target : 찾았다.
    - arr[mid] <  target : target은 오른쪽에 있다 → lo = mid + 1
    - arr[mid] >  target : target은 왼쪽에 있다  → hi = mid - 1
    구간이 빌 때(lo > hi)까지 못 찾으면 없는 값이다. 경계가 닫힌 구간 [lo, hi]라
    조건은 'lo <= hi', 버릴 때 mid를 다시 후보에 넣지 않으려 ±1을 붙이는 게 off-by-one의 핵심.
    """
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def lower_bound(arr, target):
    """arr에서 target '이상'이 처음 나오는 위치를 반환한다. O(log n). (bisect_left와 동일)

    값을 찾는 게 아니라 '경계'를 찾는다. 반열린 구간 [lo, hi)로 잡고 hi를 len(arr)에서
    시작한다(삽입 위치가 맨 끝일 수 있으므로). arr[mid] < target이면 mid는 답이 될 수
    없으니 lo = mid + 1로 버리고, 아니면(>=) mid도 후보라 hi = mid로 남긴다. 중복이 있어도
    가장 왼쪽 경계로 수렴한다. 없는 값이면 '끼워 넣을 자리'를 돌려준다.
    """
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(arr, target):
    """arr에서 target '초과'가 처음 나오는 위치를 반환한다. O(log n). (bisect_right와 동일)

    lower_bound와 부등호 하나만 다르다. arr[mid] <= target이면 mid까지는 버리고
    (lo = mid + 1), target보다 커야(>)비로소 후보로 남긴다(hi = mid). 그래서 같은 값들의
    '오른쪽 끝 다음'으로 수렴한다.
    """
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def count_occurrences(arr, target):
    """정렬된 arr에 target이 몇 개 있는지 O(log n)에 센다. upper_bound - lower_bound.

    같은 값이 뭉쳐 있는 구간의 [처음, 끝+1)을 두 번의 경계 탐색으로 집으면, 그 폭이 곧
    개수다. 하나하나 세면 O(n)이지만 경계 두 번이면 O(log n)이다.
    """
    return upper_bound(arr, target) - lower_bound(arr, target)


def max_cut_length(cables, n):
    """길이가 cables인 랜선들을 같은 길이로 잘라 n개 이상 만들 때, 최대 길이를 반환한다.

    매개변수 탐색 — '최대 길이'(최적화)를 곧장 구하는 대신, '길이 L로 자르면 n개가 나오나?'
    라는 결정 문제로 바꾼다. 판정은 feasible(L) = sum(c // L) >= n. L이 커지면 조각 수는
    줄기만 하니(단조), 되는 L 중 '가장 큰' 값을 답의 범위 [1, max(cables)]에서 이분한다.

    시간: O(log(max) × K), 공간 O(1). K는 랜선 개수. 파이썬 정수라 오버플로 걱정은 없다.
    """
    lo, hi = 1, max(cables)
    best = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        pieces = sum(c // mid for c in cables)   # 길이 mid로 자를 때 나오는 조각 수
        if pieces >= n:                          # 충분하다 → 더 길게 잘라 본다
            best = mid
            lo = mid + 1
        else:                                    # 모자란다 → 더 짧게
            hi = mid - 1
    return best


def max_tree_cut_height(trees, m):
    """높이가 trees인 나무들을 절단기 높이 H로 잘라 m 이상 얻을 때, 최대 H를 반환한다.

    랜선 자르기와 같은 틀, 판정 함수만 다르다. 높이 H로 자르면 얻는 나무 총량은
    sum(t - H for t in trees if t > H). feasible(H) = 그 총량 >= m이고, H가 커지면 총량은
    줄기만 하니(단조) '되는 최대 H'를 [0, max(trees)]에서 이분한다. H는 0일 수도 있어
    범위가 1이 아니라 0에서 시작한다.

    시간: O(log(max) × N), 공간 O(1).
    """
    lo, hi = 0, max(trees)
    best = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        harvested = sum(t - mid for t in trees if t > mid)
        if harvested >= m:                       # 충분히 얻는다 → 절단기를 더 높인다
            best = mid
            lo = mid + 1
        else:                                    # 모자란다 → 더 낮춘다
            hi = mid - 1
    return best


# ── 내장 bisect 대조(실전 트랙) ─────────────────────────────────
# 직접 짠 lower_bound·upper_bound는 아래 내장과 결과가 같다.
#   bisect.bisect_left(arr, x)   ==  lower_bound(arr, x)
#   bisect.bisect_right(arr, x)  ==  upper_bound(arr, x)
#   bisect.insort(arr, x)        →  정렬을 유지하며 삽입(삽입 자체는 O(n))
# 실전 코테에선 이 세 줄이면 경계 탐색이 끝난다. 원리는 위에서 손으로 봤으니 믿고 쓴다.

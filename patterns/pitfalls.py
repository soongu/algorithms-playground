"""코딩테스트에서 자주 틀리는 함정 모음 — 틀린 판과 고친 판을 나란히. (F-3)

풀이 논리는 맞는데 채점에서 떨어지는 경우가 있다. 원인은 대개 알고리즘이 아니라
'경계'다. 여기 모은 함정은 전부 그런 자리다 — 평범한 입력에서는 멀쩡히 통과하고
딱 한 지점에서만 무너진다. 그래서 눈으로 코드를 읽어서는 안 잡히고, 경계 입력을
직접 넣어 봐야 잡힌다.

  ① 깊이 함정  : 재귀가 입력 크기만큼 깊어져 RecursionError
                 (recursive_sum_to · dfs_recursive)
  ② 경계 함정  : 범위 끝에서 한 칸 어긋난다 (binary_search_wrong)
  ③ 빈 입력    : 원소가 없거나 하나뿐일 때 터진다 (max_gap_wrong)
  ④ 초깃값     : 답이 전부 음수면 0으로 잡은 초깃값이 정답을 가린다
                 (max_subarray_sum_wrong)
  ⑤ 중복 값    : 같은 값이 두 번 나올 때만 틀린다 (second_largest_wrong)
  ⑥ 음수 나눗셈: 파이썬 //는 0이 아니라 아래쪽으로 버린다
                 (divide_toward_zero_wrong)

각 함정의 `_wrong`은 '그럴듯해 보이지만 틀린' 판이고, `_fixed`가 고친 판이다.
두 판을 같은 입력에 넣어 보면 어디서 갈리는지가 바로 보인다.

    입력 대부분          경계 입력 하나
    ┌──────────┐        ┌──────────┐
    │ _wrong   │ 정답    │ _wrong   │ 오답 또는 예외
    │ _fixed   │ 정답    │ _fixed   │ 정답
    └──────────┘        └──────────┘
         통과                여기서 떨어진다
"""

import math
import sys
from contextlib import contextmanager

# 재귀 깊이를 가늠할 때 남겨 두는 여유분. 파이썬 인터프리터와 우리 함수 바깥의
# 호출들이 이미 스택을 조금 쓰고 있어서, 예상 깊이에 딱 맞추면 아슬아슬하다.
RECURSION_MARGIN = 100

# 한도를 올려서 버틸 만한 상한. 이보다 깊어질 것 같으면 한도를 올리는 대증요법
# 대신 반복문으로 갈아타는 게 안전하다 — 파이썬 호출 스택은 프레임 하나가 무겁다.
SAFE_RAISE_MAX = 100_000


# ─────────────────────────────────────────────────────────────
# ① 깊이 함정 — 재귀가 입력 크기만큼 깊어질 때
# ─────────────────────────────────────────────────────────────


def recursive_sum_to(n):
    """1부터 n까지 더한 값을 재귀로 구한다 — 깊이가 n이라 큰 n에서 터진다.

    시간 O(n) · 공간 O(n) (호출 스택이 n단 쌓인다)

    논리는 완벽하다. 문제는 n이 곧 재귀 깊이라는 것. 파이썬 기본 한도가 1000
    언저리라 n이 수천만 돼도 RecursionError가 난다. 코딩테스트 입력이 n ≤ 100,000
    이면 이 풀이는 손도 못 대고 떨어진다.
    """
    if n == 0:
        return 0
    return n + recursive_sum_to(n - 1)


def iterative_sum_to(n):
    """같은 값을 반복문으로 구한다 — 깊이 개념이 없어 n이 아무리 커도 안전하다.

    시간 O(n) · 공간 O(1)

    재귀를 반복으로 바꾸면 호출 스택을 쓰지 않으니 한도와 무관해진다. 공간도
    O(n)에서 O(1)로 준다. (물론 이 합은 n*(n+1)//2로 O(1)에 끝나지만, 여기서
    보려는 건 '깊이가 사라진다'는 점이다.)
    """
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def dfs_recursive(graph, start, visited=None, order=None):
    """재귀로 DFS를 돌며 방문 순서를 반환한다 — 그래프가 길면 깊이에서 터진다.

    시간 O(V+E) · 공간 O(V) (호출 스택이 최악일 때 정점 수만큼 쌓인다)

    실전에서 깊이 함정이 가장 자주 나타나는 얼굴이다. 정점이 한 줄로 이어진
    그래프(또는 한쪽으로 치우친 트리)면 재귀 깊이가 정점 수를 그대로 따라간다.
    """
    if visited is None:
        visited, order = set(), []
    visited.add(start)
    order.append(start)
    for nxt in graph[start]:
        if nxt not in visited:
            dfs_recursive(graph, nxt, visited, order)
    return order


def dfs_iterative(graph, start):
    """같은 DFS를 명시적 스택으로 돌린다 — 깊이 한도와 무관하고 순서도 같다.

    시간 O(V+E) · 공간 O(V) (직접 만든 스택. 호출 스택은 쓰지 않는다)

    재귀가 자동으로 쓰던 호출 스택을 우리가 리스트로 직접 들고 있는 것뿐이라
    하는 일은 똑같다. 이웃을 뒤집어 넣는(reversed) 이유는 스택이 마지막에 넣은
    것부터 꺼내기 때문 — 그래야 재귀와 같은 순서가 나온다.
    """
    visited, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for nxt in reversed(graph[node]):
            if nxt not in visited:
                stack.append(nxt)
    return order


def make_chain_graph(n):
    """0 → 1 → 2 → … → n-1로 한 줄로 이어진 그래프를 만든다(깊이 함정 재현용).

    시간 O(n) · 공간 O(n)
    """
    return {i: ([i + 1] if i + 1 < n else []) for i in range(n)}


@contextmanager
def recursion_limit(new_limit):
    """재귀 깊이 한도를 잠시 올렸다가 블록을 벗어나면 반드시 원래대로 되돌린다.

    시간 O(1) · 공간 O(1)

    한도를 올린 채 두면 그 뒤에 도는 다른 코드까지 영향을 받는다. 되돌리는 일을
    finally에 맡겨야 중간에 예외가 나도 한도가 원상 복구된다.

        with recursion_limit(20000):
            recursive_sum_to(5000)

    한도를 올리는 건 어디까지나 '1000보다 조금 더 깊은' 재귀를 위한 것이다.
    수십만 단계가 필요하면 한도가 아니라 실제 스택 메모리가 바닥나므로,
    그때는 반복문으로 바꾸는 게 유일한 답이다.
    """
    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(new_limit)
    try:
        yield
    finally:
        sys.setrecursionlimit(old_limit)


def estimate_recursion_depth(shape, n):
    """입력의 '모양'과 크기 n으로 재귀가 최대 몇 단계까지 내려갈지 가늠한다.

    시간 O(1) · 공간 O(1)

    코드를 짜기 전에 이 값을 먼저 어림해 보는 습관이 깊이 함정을 막는다.

      "chain"         한 줄로 이어진 그래프·한쪽으로 치우친 트리 → n
      "balanced_tree" 균형 잡힌 이진 트리 → 약 log2(n) + 1
      "grid"          r×c 격자를 전부 훑는 경우 → 최악에 칸 수 전체 (n = r*c)
      "binary_split"  절반씩 쪼개는 분할정복 → 약 log2(n) + 1
    """
    if n <= 0:
        return 0
    if shape in ("chain", "grid"):
        return n
    if shape in ("balanced_tree", "binary_split"):
        return math.floor(math.log2(n)) + 1
    raise ValueError(f"모르는 모양입니다: {shape}")


def recursion_strategy(shape, n, limit=None):
    """예상 깊이를 보고 재귀를 그대로 둘지, 한도를 올릴지, 반복으로 바꿀지 고른다.

    시간 O(1) · 공간 O(1)

    반환값
      "as-is"               지금 한도 안에 여유 있게 든다. 재귀 그대로 간다
      "raise-limit"         한도만 올리면 된다
      "switch-to-iteration" 너무 깊다. 한도를 올려도 위험하니 반복문으로 바꾼다
    """
    if limit is None:
        limit = sys.getrecursionlimit()
    depth = estimate_recursion_depth(shape, n)
    if depth + RECURSION_MARGIN <= limit:
        return "as-is"
    if depth <= SAFE_RAISE_MAX:
        return "raise-limit"
    return "switch-to-iteration"


# ─────────────────────────────────────────────────────────────
# ② 경계 함정 — 범위 끝에서 한 칸 어긋난다
# ─────────────────────────────────────────────────────────────


def binary_search_wrong(arr, target):
    """정렬된 배열에서 target의 인덱스를 찾는다 — 오른쪽 끝이 한 칸 넘쳐 있다.

    시간 O(log n) · 공간 O(1)

    right를 len(arr)로 잡았다(len(arr) - 1이어야 한다). 배열 안에 있는 값을
    찾을 때는 멀쩡히 맞는데, target이 모든 원소보다 크면 left가 len(arr)까지
    밀려 arr[len(arr)]를 읽고 IndexError가 난다. '없는 값을 찾는' 입력이
    테스트 케이스에 하나라도 있으면 그때 터진다.
    """
    left, right = 0, len(arr)
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_fixed(arr, target):
    """같은 이진 탐색 — 오른쪽 끝을 len(arr) - 1로 잡아 범위를 벗어나지 않는다.

    시간 O(log n) · 공간 O(1)

    탐색 범위를 '실제로 읽어도 되는 인덱스'로만 잡는 게 핵심이다. 없는 값이면
    left가 right를 지나쳐 반복이 끝나고 -1을 돌려준다.
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


# ─────────────────────────────────────────────────────────────
# ③ 빈 입력 / n=1 함정
# ─────────────────────────────────────────────────────────────


def max_gap_wrong(arr):
    """이웃한 두 원소의 차이 중 최댓값을 구한다 — 원소가 1개 이하면 터진다.

    시간 O(n) · 공간 O(1)

    원소가 하나면 비교할 이웃 쌍이 없어 max()에 빈 것이 넘어가고, max()는 빈
    것을 받으면 ValueError를 낸다. n ≥ 2를 은근히 가정한 코드다 — 문제에
    'n은 1일 수도 있다'가 적혀 있으면 여기서 떨어진다.
    """
    return max(arr[i + 1] - arr[i] for i in range(len(arr) - 1))


def max_gap_fixed(arr):
    """같은 최대 차이 — 비교할 쌍이 없으면 0을 돌려준다.

    시간 O(n) · 공간 O(1)

    max()에 무엇이든 넘기기 전에 '넘길 것이 있는지' 먼저 확인한다. 빈 입력과
    n=1을 앞에서 걸러 주는 한 줄이 이런 함정을 통째로 막는다.
    """
    if len(arr) < 2:
        return 0
    return max(arr[i + 1] - arr[i] for i in range(len(arr) - 1))


# ─────────────────────────────────────────────────────────────
# ④ 초깃값 함정 — 답이 전부 음수일 때
# ─────────────────────────────────────────────────────────────


def max_subarray_sum_wrong(arr):
    """연속 부분 배열의 합 중 최댓값을 구한다 — 전부 음수면 0을 돌려준다.

    시간 O(n) · 공간 O(1)

    최댓값의 초깃값을 0으로 잡은 게 함정이다. 0은 '아무것도 고르지 않은 상태'의
    합이라, 원소를 반드시 하나는 골라야 하는 문제에서는 답이 될 수 없다. 배열에
    양수가 하나라도 있으면 멀쩡히 맞고, 전부 음수일 때만 조용히 0을 뱉는다.
    """
    best = 0
    cur = 0
    for x in arr:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


def max_subarray_sum_fixed(arr):
    """같은 최대 부분합 — 초깃값을 첫 원소로 잡아 전부 음수여도 맞힌다.

    시간 O(n) · 공간 O(1)

    '반드시 하나는 고른다'는 조건을 초깃값으로 표현한 것이다. 첫 원소에서
    출발하면 후보가 항상 실제로 고른 구간이라 0이 끼어들 틈이 없다.
    """
    if not arr:
        return 0
    best = cur = arr[0]
    for x in arr[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


# ─────────────────────────────────────────────────────────────
# ⑤ 중복 값 함정
# ─────────────────────────────────────────────────────────────


def second_largest_wrong(arr):
    """두 번째로 큰 값을 구한다 — 최댓값이 두 번 나오면 그 최댓값을 돌려준다.

    시간 O(n log n) · 공간 O(n) (정렬)

    정렬한 뒤 뒤에서 두 번째를 집는 흔한 풀이다. 값이 전부 다르면 맞는다.
    그런데 최댓값이 중복이면 뒤에서 두 번째도 여전히 최댓값이라, '두 번째로 큰
    값'이 아니라 '최댓값'이 나온다. 중복이 있을 때만 틀리니 예제 입력으로는
    좀처럼 안 걸린다.
    """
    if len(arr) < 2:
        return None
    return sorted(arr)[-2]


def second_largest_fixed(arr):
    """같은 문제 — 중복을 먼저 걷어내고 두 번째로 큰 '서로 다른' 값을 찾는다.

    시간 O(n log n) · 공간 O(n) (중복 제거 + 정렬)

    set으로 중복을 없앤 뒤 크기를 다시 확인한다. 서로 다른 값이 2개 미만이면
    두 번째로 큰 값이 아예 없으므로 None이다.
    """
    uniq = sorted(set(arr))
    if len(uniq) < 2:
        return None
    return uniq[-2]


# ─────────────────────────────────────────────────────────────
# ⑥ 음수 나눗셈 함정
# ─────────────────────────────────────────────────────────────


def divide_toward_zero_wrong(a, b):
    """a를 b로 나눈 몫을 0 방향으로 버린다 — 는 의도였지만 //는 아래로 버린다.

    시간 O(1) · 공간 O(1)

    파이썬의 //는 결과를 아래쪽(음의 무한대 방향)으로 버린다. 그래서 -7 // 2는
    -3이 아니라 -4다. 양수끼리면 두 방향이 같아서 차이가 안 보이고, 나누어
    떨어질 때도 같다. 음수이면서 나머지가 남을 때만 1 차이로 어긋난다.
    """
    return a // b


def divide_toward_zero_fixed(a, b):
    """같은 몫을 0 방향으로 버린다 — 부호를 떼고 나눈 뒤 부호를 되붙인다.

    시간 O(1) · 공간 O(1)

    절댓값끼리 나누면 버림 방향 문제가 사라지고, 부호는 마지막에 결정하면 된다.

    int(a / b)로도 되지 않냐고 할 수 있는데, 그건 실수 나눗셈을 거치므로 값이
    아주 큰 정수에서 정밀도가 깨진다. 정수만으로 끝내는 이 방식이 안전하다.
    """
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient

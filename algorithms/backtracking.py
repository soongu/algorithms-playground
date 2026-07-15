"""재귀·완전탐색·백트래킹 — '영리한 지름길이 없으면 다 뒤진다'는 사고. (E-1)

지금까지(D)는 정렬을 발판 삼아 '영리하게 훑어' O(n)·O(log n)으로 눌렀다. 그런데
세상엔 지름길이 없어 '모든 경우를 다 뒤져야만' 답이 나오는 문제가 있다. 그 완전탐색의
뼈대가 자기 자신을 부르는 재귀(recursion)이고, 재귀는 종료 조건(base case)에서 되돌아온다.

  '1초 ≈ 1억 연산' 잣대로 보면, 완전탐색은 경우의 수가 폭발한다. 부분집합은 2ⁿ,
  순열은 n!이다. n=20이면 2²⁰ ≈ 100만이라 버티지만, n=30이면 2³⁰ ≈ 10억이라 아슬,
  순열은 n=11만 돼도 11! ≈ 4천만, n=13이면 13! ≈ 62억이라 이미 시간 초과. 그래서
  완전탐색은 'n이 작다'가 전제고, 커지면 가지치기(백트래킹)나 DP(E-4)로 넘어간다.

이 파일이 담는 다섯 결.

  ① 재귀의 두 기둥       : 종료 조건 + 자기 호출. factorial (재귀) / factorial_iter (반복)
  ② 완전탐색            : 각 원소를 넣거나 뺀다 → 2ⁿ개 부분집합 전부 (all_subsets)
  ③ 순열               : 순서가 있는 나열, n! (permutations, itertools 대조)
  ④ 조합               : 순서가 없는 선택, nCr (combinations, itertools 대조)
  ⑤ 백트래킹           : 가망 없는 가지를 미리 접는다 — 부분집합 합(subset_sum)·N-Queen(solve_n_queens)
"""


def factorial(n):
    """n! = n × (n-1) × ... × 1 을 재귀로 구한다 (0! = 1).

    재귀의 두 기둥이 그대로 보인다. 종료 조건(base case)은 'n이 0 또는 1이면 1을 돌려주고
    더 파고들지 않는다'이고, 재귀 호출은 'factorial(n)을 factorial(n-1)로 미룬다'(점화)다.
    호출이 스택에 n번 쌓였다가 종료 조건에서 거꾸로 풀리며(unwind) 결과가 위로 전달된다.
    시간 O(n), 공간 O(n) — 호출 스택이 n칸까지 쌓인다.
    """
    if n <= 1:              # 종료 조건: 더 파고들지 않고 되돌아간다
        return 1
    return n * factorial(n - 1)


def factorial_iter(n):
    """factorial과 같은 값을 반복문으로 구한다 — 호출 스택 없이 O(1) 공간.

    재귀로 표현되는 계산은 대부분 반복으로도 쓸 수 있다. 반복은 호출 스택을 쓰지 않아
    깊이 한계(sys.setrecursionlimit)에 걸리지 않고 공간이 O(1)이다. 대신 재귀가 더
    '점화식 그대로'라 읽기 쉬운 경우가 많다 — 트리·그래프 탐색처럼. 시간 O(n), 공간 O(1).
    """
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


def all_subsets(items):
    """items의 모든 부분집합(멱집합)을 완전탐색으로 만들어 반환한다 — 2ⁿ개.

    완전탐색의 뼈대. 원소를 하나씩 보며 '넣는 가지'와 '빼는 가지'로 갈라져 내려간다.
    n개를 다 결정하면(종료 조건) 그때의 선택을 하나의 부분집합으로 담는다. 각 원소가
    2갈래라 잎이 2ⁿ개 — 그래서 부분집합이 2ⁿ개다. 시간·공간 O(2ⁿ). n이 20을 넘으면
    개수 자체가 100만을 넘어 완전탐색이 부담스러워지는 지점이다.
    """
    result = []
    n = len(items)

    def choose(i, current):
        if i == n:                  # 종료 조건: n개를 모두 결정했다
            result.append(current[:])
            return
        current.append(items[i])    # 가지 1: items[i]를 넣는다
        choose(i + 1, current)
        current.pop()               # 가지 2: items[i]를 뺀다(되돌리고 진행)
        choose(i + 1, current)

    choose(0, [])
    return result


def permutations(items, r=None):
    """items에서 r개를 뽑아 순서 있게 나열한 순열을 모두 반환한다(r 생략 시 전체 순열).

    순서가 있는 나열 — [1,2]와 [2,1]을 다르게 센다. '아직 안 쓴' 원소를 used 배열로
    체크하며 하나씩 골라 내려가고, r개를 채우면(종료 조건) 담는다. 전체 순열은 n!개라
    시간 O(n! × n). 코테의 'N과 M(순열)' 유형이 이 골격이다. 실전에선 직접 짜기보다
    itertools.permutations(items, r)를 쓴다 — C로 구현돼 빠르고 버그가 없다.
    """
    n = len(items)
    if r is None:
        r = n
    result = []
    used = [False] * n
    current = []

    def backtrack():
        if len(current) == r:       # 종료 조건: r개를 다 골랐다
            result.append(current[:])
            return
        for i in range(n):
            if used[i]:             # 이미 쓴 원소는 건너뛴다
                continue
            used[i] = True
            current.append(items[i])
            backtrack()
            current.pop()           # 되돌리기(백트래킹)
            used[i] = False

    backtrack()
    return result


def combinations(items, r):
    """items에서 r개를 순서 없이 고른 조합을 모두 반환한다 — nCr개.

    순서가 없는 선택 — [1,2]와 [2,1]을 같은 것으로 본다. 순열과의 결정적 차이는 start
    인덱스다. 이미 고른 자리보다 '뒤에서만' 다음 원소를 고르게 해(i+1부터) 순서가 뒤집힌
    중복을 원천 봉쇄한다. 그래서 조합엔 used 배열이 없다. 시간 O(nCr × r). 실전에선
    itertools.combinations(items, r)를 쓴다.
    """
    n = len(items)
    result = []
    current = []

    def backtrack(start):
        if len(current) == r:           # 종료 조건: r개를 다 골랐다
            result.append(current[:])
            return
        for i in range(start, n):       # start부터 — 뒤에서만 골라 순서 중복 제거
            current.append(items[i])
            backtrack(i + 1)
            current.pop()               # 되돌리기(백트래킹)

    backtrack(0)
    return result


def subset_sum(nums, target):
    """nums의 부분집합 중 합이 정확히 target인 것이 있으면 True (백트래킹·가지치기).

    완전탐색(all_subsets)이 2ⁿ개를 '다 만들고 나서' 확인한다면, 백트래킹은 '만드는 도중에'
    가망 없는 가지를 접는다. 여기선 nums가 음이 아닌 정수라, 남은 목표(remaining)가 음수로
    떨어지면 그 아래로는 절대 target을 못 맞춘다 — 즉시 되돌아간다(가지치기). 이 한 줄이
    탐색 나무의 큰 가지를 통째로 쳐 낸다. 최악은 여전히 O(2ⁿ)지만 실제 탐색은 크게 준다.
    코테의 '부분 수열의 합' 유형이 이 골격이다.
    """
    n = len(nums)

    def backtrack(i, remaining):
        if remaining == 0:              # 종료 조건: 목표를 정확히 맞췄다
            return True
        if i == n or remaining < 0:     # 다 봤거나, 넘어섰으면(가지치기) 실패
            return False
        # 가지 1: nums[i]를 쓴다 / 가지 2: 안 쓴다 — 하나라도 True면 True
        return backtrack(i + 1, remaining - nums[i]) or backtrack(i + 1, remaining)

    return backtrack(0, target)


def solve_n_queens(n):
    """n×n 체스판에 퀸 n개를 서로 공격 못 하게 놓는 모든 방법을 반환한다(백트래킹).

    각 해는 길이 n의 리스트로, 인덱스=행·값=열이다. 예: [1, 3, 0, 2]는 0행 1열, 1행 3열,
    2행 0열, 3행 2열에 퀸을 둔 배치다. 한 행에 퀸 하나씩 순서대로 놓되, 놓기 전에 '같은 열'
    이나 '같은 대각선'이면 그 가지를 즉시 접는다(가지치기). 대각선 충돌은 두 퀸의
    (행 차이 == 열 차이)로 판정한다. 놓을 수 없으면 되돌아가(백트래킹) 다음 열을 시도한다.
    최악은 O(n!)이지만 가지치기로 실제 탐색은 훨씬 준다. n=8이 92개 해로 유명하다.
    """
    result = []
    cols = []                       # cols[r] = r행에 놓은 퀸의 열

    def is_safe(row, col):
        for r in range(row):        # 이미 놓은 윗행들과만 비교하면 된다
            c = cols[r]
            if c == col or abs(row - r) == abs(col - c):
                return False        # 같은 열 또는 같은 대각선 → 놓을 수 없다
        return True

    def backtrack(row):
        if row == n:                # 종료 조건: n개를 모두 놓았다
            result.append(cols[:])
            return
        for col in range(n):
            if is_safe(row, col):   # 안전한 칸만 가지로 뻗는다(가지치기)
                cols.append(col)
                backtrack(row + 1)
                cols.pop()          # 되돌리기(백트래킹)

    backtrack(0)
    return result

"""동적 계획법(dynamic programming, DP) — '한 번 푼 건 적어 두고 다시 쓴다'. (E-4·E-5)

E-3의 min_coins_bruteforce에서 완전탐색이 왜 느린지를 봤다: 같은 '남은 금액'을 몇
번이고 처음부터 다시 계산하기 때문이었다. remaining=3을 1+1+1로 닿든 3으로 닿든 그
아래 탐색은 똑같은데 매번 새로 판다. 이 낭비를 없애는 한 문장이 동적 계획법이다 —
'한 번 푼 부분 문제의 답은 적어 두고, 다음에 필요하면 계산 대신 꺼내 쓴다'. 그러면
E-3에서 지수(O(len(coins)^(amount/min(coins))))였던 거스름돈이 O(amount×len(coins))로
내려앉는다. 이 파일이 E-3로 흘려둔 그 복선을 회수한다.

DP가 통하는 문제에는 두 조건이 있다.

  겹치는 부분 문제(overlapping subproblems)
    : 큰 문제를 풀다 보면 '같은 작은 문제'를 여러 번 다시 만난다. 피보나치가
      fib(2)를 수도 없이 다시 계산하는 것처럼. 그래서 적어 두는 게 이득이 된다.
  최적 부분 구조(optimal substructure)
    : 큰 문제의 최적해가 작은 부분 문제의 최적해로 조립된다. amount원의 최소 동전
      수는 '(amount-coin)원의 최소 동전 수 + 1'들 중 가장 작은 것이다.

적어 두는 방법은 두 갈래다 — 이 파일은 거의 모든 문제를 두 방식으로 나란히 짠다.

  ① 메모이제이션(memoization, top-down)
    : 재귀는 그대로 두고, 함수 입구에서 '이미 푼 값이면 꺼내고, 처음이면 계산해서
      적어 둔다'. 완전탐색 코드에 dict 한 겹만 씌우면 되니 E-3 재귀에서 가장 적게
      고친다. 파이썬에선 @functools.cache 한 줄로도 같은 효과를 낸다.
  ② 타뷸레이션(tabulation, bottom-up)
    : 재귀를 접고, 가장 작은 부분 문제부터 표(dp 배열)를 채워 올라간다. 재귀 스택이
      없어 깊은 입력에서도 안전하고, 필요한 칸만 남기면 공간을 O(1)까지 줄인다
      (피보나치·계단은 직전 두 값만 있으면 되니 변수 두 개면 끝난다).

이 파일은 그 두 트랙을 피보나치(fib)·거스름돈(min_coins)·계단(climb_stairs)에서
쌍으로 보여 주고, 1차원 DP의 대표 유형(타일링·1로 만들기·동전 조합 수)을 덧붙인다.

E-5는 여기서 한 걸음 더 나아가, 표가 한 줄이 아니라 '두 축'을 갖는 2차원 DP로
넘어간다 — 0/1 배낭(물건 축 × 무게 축), 최장 공통 부분 수열·편집 거리(문자열 두
개의 축), 구간 DP(구간의 시작 × 끝)까지. 축이 하나 늘면 표가 2차원이 되고, 점화식은
'바로 위·왼쪽·왼쪽 위' 같은 이웃 칸을 참조하며 채워 올라간다. 최장 증가 부분 수열
(LIS)은 O(n²) 표 채우기와, D-3 이진 탐색을 회수한 O(n log n) 두 트랙으로 함께 본다.

(교안에는 이 모듈의 pytest 코드가 아니라, 아래 구현의 발췌와 입력→출력 예시만
인용한다.)
"""

import bisect
import functools

from algorithms.greedy_divide import min_coins_bruteforce


# ── 피보나치: 지수(완전탐색) → 다항(DP), 두 트랙으로 ──────────────────────
def fibonacci_naive(n, counter=None):
    """n번째 피보나치 수를 순수 재귀로 구한다 — DP를 안 쓴 완전탐색. 지수 시간.

    점화식 fib(n) = fib(n-1) + fib(n-2), fib(0)=0, fib(1)=1.

    정의를 그대로 코드로 옮긴 순수 재귀다. 문제는 fib(n-1)과 fib(n-2)가 그 아래에서
    같은 작은 값들을 겹쳐 다시 계산한다는 것 — fib(5)만 그려 봐도 fib(2)가 세 번,
    fib(3)이 두 번 불린다. 이 '겹치는 부분 문제'가 호출 수를 지수로 부풀린다.
    E-3 min_coins_bruteforce가 같은 남은 금액을 다시 판 것과 똑같은 낭비다.

    시간 O(2ⁿ): 호출 수가 대략 2배씩 늘어 fib(n) 계산에 약 2·fib(n+1)-1번 호출된다
    (n=30이면 약 269만 번). 공간 O(n): 재귀 스택 깊이는 n뿐이다(호출은 많아도 한
    갈래씩 내려갔다 올라온다). n이 40을 넘어가면 눈에 띄게 느려지니 n=35 근처가 한계다.

    counter에 [0] 리스트를 주면 호출마다 counter[0]을 1 올린다(호출 폭발을 눈으로
    재는 용 — E-3 power의 trace와 같은 관례). 계산 자체엔 영향이 없다.
    """
    if counter is not None:
        counter[0] += 1                 # 이 함수가 몇 번 불렸는지 기록(폭발 실측용)
    if n < 2:                           # fib(0)=0, fib(1)=1 — 종료 조건
        return n
    return fibonacci_naive(n - 1, counter) + fibonacci_naive(n - 2, counter)


def fibonacci_memo(n, counter=None):
    """n번째 피보나치 수를 메모이제이션으로 구한다 — 직접 만든 dict에 적어 둔다. O(n).

    점화식은 fibonacci_naive와 같다: fib(n) = fib(n-1) + fib(n-2). 달라진 건 단 하나,
    '한 번 계산한 값은 memo에 적어 두고 다음엔 꺼내 쓴다'. 처음 보는 n만 실제로 계산
    하니 각 값은 딱 한 번씩만 만들어진다. 겹치는 부분 문제가 사라지면서 지수가 선형이
    된다. 완전탐색 코드(fibonacci_naive)에 dict 한 겹만 씌운 top-down 방식이다.

    시간 O(n): 서로 다른 부분 문제가 0..n까지 n+1개뿐이고 각각 한 번만 계산한다
    (memo에 걸린 호출은 그 자리에서 바로 값을 돌려준다). 공간 O(n): memo dict가 n칸,
    재귀 스택이 n 깊이. counter로 호출 수를 재 보면 대략 2n-1번에 그친다 — fib(30)이
    269만 번이던 fibonacci_naive와 달리 59번이면 끝난다.

    counter는 fibonacci_naive와 같은 관례(호출마다 +1). memo에 값이 있어 바로 반환한
    호출도 '한 번 불린 것'이라 세어, 선형 이하로 줄었음을 눈으로 확인할 수 있다.
    """
    memo = {}                           # 부분 문제의 답을 적어 두는 공책(top-down)

    def fib(k):
        if counter is not None:
            counter[0] += 1
        if k < 2:                       # 종료 조건: fib(0)=0, fib(1)=1
            return k
        if k in memo:                   # 이미 푼 값이면 계산하지 않고 꺼낸다
            return memo[k]
        memo[k] = fib(k - 1) + fib(k - 2)   # 처음 보는 값만 계산해서 적어 둔다
        return memo[k]

    return fib(n)


@functools.cache
def fibonacci_cache(n):
    """n번째 피보나치 수를 @functools.cache 한 줄로 구한다 — 내장 메모이제이션. O(n).

    점화식·값은 fibonacci_memo와 똑같다. 다른 건 memo dict를 손으로 만들지 않고
    데코레이터 @functools.cache에 맡긴다는 것뿐 — 함수 인자를 열쇠로 반환값을 자동으로
    적어 두고 다시 부르면 꺼내 준다. 실전 코테에선 이렇게 한 줄로 top-down DP를 켠다
    (직접 구현 트랙 fibonacci_memo로 원리를 본 뒤, 실전은 이 내장 트랙으로).

    시간 O(n)·공간 O(n): 논리는 fibonacci_memo와 동일하다(캐시가 부분 문제당 한 번만
    계산하게 만든다). 캐시는 함수에 눌러붙어 호출 사이에 값이 남으니, 같은 인자를 다시
    부르면 두 번째부터는 O(1)이다. 표준 라이브러리 구현이라 dict 손구현보다 빠르고
    버그가 없다 — '원리는 직접, 실전은 내장'의 전형이다.
    """
    if n < 2:                           # 종료 조건: fib(0)=0, fib(1)=1
        return n
    return fibonacci_cache(n - 1) + fibonacci_cache(n - 2)


def fibonacci_tabulation(n):
    """n번째 피보나치 수를 타뷸레이션으로 구한다 — 아래에서 위로, 변수 두 개. O(n)/O(1).

    점화식 dp[i] = dp[i-1] + dp[i-2]. 재귀를 접고 fib(0), fib(1)부터 차례로 위로 채워
    올라가는 bottom-up이다. 핵심은 dp[i]가 바로 앞 두 값만 있으면 구해진다는 것 — 표
    전체를 남길 필요 없이 '직전 값(prev)'과 '지금 값(curr)' 두 개만 굴리면 된다. 그래서
    공간이 O(n)에서 O(1)로 줄어든다(롤링 배열 기법).

    시간 O(n): 2부터 n까지 한 번씩 훑는다. 공간 O(1): 변수 두 개면 충분하다 — 재귀
    스택도 없다. 그래서 n이 아주 커도(스택 넘칠 걱정 없이) 안전하다. dp[i]=dp[i-1]+dp[i-2]
    라는 같은 점화식을 메모이제이션은 위에서 아래로, 타뷸레이션은 아래에서 위로 푼다.
    """
    if n < 2:                           # fib(0)=0, fib(1)=1
        return n
    prev, curr = 0, 1                   # dp[0], dp[1]
    for _ in range(2, n + 1):           # dp[2]부터 dp[n]까지 아래에서 위로
        prev, curr = curr, prev + curr  # 창 두 칸을 한 칸씩 민다 = dp[i]=dp[i-1]+dp[i-2]
    return curr


# ── 거스름돈 DP: E-3 완전탐색(지수)의 복선을 회수한다(다항) ────────────────
def min_coins_memo(amount, coins):
    """최소 동전 개수를 메모이제이션으로 구한다 — E-3 완전탐색에 dict 한 겹. 못 만들면 -1.

    점화식 dp[a] = min(dp[a-coin] + 1) for coin in coins, dp[0]=0.

    E-3 min_coins_bruteforce와 계약이 똑같다(0원→0, [1,3,4]로 6원→2, 못 만들면 -1).
    구현도 그 완전탐색 재귀 그대로인데, '남은 금액 remaining을 한 번 풀면 memo에 적어
    두고 다시 만나면 꺼내 쓰는' 한 겹만 얹었다. E-3에서 remaining=3을 몇 번이고 다시
    계산하던 낭비가 사라지면서, 지수 시간이 다항으로 내려앉는다 — E-3로 흘려둔 복선의
    회수다.

    시간 O(amount × len(coins)): 서로 다른 부분 문제(남은 금액)가 0..amount로 amount+1
    개뿐이고, 각 금액에서 동전 종류 수만큼 살펴본다. 공간 O(amount): memo와 재귀 스택
    (깊이는 amount/최소동전). 반환은 최소 동전 개수(int), 어느 조합으로도 못 만들면 -1.
    """
    memo = {}                           # 남은 금액 → 그 금액의 최소 동전 수

    def search(remaining):
        if remaining == 0:              # 딱 맞췄다 — 더 쓸 동전이 없다
            return 0
        if remaining < 0:               # 넘어섰다 — 이 가지는 가망 없다
            return float("inf")
        if remaining in memo:           # 이미 푼 금액이면 다시 파지 않고 꺼낸다
            return memo[remaining]
        fewest = float("inf")
        for coin in coins:              # 동전 하나를 쓰는 모든 경우 중 최소
            fewest = min(fewest, search(remaining - coin) + 1)
        memo[remaining] = fewest        # 처음 푼 금액만 적어 둔다
        return fewest

    result = search(amount)
    return -1 if result == float("inf") else result


def min_coins_tabulation(amount, coins):
    """최소 동전 개수를 타뷸레이션으로 구한다 — 0원부터 위로 표를 채운다. 못 만들면 -1.

    점화식 dp[a] = min(dp[a-coin] + 1) for coin in coins (coin <= a), dp[0]=0.

    min_coins_memo와 계약·점화식이 같고, 방향만 bottom-up이다. dp[0]=0(0원은 동전 0개)
    에서 시작해 1원, 2원… amount원까지 각 금액의 최소 동전 수를 차례로 채운다. dp[a]는
    'a에서 동전 하나를 뺀 자리(dp[a-coin])'들 중 가장 작은 값에 1을 더한 것이다. 아직
    못 만든 금액은 무한대(inf)로 두고, 끝까지 무한대면 -1로 돌려준다.

    시간 O(amount × len(coins)): 금액 amount개 × 동전 종류. 공간 O(amount): dp 배열
    한 줄(재귀 스택 없음 — 깊은 amount에서도 안전하다). 반환은 최소 동전 개수, 못
    만들면 -1. 코테의 '동전 교환(최소 개수)' 유형(백준 2294 형)이 이 골격이다.
    """
    dp = [0] + [float("inf")] * amount  # dp[0]=0, 나머지는 아직 못 만듦(inf)
    for a in range(1, amount + 1):      # 1원부터 amount원까지 아래에서 위로
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1    # 동전 하나 뺀 자리 + 1이 더 적으면 갱신
    return -1 if dp[amount] == float("inf") else dp[amount]


# ── 1차원 DP 대표 유형: 계단·타일·1로 만들기·동전 조합 수 ──────────────────
def climb_stairs(n):
    """n칸 계단을 1칸 또는 2칸씩 오르는 방법의 수 — 타뷸레이션. O(n)/O(1).

    점화식 dp[i] = dp[i-1] + dp[i-2], dp[0]=1, dp[1]=1.

    n번째 칸에 도착하는 마지막 한 걸음은 '1칸 올라옴' 아니면 '2칸 올라옴' 둘 중
    하나다. 그래서 n칸까지의 방법 수는 (n-1)칸까지의 방법 수 + (n-2)칸까지의 방법
    수다 — 피보나치와 똑같은 점화식이다(초깃값만 dp[0]=1로 다르다: 0칸은 '가만히
    있는 한 가지'). 직전 두 값만 있으면 되니 변수 두 개로 굴린다(롤링).

    시간 O(n)·공간 O(1). climb_stairs(0)=1, (1)=1, (2)=2, (3)=3. 코테 '계단 오르기'
    유형의 기본형이다(한 걸음 1·2칸 → 피보나치, 1·2·3칸이면 3항 점화식으로 확장).
    """
    if n < 2:                           # 0칸·1칸은 한 가지뿐
        return 1
    prev, curr = 1, 1                   # dp[0]=1, dp[1]=1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr  # dp[i]=dp[i-1]+dp[i-2]
    return curr


def climb_stairs_memo(n):
    """n칸 계단 오르기를 메모이제이션으로 구한다 — top-down 대조. climb_stairs와 같은 값.

    점화식 dp[n] = dp[n-1] + dp[n-2], dp[0]=1, dp[1]=1.

    climb_stairs(타뷸레이션)와 같은 문제를 위에서 아래로 푼다. climb(n)을 climb(n-1)과
    climb(n-2)로 쪼개 내려가되, 한 번 구한 칸은 memo에 적어 다시 계산하지 않는다. 같은
    점화식을 bottom-up으로도 top-down으로도 풀 수 있음을 보여 주는 두 트랙 대조다.

    시간 O(n): 부분 문제가 0..n로 n+1개, 각 한 번. 공간 O(n): memo와 재귀 스택. 값은
    climb_stairs와 완전히 같다(방향만 반대).
    """
    memo = {}

    def climb(k):
        if k < 2:                       # 0칸·1칸은 한 가지
            return 1
        if k in memo:                   # 이미 구한 칸이면 꺼낸다
            return memo[k]
        memo[k] = climb(k - 1) + climb(k - 2)
        return memo[k]

    return climb(n)


def tile_2xn(n):
    """2×n 격자를 2×1 도미노로 빈틈없이 채우는 방법의 수 — 타뷸레이션. O(n)/O(1).

    점화식 dp[i] = dp[i-1] + dp[i-2], dp[0]=1, dp[1]=1.

    2×n 격자의 맨 오른쪽 칸을 채우는 방법은 둘뿐이다 — 세로 도미노 하나로 마지막 열을
    통째로 덮으면 2×(n-1)이 남고, 가로 도미노 두 개로 마지막 두 열을 덮으면 2×(n-2)가
    남는다. 그래서 방법 수가 dp[n-1] + dp[n-2]로 갈린다 — 계단·피보나치와 똑같은 모양
    이다(같은 점화식이 서로 달라 보이는 문제들 밑에 깔려 있다는 게 DP의 묘미다).

    시간 O(n)·공간 O(1)(직전 두 값만 굴린다). 파이썬 큰 정수라 모듈로 없이 그대로 센다
    (실전 코테는 답이 커서 흔히 %1_000_000_007을 요구한다 — 개념만 짚고 넘어간다).
    tile_2xn(0)=1, (1)=1, (2)=2, (3)=3. 코테 '2×n 타일링' 유형(백준 11726 형)이다.
    """
    if n < 2:                           # 0열은 빈 채움 한 가지, 1열은 세로 하나뿐
        return 1
    prev, curr = 1, 1                   # dp[0]=1, dp[1]=1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr  # dp[i]=dp[i-1]+dp[i-2]
    return curr


def make_1(n):
    """n을 1로 만드는 최소 연산 수 — 타뷸레이션. 연산은 -1, ÷2, ÷3. O(n)/O(n).

    점화식 dp[i] = min(dp[i-1], dp[i//2] if i%2==0, dp[i//3] if i%3==0) + 1, dp[1]=0.

    n에서 1까지 줄이는 데 쓸 수 있는 연산은 세 가지 — 1 빼기, 2로 나누기(2의 배수일
    때만), 3으로 나누기(3의 배수일 때만). '지금 수 i를 1로 만드는 최소 연산 수'는
    '한 연산으로 갈 수 있는 자리들의 최소 연산 수 + 1'이다. 그리디로 '큰 나눗셈부터'
    집으면 틀린다(10을 2로 나눠 5로 가면 손해, 1을 빼 9로 가야 짧다) — 그래서 모든
    작은 자리를 표에 채워 두고 최소를 고르는 DP가 필요하다.

    시간 O(n): 2부터 n까지 각 자리에서 상수 번(최대 세 갈래) 본다. 공간 O(n): dp 배열
    (피보나치처럼 두 칸만으로는 안 된다 — i//2, i//3이 멀리 떨어진 칸을 참조하므로 표
    전체가 필요하다). make_1(1)=0, make_1(10)=3(10→9→3→1). 코테 백준 1463 형이다.
    """
    dp = [0] * (n + 1)                  # dp[0], dp[1]=0에서 시작
    for i in range(2, n + 1):
        best = dp[i - 1]                # 1을 빼는 경우
        if i % 2 == 0:
            best = min(best, dp[i // 2])    # 2로 나누는 경우
        if i % 3 == 0:
            best = min(best, dp[i // 3])    # 3으로 나누는 경우
        dp[i] = best + 1                # 셋 중 가장 짧은 자리 + 이번 연산 1번
    return dp[n]


def coin_change_ways(amount, coins):
    """amount를 만드는 동전 조합의 수(순서 무관) — 타뷸레이션. O(amount × len(coins)).

    점화식 dp[a] += dp[a - coin] (동전을 바깥 루프에 두고), dp[0]=1.

    최소 개수(min_coins)가 아니라 '몇 가지 조합으로 만들 수 있나'를 센다. [1,2]로 3원
    을 만드는 조합은 {1,1,1}과 {1,2} 두 가지 — {1,2}와 {2,1}은 같은 조합이라 한 번만
    센다. 순서를 구분하지 않으려면 동전을 바깥 루프에 둔다: 1원을 다 쓰고 나서 2원을
    얹는 식으로, 늘 '작은 동전 → 큰 동전' 순서로만 조합을 쌓아 중복을 막는다(동전을
    안쪽 루프에 두면 순서를 구분해 순열의 수를 세게 된다 — 다른 문제다).

    시간 O(amount × len(coins)): 동전 종류 × 금액. 공간 O(amount): dp 배열 한 줄.
    coin_change_ways(0, coins)=1(아무것도 안 쓰는 한 가지). 코테 '동전 교환(가짓수)'
    유형(백준 2293 형)이다 — 같은 동전 문제라도 '최소 개수'와 '조합 수'는 다른 DP다.
    """
    dp = [1] + [0] * amount             # dp[0]=1: 0원은 '아무것도 안 쓰는' 한 가지
    for coin in coins:                  # 동전을 바깥 루프에 두면 순서 무관 조합만 센다
        for a in range(coin, amount + 1):
            dp[a] += dp[a - coin]       # coin을 한 번 더 쓰는 조합들을 더한다
    return dp[amount]


# ══════════════════════════════════════════════════════════════════════════
# E-5: 2차원 DP — 표가 '두 축'을 갖는다(물건×무게, 문자열×문자열, 구간 시작×끝)
# ══════════════════════════════════════════════════════════════════════════

# ── 0/1 배낭: 물건 축 × 무게 축의 2차원 표 → 1차원 롤링으로 공간 최적화 ─────
def knapsack_2d(items, capacity):
    """0/1 배낭 — 무게 한도 안에서 담을 수 있는 최대 가치. 2차원 표. O(n×capacity).

    점화식 dp[i][w] = max(dp[i-1][w], dp[i-1][w-wi] + vi)  (w >= wi일 때만 담는 갈래).

    items는 (무게, 가치) 목록이고 각 물건은 통째로 담거나(1개) 안 담거나(0개) 둘
    중 하나다(그래서 '0/1' 배낭 — 쪼갤 수 없다). 표의 두 축은 '몇 번째 물건까지
    보았나(i)'와 '남은 무게 한도(w)'다. i번째 물건 앞에서 선택은 둘뿐이다 — 안 담으면
    dp[i-1][w] 그대로, 담으면(무게가 w 이하일 때만) 그 물건 무게 wi를 뺀 자리의 최적
    dp[i-1][w-wi]에 가치 vi를 더한다. 둘 중 큰 값이 dp[i][w]다. 무게가 정수라서 무게
    축을 칸으로 쪼갤 수 있다는 게 이 DP가 도는 열쇠다.

    시간 O(n×capacity): (물건 수 n) × (무게 칸 capacity+1)만큼 표를 채운다. 공간
    O(n×capacity): (n+1)×(capacity+1) 표 전체. '1초 1억 연산' 잣대로 n×capacity가
    1e8 언저리(예: 물건 1000개 × 한도 10만)까지가 안전선이다. 반환은 최대 가치(int).

    knapsack_2d([(2,3),(3,4),(4,5),(5,6)], 5) → 7  (무게2+무게3 = 가치3+4)
    knapsack_2d([], 5) → 0,  knapsack_2d([(6,13)], 5) → 0  (무게6은 한도5에 안 들어감)
    """
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]   # (물건 축 i) × (무게 축 w)
    for i in range(1, n + 1):
        wi, vi = items[i - 1]           # i번째 물건의 (무게, 가치)
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]     # 안 담는 갈래: 위 줄 그대로 물려받는다
            if w >= wi:                 # 담을 무게 여유가 있을 때만
                dp[i][w] = max(dp[i][w], dp[i - 1][w - wi] + vi)   # 담는 갈래와 비교
    return dp[n][capacity]


def knapsack_1d(items, capacity):
    """0/1 배낭을 1차원 배열 + 무게 역순 순회로 공간만 줄인다. O(n×capacity)/O(capacity).

    점화식 for (wi, vi) in items: for w in range(capacity, wi-1, -1): dp[w] = max(dp[w], dp[w-wi] + vi).

    knapsack_2d와 답은 완전히 같고, 표를 한 줄(dp[w])로 접었다. dp[i][w]가 오직 '바로
    윗줄(i-1)'만 참조하므로, 줄을 통째로 남길 필요 없이 한 줄을 덮어쓰며 굴리면 된다.
    핵심은 무게를 '큰 쪽에서 작은 쪽으로' 역순으로 도는 것이다 — dp[w]를 갱신할 때
    dp[w-wi]가 아직 '이번 물건을 안 쓴 값(윗줄)'으로 남아 있어야 각 물건을 최대 한 번만
    담는다. 정순(작은 무게→큰 무게)으로 돌면 방금 이 물건으로 갱신한 dp[w-wi]를 다시
    참조해 같은 물건을 여러 번 담게 된다(그건 '무한 개수' 배낭이라 다른 문제다).

    시간 O(n×capacity): 2차원과 같은 칸 수를 훑는다. 공간 O(capacity): 표를 한 줄로
    접어 (n+1)배를 아꼈다 — 물건 수 n이 아무리 커도 배열 길이는 capacity+1 고정이다.
    실전 코테에서 무게 한도가 커 2차원 표가 메모리를 넘길 때 쓰는 표준 최적화다.

    모든 입력에서 knapsack_1d(items, cap) == knapsack_2d(items, cap).
    knapsack_1d([(6,13),(4,8),(3,6),(5,12)], 10) → 21  (무게6+무게4 = 가치13+8)
    """
    dp = [0] * (capacity + 1)           # 무게 축 한 줄만 유지(윗줄을 덮어쓰며 굴린다)
    for wi, vi in items:
        for w in range(capacity, wi - 1, -1):   # 역순: dp[w-wi]가 '이 물건 안 쓴 값'이게
            dp[w] = max(dp[w], dp[w - wi] + vi)
    return dp[capacity]


# ── 최장 증가 부분 수열(LIS): O(n²) 표 채우기 → D-3 이진 탐색으로 O(n log n) ─
def lis_n2(arr):
    """최장 증가 부분 수열(LIS)의 길이 — 엄격 증가. dp[i] 표 채우기. O(n²)/O(n).

    점화식 dp[i] = max(dp[j] + 1 for j < i if arr[j] < arr[i]), 그런 j가 없으면 1.

    '부분 수열'은 원소 순서를 지키되 사이를 건너뛰어 골라낸 수열이다(연속일 필요 없다).
    그중 값이 계속 커지는(엄격 증가) 가장 긴 것의 길이를 구한다. dp[i]를 'arr[i]로 끝나는
    LIS의 길이'로 정의하면, arr[i] 앞의 모든 j를 훑어 arr[j] < arr[i]인(내 앞에 오면서 나보다
    작은) 자리 중 가장 긴 dp[j]에 나를 하나 얹는다. 앞에 이어붙일 게 없으면 나 혼자라 1이다.
    최종 답은 dp 전체의 최댓값이다(가장 긴 수열이 어디서 끝날지 모르니 전부 보고 고른다).

    시간 O(n²): 각 i마다 앞의 j를 전부 훑는 이중 루프. 공간 O(n): dp 배열. '1초 1억 연산'
    잣대로 n이 1만 언저리까지 O(n²)가 든다 — 그보다 크면 아래 lis_nlogn이 필요하다.

    lis_n2([10,20,10,30,20,50]) → 4  (10,20,30,50),  lis_n2([3,10,2,1,20]) → 3  (3,10,20)
    lis_n2([]) → 0,  lis_n2([5]) → 1,  lis_n2([5,4,3,2,1]) → 1  (내림차순이면 각자 혼자)
    """
    n = len(arr)
    if n == 0:                          # 빈 수열의 LIS 길이는 0
        return 0
    dp = [1] * n                        # dp[i]: arr[i]로 끝나는 LIS 길이(최소 나 혼자=1)
    for i in range(n):
        for j in range(i):              # 내 앞의 모든 원소를 훑어
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:   # 나보다 작으면 이어붙일 후보
                dp[i] = dp[j] + 1       # 가장 긴 앞 수열에 나를 하나 얹는다
    return max(dp)                      # 어디서 끝나든 가장 긴 것이 답


def lis_nlogn(arr):
    """같은 LIS 길이를 D-3 이진 탐색으로 O(n log n)에 구한다 — tails 배열 + bisect.

    핵심 아이디어 tails[k] = '길이 k+1인 증가 수열들'의 마지막 원소 중 가능한 최솟값.

    lis_n2의 O(n²)를 이진 탐색으로 눌러 O(n log n)으로 내린다. tails는 늘 오름차순으로
    유지되는 배열이다. 원소 x를 볼 때 bisect_left(tails, x)로 'x가 들어갈 가장 왼쪽
    자리 k'를 찾는다 — 엄격 증가라 x와 같은 값을 밀어내는 bisect_left를 쓴다. k가 tails
    끝이면 더 긴 수열을 새로 만든 것이라 뒤에 붙이고, 아니면 tails[k]를 x로 낮춰 '같은
    길이를 더 작은 끝으로' 갈아끼운다(끝이 작을수록 뒤에 이어붙일 여지가 커진다). tails에
    쌓이는 건 실제 LIS 자체가 아니라 그 '길이'뿐이지만, len(tails)가 정확히 LIS 길이가
    된다. D-3에서 정렬된 배열에 bisect로 자리를 찾던 그 감각을 그대로 회수한다.

    시간 O(n log n): 원소 n개 각각에 대해 tails(길이 ≤ n)를 이진 탐색(O(log n)). 공간
    O(n): tails 배열. n이 수십만~백만이어도 여유롭게 든다(lis_n2가 못 버티는 크기).

    모든 입력에서 lis_nlogn(arr) == lis_n2(arr)  (같은 길이, 방식만 다르다).
    lis_nlogn([10,20,10,30,20,50]) → 4,  lis_nlogn([5,4,3,2,1]) → 1,  lis_nlogn([]) → 0
    """
    tails = []                          # tails[k]: 길이 k+1 증가 수열의 최소 끝값(오름차순)
    for x in arr:
        k = bisect.bisect_left(tails, x)    # D-3 이진 탐색: x가 들어갈 왼쪽 자리
        if k == len(tails):             # 기존 어떤 끝보다 커 새 길이를 연다
            tails.append(x)
        else:                           # 같은 길이를 더 작은 끝(x)으로 갈아끼운다
            tails[k] = x
    return len(tails)                   # tails 길이가 곧 LIS 길이


# ── 최장 공통 부분 수열(LCS): 길이 → 역추적으로 실제 문자열 복원 ────────────
def lcs_length(a, b):
    """두 문자열의 최장 공통 부분 수열(LCS) 길이 — 2차원 표. O(m×n)/O(m×n).

    점화식 a[i-1]==b[j-1]이면 dp[i][j] = dp[i-1][j-1] + 1,
           아니면 dp[i][j] = max(dp[i-1][j], dp[i][j-1]).

    두 문자열에서 순서를 지키며 공통으로 골라낼 수 있는 가장 긴 부분 수열의 길이다(연속
    부분 문자열이 아니라 사이를 건너뛰어도 된다). dp[i][j]를 'a의 앞 i글자와 b의 앞 j글자
    사이 LCS 길이'로 두면, 두 끝 글자가 같을 땐 그 글자를 공통으로 채택하고 양쪽에서 한
    칸씩 물러난 대각선 dp[i-1][j-1]에 1을 더한다. 다르면 a의 끝을 버리거나(dp[i-1][j])
    b의 끝을 버린(dp[i][j-1]) 두 경우 중 큰 쪽을 물려받는다. 표를 왼쪽 위에서 오른쪽
    아래로 채우면 dp[m][n]이 전체 LCS 길이다.

    시간 O(m×n)·공간 O(m×n): (m+1)×(n+1) 표를 한 번씩 채운다. '1초 1억 연산' 잣대로
    두 문자열 길이의 곱이 1e8 언저리까지 든다. 반환은 LCS 길이(int). DNA 서열 비교,
    diff(파일 차이), 유사도 측정에서 그대로 쓰이는 골격이다.

    lcs_length("ACAYKP","CAPCAK") → 4  (ACAK),  lcs_length("ABCBDAB","BDCAB") → 4
    lcs_length("abc","abc") → 3,  lcs_length("abc","xyz") → 0,  lcs_length("","abc") → 0
    """
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]      # (a 축 i) × (b 축 j) 표
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:    # 끝 글자가 같다 — 공통으로 채택하고 대각선 +1
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:                       # 다르다 — 한쪽 끝을 버린 두 경우 중 큰 값
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def lcs_reconstruct(a, b):
    """실제 LCS 문자열 하나를 역추적으로 복원한다(결정적 규칙). O(m×n), 복원 O(m+n).

    표는 lcs_length와 똑같이 채우고, 오른쪽 아래(i=m, j=n)에서 시작해 화살표를 거꾸로
    되짚어 올라오며 채택한 글자를 모은다.

    E-4의 경로 복원(값만 구한 DP 표를 되짚어 '실제 답'을 재구성하던) 패턴의 2차원 확장
    이다. dp 표를 다 채운 뒤 끝 칸에서 출발해, a[i-1]==b[j-1]이면 그 글자를 답에 넣고
    대각선(i-1, j-1)으로 물러난다. 다르면 어느 이웃에서 이 값이 왔는지 되짚어야 하는데,
    dp[i-1][j] >= dp[i][j-1]이면 위로(i-1), 아니면 왼쪽으로(j-1) 간다 — 이 '같으면 위
    우선(>=)' 규칙이 여러 후보 LCS 중 '결정적으로 하나'를 고르게 만든다. 글자는 끝에서
    앞으로 모이므로 마지막에 뒤집어 반환한다.

    시간 O(m×n): 표 채우기가 지배(복원은 끝 칸에서 한 칸씩 물러나 O(m+n) 추가). 공간
    O(m×n): 표 전체. 반환은 길이가 lcs_length(a,b)와 같은, a·b 양쪽의 부분 수열인
    문자열이다. '얼마나 닮았나(길이)'를 넘어 '무엇이 닮았나(실제 공통 조각)'를 뽑는다.

    lcs_reconstruct("ACAYKP","CAPCAK") → "ACAK"   (길이 4, a·b 양쪽의 부분 수열)
    lcs_reconstruct("ABCBDAB","BDCAB") → "BCAB",  lcs_reconstruct("abc","abc") → "abc"
    """
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    i, j = m, n                         # 오른쪽 아래 끝에서 시작해 화살표를 되짚는다
    chosen = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:        # 공통 글자다 — 채택하고 대각선으로
            chosen.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:  # 같으면 위 우선 — 결정적 하나를 고른다
            i -= 1
        else:
            j -= 1
    chosen.reverse()                    # 끝→앞으로 모았으니 뒤집으면 원래 순서
    return "".join(chosen)


# ── 편집 거리(Levenshtein): 삽입·삭제·교체 최소 횟수 ──────────────────────
def edit_distance(a, b):
    """편집 거리(Levenshtein) — a를 b로 바꾸는 최소 연산 수(삽입·삭제·교체 각 1). O(m×n).

    점화식 a[i-1]==b[j-1]이면 dp[i][j] = dp[i-1][j-1],
           아니면 dp[i][j] = 1 + min(dp[i-1][j] 삭제, dp[i][j-1] 삽입, dp[i-1][j-1] 교체).
    경계 dp[i][0] = i(a의 i글자를 모두 삭제), dp[0][j] = j(b의 j글자를 모두 삽입).

    dp[i][j]를 'a의 앞 i글자를 b의 앞 j글자로 바꾸는 최소 연산 수'로 둔다. 끝 글자가
    같으면 손댈 필요 없이 대각선 값을 그대로 물려받는다. 다르면 세 갈래 중 최소에 1을
    더한다 — a의 끝 글자를 지우거나(위 dp[i-1][j]), b의 끝 글자를 새로 끼워 넣거나(왼쪽
    dp[i][j-1]), a의 끝을 b의 끝으로 바꿔치기(대각선 dp[i-1][j-1]). 경계 줄은 한쪽이 빈
    문자열일 때라 나머지를 전부 지우거나(삭제) 채워 넣는(삽입) 횟수가 그대로 거리다.

    시간 O(m×n)·공간 O(m×n): LCS와 같은 크기의 표를 채운다(둘은 사실 같은 2차원 DP의
    사촌이다). '1초 1억 연산'으로 길이 곱 1e8 언저리까지. 맞춤법 교정, 검색어 오타 보정
    ('이거 찾으셨나요?'), 자동완성 거리 계산에서 쓰이는 그 알고리즘이다.

    edit_distance("kitten","sitting") → 3,  edit_distance("sunday","saturday") → 3
    edit_distance("abc","abc") → 0,  edit_distance("","abc") → 3,  edit_distance("abc","") → 3
    """
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i                    # a의 i글자 → 빈 문자열: 전부 삭제(i번)
    for j in range(n + 1):
        dp[0][j] = j                    # 빈 문자열 → b의 j글자: 전부 삽입(j번)
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:    # 끝 글자가 같다 — 손대지 않고 대각선 물려받기
                dp[i][j] = dp[i - 1][j - 1]
            else:                       # 삭제·삽입·교체 세 갈래 중 최소 + 1
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]


# ── 구간 DP 맛보기: 행렬 곱셈 순서(interval DP) ────────────────────────────
def matrix_chain_order(dims):
    """구간 DP — 행렬 연쇄 곱셈의 최소 스칼라 곱셈 횟수. O(n³)/O(n²).

    점화식 dp[i][j] = min(dp[i][k] + dp[k+1][j] + dims[i-1]*dims[k]*dims[j] for k in [i, j-1]),
           dp[i][i] = 0(행렬 하나는 곱할 게 없다).

    dims 길이가 n+1이면 행렬이 n개다(i번째 행렬 크기 = dims[i-1] × dims[i]). 행렬 곱은
    결합법칙이 성립해 (AB)C든 A(BC)든 결과는 같지만, 중간 곱셈 횟수는 괄호를 어디에
    치느냐로 크게 달라진다. dp[i][j]를 'i번째..j번째 행렬을 곱하는 최소 비용'으로 두고,
    그 구간을 마지막에 어디서 둘로 가를지(k)를 전부 시도한다 — 왼쪽 덩어리 dp[i][k],
    오른쪽 덩어리 dp[k+1][j], 그리고 둘을 합칠 때 드는 dims[i-1]*dims[k]*dims[j]의 합
    중 최소다. 구간 길이를 2부터 늘려 가며 작은 구간을 먼저 채워야 큰 구간이 참조할 값이
    준비된다 — 이것이 '구간 DP(interval DP)'의 전형적인 채우기 순서다.

    시간 O(n³): 구간 (i,j) 쌍이 O(n²)개, 각 구간에서 가르는 지점 k를 O(n)번 훑는다.
    공간 O(n²): dp 표. '1초 1억 연산'으로 행렬 수 n이 400~500 언저리까지 든다. 반환은
    최소 곱셈 횟수(int)다. 구간을 쪼개 최적으로 합치는 이 골격은 팰린드롬 분할·돌 합치기
    같은 구간 DP 유형으로 그대로 이어진다.

    matrix_chain_order([10,30,5,60]) → 4500  ((AB)C: 10*30*5 + 10*5*60 = 1500+3000)
    matrix_chain_order([40,20,30,10,30]) → 26000,  matrix_chain_order([10,20]) → 0  (행렬 1개)
    matrix_chain_order([5,10,3]) → 150  (5*10*3, 행렬 2개는 곱하는 순서가 하나뿐)
    """
    n = len(dims) - 1                   # 행렬 개수
    if n <= 1:                          # 행렬이 0개·1개면 곱할 게 없다
        return 0
    dp = [[0] * (n + 1) for _ in range(n + 1)]      # dp[i][j]: i..j 구간 최소 비용
    for length in range(2, n + 1):      # 구간 길이를 2부터 늘려 간다(작은 구간 먼저)
        for i in range(1, n - length + 2):
            j = i + length - 1          # 길이 length인 구간 [i, j]
            dp[i][j] = float("inf")
            for k in range(i, j):       # 마지막에 [i,k] | [k+1,j]로 가르는 지점을 전부
                cost = dp[i][k] + dp[k + 1][j] + dims[i - 1] * dims[k] * dims[j]
                if cost < dp[i][j]:
                    dp[i][j] = cost     # 가장 싸게 가르는 방법을 채택
    return dp[1][n]


if __name__ == "__main__":
    # uv run python -m algorithms.dp   (다른 모듈을 임포트하므로 -m으로 실행)

    # ── 피보나치 네 트랙이 같은 값을 낸다(방식만 다르다) ──────────────
    print("fib(10) 네 방식:",
          fibonacci_naive(10),
          fibonacci_memo(10),
          fibonacci_cache(10),
          fibonacci_tabulation(10))                       # 55 55 55 55

    # ── 완전탐색(지수) vs 메모(선형): 같은 값, 호출 수는 하늘과 땅 ──────
    naive_calls, memo_calls = [0], [0]
    fibonacci_naive(30, naive_calls)
    fibonacci_memo(30, memo_calls)
    print(f"fib(30) = {fibonacci_tabulation(30)}")        # 832040
    print(f"  순수 재귀 호출 수 : {naive_calls[0]:>9,}")   # 2,692,537
    print(f"  메모이제이션 호출 : {memo_calls[0]:>9,}")     # 59
    print(f"  → 269만 번이 59번으로 줄었다(같은 답)")

    # ── E-3 완전탐색과 E-4 DP가 같은 답(거스름돈 복선 회수) ─────────────
    weird = [1, 3, 4]
    print("6원([1,3,4]) 최소 동전:",
          min_coins_bruteforce(6, weird),                 # 2 (E-3 완전탐색, 지수)
          min_coins_memo(6, weird),                       # 2 (E-4 메모, 다항)
          min_coins_tabulation(6, weird))                 # 2 (E-4 타뷸, 다항)
    print("5원([3]) 못 만듦:",
          min_coins_memo(5, [3]),                         # -1
          min_coins_tabulation(5, [3]))                   # -1

    # ── 1차원 DP 대표 유형 ────────────────────────────────────────────
    print("계단 5칸(1·2칸씩):",
          climb_stairs(5), climb_stairs_memo(5))          # 8 8
    print("2×5 타일링:", tile_2xn(5))                      # 8
    print("10을 1로 만들기(최소 연산):", make_1(10))         # 3 (10→9→3→1)
    print("5원 조합 수([1,2,5]):", coin_change_ways(5, [1, 2, 5]))   # 4

    # ── E-5: 2차원 DP ─────────────────────────────────────────────────
    treasure = [(6, 13), (4, 8), (3, 6), (5, 12)]
    print("\n0/1 배낭(한도 10) 2D·1D:",
          knapsack_2d(treasure, 10),                      # 21 (무게6+무게4 = 13+8)
          knapsack_1d(treasure, 10))                      # 21 (같은 답, 공간 O(capacity))

    seq = [10, 20, 10, 30, 20, 50]
    print("LIS n²·nlogn:",
          lis_n2(seq), lis_nlogn(seq))                    # 4 4 (10,20,30,50)

    print("LCS 길이·복원(ACAYKP, CAPCAK):",
          lcs_length("ACAYKP", "CAPCAK"),                 # 4
          lcs_reconstruct("ACAYKP", "CAPCAK"))            # ACAK

    print("편집 거리(kitten→sitting):",
          edit_distance("kitten", "sitting"))             # 3

    print("행렬 곱 최소 횟수([10,30,5,60]):",
          matrix_chain_order([10, 30, 5, 60]))            # 4500 ((AB)C)

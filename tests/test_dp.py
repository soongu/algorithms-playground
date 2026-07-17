"""E-4 동적 계획법(메모이제이션·타뷸레이션) 구현을 입력→출력으로 못박는다.

같은 점화식을 네 방식(순수 재귀·메모·@cache·타뷸)으로 푼 피보나치가 한 값으로
모이는지, E-3 완전탐색(min_coins_bruteforce)과 E-4 DP가 같은 최소 동전 수를 내는지,
메모이제이션이 순수 재귀의 지수적 호출 폭발을 선형 이하로 눌러 주는지까지 경계와
함께 기계로 보증한다. (교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.greedy_divide import min_coins_bruteforce
from algorithms.dp import (
    fibonacci_naive,
    fibonacci_memo,
    fibonacci_cache,
    fibonacci_tabulation,
    min_coins_memo,
    min_coins_tabulation,
    climb_stairs,
    climb_stairs_memo,
    tile_2xn,
    make_1,
    coin_change_ways,
)


# 피보나치 앞자리 — fib(0)=0부터 fib(15)=610까지 손으로 검산한 정답표.
FIB = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]


# ── 피보나치: 네 방식 각각의 정확성 ───────────────────────────
def test_fibonacci_naive_values():
    assert fibonacci_naive(0) == 0
    assert fibonacci_naive(1) == 1
    assert fibonacci_naive(10) == 55


def test_fibonacci_memo_values():
    assert fibonacci_memo(0) == 0
    assert fibonacci_memo(1) == 1
    assert fibonacci_memo(10) == 55


def test_fibonacci_cache_values():
    assert fibonacci_cache(0) == 0
    assert fibonacci_cache(1) == 1
    assert fibonacci_cache(10) == 55


def test_fibonacci_tabulation_values():
    assert fibonacci_tabulation(0) == 0
    assert fibonacci_tabulation(1) == 1
    assert fibonacci_tabulation(2) == 1        # 경계: fib(2)=fib(1)+fib(0)=1
    assert fibonacci_tabulation(10) == 55


def test_fibonacci_tabulation_matches_table():
    # 손으로 검산한 정답표와 한 자리씩 대조
    for n, expected in enumerate(FIB):
        assert fibonacci_tabulation(n) == expected


def test_fibonacci_four_tracks_agree():
    # 네 방식이 같은 값을 낸다 — 방식만 다르고 답은 하나다(작은 n으로 순수 재귀도 감당)
    for n in range(0, 16):
        expected = FIB[n]
        assert fibonacci_naive(n) == expected
        assert fibonacci_memo(n) == expected
        assert fibonacci_cache(n) == expected
        assert fibonacci_tabulation(n) == expected


def test_fibonacci_tabulation_is_constant_space_big_n():
    # 롤링 변수라 재귀 스택 없이 큰 n도 계산한다(값은 내장 계산과 대조)
    assert fibonacci_tabulation(100) == 354224848179261915075


# ── 호출 횟수: 순수 재귀는 지수, 메모는 선형 이하 ──────────────
def test_fibonacci_naive_call_count_explodes():
    # fib(30)을 순수 재귀로 구하면 호출이 수백만 번 — n²보다 압도적으로 많다
    counter = [0]
    fibonacci_naive(30, counter)
    assert counter[0] == 2692537          # 2·fib(31)-1
    assert counter[0] > 30 * 30 * 30      # 지수라 n의 어떤 다항보다 크게 폭발한다


def test_fibonacci_memo_call_count_is_linear():
    # 같은 fib(30)을 메모로 구하면 호출이 선형 이하(상수×n)로 눌린다
    n = 30
    counter = [0]
    fibonacci_memo(n, counter)
    assert counter[0] == 2 * n - 1        # 정확히 2n-1 = 59번
    assert counter[0] <= 4 * n            # 상수×n 경계 보증


def test_fibonacci_memo_far_fewer_calls_than_naive():
    naive, memo = [0], [0]
    fibonacci_naive(25, naive)
    fibonacci_memo(25, memo)
    assert memo[0] < naive[0]             # 같은 답, 호출은 하늘과 땅 차이


# ── 거스름돈 DP: E-3 완전탐색과 같은 계약(0→0, 못 만들면 -1) ────
def test_min_coins_memo_counterexample():
    # [1,3,4]로 6원 — 진짜 최소는 3+3=2개(그리디는 [4,1,1] 3개였다)
    assert min_coins_memo(6, [1, 3, 4]) == 2


def test_min_coins_tabulation_counterexample():
    assert min_coins_tabulation(6, [1, 3, 4]) == 2


def test_min_coins_zero_amount():
    # 0원은 동전 0개 — 못 만든 것(-1)과 구분된다
    assert min_coins_memo(0, [1, 3, 4]) == 0
    assert min_coins_tabulation(0, [1, 3, 4]) == 0


def test_min_coins_single_coin():
    assert min_coins_memo(4, [1, 3, 4]) == 1
    assert min_coins_tabulation(4, [1, 3, 4]) == 1


def test_min_coins_impossible_returns_minus_one():
    # 3원짜리로 5원은 못 만든다 → -1
    assert min_coins_memo(5, [3]) == -1
    assert min_coins_tabulation(5, [3]) == -1


def test_min_coins_exact_multiple():
    assert min_coins_memo(9, [3]) == 3
    assert min_coins_tabulation(9, [3]) == 3


def test_min_coins_dp_matches_bruteforce():
    # E-3 완전탐색(지수) == E-4 메모 == E-4 타뷸 — 같은 답, 다른 복잡도
    coins = [1, 3, 4]
    for amount in range(0, 21):
        brute = min_coins_bruteforce(amount, coins)
        assert min_coins_memo(amount, coins) == brute
        assert min_coins_tabulation(amount, coins) == brute


def test_min_coins_dp_matches_bruteforce_korean_coins():
    # 한국 동전 체계에서도 세 구현이 완전히 일치
    coins = [1, 5, 10, 50]
    for amount in range(0, 31):
        brute = min_coins_bruteforce(amount, coins)
        assert min_coins_memo(amount, coins) == brute
        assert min_coins_tabulation(amount, coins) == brute


# ── 계단 오르기: 타뷸 == 메모 ─────────────────────────────────
def test_climb_stairs_base_cases():
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3


def test_climb_stairs_representative():
    # 5칸을 1·2칸씩: 8가지 (피보나치 형태)
    assert climb_stairs(5) == 8


def test_climb_stairs_memo_matches_tabulation():
    # 같은 문제를 top-down·bottom-up으로 풀어도 값이 같다
    for n in range(0, 21):
        assert climb_stairs_memo(n) == climb_stairs(n)


# ── 2×n 타일링 ───────────────────────────────────────────────
def test_tile_2xn_base_cases():
    assert tile_2xn(0) == 1
    assert tile_2xn(1) == 1
    assert tile_2xn(2) == 2
    assert tile_2xn(3) == 3


def test_tile_2xn_representative():
    assert tile_2xn(5) == 8


def test_tile_2xn_is_fibonacci_shaped():
    # 초깃값이 dp[0]=dp[1]=1이라 계단 오르기와 값이 겹친다(같은 점화식)
    for n in range(0, 16):
        assert tile_2xn(n) == climb_stairs(n)


# ── n을 1로 만들기(백준 1463 형) ─────────────────────────────
def test_make_1_base_case():
    assert make_1(1) == 0                 # 1은 이미 1 — 연산 0번


def test_make_1_representative():
    # 10 → 9 → 3 → 1: 세 번 (÷2로 5로 가면 손해)
    assert make_1(10) == 3


def test_make_1_small_values():
    # 2→1(÷2, 1번), 3→1(÷3, 1번), 4→2→1(÷2 두 번, 2번), 6→2→1 또는 6→3→1(2번)
    assert make_1(2) == 1
    assert make_1(3) == 1
    assert make_1(4) == 2
    assert make_1(6) == 2


def test_make_1_greedy_would_fail():
    # 그리디로 '큰 나눗셈부터'면 10→5(÷2)→...로 손해 — DP라야 3번을 찾는다
    assert make_1(10) == 3


# ── 동전 조합의 수(순서 무관, 백준 2293 형) ───────────────────
def test_coin_change_ways_zero_amount():
    # 0원은 '아무것도 안 쓰는' 한 가지
    assert coin_change_ways(0, [1, 2, 5]) == 1


def test_coin_change_ways_representative():
    # 5원을 [1,2,5]로: {5}, {2,2,1}, {2,1,1,1}, {1,1,1,1,1} = 4가지
    assert coin_change_ways(5, [1, 2, 5]) == 4


def test_coin_change_ways_order_does_not_matter():
    # {1,2}와 {2,1}은 같은 조합 — 3원([1,2])은 {1,1,1},{1,2} 두 가지뿐
    assert coin_change_ways(3, [1, 2]) == 2


def test_coin_change_ways_single_coin():
    # 4원을 [2]로: {2,2} 한 가지. 홀수는 못 만드니 0가지
    assert coin_change_ways(4, [2]) == 1
    assert coin_change_ways(5, [2]) == 0


def test_coin_change_ways_classic_ten():
    # 10원을 [1,2,5]로 만드는 조합 수 = 10가지(코테 빈출 검산값)
    assert coin_change_ways(10, [1, 2, 5]) == 10

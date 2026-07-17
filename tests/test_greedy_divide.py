"""E-3 그리디(회의실 배정·거스름돈)와 분할정복(거듭제곱) 구현을 입력→출력으로 못박는다.

그리디의 정당성이 '정렬 기준'에 달려 있음(종료 정렬 vs 시작 정렬), 그리디가 늘 최적은
아님([1,3,4] 동전에서 그리디 3개 vs 최적 2개), 분할정복 거듭제곱의 호출 수가 로그로
줄어듦(2^1000이 열한 번)까지 경계와 함께 기계로 보증한다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.greedy_divide import (
    greedy_interval_scheduling,
    change_making_greedy,
    min_coins_bruteforce,
    power,
)


# 회의실 배정의 코테 대표 케이스 — 종료 시각 기준으로 고르면 최대 4개.
CLASSIC_INTERVALS = [
    (1, 4), (3, 5), (0, 6), (5, 7), (3, 9),
    (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16),
]


# ── 그리디: 회의실 배정(구간 스케줄링) ─────────────────────
def test_interval_scheduling_classic():
    # (1,4) → (5,7) → (8,11) → (12,16): 네 개가 최대
    assert greedy_interval_scheduling(CLASSIC_INTERVALS) == 4


def test_interval_scheduling_empty():
    assert greedy_interval_scheduling([]) == 0


def test_interval_scheduling_single():
    assert greedy_interval_scheduling([(1, 5)]) == 1


def test_interval_scheduling_all_overlap():
    # 셋이 서로 겹쳐 하나밖에 못 고른다
    assert greedy_interval_scheduling([(1, 5), (2, 6), (3, 7)]) == 1


def test_interval_scheduling_none_overlap():
    # 아무도 안 겹치면 전부 고른다
    assert greedy_interval_scheduling([(1, 2), (3, 4), (5, 6)]) == 3


def test_interval_scheduling_touching_ends_not_overlap():
    # 끝나는 시각과 시작 시각이 같으면 이어서 쓸 수 있다 → 겹침 아님
    assert greedy_interval_scheduling([(1, 3), (3, 5)]) == 2


def test_interval_scheduling_touching_chain():
    assert greedy_interval_scheduling([(0, 1), (1, 2), (2, 3), (3, 4)]) == 4


def test_interval_scheduling_end_sort_beats_start_sort():
    # 그리디 정당성의 핵심 — 정렬 기준이 틀리면 답이 틀린다.
    # 종료 정렬: (1,2) → (3,4)로 2개. 시작 정렬이면 (0,10)을 먼저 집어 1개뿐.
    assert greedy_interval_scheduling([(0, 10), (1, 2), (3, 4)]) == 2


def test_interval_scheduling_ignores_input_order():
    # 함수가 스스로 정렬하므로 입력 순서에 흔들리지 않는다
    shuffled = [(12, 16), (3, 5), (8, 11), (1, 4), (0, 6), (5, 7)]
    assert greedy_interval_scheduling(shuffled) == 4


def test_interval_scheduling_does_not_mutate_input():
    intervals = [(3, 5), (1, 4), (5, 7)]
    greedy_interval_scheduling(intervals)
    assert intervals == [(3, 5), (1, 4), (5, 7)]


# ── 그리디: 거스름돈 ──────────────────────────────────────
def test_change_making_korean_coins():
    # 1370원 = 500×2 + 100×3 + 50 + 10×2
    assert change_making_greedy(1370, [1, 5, 10, 50, 100, 500]) == [
        500, 500, 100, 100, 100, 50, 10, 10
    ]


def test_change_making_korean_coins_sum_matches():
    used = change_making_greedy(1370, [1, 5, 10, 50, 100, 500])
    assert sum(used) == 1370


def test_change_making_descending_order():
    # 큰 동전부터 담는다
    used = change_making_greedy(1370, [1, 5, 10, 50, 100, 500])
    assert used == sorted(used, reverse=True)


def test_change_making_zero_amount():
    assert change_making_greedy(0, [1, 5, 10]) == []


def test_change_making_exact_single_coin():
    assert change_making_greedy(500, [1, 5, 10, 50, 100, 500]) == [500]


def test_change_making_input_coin_order_irrelevant():
    # 함수가 내림차순으로 정렬하므로 입력 순서는 상관없다
    assert change_making_greedy(18, [500, 1, 100, 10, 50, 5]) == [10, 5, 1, 1, 1]


def test_change_making_impossible_returns_none():
    # 3원짜리로 5원을 만들 수 없다 → None (0원의 []와 구분된다)
    assert change_making_greedy(5, [3]) is None


def test_change_making_greedy_gets_stuck():
    # 4를 먼저 집으면 남은 2를 3으로 못 채운다 → 그리디는 실패로 본다
    assert change_making_greedy(6, [3, 4]) is None


def test_change_making_counterexample_is_suboptimal():
    # [1,3,4] 체계에서 6원: 그리디는 4를 먼저 집어 [4,1,1] 세 개
    assert change_making_greedy(6, [1, 3, 4]) == [4, 1, 1]
    assert len(change_making_greedy(6, [1, 3, 4])) == 3


def test_change_making_does_not_mutate_coins():
    coins = [1, 5, 10, 50, 100, 500]
    change_making_greedy(1370, coins)
    assert coins == [1, 5, 10, 50, 100, 500]


# ── 완전탐색: 진짜 최소 동전 개수 ─────────────────────────
def test_min_coins_counterexample_beats_greedy():
    # 그리디의 반례 — 3+3=6으로 두 개면 된다. 그리디는 세 개였다.
    assert min_coins_bruteforce(6, [1, 3, 4]) == 2
    assert len(change_making_greedy(6, [1, 3, 4])) == 3
    assert min_coins_bruteforce(6, [1, 3, 4]) < len(change_making_greedy(6, [1, 3, 4]))


def test_min_coins_zero_amount():
    assert min_coins_bruteforce(0, [1, 3, 4]) == 0


def test_min_coins_single_coin():
    assert min_coins_bruteforce(4, [1, 3, 4]) == 1


def test_min_coins_impossible_returns_minus_one():
    assert min_coins_bruteforce(5, [3]) == -1


def test_min_coins_matches_greedy_on_korean_coins():
    # 한국 동전 체계는 그리디가 최적이 되도록 설계돼 있다 (18원 = 10+5+1+1+1)
    coins = [1, 5, 10, 50, 100, 500]
    assert min_coins_bruteforce(18, coins) == len(change_making_greedy(18, coins)) == 5


def test_min_coins_matches_greedy_on_small_amounts():
    # 한국 동전 체계에선 작은 금액 전부에서 그리디 = 최적
    coins = [1, 5, 10, 50]
    for amount in range(0, 21):
        assert min_coins_bruteforce(amount, coins) == len(change_making_greedy(amount, coins))


def test_min_coins_exact_multiple():
    assert min_coins_bruteforce(9, [3]) == 3


# ── 분할정복: 빠른 거듭제곱 ───────────────────────────────
def test_power_basic():
    assert power(2, 10) == 1024


def test_power_exp_zero():
    assert power(2, 0) == 1


def test_power_exp_one():
    assert power(2, 1) == 2


def test_power_odd_exponent():
    assert power(3, 5) == 243


def test_power_base_one():
    assert power(1, 100) == 1


def test_power_matches_builtin_small():
    for base in range(0, 6):
        for exp in range(0, 11):
            assert power(base, exp) == base ** exp


def test_power_big_integer():
    # 파이썬 큰 정수 — 내장 2**1000과 한 자리도 다르지 않다
    assert power(2, 1000) == 2 ** 1000


def test_power_matches_builtin_pow():
    assert power(7, 13) == pow(7, 13)


def test_power_call_count_is_logarithmic():
    # 분할정복의 심장 — 지수를 반씩 접어 2^1000을 열한 번 만에 끝낸다.
    # 단순 반복 곱셈이었다면 1000번 곱해야 했다.
    trace = []
    power(2, 1000, trace)
    assert trace == [1000, 500, 250, 125, 62, 31, 15, 7, 3, 1, 0]
    assert len(trace) == 11


def test_power_call_count_grows_by_one_when_exp_doubles():
    # 지수가 두 배가 될 때 호출은 딱 한 번 는다 = O(log exp)
    small, big = [], []
    power(2, 1000, small)
    power(2, 2000, big)
    assert len(big) == len(small) + 1


def test_power_trace_halves_each_step():
    trace = []
    power(2, 100, trace)
    for prev, nxt in zip(trace, trace[1:]):
        assert nxt == prev // 2

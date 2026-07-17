"""E-4 과제 풀이(1·2·3칸 계단·이웃하지 않게 최대합·1로 만들기 경로 복원)가
입력→출력으로 정확한지 못박는다. (교안 답안에는 이 테스트를 인용하지 않는다.)
"""

from algorithms.exercises_e4 import (
    climb_stairs_123,
    max_non_adjacent_sum,
    make_1_path,
)
from algorithms.dp import make_1


# ── [기초] 1·2·3칸 계단 오르기 ────────────────────────────
def test_climb_stairs_123_three():
    # (1,1,1)·(1,2)·(2,1)·(3) 네 가지 (교안 발제 예시)
    assert climb_stairs_123(3) == 4


def test_climb_stairs_123_base_cases():
    assert climb_stairs_123(0) == 1     # 0칸은 가만히 있는 한 가지
    assert climb_stairs_123(1) == 1     # 1칸 한 걸음
    assert climb_stairs_123(2) == 2     # (1,1)·(2)


def test_climb_stairs_123_four():
    # dp[4]=dp[3]+dp[2]+dp[1]=4+2+1
    assert climb_stairs_123(4) == 7


def test_climb_stairs_123_five():
    # dp[5]=dp[4]+dp[3]+dp[2]=7+4+2
    assert climb_stairs_123(5) == 13


def test_climb_stairs_123_recurrence_holds():
    # 손으로 센 값들이 3항 점화식을 그대로 따른다
    for k in range(3, 20):
        assert climb_stairs_123(k) == (
            climb_stairs_123(k - 1)
            + climb_stairs_123(k - 2)
            + climb_stairs_123(k - 3)
        )


# ── [응용] 이웃하지 않게 골라 최대합 ──────────────────────
def test_max_non_adjacent_sum_pick_ends():
    # 3+10 = 13 (2·7을 건너뛴다) (교안 발제 예시)
    assert max_non_adjacent_sum([3, 2, 7, 10]) == 13


def test_max_non_adjacent_sum_pick_alternating():
    # 3+5+7 = 15 (교안 발제 예시)
    assert max_non_adjacent_sum([3, 2, 5, 10, 7]) == 15


def test_max_non_adjacent_sum_empty():
    assert max_non_adjacent_sum([]) == 0


def test_max_non_adjacent_sum_single():
    assert max_non_adjacent_sum([5]) == 5


def test_max_non_adjacent_sum_two_pick_larger():
    # 이웃이라 하나만 — 더 큰 5
    assert max_non_adjacent_sum([5, 1]) == 5


def test_max_non_adjacent_sum_all_negative():
    # 음수뿐이면 아무것도 안 골라 0 (최소 0 규칙)
    assert max_non_adjacent_sum([-1, -2]) == 0


def test_max_non_adjacent_sum_negative_in_middle():
    # 5+? 이웃 제약 — 5와 8은 한 칸 건너 함께, 음수는 안 고른다
    assert max_non_adjacent_sum([5, -3, 8]) == 13


def test_max_non_adjacent_sum_never_below_zero():
    # 안 고를 자유가 있어 어떤 입력도 음수를 돌려주지 않는다
    assert max_non_adjacent_sum([-5, -1, -100]) == 0


# ── [심화] 1로 만들기 + 경로 복원 ─────────────────────────
def test_make_1_path_representative():
    # 대표 경로 — 10-1→9, 9÷3→3, 3÷3→1 (교안 발제 예시)
    assert make_1_path(10) == (3, [10, 9, 3, 1])


def test_make_1_path_one():
    assert make_1_path(1) == (0, [1])


def test_make_1_path_two():
    assert make_1_path(2) == (1, [2, 1])


def test_make_1_path_count_matches_dp_make_1():
    # 반환 최소 횟수가 dp.py make_1과 완전히 일치한다(교차 검증)
    for n in range(1, 200):
        ops, _ = make_1_path(n)
        assert ops == make_1(n)


def test_make_1_path_is_valid_route():
    # 특정 경로를 하드코딩하지 않고 유효성으로 검증:
    #   길이 == 최소횟수+1 · 첫 원소==n · 마지막==1 · 각 단계가 유효한 연산
    for n in range(1, 200):
        ops, path = make_1_path(n)
        assert len(path) == ops + 1     # 연산 한 번마다 수 하나가 늘어난다
        assert path[0] == n             # 출발은 n
        assert path[-1] == 1            # 도착은 1
        for cur, nxt in zip(path, path[1:]):
            valid = (
                nxt == cur - 1                      # -1
                or (cur % 2 == 0 and nxt == cur // 2)   # ÷2
                or (cur % 3 == 0 and nxt == cur // 3)   # ÷3
            )
            assert valid                # 각 단계는 -1·÷2·÷3 중 하나여야 한다

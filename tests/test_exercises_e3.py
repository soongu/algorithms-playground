"""E-3 과제 풀이(곱하기 혹은 더하기·구명보트·색종이 만들기)가 입력→출력으로
정확한지 못박는다. (교안 답안에는 이 테스트를 인용하지 않는다.)
"""

from algorithms.exercises_e3 import max_result, min_boats, count_papers


# ── [기초] 곱하기 혹은 더하기 ─────────────────────────────
def test_max_result_with_zero_and_multiply():
    # 0+2 → ×9 → ×8 → ×4 = 576 (교안 발제 예시)
    assert max_result("02984") == 576


def test_max_result_all_multiply():
    # 5×6 → ×7 = 210 (교안 발제 예시)
    assert max_result("567") == 210


def test_max_result_single_zero():
    assert max_result("0") == 0


def test_max_result_single_digit():
    assert max_result("7") == 7


def test_max_result_all_zero():
    assert max_result("000") == 0


def test_max_result_all_one():
    # 1을 곱해 봐야 제자리라 전부 더한다 — 1+1+1
    assert max_result("111") == 3


def test_max_result_leading_one():
    # 1+2 = 3 → ×3 = 9. 첫 자리에서 곱했다면 1×2×3 = 6뿐이다
    assert max_result("123") == 9


def test_max_result_zero_in_middle():
    # 9+0 = 9 → ×9 = 81. 0을 곱했다면 쌓은 값이 통째로 날아간다
    assert max_result("909") == 81


def test_max_result_large_digits_all_multiply():
    assert max_result("99999") == 9 ** 5


def test_max_result_beats_all_multiply_and_all_add():
    # 그리디가 '전부 곱하기'·'전부 더하기' 어느 쪽보다도 크거나 같다
    s = "1023498"
    all_multiply = 1
    all_add = 0
    for ch in s:
        all_multiply *= int(ch)
        all_add += int(ch)
    assert max_result(s) >= all_multiply
    assert max_result(s) >= all_add


# ── [응용] 구명보트 ───────────────────────────────────────
def test_min_boats_basic():
    # 정렬 [50, 50, 70, 80] → 80 혼자·70 혼자·50+50 (교안 발제 예시)
    assert min_boats([70, 50, 80, 50], 100) == 3


def test_min_boats_all_alone():
    # 정렬 [50, 70, 80] → 어떤 둘을 붙여도 100을 넘어 전원 혼자 (교안 발제 예시)
    assert min_boats([70, 80, 50], 100) == 3


def test_min_boats_one_pair():
    # 정렬 [40, 50, 60, 90] → 90 혼자·40+60·50 혼자 (교안 발제 예시)
    assert min_boats([40, 50, 60, 90], 100) == 3


def test_min_boats_empty():
    assert min_boats([], 100) == 0


def test_min_boats_single_person():
    assert min_boats([50], 100) == 1


def test_min_boats_everyone_pairs_up():
    # 둘씩 딱 맞아떨어진다 — 네 명이 보트 두 대
    assert min_boats([50, 50, 50, 50], 100) == 2


def test_min_boats_everyone_alone():
    # 두 명만 타도 limit을 넘어 전원 혼자
    assert min_boats([90, 95, 99], 100) == 3


def test_min_boats_sum_exactly_limit():
    # 합이 limit과 정확히 같으면 함께 탈 수 있다(이하 조건)
    assert min_boats([40, 60], 100) == 1


def test_min_boats_does_not_mutate_input():
    people = [70, 50, 80, 50]
    min_boats(people, 100)
    assert people == [70, 50, 80, 50]       # sorted가 새 리스트를 만든다 — 입력은 보존


def test_min_boats_never_below_lower_bound():
    # 보트 한 대에 최대 두 명이니 어떤 답도 ceil(인원/2) 밑으로는 못 내려간다
    people = [30, 40, 50, 60, 70, 80]
    assert min_boats(people, 200) == 3      # 전원 둘씩 = 하한에 딱 붙는다


# ── [심화] 색종이 만들기 ──────────────────────────────────
def test_count_papers_all_blue():
    # 전부 파란색이라 자르지 않고 한 장 (교안 발제 예시)
    assert count_papers([[1, 1], [1, 1]]) == (0, 1)


def test_count_papers_mixed_2x2():
    # 색이 섞여 4등분 — 1×1 네 장 (교안 발제 예시)
    assert count_papers([[0, 1], [1, 0]]) == (2, 2)


def test_count_papers_single_white_cell():
    assert count_papers([[0]]) == (1, 0)


def test_count_papers_single_blue_cell():
    assert count_papers([[1]]) == (0, 1)


def test_count_papers_all_white_4x4():
    # 4×4가 통째로 한 색 — 4등분조차 하지 않는다
    assert count_papers([[0] * 4 for _ in range(4)]) == (1, 0)


def test_count_papers_one_quadrant_mixed_4x4():
    grid = [
        [1, 1, 0, 0],
        [1, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 0],
    ]
    # 4등분 → 왼위 파랑 1장 / 오른위 흰색 1장 / 왼아래 흰색 1장 /
    # 오른아래만 섞여 다시 4등분해 1×1 네 장(흰 3·파랑 1) = 흰 5·파랑 2
    assert count_papers(grid) == (5, 2)


def test_count_papers_8x8_mixed():
    grid = [
        [1, 1, 0, 0, 0, 0, 1, 1],
        [1, 1, 0, 0, 0, 0, 1, 1],
        [0, 0, 0, 0, 1, 1, 0, 0],
        [0, 0, 0, 0, 1, 1, 0, 0],
        [1, 0, 0, 0, 1, 1, 1, 1],
        [0, 1, 0, 0, 1, 1, 1, 1],
        [0, 0, 1, 1, 1, 1, 1, 1],
        [0, 0, 1, 1, 1, 1, 1, 1],
    ]
    # 사분면별 손계산 — 왼위(흰3·파1)·오른위(흰2·파2)·왼아래(흰4·파3)·오른아래(파1)
    assert count_papers(grid) == (9, 7)


def test_count_papers_checkerboard_cuts_to_cells():
    # 체스판은 어느 조각도 한 색이 아니라 1×1까지 쪼개진다 — 4×4면 16장
    grid = [[(r + c) % 2 for c in range(4)] for r in range(4)]
    assert count_papers(grid) == (8, 8)


def test_count_papers_half_and_half_4x4():
    grid = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [1, 1, 1, 1],
        [1, 1, 1, 1],
    ]
    # 위아래로 반씩 갈리면 4등분에서 멈춘다 — 2×2 네 장(흰 2·파랑 2), 1×1까지 안 내려간다
    assert count_papers(grid) == (2, 2)


def test_count_papers_2x2_half_and_half():
    # 2×2가 반씩 갈리면 더 쪼갤 데가 1×1뿐 — 네 장이 된다
    assert count_papers([[0, 0], [1, 1]]) == (2, 2)

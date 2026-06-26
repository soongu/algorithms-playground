"""B-1 과제 풀이가 입력→출력으로 정확한지 못박는다. (교안 답안에 인용)"""

from structures.exercises_b1 import (
    is_valid_parens,
    last_card,
    days_until_warmer,
)


# ── [기초] 한 종류 괄호 ─────────────────────────────────────────────────────
def test_is_valid_parens():
    assert is_valid_parens("(())") is True
    assert is_valid_parens("()()") is True
    assert is_valid_parens("())(") is False     # 개수는 맞지만 닫는 게 먼저 많아짐
    assert is_valid_parens("(((") is False
    assert is_valid_parens("") is True


# ── [응용] 원형 큐로 카드 버리기 ────────────────────────────────────────────
def test_last_card():
    assert last_card(1) == 1
    assert last_card(2) == 2
    assert last_card(4) == 4
    assert last_card(6) == 4


# ── [심화] 며칠 뒤 더 따뜻한 날 (모노토닉 스택) ─────────────────────────────
def test_days_until_warmer():
    assert days_until_warmer([3, 1, 4, 2]) == [2, 1, 0, 0]
    assert days_until_warmer([1, 2, 3, 4]) == [1, 1, 1, 0]   # 매일 다음 날이 더 따뜻
    assert days_until_warmer([4, 3, 2, 1]) == [0, 0, 0, 0]   # 계속 추워짐 → 전부 0
    assert days_until_warmer([]) == []

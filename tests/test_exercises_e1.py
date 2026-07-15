"""E-1 과제 풀이(재귀 거듭제곱·부분 수열 합 개수·올바른 괄호)가 정확한지 못박는다.

기초(power)·응용(count_subset_sum)·심화(generate_parentheses)를 경계까지 검증한다.
(교안·답안 본문에는 이 테스트 코드를 인용하지 않는다.)
"""

from algorithms.exercises_e1 import (
    power,
    count_subset_sum,
    generate_parentheses,
)


# ── [기초] 재귀 거듭제곱 ────────────────────────────────────────
def test_power():
    assert power(2, 10) == 1024
    assert power(3, 0) == 1        # 종료 조건: 지수 0 → 1
    assert power(5, 1) == 5
    assert power(2, 0) == 1
    assert power(10, 3) == 1000
    assert power(7, 2) == 49


# ── [응용] 합이 target인 부분 수열의 개수 ──────────────────────
def test_count_subset_sum():
    assert count_subset_sum([1, 2, 3], 3) == 2        # [3], [1,2]
    assert count_subset_sum([3, 34, 4, 12, 5, 2], 9) == 2   # [4,5], [3,4,2]
    assert count_subset_sum([1, 1, 1, 1], 2) == 6     # 4C2
    assert count_subset_sum([2, 4, 6], 6) == 2        # [6], [2,4]
    assert count_subset_sum([1, 2, 3], 100) == 0
    assert count_subset_sum([], 0) == 1               # 공집합 합 0
    assert count_subset_sum([5], 5) == 1


# ── [심화] 올바른 괄호 만들기 ──────────────────────────────────
def test_generate_parentheses():
    assert sorted(generate_parentheses(1)) == ["()"]
    assert sorted(generate_parentheses(2)) == sorted(["(())", "()()"])
    assert len(generate_parentheses(3)) == 5          # 카탈란 수 C(3) = 5
    assert sorted(generate_parentheses(3)) == sorted(
        ["((()))", "(()())", "(())()", "()(())", "()()()"]
    )


def test_generate_parentheses_all_valid():
    # 반환된 모든 문자열이 짝이 맞는 올바른 괄호인지 검증
    for n in range(1, 6):
        for s in generate_parentheses(n):
            assert len(s) == 2 * n
            bal = 0
            for ch in s:
                bal += 1 if ch == "(" else -1
                assert bal >= 0          # 닫는 괄호가 앞서지 않는다
            assert bal == 0              # 여는/닫는 개수가 같다

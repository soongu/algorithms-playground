"""A-1 과제 풀이 코드가 빅오 공식과 맞는지 못박는다."""

from complexity.exercises import (
    ex_a,
    ex_b,
    ex_c,
    ex_d,
    ex_e,
    has_common_pairs,
    has_common_seen,
)


# ── [기초] 판정 연습 — 연산 수가 판정 빅오와 일치 ──────────────────────────────
def test_ex_a_linear():
    assert ex_a(1000) == 1000                 # O(n)


def test_ex_b_triangular_is_quadratic():
    assert ex_b(100) == 100 * 99 // 2         # O(n^2) (삼각형도 n^2)


def test_ex_c_logarithmic():
    assert ex_c(8) == 4                        # 8→4→2→1 (+1) → O(log n)
    assert ex_c(1024) == 11


def test_ex_d_two_sequential_loops_is_linear():
    assert ex_d(1000) == 2000                  # 2n → O(n) (순차는 합)


def test_ex_e_constant_inner_is_linear():
    assert ex_e(1000) == 100_000               # n*100 → O(n) (상수 중첩)


# ── [응용] 공통 원소 ──────────────────────────────────────────────────────────
def test_has_common_pairs_no_match_full_scan():
    a, b = list(range(50)), list(range(50, 100))
    found, ops = has_common_pairs(a, b)
    assert found is False
    assert ops == 50 * 50                      # 공통 없음 → 모든 쌍 비교 O(n*m)


def test_has_common_seen_linear_scan():
    a, b = list(range(50)), list(range(50, 100))
    found, ops = has_common_seen(a, b)
    assert found is False
    assert ops == 50                           # b만 한 번 훑음 → O(n+m)


def test_has_common_found():
    found, ops = has_common_seen([1, 2, 3], [9, 8, 3])
    assert found is True

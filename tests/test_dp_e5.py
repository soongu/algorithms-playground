"""E-5 2차원 DP(0/1 배낭·LIS·LCS·편집 거리·구간 DP)를 입력→출력으로 못박는다.

배낭은 2차원 표와 1차원 롤링이 같은 답을 내는지, LIS는 O(n²)와 O(n log n) 두 트랙이
모든 입력에서 같은 길이를 내는지(랜덤·큰 입력 포함), LCS 복원 문자열이 실제로 두
문자열 양쪽의 부분 수열이면서 길이가 lcs_length와 맞는지, 편집 거리·구간 DP가 손으로
검산한 값과 일치하는지까지 경계와 함께 기계로 보증한다. (교안에는 이 테스트 코드를
인용하지 않는다.)
"""

import random

from algorithms.dp import (
    knapsack_2d,
    knapsack_1d,
    lis_n2,
    lis_nlogn,
    lcs_length,
    lcs_reconstruct,
    edit_distance,
    matrix_chain_order,
)


# ── 헬퍼: sub가 full의 부분 수열인가(순서 유지, 사이 건너뛰기 허용) ──────
def is_subsequence(sub, full):
    it = iter(full)
    return all(ch in it for ch in sub)


def test_is_subsequence_helper_sanity():
    # 헬퍼 자체가 맞는지부터 못박는다
    assert is_subsequence("ACAK", "ACAYKP")
    assert is_subsequence("ACAK", "CAPCAK")
    assert is_subsequence("", "abc")
    assert not is_subsequence("aca", "ACAYKP")     # 대소문자 구분
    assert not is_subsequence("cba", "abc")        # 순서가 어긋나면 부분 수열 아님


# ── 0/1 배낭: 2차원 표 ────────────────────────────────────────
def test_knapsack_2d_representative():
    # 무게2(가치3) + 무게3(가치4) = 무게5 안에서 가치 7
    assert knapsack_2d([(2, 3), (3, 4), (4, 5), (5, 6)], 5) == 7


def test_knapsack_2d_empty_and_too_heavy():
    assert knapsack_2d([], 5) == 0                 # 물건이 없으면 가치 0
    assert knapsack_2d([(6, 13)], 5) == 0          # 무게6은 한도5에 안 들어감
    assert knapsack_2d([(2, 3)], 0) == 0           # 한도0이면 아무것도 못 담음


def test_knapsack_2d_pick_best_pair():
    # 무게6(13)+무게4(8)=무게10, 가치21이 최적(무게5+무게4=20보다 크다)
    assert knapsack_2d([(6, 13), (4, 8), (3, 6), (5, 12)], 10) == 21


def test_knapsack_2d_single_item_fits():
    assert knapsack_2d([(3, 10)], 5) == 10
    assert knapsack_2d([(3, 10)], 3) == 10
    assert knapsack_2d([(3, 10)], 2) == 0


# ── 0/1 배낭: 1차원 롤링이 2차원과 완전히 같은 답 ──────────────
def test_knapsack_1d_matches_2d_fixed_cases():
    cases = [
        ([(2, 3), (3, 4), (4, 5), (5, 6)], 5),
        ([(6, 13), (4, 8), (3, 6), (5, 12)], 10),
        ([], 5),
        ([(6, 13)], 5),
        ([(1, 1), (1, 1), (1, 1)], 2),
        ([(3, 10)], 3),
    ]
    for items, cap in cases:
        assert knapsack_1d(items, cap) == knapsack_2d(items, cap)


def test_knapsack_1d_matches_2d_random():
    # 랜덤 입력 다수에서 2D와 1D가 한 번도 어긋나지 않는다
    rng = random.Random(20260719)
    for _ in range(200):
        n = rng.randint(0, 8)
        cap = rng.randint(0, 15)
        items = [(rng.randint(1, 8), rng.randint(1, 20)) for _ in range(n)]
        assert knapsack_1d(items, cap) == knapsack_2d(items, cap)


def test_knapsack_1d_uses_each_item_at_most_once():
    # 역순 순회 덕에 각 물건은 최대 한 번만 담긴다 —
    # 무게2(가치3) 한 개짜리를 한도10에 넣어도 가치는 3(여러 번 담기지 않음)
    assert knapsack_1d([(2, 3)], 10) == 3
    assert knapsack_2d([(2, 3)], 10) == 3


# ── LIS: O(n²) 표 채우기 ──────────────────────────────────────
def test_lis_n2_representative():
    assert lis_n2([10, 20, 10, 30, 20, 50]) == 4   # 10,20,30,50
    assert lis_n2([3, 10, 2, 1, 20]) == 3          # 3,10,20


def test_lis_n2_edge_cases():
    assert lis_n2([]) == 0                          # 빈 수열
    assert lis_n2([5]) == 1                         # 한 원소
    assert lis_n2([5, 4, 3, 2, 1]) == 1            # 내림차순이면 각자 혼자
    assert lis_n2([7, 7, 7, 7]) == 1              # 엄격 증가라 같은 값은 못 잇는다


def test_lis_n2_strictly_increasing():
    assert lis_n2([1, 2, 3, 4, 5]) == 5           # 이미 증가하면 전체가 LIS


# ── LIS: O(n log n) 이진 탐색 트랙이 O(n²)와 같은 길이 ─────────
def test_lis_nlogn_matches_n2_fixed_cases():
    cases = [
        [10, 20, 10, 30, 20, 50],
        [3, 10, 2, 1, 20],
        [],
        [5],
        [5, 4, 3, 2, 1],
        [7, 7, 7, 7],
        [1, 2, 3, 4, 5],
    ]
    for arr in cases:
        assert lis_nlogn(arr) == lis_n2(arr)


def test_lis_nlogn_matches_n2_random():
    # 랜덤·중복 있는 입력에서도 두 트랙이 항상 같은 길이(엄격 증가 기준)
    rng = random.Random(514229)
    for _ in range(200):
        arr = [rng.randint(0, 30) for _ in range(rng.randint(0, 40))]
        assert lis_nlogn(arr) == lis_n2(arr)


def test_lis_nlogn_handles_large_input():
    # n²가 버거운 크기에서도 O(n log n)은 즉시 답을 낸다(값은 명백한 케이스로 검산)
    assert lis_nlogn(list(range(10000))) == 10000
    assert lis_nlogn(list(range(10000, 0, -1))) == 1


# ── LCS: 길이 ─────────────────────────────────────────────────
def test_lcs_length_representative():
    assert lcs_length("ACAYKP", "CAPCAK") == 4     # ACAK
    assert lcs_length("ABCBDAB", "BDCAB") == 4


def test_lcs_length_edge_cases():
    assert lcs_length("abc", "abc") == 3           # 완전히 같으면 전체
    assert lcs_length("abc", "xyz") == 0           # 공통 글자 없음
    assert lcs_length("", "abc") == 0              # 한쪽이 비면 0
    assert lcs_length("abc", "") == 0


# ── LCS: 실제 문자열 복원(역추적) ─────────────────────────────
def test_lcs_reconstruct_is_valid_subsequence_of_both():
    pairs = [
        ("ACAYKP", "CAPCAK"),
        ("ABCBDAB", "BDCAB"),
        ("abc", "abc"),
        ("abc", "xyz"),
        ("", "abc"),
        ("AGGTAB", "GXTXAYB"),
    ]
    for a, b in pairs:
        sub = lcs_reconstruct(a, b)
        assert len(sub) == lcs_length(a, b)        # 길이가 LCS 길이와 일치
        assert is_subsequence(sub, a)              # a의 부분 수열
        assert is_subsequence(sub, b)              # b의 부분 수열


def test_lcs_reconstruct_deterministic_string():
    # '같으면 위 우선(>=)' 규칙이 내는 결정적 문자열(코드가 SoT)
    assert lcs_reconstruct("ACAYKP", "CAPCAK") == "ACAK"
    assert lcs_reconstruct("ABCBDAB", "BDCAB") == "BCAB"
    assert lcs_reconstruct("abc", "abc") == "abc"
    assert lcs_reconstruct("abc", "xyz") == ""


def test_lcs_reconstruct_matches_n2_random_length():
    rng = random.Random(28657)
    alphabet = "ABCD"
    for _ in range(150):
        a = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 10)))
        b = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 10)))
        sub = lcs_reconstruct(a, b)
        assert len(sub) == lcs_length(a, b)
        assert is_subsequence(sub, a)
        assert is_subsequence(sub, b)


# ── 편집 거리(Levenshtein) ────────────────────────────────────
def test_edit_distance_representative():
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("sunday", "saturday") == 3


def test_edit_distance_edge_cases():
    assert edit_distance("abc", "abc") == 0        # 같으면 0
    assert edit_distance("", "abc") == 3           # 빈 문자열 → 3글자: 삽입 3번
    assert edit_distance("abc", "") == 3           # 3글자 → 빈 문자열: 삭제 3번
    assert edit_distance("", "") == 0


def test_edit_distance_symmetry():
    # 삽입·삭제 비용이 같으니 편집 거리는 대칭이다
    pairs = [("kitten", "sitting"), ("sunday", "saturday"), ("flaw", "lawn")]
    for a, b in pairs:
        assert edit_distance(a, b) == edit_distance(b, a)


def test_edit_distance_single_operations():
    assert edit_distance("cat", "cut") == 1        # 교체 1번
    assert edit_distance("cat", "cats") == 1       # 삽입 1번
    assert edit_distance("cats", "cat") == 1       # 삭제 1번


# ── 구간 DP: 행렬 연쇄 곱셈 순서 ──────────────────────────────
def test_matrix_chain_order_representative():
    # ((AB)C): 10*30*5 + 10*5*60 = 1500 + 3000 = 4500
    assert matrix_chain_order([10, 30, 5, 60]) == 4500


def test_matrix_chain_order_four_matrices():
    assert matrix_chain_order([40, 20, 30, 10, 30]) == 26000


def test_matrix_chain_order_small():
    assert matrix_chain_order([10, 20]) == 0       # 행렬 1개 — 곱할 게 없다
    assert matrix_chain_order([5, 10, 3]) == 150   # 행렬 2개 — 순서가 하나뿐(5*10*3)


def test_matrix_chain_order_empty():
    assert matrix_chain_order([10]) == 0           # 행렬 0개
    assert matrix_chain_order([]) == 0

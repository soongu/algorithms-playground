"""문제 분별 도구가 지문 실마리를 알고리즘 후보로 옮기는지 확인한다.

이 도구는 '확정'이 아니라 '후보'를 낸다. 그래서 테스트도 '정확히 하나'가 아니라
'맞는 후보가 목록에 들어 있는가'와 '입력 크기로 완전탐색 가능 여부가 갈리는가'를
본다. (교안에는 이 테스트를 인용하지 않는다.)
"""

from patterns.problem_classifier import (
    Suggestion,
    classify,
    match_keywords,
    size_hint,
)


def _algorithms(suggestions):
    return {s.algorithm for s in suggestions}


# ── 키워드 → 후보 ──────────────────────────────────────────────────────────
def test_shortest_path_keyword_suggests_dijkstra():
    hits = match_keywords("두 지점 사이 최소 비용으로 가는 경로를 구하라")
    assert "다익스트라" in _algorithms(hits)


def test_order_keyword_suggests_topological_sort():
    hits = match_keywords("어떤 과목을 먼저 들어야 하는 선행 관계가 있다")
    assert "위상 정렬" in _algorithms(hits)


def test_cycle_keyword_suggests_union_find():
    hits = match_keywords("두 사람이 같은 그룹인지, 사이클이 생기는지 판정하라")
    assert "유니온 파인드" in _algorithms(hits)


def test_span_keyword_suggests_mst():
    hits = match_keywords("모든 섬을 전부 잇는 최소 비용의 다리를 놓아라")
    assert "MST(크루스칼/프림)" in _algorithms(hits)


def test_all_pairs_keyword_suggests_floyd():
    hits = match_keywords("각 도시 사이의 거리를 모두 구하라")
    assert "플로이드-워셜" in _algorithms(hits)


def test_returns_multiple_candidates_when_clues_overlap():
    # 실전 지문은 실마리가 여럿 섞인다 — 후보가 둘 이상 나오는 게 정상이다.
    hits = match_keywords("연속한 부분 배열 중 모든 경우를 살펴 최대를 구하라")
    algos = _algorithms(hits)
    assert len(algos) >= 2
    assert "투 포인터/슬라이딩 윈도우/누적합" in algos
    assert "백트래킹/완전탐색" in algos


def test_unknown_text_returns_no_candidates():
    # 익숙한 실마리가 없으면 빈 목록 — '모르니 구현·완전탐색부터'라는 신호다.
    assert match_keywords("어떤 실마리도 없는 밋밋한 지문") == []


def test_suggestion_carries_module_and_clue():
    hits = match_keywords("최단 거리")
    dijkstra = next(s for s in hits if s.algorithm == "다익스트라")
    assert isinstance(dijkstra, Suggestion)
    assert dijkstra.module == "F-1"
    assert dijkstra.clue


# ── 입력 크기 힌트 ─────────────────────────────────────────────────────────
def test_size_hint_small_n_allows_brute_force():
    note, allowed = size_hint(20)
    assert "O(2^n)" in allowed
    assert "완전탐색" in note


def test_size_hint_large_n_rejects_quadratic():
    note, allowed = size_hint(100_000)
    assert "O(n^2)" not in allowed
    assert "O(n log n)" in allowed


def test_size_hint_mid_n_allows_quadratic():
    _, allowed = size_hint(1_000)
    assert "O(n^2)" in allowed


# ── 통합: 지문 + 크기 ──────────────────────────────────────────────────────
def test_classify_without_size_has_only_candidates():
    out = classify("최단 거리를 구하라")
    assert "다익스트라" in _algorithms(out["candidates"])
    assert "size_note" not in out


def test_classify_with_size_adds_size_fields():
    out = classify("가능한 모든 조합을 살펴라", n=15)
    assert "백트래킹/완전탐색" in _algorithms(out["candidates"])
    assert "완전탐색" in out["size_note"]
    assert "O(2^n)" in out["feasible_complexities"]

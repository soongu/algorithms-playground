"""F-3 빠른 출력·토막 일괄 읽기가 입력→출력으로 정확한지 못박는다.

쓰는 통로를 io.StringIO().write로 주입해 '실제로 나간 내용'을 그대로 받아 본다.
세 가지 출력 방식(print 반복·write 반복·join 일괄)은 속도만 다르고 결과가
글자 하나까지 같아야 한다 — 그게 갈아 끼워도 안전하다는 근거다.
빅오는 코드 docstring에 적혀 있고, 이 테스트는 '결과가 맞는지'를 보증한다.
(교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import io

from patterns.fast_io import (
    measure_output,
    solve_doubled,
    token_reader,
    write_grid,
    write_lines,
    write_lines_one_by_one,
    write_lines_with_print,
)


# ── 출력 누적: 세 방식의 결과가 같은가 ──────────────────────────────────────
def test_write_lines_joins_with_newline():
    out = io.StringIO()
    write_lines([1, 2, 3], out.write)
    assert out.getvalue() == "1\n2\n3\n"


def test_write_lines_calls_write_only_once():
    # 일괄 출력의 핵심은 '호출 횟수 1'이다 — 값이 많아도 write는 한 번뿐.
    calls = []
    write_lines(range(100), calls.append)
    assert len(calls) == 1


def test_one_by_one_calls_write_per_value():
    calls = []
    write_lines_one_by_one([1, 2, 3], calls.append)
    assert len(calls) == 3
    assert "".join(calls) == "1\n2\n3\n"


def test_three_output_ways_produce_identical_text():
    values = [10, -3, 0, 7]
    a, b, c = io.StringIO(), io.StringIO(), io.StringIO()
    write_lines_with_print(values, a)
    write_lines_one_by_one(values, b.write)
    write_lines(values, c.write)
    assert a.getvalue() == b.getvalue() == c.getvalue() == "10\n-3\n0\n7\n"


def test_write_lines_converts_non_int_values():
    out = io.StringIO()
    write_lines(["abc", 1.5, True], out.write)
    assert out.getvalue() == "abc\n1.5\nTrue\n"


def test_write_lines_accepts_generator():
    out = io.StringIO()
    write_lines((x * x for x in range(4)), out.write)
    assert out.getvalue() == "0\n1\n4\n9\n"


# ── 격자 출력 ───────────────────────────────────────────────────────────────
def test_write_grid_rows_and_columns():
    out = io.StringIO()
    write_grid([[1, 2, 3], [4, 5, 6]], out.write)
    assert out.getvalue() == "1 2 3\n4 5 6\n"


def test_write_grid_calls_write_only_once():
    calls = []
    write_grid([[1, 2], [3, 4], [5, 6]], calls.append)
    assert len(calls) == 1


# ── 토막 일괄 읽기 ──────────────────────────────────────────────────────────
def test_token_reader_crosses_line_boundaries():
    # 줄 구조와 무관하게 공백·줄바꿈을 가리지 않고 순서대로 꺼낸다.
    fake_input = io.StringIO("3\n10 20\n30\n")
    next_token = token_reader(fake_input.read)
    assert [next_token() for _ in range(4)] == ["3", "10", "20", "30"]


def test_token_reader_handles_extra_whitespace():
    fake_input = io.StringIO("  5   7  \n\n  9 \n")
    next_token = token_reader(fake_input.read)
    assert [next_token() for _ in range(3)] == ["5", "7", "9"]


# ── 읽기·출력 양쪽을 붙인 골격 ──────────────────────────────────────────────
def test_solve_doubled_end_to_end():
    fake_input = io.StringIO("3\n1 2 3\n")
    out = io.StringIO()
    solve_doubled(fake_input.read, out.write)
    assert out.getvalue() == "2\n4\n6\n"


def test_solve_doubled_reads_only_n_values():
    # n보다 뒤에 값이 더 있어도 앞의 n개만 쓴다.
    fake_input = io.StringIO("2\n5 6 7 8\n")
    out = io.StringIO()
    solve_doubled(fake_input.read, out.write)
    assert out.getvalue() == "10\n12\n"


def test_solve_doubled_values_spread_over_lines():
    fake_input = io.StringIO("4\n1\n2\n3\n4\n")
    out = io.StringIO()
    solve_doubled(fake_input.read, out.write)
    assert out.getvalue() == "2\n4\n6\n8\n"


# ── 실측 함수 ───────────────────────────────────────────────────────────────
def test_measure_output_returns_three_positive_timings():
    result = measure_output(1000)
    assert set(result) == {"print", "write", "join"}
    assert all(seconds > 0 for seconds in result.values())


def test_measure_output_writes_same_content_for_each_way(tmp_path):
    # 측정용 경로를 주면 실제 파일로 내보낸다 — 마지막에 남는 건 join 판의 결과.
    target = tmp_path / "out.txt"
    measure_output(5, target_path=str(target))
    assert target.read_text() == "0\n1\n2\n3\n4\n"

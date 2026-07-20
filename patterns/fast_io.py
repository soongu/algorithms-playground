"""빠른 입출력 — sys.stdin으로 시간 초과(TLE)를 피한다. (A-2)

입력이 수십만 줄로 커지면 input()은 너무 느려 '풀이는 맞는데 시간 초과'가
난다. input()은 매 호출마다 줄을 다듬는 부가 작업을 하는데, sys.stdin.readline은
그 군더더기가 없어 훨씬 빠르다. 둘 다 한 줄 읽기 자체는 O(줄 길이)지만,
호출당 상수(constant)가 작아 대량 입력에서 차이가 벌어진다.

읽는 통로만 read_line으로 떼어 두면, 실전에선 sys.stdin.readline을 넘기고
테스트에선 가짜 입력을 넘겨 같은 로직을 검증할 수 있다.

--- 나가는 쪽(출력) — F-3에서 잇는다 ---

들어오는 쪽을 빠르게 했으면 나가는 쪽도 같은 문제를 겪는다. 답이 수십만 줄이면
반복문 안에서 print()를 그만큼 호출하게 되는데, 호출 하나하나의 상수가 쌓여
'풀이는 맞는데 시간 초과'가 다시 난다. 해법도 같은 결이다 — 답을 리스트에 모아
'\\n'.join으로 한 문자열을 만들고 sys.stdout.write로 딱 한 번 내보낸다.

여기서도 빅오는 바뀌지 않는다. n줄을 내보내는 일은 어느 쪽이든 O(n)이다.
바뀌는 건 A-2에서와 똑같이 상수배다. 대신 출력을 모아 두는 만큼 메모리를
쓰므로(공간 O(전체 출력 길이)), 시간을 사고 공간을 내주는 맞바꿈이다.

쓰는 통로도 read_line처럼 write 인자로 떼어 둔다. 실전에선 sys.stdout.write를
넘기고, 테스트에선 io.StringIO().write를 넘겨 나간 내용을 그대로 받아 본다.
"""

import sys


def sum_of_line(read_line):
    """두 줄을 읽는다: 첫 줄 n, 둘째 줄 n개의 정수. 그 정수들의 합을 돌려준다.

    read_line은 '한 줄을 돌려주는 함수'다. 실전: sum_of_line(sys.stdin.readline).
    입력 길이에 비례 → 시간 O(n).
    """
    n = int(read_line())
    nums = list(map(int, read_line().split()))
    return sum(nums[:n])


# ── 나가는 쪽: 출력 누적 (F-3) ────────────────────────────────────────────


def write_lines_with_print(values, out):
    """값들을 한 줄에 하나씩, print()를 값마다 한 번씩 호출해 내보낸다.

    학생이 가장 먼저 쓰는 형태이자 대량 출력에서 시간 초과를 부르는 쪽이다.
    시간 O(n), 공간 O(1)(모아 두지 않는다). 빅오는 아래 write_lines와 똑같지만
    print() 호출당 상수가 커서 실측이 벌어진다.
    """
    for value in values:
        print(value, file=out)


def write_lines_one_by_one(values, write):
    """값들을 한 줄에 하나씩, write를 값마다 한 번씩 호출해 내보낸다.

    print()를 sys.stdout.write로 바꾼 중간 단계다. print()가 하던 부가 작업
    (인자 훑기·sep/end 처리)이 빠져 print 판보다 빠르지만, 호출 자체는 여전히
    n번이라 아래 일괄 출력에는 못 미친다. 시간 O(n), 공간 O(1).
    """
    for value in values:
        write(str(value) + "\n")


def write_lines(values, write):
    """값들을 한 줄에 하나씩, 모아서 write 한 번으로 내보낸다 — 실전 코테 표준.

    문자열로 바꿔 리스트에 모은 뒤 '\\n'.join으로 한 문자열을 만들고 write를
    딱 한 번 호출한다. 시간 O(n)으로 위 두 함수와 빅오가 같다. 바뀌는 건 상수배다
    (A-2에서 입력에 대해 짚은 것과 같은 논리 — 빅오가 버린 상수가 승부를 가른다).

    공짜는 아니다. 출력 전체를 메모리에 들고 있으므로 공간이 O(1)에서
    O(전체 출력 길이)로 는다. 시간을 사고 공간을 내주는 맞바꿈이다.
    """
    write("\n".join(map(str, values)) + "\n")


def write_grid(rows, write):
    """2차원 격자를 '한 줄에 한 행, 값은 공백으로' 모아서 한 번에 내보낸다.

    행 안은 ' '.join, 행 사이는 '\\n'.join으로 두 번 이어 붙인 뒤 write 한 번.
    행 h개·열 w개면 시간 O(h·w), 공간 O(h·w)다. 격자 답을 print(*row)로 h번
    내보내는 형태를 한 번의 출력으로 바꾸는 자리다.
    """
    write("\n".join(" ".join(map(str, row)) for row in rows) + "\n")


# ── 들어오는 쪽: 토막(token) 일괄 읽기 (F-3) ──────────────────────────────


def token_reader(read_all):
    """입력 전체를 한 번에 읽어 공백으로 쪼개 두고, 토막을 하나씩 꺼내는 함수를 준다.

    A-2의 readline이 '줄 단위'였다면 이쪽은 '토막 단위'다. 줄바꿈과 공백을 가리지
    않고 sys.stdin.read().split()으로 전부 쪼개 두므로, 값이 몇 줄에 걸쳐 흩어져
    있어도 next_token()을 부른 횟수만큼 순서대로 꺼내 쓸 수 있다. 줄 구조가
    들쭉날쭉한 입력에서 특히 편하다.

    실전: next_token = token_reader(sys.stdin.read).
    전체 입력 길이 m에 대해 쪼개는 데 시간 O(m), 토막을 담아 두므로 공간 O(m).
    꺼내는 것 자체는 호출당 O(1)이다.
    """
    tokens = iter(read_all().split())
    return lambda: next(tokens)


def solve_doubled(read_all, write):
    """읽기·출력 양쪽을 다 빠르게 한 골격: n개의 수를 읽어 각각 2배를 한 줄씩 낸다.

    첫 토막이 개수 n, 이어지는 n개가 수다. 입력은 토막 일괄 읽기로, 출력은
    누적 후 한 번에 — 코테에서 대량 입출력 문제를 만났을 때의 표준 뼈대다.
    시간 O(n), 공간 O(n).

    실전: solve_doubled(sys.stdin.read, sys.stdout.write).
    """
    next_token = token_reader(read_all)
    n = int(next_token())
    write_lines([int(next_token()) * 2 for _ in range(n)], write)


# ── 실측: 출력 방식별 경과 시간 (F-3) ─────────────────────────────────────


def measure_output(n, target_path=None):
    """출력 방식 세 가지의 경과 시간을 실제로 재서 초 단위로 돌려준다.

    터미널로 내보내면 화면에 그리는 비용과 줄 단위 버퍼링이 섞여 측정이 왜곡되므로,
    기본값으로 os.devnull(빈 구멍) 파일에 내보내 순수 출력 비용만 잰다. 판정
    서버가 출력을 파일·파이프로 받는 상황과 같은 조건이다.

    print 판은 sys.stdout을 그 파일로 갈아 끼운 뒤 print(value)를 그대로 부른다 —
    학생이 실제로 쓰는 모습 그대로 재기 위해서다.

    돌려주는 값: {'print': 초, 'write': 초, 'join': 초}
    """
    import contextlib
    import os
    import time

    path = target_path or os.devnull
    values = range(n)
    result = {}

    with open(path, "w") as out:
        start = time.perf_counter()
        with contextlib.redirect_stdout(out):
            for value in values:
                print(value)
        result["print"] = time.perf_counter() - start

    with open(path, "w") as out:
        start = time.perf_counter()
        write_lines_one_by_one(values, out.write)
        result["write"] = time.perf_counter() - start

    with open(path, "w") as out:
        start = time.perf_counter()
        write_lines(values, out.write)
        result["join"] = time.perf_counter() - start

    return result


def main():
    # 실전 코테에서 쓰는 모습: 표준 입력을 sys.stdin.readline으로 빠르게 읽는다.
    print(sum_of_line(sys.stdin.readline))


if __name__ == "__main__":
    main()

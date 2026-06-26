"""빠른 입출력 — sys.stdin으로 시간 초과(TLE)를 피한다. (A-2)

입력이 수십만 줄로 커지면 input()은 너무 느려 '풀이는 맞는데 시간 초과'가
난다. input()은 매 호출마다 줄을 다듬는 부가 작업을 하는데, sys.stdin.readline은
그 군더더기가 없어 훨씬 빠르다. 둘 다 한 줄 읽기 자체는 O(줄 길이)지만,
호출당 상수(constant)가 작아 대량 입력에서 차이가 벌어진다.

읽는 통로만 read_line으로 떼어 두면, 실전에선 sys.stdin.readline을 넘기고
테스트에선 가짜 입력을 넘겨 같은 로직을 검증할 수 있다.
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


def main():
    # 실전 코테에서 쓰는 모습: 표준 입력을 sys.stdin.readline으로 빠르게 읽는다.
    print(sum_of_line(sys.stdin.readline))


if __name__ == "__main__":
    main()

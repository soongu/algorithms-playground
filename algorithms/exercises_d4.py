"""D-4 투 포인터·슬라이딩 윈도우·누적합 과제 풀이. (교안 D4-answers 예시답안의 정답 코드)

[기초] is_palindrome          — 마주 보는 투 포인터로 회문 검사 (Step 1 회수)
[응용] subarray_sum_positive  — 가변 슬라이딩 윈도우로 합이 정확히 target인 구간 (Step 5 회수)
[심화] longest_equal_binary   — 0→-1 치환 후 누적합+해시로 합이 0인 최장 구간 (Step 7 회수)
"""


def is_palindrome(s):
    """s가 회문(앞뒤가 같음)인지 O(n) 시간·O(1) 공간에 판정한다.

    마주 보는 투 포인터 — lo(맨 앞)와 hi(맨 뒤)가 안으로 조여 오며 문자를 견준다. 한 쌍이라도
    다르면 회문이 아니다(즉시 False). 끝까지 어긋나지 않고 두 포인터가 가운데서 만나면 회문이다.
    s == s[::-1]도 답은 같지만 뒤집은 문자열을 새로 만드느라 O(n) 공간을 쓴다 — 투 포인터는 O(1).
    """
    lo, hi = 0, len(s) - 1
    while lo < hi:
        if s[lo] != s[hi]:
            return False
        lo += 1
        hi -= 1
    return True


def subarray_sum_positive(arr, target):
    """양수 배열 arr에서 합이 정확히 target인 연속 구간의 (시작, 끝)을 O(n)에 반환한다(없으면 None).

    가변 슬라이딩 윈도우 — 오른쪽 right로 창문을 넓히고, 합이 target을 넘으면 왼쪽 left를
    조인다. 양수 배열이라 넓히면 합이 커지고 조이면 작아지는 단조성이 보장돼, 넘으면 조이고
    부족하면 넓히는 판단이 옳다. 합이 정확히 target이 되는 순간의 (left, right)가 답이다.
    두 포인터가 되돌아오지 않아 O(n) 시간·O(1) 공간. 끝 인덱스는 포함이다.
    """
    left = 0
    window = 0
    for right in range(len(arr)):
        window += arr[right]                     # 오른쪽으로 창문을 넓힌다
        while window > target and left <= right:  # 넘으면 왼쪽을 조인다
            window -= arr[left]
            left += 1
        if window == target:
            return (left, right)
    return None


def longest_equal_binary(arr):
    """0과 1로 된 arr에서 0과 1의 개수가 같은 최장 연속 구간의 길이를 O(n)에 반환한다.

    0을 -1로 바꿔 생각하면 '0과 1의 개수가 같다' == '그 구간의 합이 0'이 된다. 구간 합은
    누적합의 차라, '합이 0인 구간' == '누적합이 같은 두 위치 사이'다. 그래서 누적합(running)을
    굴리며 각 값이 '처음 나온 위치'만 해시에 저장한다 — 같은 값을 다시 만나면 그 사이가 합 0
    구간이고, 처음 위치와의 거리가 가장 길다. first[0] = -1은 맨 앞부터 시작하는 구간을 위한
    빈 접두다. 시간 O(n), 공간 O(n).
    """
    first = {0: -1}
    running = 0
    best = 0
    for i, x in enumerate(arr):
        running += 1 if x == 1 else -1
        if running in first:
            best = max(best, i - first[running])
        else:
            first[running] = i
    return best

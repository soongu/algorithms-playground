"""슬라이딩 윈도우 — 구간(창문)을 미끄러뜨리며 O(n)에 훑는 실전 틀. (D-4)

슬라이딩 윈도우는 '같은 방향 투 포인터'(algorithms/two_pointers.py)의 한 갈래다. 두
포인터(left·right)가 구간의 양 끝을 잡고 둘 다 왼쪽에서 오른쪽으로만 움직이며, 그 사이의
'창문'을 유지한다. 창문이 한 칸 밀릴 때 처음부터 다시 더하지 않고, 나가는 값만 빼고
들어오는 값만 더해 O(1)에 갱신하는 게 핵심이다. 그래서 매 구간을 새로 훑는 O(n·k)·O(n²)가
O(n)으로 준다.

  ① 고정 길이 창문 : 크기 k가 고정. 한 칸 밀며 (들어온 값 - 나간 값)만 갱신 (max_sum_window)
  ② 가변 길이 창문 : 오른쪽으로 넓히고, 조건을 넘으면 왼쪽을 조인다 (min_len_subarray·longest_unique)

'1초 ≈ 1억 연산' 잣대로, 길이 k 부분합의 최댓값을 매 구간 sum()으로 구하면 O(n·k)다.
슬라이딩 윈도우로 갱신만 하면 O(n). n·k가 시간을 넘길 때 이 차이가 합격/불합격을 가른다.
"""


def max_sum_window(arr, k):
    """길이 k인 연속 구간의 합 중 최댓값을 O(n)에 반환한다(불가능하면 0).

    고정 길이 슬라이딩 윈도우. 먼저 앞의 k개로 첫 창문을 만들고, 창문을 한 칸씩 밀 때마다
    '새로 들어온 arr[i]를 더하고 빠져나간 arr[i-k]를 뺀다'로 O(1)에 갱신한다. 매 구간을
    sum(arr[i:i+k])로 새로 더하면 O(n·k)지만, 갱신만 하면 O(n)·O(1) 공간이다.

    슬라이싱 sum(arr[i:i+k])은 짧고 편하지만 매번 k개를 다시 더해 O(k)다 — 창문이 많으면
    이 편함이 O(n·k)로 돌아온다. 그래서 실전에선 '빼고 더하는' 갱신을 손에 익힌다.
    """
    n = len(arr)
    if k <= 0 or k > n:
        return 0
    window = sum(arr[:k])
    best = window
    for i in range(k, n):
        window += arr[i] - arr[i - k]        # 들어온 값 더하고 나간 값 뺀다 (O(1))
        if window > best:
            best = window
    return best


def min_len_subarray(arr, target):
    """합이 target 이상인 가장 짧은 연속 구간의 길이를 O(n)에 반환한다(없으면 0).

    가변 길이 슬라이딩 윈도우(양수 배열 가정, LeetCode 209). right를 오른쪽으로 밀어
    창문을 넓히다가, 창문 합이 target 이상이 되면 left를 조여 창문을 줄이며 '조건을
    유지하는 최소 길이'를 노린다. left와 right가 각자 최대 n번만 나아가니 O(n)·O(1).

    두 포인터가 되돌아가지 않는 게 O(n)의 비결이다 — 넓혔다 줄이길 반복해도 각 원소는
    창문에 한 번 들어오고 한 번 나갈 뿐이다.
    """
    n = len(arr)
    left = 0
    window = 0
    best = n + 1
    for right in range(n):
        window += arr[right]                 # 오른쪽으로 창문을 넓힌다
        while window >= target:              # 조건을 만족하면 왼쪽을 조여 최소 길이를 노린다
            best = min(best, right - left + 1)
            window -= arr[left]
            left += 1
    return best if best <= n else 0


def longest_unique(s):
    """중복 문자가 없는 가장 긴 부분 문자열의 길이를 O(n)에 반환한다(LeetCode 3).

    가변 길이 슬라이딩 윈도우 + 해시. last[문자] = 그 문자를 마지막으로 본 인덱스를
    dict에 유지한다. right를 밀며 새 문자를 보는데, 그 문자가 '지금 창문 안(left 이상)'에서
    이미 나왔다면 left를 그 다음 칸으로 점프시켜 중복을 창문 밖으로 밀어낸다. 매 칸에서
    창문 길이(right - left + 1)의 최댓값을 갱신한다. 한 번 훑으니 O(n), 공간은 문자 종류만큼.

    last[ch] >= left 조건이 핵심이다 — 창문 밖에 남은 옛 중복은 무시해야 창문을 헛되이
    줄이지 않는다("abba"에서 마지막 a를 만날 때 옛 a는 이미 창문 밖이라 점프하지 않는다).
    """
    last = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1              # 중복을 만나면 창문 왼쪽을 그 다음으로 점프
        last[ch] = right
        best = max(best, right - left + 1)
    return best

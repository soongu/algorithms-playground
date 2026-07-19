"""E-5 과제 풀이 — 격자 최소 경로 합·최장 공통 부분 문자열·최장 바이토닉 부분 수열. (E-5)

[기초] grid_min_path_sum          : 좌상단→우하단, 오른쪽·아래로만 갈 때 지나는 칸 합의 최소.
[응용] longest_common_substring   : 두 문자열의 최장 공통 '부분 문자열'(연속) 길이. LCS와 대조.
[심화] longest_bitonic_subsequence: 증가하다 감소하는 최장 부분 수열 길이. LIS를 양방향으로 결합.

E-5 본편(dp.py)의 knapsack·lis·lcs·edit_distance·matrix_chain을 응용한 별도 과제 3개다.
전부 2차원 표(또는 두 개의 1차원 표)를 채우는 DP다. (교안 답안에는 이 파일의 pytest가
아니라 함수 구현과 입력→출력 예시만 인용한다.)
"""


def grid_min_path_sum(grid):
    """좌상단(0,0)→우하단(m-1,n-1)을 오른쪽·아래로만 갈 때 지나는 칸 값 합의 최소 — 2차원 DP.

    점화식 dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]).
    첫 행 dp[0][j] = dp[0][j-1] + grid[0][j] (왼쪽에서만 옴),
    첫 열 dp[i][0] = dp[i-1][0] + grid[i][0] (위에서만 옴), dp[0][0] = grid[0][0].

    E-5의 2차원 DP 입문이다. 어떤 칸 (i,j)에 도착하는 마지막 한 걸음은 둘 중 하나다 —
    바로 위 칸 (i-1,j)에서 아래로 내려오거나, 바로 왼쪽 칸 (i,j-1)에서 오른쪽으로 오거나.
    그러니 (i,j)까지의 최소 합은 '위 칸까지의 최소'와 '왼 칸까지의 최소' 중 작은 쪽에 지금
    칸 값을 더한 것이다. 첫 행은 위가 없어 왼쪽으로만, 첫 열은 왼쪽이 없어 위로만 누적한다.

    표를 좌상단부터 행 우선으로 채우면 dp[i-1][j]·dp[i][j-1]은 늘 이미 계산돼 있다.
    도착 칸 dp[m-1][n-1]이 답이다. 경로 자체가 필요하면 came_from을 함께 적어 되짚으면 된다.

    시간 O(m×n): 모든 칸을 한 번씩 채운다. 공간 O(m×n): 표 전체(단 한 행씩만 참조하니
    직전 행만 남기면 O(n)으로 줄일 수 있다 — 롤링 배열). 코테 '최소/최대 경로 합'의 표준형이다.
    예) grid_min_path_sum([[1,3,1],[1,5,1],[4,2,1]])=7 (1→3→1→1→1),
        grid_min_path_sum([[5]])=5, ([[1,2,3]])=6 (첫 행), ([[1],[2],[3]])=6 (첫 열).
    """
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]        # dp[i][j] = (0,0)에서 (i,j)까지 최소 합
    dp[0][0] = grid[0][0]                    # 출발 칸은 자기 값
    for j in range(1, n):                    # 첫 행: 왼쪽에서만 온다
        dp[0][j] = dp[0][j - 1] + grid[0][j]
    for i in range(1, m):                    # 첫 열: 위에서만 온다
        dp[i][0] = dp[i - 1][0] + grid[i][0]
    for i in range(1, m):                    # 나머지 칸: 위·왼쪽 중 작은 쪽 + 지금 값
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])
    return dp[m - 1][n - 1]                   # 도착 칸이 답


def longest_common_substring(a, b):
    """두 문자열의 최장 공통 '부분 문자열'(연속) 길이 — 2차원 DP. LCS(부분 수열)와 대조.

    점화식 dp[i][j] = dp[i-1][j-1] + 1  (a[i-1] == b[j-1]일 때),
                    dp[i][j] = 0        (다르면 0으로 리셋 — 연속이 끊긴다).
    답 = 표 전체 dp[i][j]의 최댓값. dp[i][j] = a의 i번째·b의 j번째에서 '끝나는' 공통 연속 길이.

    lcs_length(부분 수열, subsequence)는 '떨어져 있어도 순서만 맞으면' 이어 세지만, 부분
    문자열(substring)은 '붙어 있어야' 한다. 그래서 두 글자가 같으면 대각선 dp[i-1][j-1]에
    1을 더해 이어 가고, 한 글자라도 다르면 그 자리에서 연속이 끊기니 0으로 리셋한다. LCS가
    '리셋 없이 위·왼쪽 중 큰 값을 물려받는' 것과 정확히 대비되는 지점이다.

    dp[i][j]는 '거기서 끝나는' 연속 길이라, 답은 마지막 칸이 아니라 표 전체의 최댓값이다.
    실제 부분 문자열이 필요하면 최댓값이 나온 (i,j)에서 그 길이만큼 a를 잘라내면 된다.

    시간 O(m×n): 두 문자열 길이 곱만큼 칸을 채운다. 공간 O(m×n): 표 전체(대각선만 쓰니
    두 행으로 O(min(m,n))까지 줄일 수 있다). 코테 문자열 DP의 대표 유형이다.
    예) longest_common_substring("ABABC","BABCA")=4 ("BABC"),
        ("abcdef","zabcf")=3 ("abc"), ("xyz","abc")=0, ("","abc")=0.
    """
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]   # dp[i][j] = a[i-1]·b[j-1]에서 끝나는 공통 연속 길이
    best = 0                                       # 표 전체 최댓값이 답
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:               # 같으면 대각선 + 1로 연속을 잇는다
                dp[i][j] = dp[i - 1][j - 1] + 1
                best = max(best, dp[i][j])
            # 다르면 dp[i][j]는 0 그대로 — 연속이 끊겨 리셋된다
    return best


def longest_bitonic_subsequence(arr):
    """증가하다 감소하는 최장 부분 수열 길이 — LIS를 양방향으로 결합. O(n²) 시간·O(n) 공간.

    점화식 inc[i] = max(inc[j] + 1  for j < i if arr[j] < arr[i])  (없으면 1),
           dec[i] = max(dec[j] + 1  for j > i if arr[j] < arr[i])  (없으면 1),
           답     = max(inc[i] + dec[i] - 1).

    바이토닉(bitonic)은 '증가하다가 감소'하는 모양이다(한쪽만 있어도 된다). 각 원소 i를
    산의 정점으로 삼으면, 왼쪽에서 i까지 엄격히 증가하는 최장 길이가 inc[i](왼→오 LIS),
    i에서 오른쪽으로 엄격히 감소하는 최장 길이가 dec[i](오→왼 방향으로 보면 LIS)다. i를
    양쪽이 공유하니 정점을 한 번 겹쳐 세어 inc[i] + dec[i] - 1이 i를 정점으로 한 바이토닉
    길이다. 모든 i에 대해 최대를 취하면 답이다.

    inc는 lis_n2와 똑같이 왼쪽을 보고, dec는 오른쪽을 보며 같은 논리를 뒤집어 채운다.
    '증가만'인 배열은 dec가 전부 1이라 답이 그냥 LIS 길이가 되고, '감소만'도 대칭으로 처리된다.

    시간 O(n²): inc·dec 각각 이중 루프(코테 n ≤ 수천이면 넉넉하다). 공간 O(n): 표 두 개.
    예) longest_bitonic_subsequence([1,2,5,3,2])=5 (전체가 바이토닉),
        ([1,11,2,10,4,5,2,1])=6, ([1,2,3,4])=4 (증가만), ([])=0, ([5])=1.
    """
    n = len(arr)
    if n == 0:                               # 빈 수열은 0
        return 0
    inc = [1] * n                            # inc[i] = i에서 끝나는 최장 증가 길이(왼→오 LIS)
    for i in range(n):
        for j in range(i):                   # 왼쪽에서 더 작은 값 뒤에 이어 붙인다
            if arr[j] < arr[i]:
                inc[i] = max(inc[i], inc[j] + 1)
    dec = [1] * n                            # dec[i] = i에서 시작하는 최장 감소 길이(오→왼 LIS)
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):            # 오른쪽에서 더 작은 값 앞에 이어 붙인다
            if arr[j] < arr[i]:
                dec[i] = max(dec[i], dec[j] + 1)
    return max(inc[i] + dec[i] - 1 for i in range(n))   # 정점을 겹쳐 세니 -1


if __name__ == "__main__":
    # uv run python algorithms/exercises_e5.py

    # [기초] 격자 최소 경로 합 — 위·왼쪽 중 작은 쪽에 지금 칸 값을 더한다.
    print("min_path([[1,3,1],[1,5,1],[4,2,1]]) →",
          grid_min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))   # 7 — 1→3→1→1→1
    print("min_path([[5]])       →", grid_min_path_sum([[5]]))         # 5
    print("min_path([[1,2,3]])   →", grid_min_path_sum([[1, 2, 3]]))   # 6 — 첫 행
    print("min_path([[1],[2],[3]]) →", grid_min_path_sum([[1], [2], [3]]))  # 6 — 첫 열

    # [응용] 최장 공통 부분 문자열(연속) — 다르면 0으로 리셋, 표 전체 최댓값.
    print('lcsubstr("ABABC","BABCA") →', longest_common_substring("ABABC", "BABCA"))  # 4 — BABC
    print('lcsubstr("abcdef","zabcf") →', longest_common_substring("abcdef", "zabcf"))  # 3 — abc
    print('lcsubstr("xyz","abc")     →', longest_common_substring("xyz", "abc"))  # 0
    print('lcsubstr("","abc")        →', longest_common_substring("", "abc"))     # 0

    # [심화] 최장 바이토닉 부분 수열 — inc + dec - 1의 최대.
    print("bitonic([1,2,5,3,2])          →", longest_bitonic_subsequence([1, 2, 5, 3, 2]))  # 5
    print("bitonic([1,11,2,10,4,5,2,1])  →", longest_bitonic_subsequence([1, 11, 2, 10, 4, 5, 2, 1]))  # 6
    print("bitonic([1,2,3,4])            →", longest_bitonic_subsequence([1, 2, 3, 4]))  # 4 — 증가만
    print("bitonic([5])                  →", longest_bitonic_subsequence([5]))  # 1
    print("bitonic([])                   →", longest_bitonic_subsequence([]))   # 0

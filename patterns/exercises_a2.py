"""A-2 과제 풀이 — 격자 이웃 세기·애너그램·지뢰찾기. (A-2)

교안 과제의 예시 풀이를 코드베이스에서 실제로 돌려 검증한다.
각 풀이의 빅오는 docstring에 적는다.
"""

# (행 변화, 열 변화) 여덟 방향 — 상하좌우 + 대각선
EIGHT = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
]


def count_one_neighbors(grid):
    """값이 1인 칸마다 상하좌우 이웃 중 1의 개수를 세어 모두 더한다. [기초]

    격자 모든 칸을 한 번씩 보고, 각 칸의 이웃은 네 개로 고정 →
    시간 O(h*w) · 공간 O(1).
    """
    h, w = len(grid), len(grid[0])
    total = 0
    for r in range(h):
        for c in range(w):
            if grid[r][c] != 1:
                continue
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] == 1:
                    total += 1
    return total


def is_anagram(a, b):
    """두 소문자 문자열이 애너그램인지. 26칸 카운팅 배열로 센다. [응용]

    길이가 다르면 바로 False. 같으면 a는 +1, b는 -1 해서 모두 0이면 애너그램.
    시간 O(n) · 공간 O(1)(26칸 고정). (정렬해 비교하면 O(n log n)으로 더 느리다.)
    """
    if len(a) != len(b):
        return False
    counts = [0] * 26
    for ch in a:
        counts[ord(ch) - ord("a")] += 1
    for ch in b:
        counts[ord(ch) - ord("a")] -= 1
    return all(x == 0 for x in counts)


def fill_minesweeper(grid):
    """지뢰찾기 판을 완성한다. '*'는 지뢰, '.'는 빈 칸. [심화]

    각 빈 칸을 여덟 이웃의 지뢰 수(0~8)로 바꾼다. 지뢰 칸은 '*' 그대로.
    칸마다 이웃 여덟 개로 고정 → 시간 O(h*w) · 공간 O(h*w)(결과 격자).
    예: ["*..", "...", "..*"] -> ["*10", "121", "01*"]
    """
    h, w = len(grid), len(grid[0])
    result = []
    for r in range(h):
        row = []
        for c in range(w):
            if grid[r][c] == "*":
                row.append("*")
                continue
            mines = 0
            for dr, dc in EIGHT:
                nr, nc = r + dr, c + dc
                if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] == "*":
                    mines += 1
            row.append(str(mines))
        result.append("".join(row))
    return result


def read_grid(read_line, h):
    """표준 입력에서 h줄을 읽어 격자(문자열 리스트)로. [심화]

    실전: read_grid(sys.stdin.readline, h). 각 줄 끝 줄바꿈은 rstrip으로 뗀다.
    전체 글자 수에 비례 → 시간 O(h*w).
    """
    return [read_line().rstrip() for _ in range(h)]

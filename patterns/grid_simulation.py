"""2차원 격자(grid) 만들기·순회·시뮬레이션. (A-2)

격자는 미로·지도·보드 같은 코테 단골 무대다. 행(row)×열(col)을 두 겹 반복으로
훑으니 순회는 O(행×열)이다. '문제를 그대로 코드로 옮기는' 구현·시뮬레이션의
핵심은 방향 벡터(dx, dy)와 경계 검사(in_bounds) 두 가지다.
"""

# 상·하·좌·우 네 방향. (행 변화, 열 변화)
DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def make_grid(h, w, fill=0):
    """h행 w열 격자를 fill로 채워 만든다.

    ⚠️ [[fill] * w] * h 는 '같은 행' 하나를 h번 참조해서, 한 칸만 바꿔도
       모든 행이 함께 바뀌는 버그를 부른다. 컴프리헨션으로 행마다 새로 만든다.
    시간 O(h*w) · 공간 O(h*w)
    """
    return [[fill] * w for _ in range(h)]


def in_bounds(r, c, h, w):
    """좌표 (r, c)가 h×w 격자 안에 있는지. 비교 두 번이라 O(1)."""
    return 0 <= r < h and 0 <= c < w


def count_adjacent(grid, r, c, target):
    """(r, c)의 상하좌우 네 칸 중 값이 target인 칸 수를 센다.

    방향이 네 개로 고정이라, 격자가 아무리 커도 한 칸당 O(1).
    """
    h, w = len(grid), len(grid[0])
    count = 0
    for dr, dc in DIRECTIONS.values():
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc, h, w) and grid[nr][nc] == target:
            count += 1
    return count


def simulate_walk(h, w, start, moves):
    """start에서 moves(방향 글자들)대로 한 칸씩 움직인다.

    격자 밖으로 나가는 이동은 무시하고 제자리에 머문다(경계 검사).
    예: simulate_walk(3, 3, (0, 0), "DDRR") -> (2, 2)
    이동 횟수 m에 비례 → 시간 O(m) · 공간 O(1).
    """
    r, c = start
    for move in moves:
        dr, dc = DIRECTIONS[move]
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc, h, w):
            r, c = nr, nc
    return (r, c)


if __name__ == "__main__":
    grid = make_grid(3, 4, fill=0)
    grid[1][1] = 1
    grid[1][2] = 1
    print("3x4 격자:")
    for row in grid:
        print(" ", row)
    print("(0,1) 주변 1의 개수:", count_adjacent(grid, 0, 1, 1))   # 아래 한 칸
    print("(0,0)에서 DDRR 이동 후:", simulate_walk(3, 4, (0, 0), "DDRR"))

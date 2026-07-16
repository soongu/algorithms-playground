"""그래프·격자 탐색 — DFS(깊이 우선)와 BFS(너비 우선). (E-2)

C-3에서 그래프(정점·간선)를 인접 리스트로 담는 법을 배웠고, E-1에서 재귀와 그
호출 스택을 손에 익혔다. 이 둘을 합치면 그래프 위를 걷는 두 걸음걸이가 나온다.

  DFS(depth-first search, 깊이 우선 탐색)
    : 한 길로 끝까지 파고들었다가 막히면 되돌아 나온다. 재귀(또는 스택)로.
  BFS(breadth-first search, 너비 우선 탐색)
    : 가까운 곳부터 물결처럼 넓게 퍼진다. 큐(collections.deque)로.

두 탐색 모두 정점을 '한 번씩만' 방문해야 한다. 그래프엔 사이클이 있어서, 방문
표시(visited)를 안 달면 A→B→A→B…로 영원히 돈다. 그래서 visited가 심장이다.

시간 복잡도는 둘 다 O(V+E) — 정점 V개를 한 번씩 방문하고(각 O(1)), 간선 E개를
인접 리스트로 한 번씩 훑기 때문이다. 공간은 visited와 스택/큐로 O(V).

가중치가 없는 그래프에서 BFS는 한 걸음씩 넓혀 가므로, 도착한 순간의 거리가 곧
최단 거리다(F-1에서 배울 다익스트라는 가중치가 있을 때 쓴다). 이 저장소는 이
탐색들을 추상 그래프(인접 리스트)와 격자(2차원 배열) 두 무대에서 짠다.

(교안에는 이 모듈의 pytest 코드가 아니라, 아래 구현의 발췌와 입력→출력 예시만
인용한다.)
"""

from collections import deque


def dfs_recursive(graph, start, visited=None, order=None):
    """재귀 DFS — 한 정점에서 끝까지 파고들었다 되돌아온다. O(V+E) 시간·O(V) 공간.

    E-1의 재귀가 그대로 걸음이 된다. 지금 정점을 방문(기록)하고, 아직 안 간
    이웃마다 자기 자신을 다시 부른다. 되돌아옴(백트래킹)은 재귀가 끝나며 호출
    스택이 풀리는 것으로 저절로 일어난다. visited로 이미 밟은 정점을 막지 않으면
    사이클에서 무한히 돈다.

    시간 O(V+E): 정점마다 한 번 방문 + 간선을 인접 리스트로 한 번씩 훑음.
    공간 O(V): visited 집합 + 최악(일자 그래프) 재귀 깊이 V.
    """
    if visited is None:
        visited = set()
        order = []
    visited.add(start)              # 지금 정점을 방문 표시 — 다시 안 밟도록
    order.append(start)             # 방문 순서 기록
    for nxt in graph.get(start, []):
        if nxt not in visited:      # 안 가 본 이웃으로만 더 깊이
            dfs_recursive(graph, nxt, visited, order)
    return order


def dfs_stack(graph, start):
    """스택 DFS — 재귀를 명시적 스택으로 갈아 끼운 반복 버전. O(V+E) 시간·O(V) 공간.

    재귀의 호출 스택을 우리가 직접 list로 들고 다니는 것이다. 꺼낸 정점을
    방문하고, 이웃을 스택에 쌓는다. 스택은 나중에 쌓은 걸 먼저 꺼내니(LIFO),
    이웃을 '역순'으로 쌓으면 재귀 DFS와 똑같은 순서로 파고든다. 재귀 깊이 한계
    (약 1000)에 안 걸리는 게 반복 버전의 이점이다.

    같은 정점이 스택에 여러 번 쌓일 수 있어, 꺼낼 때 이미 방문했으면 건너뛴다.
    """
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()          # 가장 최근에 쌓은 정점을 꺼낸다(LIFO)
        if node in visited:         # 이미 방문했으면 헛걸음 — 건너뛴다
            continue
        visited.add(node)
        order.append(node)
        for nxt in reversed(graph.get(node, [])):   # 역순으로 쌓아 재귀와 순서를 맞춘다
            if nxt not in visited:
                stack.append(nxt)
    return order


def bfs(graph, start):
    """BFS — 큐로 가까운 곳부터 넓게. O(V+E) 시간·O(V) 공간.

    B-1의 collections.deque를 큐(FIFO)로 쓴다. 시작 정점을 큐에 넣고, 꺼내며
    아직 안 간 이웃을 뒤에 붙인다. 먼저 넣은 게 먼저 나오니 시작에서 가까운
    정점부터 물결처럼 퍼진다. 핵심은 '큐에 넣는 순간' 방문 표시를 하는 것 —
    그래야 같은 정점이 큐에 두 번 들어가지 않는다.

    시간 O(V+E), 공간 O(V)(visited + 큐). deque의 popleft/append는 O(1).
    """
    visited = {start}               # 큐에 넣는 순간 방문 표시(중복 인큐 방지)
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()      # 앞에서 꺼낸다(FIFO)
        order.append(node)
        for nxt in graph.get(node, []):
            if nxt not in visited:
                visited.add(nxt)    # 꺼낼 때가 아니라 넣을 때 표시
                queue.append(nxt)
    return order


def count_components(num_vertices, edges):
    """연결 요소(서로 이어진 덩어리)의 개수. O(V+E) 시간·O(V) 공간.

    간선으로 이어진 정점들은 한 덩어리다. 정점 0..V-1을 차례로 보며, 아직 방문
    안 한 정점을 만나면 그 정점에서 탐색을 시작해 한 덩어리를 통째로 방문 표시
    하고 개수를 하나 올린다. 새 탐색이 시작될 때마다 새 덩어리이므로, 시작 횟수가
    곧 연결 요소의 수다. (DFS든 BFS든 결과는 같다 — 여기선 BFS로.)
    """
    graph = {v: [] for v in range(num_vertices)}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)          # 무방향: 양쪽에 서로를 넣는다

    visited = set()
    count = 0
    for v in range(num_vertices):
        if v not in visited:        # 아직 어느 덩어리에도 안 든 정점
            count += 1              # 새 덩어리 발견
            for node in bfs(graph, v):
                visited.add(node)   # 이 덩어리 전체를 방문 표시
    return count


# 격자에서 상·하·좌·우 네 방향. (행 변화, 열 변화)
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def count_islands(grid):
    """섬(1로 이어진 땅 덩어리)의 개수 — 격자 위의 연결 요소 세기. O(H×W).

    2차원 격자는 '칸이 정점, 상하좌우 이웃이 간선'인 암묵적 그래프다. 1인 칸을
    차례로 보며 아직 방문 안 한 땅을 만나면, 거기서 상하좌우로 번지며 한 섬을
    통째로 방문 표시하고 섬 수를 올린다. 그래프의 연결 요소 세기와 완전히 같은
    골격이고, 이웃을 인접 리스트 대신 상하좌우 좌표 계산으로 찾을 뿐이다.

    시간·공간 모두 O(H×W): 모든 칸을 한 번씩 방문한다.
    """
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and not visited[r][c]:
                count += 1                          # 새 섬 발견
                queue = deque([(r, c)])             # 이 섬을 BFS로 번져 나간다
                visited[r][c] = True
                while queue:
                    cr, cc = queue.popleft()
                    for dr, dc in DIRECTIONS:
                        nr, nc = cr + dr, cc + dc
                        # 격자 밖으로 나가지 않고, 땅(1)이며, 아직 안 밟은 칸만
                        if 0 <= nr < rows and 0 <= nc < cols \
                                and grid[nr][nc] == 1 and not visited[nr][nc]:
                            visited[nr][nc] = True
                            queue.append((nr, nc))
    return count


def bfs_distances(graph, start):
    """시작 정점에서 각 정점까지의 최단 거리(간선 수). O(V+E) 시간·O(V) 공간.

    가중치가 없는 그래프에서 BFS는 한 걸음(간선 하나)씩 넓혀 간다. 그래서 어떤
    정점에 처음 닿은 순간의 걸음 수가 곧 최단 거리다 — 나중에 다른 길로 더 짧게
    닿을 수 없다(먼저 닿은 게 더 가깝다). dist에 '몇 걸음 만에 닿았나'를 적으며
    퍼진다. start는 0걸음.

    반환: {정점: 최단 거리} 딕셔너리. 시작에서 못 닿는 정점은 키에 없다.
    """
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph.get(node, []):
            if nxt not in dist:             # 아직 안 닿은 정점 = 지금이 최단
                dist[nxt] = dist[node] + 1  # 한 걸음 더
                queue.append(nxt)
    return dist


def maze_shortest(maze, start, goal):
    """격자 미로에서 출발→도착 최단 걸음 수. 못 닿으면 -1. O(H×W).

    0은 길, 1은 벽이다. 출발 칸에서 상하좌우로 BFS를 퍼뜨리며 각 칸까지의 걸음
    수를 적는다. 가중치 없는 격자라 BFS로 처음 도착한 순간이 최단이다. 도착 칸에
    처음 닿는 순간의 걸음 수를 돌려주고, 끝내 못 닿으면 -1이다.

    반환: 출발에서 도착까지의 걸음 수(간선 수). 출발=도착이면 0.
    시간·공간 O(H×W): 최악에 모든 칸을 한 번씩 방문.
    """
    rows, cols = len(maze), len(maze[0])
    sr, sc = start
    gr, gc = goal
    dist = {(sr, sc): 0}
    queue = deque([(sr, sc)])
    while queue:
        cr, cc = queue.popleft()
        if (cr, cc) == (gr, gc):        # 도착에 닿았다 — 지금이 최단
            return dist[(cr, cc)]
        for dr, dc in DIRECTIONS:
            nr, nc = cr + dr, cc + dc
            if 0 <= nr < rows and 0 <= nc < cols \
                    and maze[nr][nc] == 0 and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(cr, cc)] + 1
                queue.append((nr, nc))
    return -1                           # 큐가 비도록 못 닿았다 = 길이 막힘


if __name__ == "__main__":
    # DFS와 BFS의 방문 순서가 확 다르게 보이는 예제 그래프.
    #        0            무방향 간선 6개(사이클 0-1-3-5-4-2-0):
    #       / \           0-1, 0-2, 1-3, 2-4, 3-5, 4-5
    #      1   2
    #      |   |
    #      3   4
    #       \ /
    #        5
    g = {
        0: [1, 2],
        1: [0, 3],
        2: [0, 4],
        3: [1, 5],
        4: [2, 5],
        5: [3, 4],
    }
    print("DFS(재귀):", dfs_recursive(g, 0))     # [0, 1, 3, 5, 4, 2] — 끝까지 파고
    print("DFS(스택):", dfs_stack(g, 0))         # [0, 1, 3, 5, 4, 2] — 같은 순서
    print("BFS(큐):  ", bfs(g, 0))               # [0, 1, 2, 3, 4, 5] — 레벨 순
    print("BFS 거리: ", bfs_distances(g, 0))     # {0:0, 1:1, 2:1, 3:2, 4:2, 5:3}

    # 연결 요소 3개: {0,1,2}, {3,4}, {5}
    print("연결 요소:", count_components(6, [(0, 1), (1, 2), (3, 4)]))   # 3

    # 섬 5개
    grid = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 0, 1, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1],
    ]
    print("섬의 개수:", count_islands(grid))     # 5

    # 미로 최단 걸음: (0,0)→(4,4)
    maze = [
        [0, 0, 1, 0, 0],
        [1, 0, 1, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0],
    ]
    print("미로 최단:", maze_shortest(maze, (0, 0), (4, 4)))   # 8

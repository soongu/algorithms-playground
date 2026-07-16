"""E-2 과제 풀이 — 도달 가능 정점 수·두 정점 최단 거리·미로 경로 복원. (E-2)

[기초] count_reachable : start에서 닿는 정점 수(자신 포함). 탐색 결과 길이.
[응용] shortest_hops   : 두 정점 사이 최단 거리(간선 수). BFS, 못 닿으면 -1.
[심화] maze_path       : 미로 최단 경로를 좌표 목록으로. BFS + 직전 칸 기록으로 복원.

교안 과제의 예시 풀이를 코드로 못박아 둔다. (교안 답안에는 이 파일의 pytest가
아니라 함수 구현과 입력→출력 예시만 인용한다.)
"""

from collections import deque

from algorithms.dfs_bfs import bfs, DIRECTIONS


def count_reachable(graph, start):
    """start에서 도달 가능한 정점의 개수(자신 포함). O(V+E) 시간·O(V) 공간.

    BFS든 DFS든 start에서 닿는 정점을 전부 방문하니, 방문한 정점의 수가 곧
    도달 가능한 정점의 수다. 방문 체크가 없으면 사이클에서 무한 루프에 빠져
    개수를 셀 수조차 없다.
    """
    return len(bfs(graph, start))


def shortest_hops(graph, start, target):
    """start에서 target까지 최단 거리(간선 수). 못 닿으면 -1. O(V+E) 시간·O(V) 공간.

    가중치 없는 그래프라 BFS로 처음 target에 닿는 순간이 최단이다. DFS는 처음
    닿은 게 최단이라는 보장이 없어 이 문제엔 맞지 않는다. 도착에 닿으면 바로
    멈춰(더 볼 것 없음) 불필요한 탐색을 아낀다.
    """
    if start == target:
        return 0                             # 자기 자신까지는 0걸음
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph.get(node, []):
            if nxt not in dist:
                if nxt == target:            # 도착에 닿는 순간이 곧 최단
                    return dist[node] + 1
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return -1                                # 큐가 비도록 못 닿음


def maze_path(maze, start, goal):
    """미로 최단 경로를 start→goal 좌표 목록으로. 못 닿으면 []. O(H×W).

    BFS로 번지되, 각 칸에 '어디서 왔는지(직전 칸)'를 parent에 기록한다. 도착에
    닿으면 그 기록을 goal에서 start까지 거꾸로 따라가며 경로를 복원하고, 마지막에
    뒤집어 start→goal 순으로 돌려준다. parent가 방문 표시도 겸한다.
    """
    rows, cols = len(maze), len(maze[0])
    parent = {start: None}                   # 각 칸의 직전 칸(시작은 None)
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        if cur == goal:                      # 도착 — 직전 칸을 거꾸로 따라 복원
            path = []
            node = goal
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]                # goal→start를 뒤집어 start→goal
        cr, cc = cur
        for dr, dc in DIRECTIONS:
            nr, nc = cr + dr, cc + dc
            if 0 <= nr < rows and 0 <= nc < cols \
                    and maze[nr][nc] == 0 and (nr, nc) not in parent:
                parent[(nr, nc)] = cur
                queue.append((nr, nc))
    return []                                # 끝내 못 닿음

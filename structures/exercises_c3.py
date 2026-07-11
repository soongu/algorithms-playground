"""C-3 그래프 표현 과제 풀이.

세 과제(가장 많이 연결된 정점·인접 행렬↔리스트 변환·진입/진출 차수)의 예시
풀이다. 그래프를 '간선 목록'으로 받아 인접 리스트/행렬로 모델링하는 코테의
기본기를 다룬다. 각 함수의 빅오는 docstring에 적었고, 테스트가 입력→출력을
보증한다. (교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""


def most_connected(n, edges):
    """[기초] 무방향 그래프에서 차수가 가장 큰 정점 번호. 동점이면 작은 번호. O(V+E).

    간선 목록을 훑으며 양 끝 정점의 차수를 하나씩 올린다(무방향이라 둘 다 +1).
    그다음 0번부터 훑어 차수가 가장 큰 정점을 고른다. 정점 순서대로 보며 '더
    큰' 것만 갱신하면, 동점일 때는 먼저 자리 잡은 작은 번호가 그대로 남는다.
    시간 O(V+E)·공간 O(V).
    """
    degree = [0] * n
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1
    best = 0
    for v in range(1, n):
        if degree[v] > degree[best]:
            best = v
    return best


def matrix_to_list(matrix):
    """[응용] 인접 행렬을 인접 리스트로 변환한다. O(V²).

    행렬은 V×V 칸을 모두 훑어야 해 O(V²)다(간선이 적어도 빈 칸까지 다 본다).
    각 행 u에서 0이 아닌 칸 v를 모아 u의 이웃 목록으로 만든다. 결과 인접
    리스트는 간선만 담아 공간이 O(V+E)로 줄어드는 게 두 표현의 트레이드오프다.
    """
    n = len(matrix)
    adj = [[] for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if matrix[u][v] != 0:
                adj[u].append(v)
    return adj


def in_out_degree(n, edges):
    """[심화] 방향 그래프에서 정점마다 (진입 차수, 진출 차수)를 구한다. O(V+E).

    간선 (u, v)는 'u에서 v로 향한다'. u의 진출 차수(나가는 화살표)와 v의 진입
    차수(들어오는 화살표)를 하나씩 올린다. 진입 차수는 나중에 위상 정렬(F-1)에서
    '먼저 처리할 정점(들어오는 게 없는)'을 고르는 열쇠가 된다. 시간 O(V+E)·공간 O(V).
    """
    indeg = [0] * n
    outdeg = [0] * n
    for u, v in edges:
        outdeg[u] += 1
        indeg[v] += 1
    return [(indeg[i], outdeg[i]) for i in range(n)]

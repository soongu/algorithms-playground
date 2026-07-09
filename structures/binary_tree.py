"""이진트리 — 노드 하나가 '자식 둘'을 가리키는 비선형 그릇. (C-1)

연결 리스트(B-2)의 노드는 'next' 하나로 다음 노드만 가리켰다. 트리의 노드는
'left'·'right' 두 포인터로 자식 둘을 가리킨다. 한 칸이 여러 칸을 가리키니
데이터가 한 줄이 아니라 가지를 치며 아래로 갈라진다(가계도가 딱 이 모양이다).

트리를 훑는(순회, traversal) 방법은 '언제 나를 방문하느냐'로 갈린다.
  전위(preorder)  : 나 → 왼쪽 → 오른쪽   (루트를 먼저)
  중위(inorder)   : 왼쪽 → 나 → 오른쪽   (BST면 정렬된 순서로 나온다)
  후위(postorder) : 왼쪽 → 오른쪽 → 나   (자식을 다 본 뒤 나)

셋 다 모든 노드를 한 번씩 보므로 시간은 O(n)이고, 재귀 호출이 트리 높이만큼
쌓이니 공간은 O(h)다(h = 트리 높이). 균형 잡힌 트리면 h ≈ log n, 한쪽으로
치우치면 h ≈ n이다.

직접 재귀로 순회를 짜 원리를 본 뒤, 실전 코테에선 보통 이 재귀 몇 줄을 그대로
쓰거나 트리를 dict로 표현한다. 그래도 한 번은 손으로 훑어 봐야 '재귀가 트리를
어떻게 타고 내려가는지'가 손에 잡힌다.
"""


# ── 노드: 값 하나 + 자식 둘(왼쪽·오른쪽)을 가리키는 두 포인터 ─────────────────
class TreeNode:
    """이진트리의 노드: 값 하나와 왼쪽·오른쪽 자식을 가리키는 포인터 둘.

    연결 리스트 노드가 next 하나였다면, 트리 노드는 left·right 둘이다.
    자식이 없으면 그 포인터는 None이다(리프 노드는 둘 다 None).
    """

    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left        # 왼쪽 자식(없으면 None)
        self.right = right      # 오른쪽 자식(없으면 None)


def build_sample_tree():
    """이 파일의 순회 시연에 쓰는 표본 트리를 만들어 루트를 돌려준다.

            1
           / \\
          2   3
         / \\   \\
        4   5   6

    노드를 직접 이어 붙여 만든다(트리도 결국 노드와 포인터다).
    """
    n4, n5, n6 = TreeNode(4), TreeNode(5), TreeNode(6)
    n2 = TreeNode(2, n4, n5)
    n3 = TreeNode(3, None, n6)
    return TreeNode(1, n2, n3)


# ── 순회 ① 재귀: '나를 언제 방문하느냐'만 다르다 ─────────────────────────────
def preorder(node):
    """전위 순회: 나 → 왼쪽 → 오른쪽. 방문값을 리스트로 모아 돌려준다.

    루트를 가장 먼저 찍고 왼쪽 서브트리, 그다음 오른쪽 서브트리로 내려간다.
    표본 트리면 [1, 2, 4, 5, 3, 6]. 시간 O(n), 공간 O(h)(재귀 깊이).
    """
    if node is None:
        return []
    return [node.val] + preorder(node.left) + preorder(node.right)


def inorder(node):
    """중위 순회: 왼쪽 → 나 → 오른쪽. '나'를 가운데에 찍는다.

    표본 트리면 [4, 2, 5, 1, 3, 6]. BST를 중위 순회하면 값이 오름차순으로
    정렬돼 나오는데, 이게 중위 순회의 결정적인 쓸모다. 시간 O(n), 공간 O(h).
    """
    if node is None:
        return []
    return inorder(node.left) + [node.val] + inorder(node.right)


def postorder(node):
    """후위 순회: 왼쪽 → 오른쪽 → 나. 자식을 다 본 뒤 나를 찍는다.

    표본 트리면 [4, 5, 2, 6, 3, 1]. '자식의 결과를 모아 나를 처리'하는 순서라,
    폴더 용량 계산이나 수식 트리 계산처럼 아래를 먼저 끝내야 하는 일에 맞는다.
    시간 O(n), 공간 O(h).
    """
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.val]


# ── 순회 ② 반복: 재귀의 '숨은 스택'을 손으로 꺼내 쌓는다 ─────────────────────
def preorder_iterative(root):
    """재귀 없이, 명시적 스택으로 전위 순회. 결과는 preorder와 똑같다.

    재귀는 사실 '호출 스택'에 노드를 쌓았다 꺼내는 일을 컴퓨터가 대신 해 준
    것이다. 그 스택을 직접 만들어 같은 순서를 낸다. 루트를 스택에 넣고, 꺼내
    방문한 뒤 오른쪽·왼쪽 순으로 넣는다 — 스택은 나중에 넣은 게 먼저 나오는
    LIFO라, 왼쪽을 나중에 넣어야 왼쪽이 먼저 꺼내진다.

    재귀 깊이가 깊은 트리(수십만 노드가 한쪽으로 치우침)에선 파이썬 재귀 한도에
    걸릴 수 있어, 이렇게 스택으로 바꾸는 게 실전의 안전장치가 된다.
    시간 O(n), 공간 O(h)(스택에 최대 트리 높이만큼 쌓임).
    """
    if root is None:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right is not None:
            stack.append(node.right)     # 오른쪽을 먼저 넣고
        if node.left is not None:
            stack.append(node.left)      # 왼쪽을 나중에 넣어야 먼저 꺼내진다
    return result


# ── 트리로 답 구하기: 자식의 결과를 모아 부모의 답 (트리 DP 맛보기) ──────────
def count_nodes(node):
    """트리의 노드 개수를 센다. '나 하나 + 왼쪽 개수 + 오른쪽 개수'. O(n).

    자식들에게 각자 개수를 물어 받아 더하는, 후위 순회식 셈이다.
    """
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


def tree_height(node):
    """트리의 높이 = 루트에서 가장 먼 리프까지의 '간선 수'.

    빈 트리는 -1, 리프(자식 없음)는 0으로 둔다. 그래야 '높이 = 1 + 자식 중
    더 높은 쪽'이 깔끔하게 맞는다. 표본 트리는 높이 2(예: 1→2→4, 간선 2개).
    한 번의 순회라 O(n). (문제에 따라 '노드 수'로 세어 리프를 1, 빈 트리를 0으로
    보기도 하니, 코테에선 그 문제의 정의를 먼저 확인해야 한다.)
    """
    if node is None:
        return -1
    return 1 + max(tree_height(node.left), tree_height(node.right))


def tree_diameter(root):
    """트리의 지름 = 임의의 두 노드를 잇는 가장 긴 경로의 간선 수.

    핵심은 '각 노드를 지나는 가장 긴 경로 = 왼쪽 깊이 + 오른쪽 깊이'라는 점이다.
    한 번의 후위 순회로 각 노드에서 '아래로 가장 먼 깊이'를 위로 올려보내며,
    그때그때 '왼쪽+오른쪽'으로 지름 후보를 갱신한다. 자식의 결과(깊이)를 모아
    부모의 답(지름)을 키우는 이 방식이 트리 동적 계획법(DP)의 맛보기다.

    모든 노드를 한 번씩만 보므로 O(n)이다(각 노드마다 높이를 따로 구하면
    O(n^2)로 느려지는데, 깊이를 올려보내며 한 번에 처리해 O(n)으로 줄인다).
    표본 트리의 지름은 4(예: 4→2→1→3→6, 간선 4개).
    """
    best = 0

    def depth(node):        # 이 노드 아래로 가장 먼 리프까지의 간선 수(없으면 -1)
        nonlocal best
        if node is None:
            return -1
        left = depth(node.left)
        right = depth(node.right)
        best = max(best, (left + 1) + (right + 1))   # 이 노드를 지나는 경로 길이
        return 1 + max(left, right)

    depth(root)
    return best


if __name__ == "__main__":
    tree = build_sample_tree()

    # 세 가지 재귀 순회 — '나를 언제 방문하느냐'만 다르다
    print("전위(나→왼→오):", preorder(tree))        # [1, 2, 4, 5, 3, 6]
    print("중위(왼→나→오):", inorder(tree))          # [4, 2, 5, 1, 3, 6]
    print("후위(왼→오→나):", postorder(tree))        # [4, 5, 2, 6, 3, 1]

    # 재귀 없이 스택으로 전위 순회 — 결과는 재귀판과 동일
    print("전위(반복·스택):", preorder_iterative(tree))  # [1, 2, 4, 5, 3, 6]

    # 트리로 답 구하기
    print("노드 수:", count_nodes(tree))             # 6
    print("높이(간선):", tree_height(tree))          # 2
    print("지름(간선):", tree_diameter(tree))        # 4

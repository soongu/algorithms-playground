"""이진탐색트리(BST) — '왼쪽은 나보다 작게, 오른쪽은 나보다 크게' 규칙을 건 트리. (C-1)

이진트리(binary_tree.py)와 노드 모양은 똑같다(TreeNode 재사용). 다른 건 딱
하나, '값을 넣는 규칙'이다. 모든 노드에서 왼쪽 서브트리의 값들은 나보다 작고,
오른쪽 서브트리의 값들은 나보다 크다. 이 규칙 덕분에 값을 찾을 때 한 노드에서
'작으면 왼쪽, 크면 오른쪽' 한쪽으로만 내려가며 매 걸음 후보를 절반씩 버린다.

  삽입/탐색/삭제  : 평균 O(log n)  /  최악 O(n)

'평균 O(log n)'은 트리가 좌우로 균형 잡혔을 때(높이 ≈ log n) 이야기다. 값을
정렬된 순서로 넣으면 한쪽으로만 자라 사실상 연결 리스트가 되고(높이 ≈ n),
탐색이 O(n)으로 무너진다. 이 최악을 막으려 실무의 트리(자바 TreeMap, DB 인덱스)는
스스로 균형을 맞추는 변형(레드-블랙 트리·B-트리)을 쓴다.

직접 삽입·탐색을 짜 원리를 본 뒤, 실전에서 '정렬 상태를 유지하며 넣고 찾기'가
필요하면 파이썬에선 보통 정렬 리스트 + bisect나 다른 자료구조를 쓴다(파이썬
표준 라이브러리엔 균형 BST가 없다). BST의 진짜 값어치는 '정렬된 공간을 절반씩
좁혀 찾는다'는 이진 탐색의 사고를 트리로 손에 익히는 데 있다.
"""

from structures.binary_tree import TreeNode, inorder, tree_height


def bst_insert(root, val):
    """BST에 값을 끼운다. 작으면 왼쪽, 크면 오른쪽으로 내려가 빈 자리에 새 노드.

    빈 자리(None)에 닿으면 거기에 새 노드를 만든다. 이미 있는 값은 무시한다
    (중복 없는 집합처럼). 재귀로 내려간 서브트리를 다시 이어 붙여 새 루트를
    돌려준다. 내려가는 길이가 곧 트리 높이라 평균 O(log n)·최악 O(n).
    """
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = bst_insert(root.left, val)
    elif val > root.val:
        root.right = bst_insert(root.right, val)
    # val == root.val 이면 아무것도 안 함(중복 무시)
    return root


def bst_search(root, val):
    """BST에서 값이 있는지 찾는다(있으면 True, 없으면 False).

    한 노드에서 '같으면 찾음, 작으면 왼쪽, 크면 오른쪽'으로 한쪽 자식만 따라
    내려간다. 매 걸음 나머지 절반을 통째로 버리는 게 정렬 배열의 이진 탐색과
    똑같은 원리다. 내려간 길이 = 트리 높이라 평균 O(log n)·최악 O(n).
    """
    node = root
    while node is not None:
        if val == node.val:
            return True
        node = node.left if val < node.val else node.right
    return False


def bst_min(root):
    """BST에서 가장 작은 값. 왼쪽으로만 끝까지 내려가면 최솟값이다. O(h).

    왼쪽 서브트리는 늘 나보다 작으니, 더 갈 왼쪽이 없는 노드가 최솟값이다.
    """
    if root is None:
        raise ValueError("empty tree has no minimum")
    node = root
    while node.left is not None:
        node = node.left
    return node.val


def build_bst(values):
    """값들을 차례로 삽입해 BST를 만들고 루트를 돌려준다(시연·테스트용). O(n·h)."""
    root = None
    for v in values:
        root = bst_insert(root, v)
    return root


if __name__ == "__main__":
    # 균형 잡힌 BST: 넣은 순서는 뒤죽박죽이라도 규칙대로 자리를 잡는다
    #         5
    #        / \
    #       3   8
    #      / \ / \
    #     1  4 7  9
    root = build_bst([5, 3, 8, 1, 4, 7, 9])
    print("탐색 4:", bst_search(root, 4))        # True
    print("탐색 6:", bst_search(root, 6))        # False
    print("최솟값:", bst_min(root))              # 1

    # 중위 순회하면 정렬된 순서로 나온다 — BST의 결정적 성질
    print("중위 순회(정렬):", inorder(root))      # [1, 3, 4, 5, 7, 8, 9]
    print("균형 트리 높이:", tree_height(root))   # 2 (간선 기준)

    # 정렬된 순서로 넣으면 한쪽으로만 자라 사실상 연결 리스트 → 최악 O(n)
    skewed = build_bst([1, 2, 3, 4, 5])
    print("치우친 트리 높이:", tree_height(skewed))   # 4 (n-1 간선, 일자)

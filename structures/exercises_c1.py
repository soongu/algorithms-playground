"""C-1 트리와 이진트리 과제 풀이.

세 과제(리프 노드 개수·좌우 대칭 판별·BST 유효성 검증)의 예시 풀이다.
각 함수의 빅오는 docstring에 적었고, 테스트가 입력→출력을 보증한다.
(교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""

from structures.binary_tree import inorder


def count_leaves(root):
    """리프 노드(자식이 하나도 없는 노드)의 개수. 시간 O(n)·공간 O(h).

    count_nodes가 "나 하나 + 왼쪽 + 오른쪽"으로 모든 노드를 셌다면, 여기선
    '나'를 셀지 말지가 조건에 달렸다. 왼쪽도 오른쪽도 없는 노드일 때만 1을
    세고, 아니면 두 자식의 리프 수를 더한다. 모든 노드를 한 번씩 봐 O(n).
    """
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return count_leaves(root.left) + count_leaves(root.right)


def is_symmetric(root):
    """트리가 좌우로 대칭(거울에 비친 듯)인지. 시간 O(n)·공간 O(h).

    한 트리를 혼자 순회하는 게 아니라, 왼쪽·오른쪽 두 서브트리를 거울처럼
    마주 보며 비교한다. 왼쪽의 바깥(left)과 오른쪽의 바깥(right)을, 왼쪽의
    안쪽(right)과 오른쪽의 안쪽(left)을 짝지어 재귀로 따진다.
    """
    def mirror(a, b):
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        return (a.val == b.val
                and mirror(a.left, b.right)     # 바깥끼리
                and mirror(a.right, b.left))    # 안쪽끼리

    if root is None:
        return True
    return mirror(root.left, root.right)


def is_valid_bst(root):
    """올바른 BST인지(왼쪽 < 나 < 오른쪽 규칙을 지키는지). 시간 O(n)·공간 O(n).

    BST를 중위 순회하면 값이 오름차순으로 나온다는 성질을 뒤집는다. 중위 순회
    결과가 '엄격히' 오름차순(이웃한 값이 늘 앞 < 뒤)이면 올바른 BST다. 같은 값이
    이웃하면(앞 >= 뒤) 규칙 위반. (각 노드에 min/max 범위를 물려주는 풀이도 있다.)
    """
    vals = inorder(root)
    return all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))

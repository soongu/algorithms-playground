"""C-1 과제 풀이가 입력→출력으로 정확한지 못박는다.

(교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""

from structures.binary_tree import TreeNode, build_sample_tree
from structures.bst import build_bst
from structures.exercises_c1 import count_leaves, is_symmetric, is_valid_bst


# ── [기초] 리프 노드 개수 ───────────────────────────────────────────────────
def test_count_leaves():
    assert count_leaves(build_sample_tree()) == 3     # 리프: 4, 5, 6
    assert count_leaves(None) == 0
    assert count_leaves(TreeNode(1)) == 1             # 노드 하나 = 리프
    # 일자 트리: 리프는 맨 끝 하나뿐
    line = TreeNode(1, TreeNode(2, TreeNode(3)))
    assert count_leaves(line) == 1


# ── [응용] 좌우 대칭 판별 ───────────────────────────────────────────────────
def test_is_symmetric():
    #       1
    #      / \
    #     2   2
    #    / \ / \
    #   3  4 4  3   → 대칭
    sym = TreeNode(1,
                   TreeNode(2, TreeNode(3), TreeNode(4)),
                   TreeNode(2, TreeNode(4), TreeNode(3)))
    assert is_symmetric(sym) is True

    #       1
    #      / \
    #     2   2
    #      \   \
    #       3   3   → 비대칭(값은 같아도 모양이 거울이 아님)
    asym = TreeNode(1,
                    TreeNode(2, None, TreeNode(3)),
                    TreeNode(2, None, TreeNode(3)))
    assert is_symmetric(asym) is False

    assert is_symmetric(None) is True
    assert is_symmetric(TreeNode(1)) is True
    # 값이 다르면 비대칭
    assert is_symmetric(TreeNode(1, TreeNode(2), TreeNode(3))) is False


# ── [심화] BST 유효성 검증 ──────────────────────────────────────────────────
def test_is_valid_bst():
    # 올바른 BST
    assert is_valid_bst(build_bst([5, 3, 8, 1, 4, 7, 9])) is True
    assert is_valid_bst(None) is True
    assert is_valid_bst(TreeNode(1)) is True

    # 규칙을 어긴 트리: 오른쪽 자식(3)이 루트(5)보다 작다
    bad = TreeNode(5, TreeNode(1), TreeNode(3))
    assert is_valid_bst(bad) is False

    # 함정: 오른쪽 서브트리 '안'에 루트보다 작은 값(4)이 숨어 있다
    #       5
    #      / \
    #     3   8
    #        /
    #       4        → 4 < 5 인데 오른쪽에 있으니 BST 아님
    trap = TreeNode(5, TreeNode(3), TreeNode(8, TreeNode(4), None))
    assert is_valid_bst(trap) is False

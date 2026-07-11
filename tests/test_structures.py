"""B-1 스택·큐·덱 구현이 입력→출력으로 정확한지 못박는다.

각 함수·메서드의 빅오는 코드 docstring에 적혀 있고, 이 테스트는 '결과가
맞는지'를 기계로 보증한다. (교안에는 이 테스트 코드를 인용하지 않는다.)
"""

import pytest

from structures.stack_queue import (
    Stack,
    Queue,
    is_balanced,
    eval_postfix,
    next_greater,
    is_palindrome_deque,
)
from structures.linked_list import (
    Node,
    SinglyLinkedList,
    DoublyLinkedList,
    remove_all_naive,
    remove_all_dummy,
    from_list,
    to_pylist,
    reverse_list,
    has_cycle,
    find_middle,
)
from structures.hash_table import (
    string_hash,
    HashTableChaining,
    HashTableOpenAddressing,
    two_sum,
    char_frequency,
)
from structures.binary_tree import (
    TreeNode,
    build_sample_tree,
    preorder,
    inorder,
    postorder,
    preorder_iterative,
    count_nodes,
    tree_height,
    tree_diameter,
)
from structures.bst import (
    bst_insert,
    bst_search,
    bst_min,
    build_bst,
)
from structures.heap import MinHeap
from structures.graph import (
    AdjacencyMatrixGraph,
    AdjacencyListGraph,
    build_adjacency_list,
)


# ── Stack: LIFO ─────────────────────────────────────────────────────────────
def test_stack_is_lifo():
    st = Stack()
    for x in [1, 2, 3]:
        st.push(x)
    assert len(st) == 3
    assert st.peek() == 3                       # 들여다봐도 그대로
    assert [st.pop() for _ in range(3)] == [3, 2, 1]    # 거꾸로 나온다
    assert st.is_empty() is True


def test_stack_pop_empty_raises():
    st = Stack()
    with pytest.raises(IndexError):
        st.pop()
    with pytest.raises(IndexError):
        st.peek()


# ── Queue: FIFO ─────────────────────────────────────────────────────────────
def test_queue_is_fifo():
    q = Queue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    assert len(q) == 3
    assert q.peek() == 1                        # 맨 앞은 처음 넣은 것
    assert [q.dequeue() for _ in range(3)] == [1, 2, 3]   # 넣은 순서 그대로
    assert q.is_empty() is True


def test_queue_dequeue_empty_raises():
    q = Queue()
    with pytest.raises(IndexError):
        q.dequeue()
    with pytest.raises(IndexError):
        q.peek()


# ── 괄호 검사 ───────────────────────────────────────────────────────────────
def test_is_balanced():
    assert is_balanced("()") is True
    assert is_balanced("({[]})") is True
    assert is_balanced("([)]") is False         # 짝은 맞지만 순서가 엇갈림
    assert is_balanced("(((") is False          # 닫히지 않음
    assert is_balanced(")(") is False           # 닫는 게 먼저 옴
    assert is_balanced("") is True              # 빈 문자열은 균형


# ── 후위 표기법 ─────────────────────────────────────────────────────────────
def test_eval_postfix():
    assert eval_postfix(["3", "4", "+", "2", "*"]) == 14     # (3 + 4) * 2
    assert eval_postfix(["5", "1", "2", "+", "4", "*", "+", "3", "-"]) == 14
    assert eval_postfix(["10", "2", "/"]) == 5               # 정수 나눗셈
    assert eval_postfix(["7"]) == 7                          # 숫자 하나


# ── 모노토닉 스택: 다음 큰 수 ───────────────────────────────────────────────
def test_next_greater():
    assert next_greater([2, 1, 3, 1]) == [3, 3, -1, -1]
    assert next_greater([1, 2, 3, 4]) == [2, 3, 4, -1]      # 계속 커지면 바로 다음
    assert next_greater([4, 3, 2, 1]) == [-1, -1, -1, -1]   # 계속 작아지면 없음
    assert next_greater([]) == []


# ── 회문 (덱 양끝) ──────────────────────────────────────────────────────────
def test_is_palindrome_deque():
    assert is_palindrome_deque("level") is True
    assert is_palindrome_deque("noon") is True              # 길이 짝수
    assert is_palindrome_deque("hello") is False
    assert is_palindrome_deque("a") is True                 # 한 글자
    assert is_palindrome_deque("") is True                  # 빈 문자열


# ── B-2 단일 연결 리스트 ────────────────────────────────────────────────────
def test_singly_append_and_push_front():
    sll = SinglyLinkedList()
    for x in [1, 2, 3]:
        sll.append(x)
    sll.push_front(0)                                       # 맨 앞 O(1)
    assert sll.to_list() == [0, 1, 2, 3]
    assert len(sll) == 4


def test_singly_empty():
    sll = SinglyLinkedList()
    assert sll.to_list() == []
    assert len(sll) == 0
    assert sll.find(1) is None


def test_singly_insert_after_o1():
    sll = SinglyLinkedList()
    for x in [1, 2, 3]:
        sll.append(x)
    node2 = sll.find(2)
    sll.insert_after(node2, 99)                             # 2 뒤에 끼우기
    assert sll.to_list() == [1, 2, 99, 3]
    assert len(sll) == 4


def test_singly_delete_after():
    sll = SinglyLinkedList()
    for x in [1, 2, 3, 4]:
        sll.append(x)
    node2 = sll.find(2)
    sll.delete_after(node2)                                 # 2 다음(3) 제거
    assert sll.to_list() == [1, 2, 4]
    assert len(sll) == 3
    tail = sll.find(4)
    sll.delete_after(tail)                                  # 꼬리 다음은 없음 → 무변화
    assert sll.to_list() == [1, 2, 4]
    assert len(sll) == 3


# ── 더미 헤드: naive와 dummy가 같은 결과 ────────────────────────────────────
def test_remove_all_naive_and_dummy_agree():
    # 맨 앞·가운데·꼬리에 target이 섞여 있어도 둘이 같은 결과
    assert to_pylist(remove_all_naive(from_list([3, 3, 1, 3, 2]), 3)) == [1, 2]
    assert to_pylist(remove_all_dummy(from_list([3, 3, 1, 3, 2]), 3)) == [1, 2]


def test_remove_all_head_and_all_targets():
    assert to_pylist(remove_all_naive(from_list([7, 7, 7]), 7)) == []   # 전부 제거
    assert to_pylist(remove_all_dummy(from_list([7, 7, 7]), 7)) == []
    assert to_pylist(remove_all_naive(from_list([1, 2, 3]), 9)) == [1, 2, 3]  # 없는 값
    assert to_pylist(remove_all_dummy(from_list([1, 2, 3]), 9)) == [1, 2, 3]


# ── B-2 이중 연결 리스트 (deque의 속) ───────────────────────────────────────
def test_doubly_both_ends_o1():
    dll = DoublyLinkedList()
    dll.append(2)
    dll.append(3)
    dll.appendleft(1)
    assert dll.to_list() == [1, 2, 3]
    assert len(dll) == 3
    assert dll.popleft() == 1
    assert dll.pop() == 3
    assert dll.to_list() == [2]


def test_doubly_pop_empty_raises():
    dll = DoublyLinkedList()
    with pytest.raises(IndexError):
        dll.pop()
    with pytest.raises(IndexError):
        dll.popleft()


def test_doubly_delete_node_o1():
    dll = DoublyLinkedList()
    for x in [1, 2, 3]:
        dll.append(x)
    mid = dll.head.next                                     # 값 2 노드
    dll.delete(mid)
    assert dll.to_list() == [1, 3]
    assert len(dll) == 2
    dll.delete(dll.head)                                    # 머리 제거
    assert dll.to_list() == [3]


# ── 뒤집기 ──────────────────────────────────────────────────────────────────
def test_reverse_list():
    assert to_pylist(reverse_list(from_list([1, 2, 3]))) == [3, 2, 1]
    assert to_pylist(reverse_list(from_list([1]))) == [1]   # 한 노드
    assert to_pylist(reverse_list(from_list([]))) == []     # 빈 리스트


# ── 사이클 검출 (플로이드) ──────────────────────────────────────────────────
def test_has_cycle():
    assert has_cycle(from_list([1, 2, 3])) is False
    assert has_cycle(from_list([])) is False
    # 꼬리를 가운데로 이어 고리를 만든다
    head = from_list([1, 2, 3, 4])
    tail = head.next.next.next                              # 값 4 노드
    tail.next = head.next                                   # 4 -> 2 로 잇기 (고리)
    assert has_cycle(head) is True


# ── 가운데 찾기 (빠른/느린 포인터) ──────────────────────────────────────────
def test_find_middle():
    assert find_middle(from_list([1, 2, 3, 4, 5])).val == 3    # 홀수: 진짜 가운데
    assert find_middle(from_list([1, 2, 3, 4])).val == 3       # 짝수: 뒤쪽 가운데
    assert find_middle(from_list([1])).val == 1


# ── B-3 해시 함수 ───────────────────────────────────────────────────────────
def test_string_hash_in_range_and_deterministic():
    for word in ["apple", "banana", "", "a"]:
        idx = string_hash(word, 8)
        assert 0 <= idx < 8                        # 늘 0..capacity-1 범위 안
    assert string_hash("apple", 8) == string_hash("apple", 8)   # 같은 입력 같은 값


# ── B-3 체이닝 해시 테이블 ──────────────────────────────────────────────────
def test_chaining_put_get_remove():
    ht = HashTableChaining()
    ht.put("a", 1)
    ht.put("b", 2)
    assert ht.get("a") == 1
    assert ht.get("b") == 2
    assert len(ht) == 2
    assert "a" in ht and "z" not in ht
    ht.remove("a")
    assert "a" not in ht
    assert len(ht) == 1
    with pytest.raises(KeyError):
        ht.get("a")
    with pytest.raises(KeyError):
        ht.remove("ghost")


def test_chaining_update_existing_key():
    ht = HashTableChaining()
    ht.put("k", 10)
    ht.put("k", 99)                                # 같은 키 → 갱신(새 칸 아님)
    assert ht.get("k") == 99
    assert len(ht) == 1


def test_chaining_collision_same_bucket():
    ht = HashTableChaining(capacity=4)
    ht.put(1, "a")
    ht.put(5, "b")                                 # 1 % 4 == 5 % 4 == 1 → 같은 칸 충돌
    assert ht.get(1) == "a"                        # 충돌해도 둘 다 찾힌다
    assert ht.get(5) == "b"
    assert len(ht) == 2


def test_chaining_resize_keeps_all():
    ht = HashTableChaining(capacity=4)
    for k in range(20):
        ht.put(k, k * 10)                          # 적재율 넘으면 리사이징 발생
    assert len(ht) == 20
    assert all(ht.get(k) == k * 10 for k in range(20))


# ── B-3 개방 주소법 해시 테이블 ─────────────────────────────────────────────
def test_open_addressing_put_get_remove():
    ht = HashTableOpenAddressing()
    ht.put("a", 1)
    ht.put("b", 2)
    assert ht.get("a") == 1
    assert ht.get("b") == 2
    assert len(ht) == 2
    ht.put("a", 100)                               # 갱신
    assert ht.get("a") == 100
    assert len(ht) == 2
    ht.remove("a")
    assert "a" not in ht
    with pytest.raises(KeyError):
        ht.get("a")


def test_open_addressing_tombstone_keeps_probe_chain():
    ht = HashTableOpenAddressing(capacity=8)
    ht.put(1, "a")
    ht.put(9, "b")                                 # 9 % 8 == 1 → 충돌, 9는 옆 칸으로
    assert ht.get(9) == "b"
    ht.remove(1)                                   # 1번 칸에 무덤(tombstone)
    assert ht.get(9) == "b"                        # 무덤 너머로 탐사 이어져 여전히 찾음
    assert 1 not in ht


def test_open_addressing_resize_keeps_all():
    ht = HashTableOpenAddressing(capacity=4)
    for k in range(30):
        ht.put(k, k * 10)
    assert len(ht) == 30
    assert all(ht.get(k) == k * 10 for k in range(30))


# ── B-3 dict / set 활용 ─────────────────────────────────────────────────────
def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3], 100) is None         # 없으면 None


def test_char_frequency():
    assert char_frequency("banana") == {"b": 1, "a": 3, "n": 2}
    assert char_frequency("") == {}


# ── C-1 이진트리 재귀 순회 ──────────────────────────────────────────────────
def test_recursive_traversals():
    tree = build_sample_tree()
    #         1
    #        / \
    #       2   3
    #      / \   \
    #     4   5   6
    assert preorder(tree) == [1, 2, 4, 5, 3, 6]     # 나 → 왼 → 오
    assert inorder(tree) == [4, 2, 5, 1, 3, 6]      # 왼 → 나 → 오
    assert postorder(tree) == [4, 5, 2, 6, 3, 1]    # 왼 → 오 → 나


def test_traversals_empty_and_single():
    assert preorder(None) == []
    assert inorder(None) == []
    assert postorder(None) == []
    single = TreeNode(7)
    assert preorder(single) == [7]
    assert inorder(single) == [7]
    assert postorder(single) == [7]


# ── C-1 반복(스택) 순회는 재귀 순회와 같은 결과 ─────────────────────────────
def test_preorder_iterative_matches_recursive():
    tree = build_sample_tree()
    assert preorder_iterative(tree) == preorder(tree)   # [1, 2, 4, 5, 3, 6]
    assert preorder_iterative(None) == []
    assert preorder_iterative(TreeNode(7)) == [7]


# ── C-1 트리로 답 구하기: 노드 수·높이·지름 ─────────────────────────────────
def test_count_nodes():
    assert count_nodes(build_sample_tree()) == 6
    assert count_nodes(None) == 0
    assert count_nodes(TreeNode(1)) == 1


def test_tree_height_edge_based():
    assert tree_height(None) == -1                  # 빈 트리
    assert tree_height(TreeNode(1)) == 0            # 리프
    assert tree_height(build_sample_tree()) == 2    # 1→2→4, 간선 2개


def test_tree_diameter():
    assert tree_diameter(build_sample_tree()) == 4  # 4→2→1→3→6, 간선 4개
    assert tree_diameter(None) == 0
    assert tree_diameter(TreeNode(1)) == 0          # 노드 하나: 경로 없음
    # 일자 트리(한쪽으로만): 지름 = 노드 수 - 1
    line = TreeNode(1, TreeNode(2, TreeNode(3)))
    assert tree_diameter(line) == 2


# ── C-1 BST 삽입·탐색 ───────────────────────────────────────────────────────
def test_bst_insert_and_search():
    root = build_bst([5, 3, 8, 1, 4, 7, 9])
    for v in [5, 3, 8, 1, 4, 7, 9]:
        assert bst_search(root, v) is True          # 넣은 값은 다 찾힌다
    for v in [0, 2, 6, 10]:
        assert bst_search(root, v) is False         # 안 넣은 값은 없다
    assert bst_search(None, 1) is False             # 빈 트리


def test_bst_inorder_is_sorted():
    # BST를 중위 순회하면 오름차순 정렬 — BST의 결정적 성질
    root = build_bst([5, 3, 8, 1, 4, 7, 9])
    assert inorder(root) == [1, 3, 4, 5, 7, 8, 9]


def test_bst_ignores_duplicates():
    root = build_bst([5, 3, 5, 3, 5])               # 중복은 무시
    assert inorder(root) == [3, 5]
    assert count_nodes(root) == 2


def test_bst_min():
    root = build_bst([5, 3, 8, 1, 4, 7, 9])
    assert bst_min(root) == 1
    with pytest.raises(ValueError):
        bst_min(None)


def test_bst_skewed_becomes_line():
    # 정렬된 순서로 넣으면 한쪽으로만 자라 사실상 연결 리스트(높이 = n-1)
    skewed = build_bst([1, 2, 3, 4, 5])
    assert tree_height(skewed) == 4                 # 최악: O(n) 높이
    assert bst_search(skewed, 5) is True
    assert inorder(skewed) == [1, 2, 3, 4, 5]       # 그래도 정렬 성질은 유지


# ── C-2 힙: 넣은 순서와 무관하게 늘 가장 작은 값이 먼저 나온다 ────────────────
def test_minheap_peek_is_smallest():
    h = MinHeap()
    for x in [5, 3, 8, 1, 4, 7, 9]:
        h.push(x)
    assert h.peek() == 1                            # 루트 조회 O(1)
    assert len(h) == 7                              # peek는 꺼내지 않는다


def test_minheap_pop_ascending_order():
    # 무작위로 넣어도 pop은 오름차순 — 힙의 결정적 성질(이 원리가 힙 정렬)
    h = MinHeap()
    for x in [5, 3, 8, 1, 4, 7, 9, 2, 6]:
        h.push(x)
    ordered = [h.pop() for _ in range(len(h))]
    assert ordered == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_minheap_push_pop_interleaved():
    h = MinHeap()
    h.push(3)
    h.push(1)
    assert h.pop() == 1                             # 지금까지 최솟값
    h.push(2)
    h.push(5)
    assert h.pop() == 2
    assert h.pop() == 3
    assert h.pop() == 5
    assert len(h) == 0


def test_minheap_handles_duplicates():
    h = MinHeap()
    for x in [4, 1, 4, 1, 2]:
        h.push(x)
    assert [h.pop() for _ in range(len(h))] == [1, 1, 2, 4, 4]


def test_minheap_empty_raises():
    h = MinHeap()
    with pytest.raises(IndexError):
        h.peek()
    with pytest.raises(IndexError):
        h.pop()


def test_minheap_heapify_builds_valid_heap():
    # 리스트를 통째로 O(n)에 힙으로 만든 뒤 꺼내도 오름차순
    h = MinHeap.heapify([5, 3, 8, 1, 4, 7, 9])
    assert h.peek() == 1
    assert [h.pop() for _ in range(len(h))] == [1, 3, 4, 5, 7, 8, 9]


def test_minheap_heapify_copies_source():
    src = [5, 3, 8, 1]
    MinHeap.heapify(src)
    assert src == [5, 3, 8, 1]                      # 원본은 건드리지 않는다


# ── C-3 인접 행렬 그래프 ────────────────────────────────────────────────────
def test_adjacency_matrix_undirected():
    g = AdjacencyMatrixGraph(5)
    for u, v in [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4)]:
        g.add_edge(u, v)
    assert g.has_edge(1, 3) is True
    assert g.has_edge(3, 1) is True                 # 무방향: 대칭이라 반대도 True
    assert g.has_edge(0, 4) is False
    assert g.neighbors(1) == [0, 2, 3]
    assert g.degree(1) == 3
    assert g.degree(4) == 1


def test_adjacency_matrix_directed_and_weight():
    g = AdjacencyMatrixGraph(3)
    g.add_edge(0, 1, weight=5, directed=True)
    assert g.has_edge(0, 1) is True
    assert g.has_edge(1, 0) is False               # 방향: 한쪽만 이어진다
    assert g.matrix[0][1] == 5                      # 가중치를 칸에 저장


# ── C-3 인접 리스트 그래프 ──────────────────────────────────────────────────
def test_adjacency_list_undirected():
    g = AdjacencyListGraph(5)
    for u, v in [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 4)]:
        g.add_edge(u, v)
    assert g.neighbors(1) == [0, 2, 3]
    assert g.neighbors(4) == [3]
    assert g.has_edge(1, 3) is True
    assert g.has_edge(0, 4) is False
    assert g.degree(1) == 3


def test_adjacency_list_directed():
    g = AdjacencyListGraph(3)
    g.add_edge(0, 1, directed=True)
    g.add_edge(0, 2, directed=True)
    assert g.neighbors(0) == [1, 2]
    assert g.neighbors(1) == []                     # 방향: 1은 나가는 간선이 없다
    assert g.degree(0) == 2


# ── C-3 실전 트랙: defaultdict(list) 인접 리스트 ────────────────────────────
def test_build_adjacency_list_undirected():
    edges = [(0, 1), (0, 2), (1, 3), (3, 4)]
    adj = build_adjacency_list(edges)               # 무방향
    assert adj[0] == [1, 2]
    assert adj[3] == [1, 4]
    assert sorted(adj[1]) == [0, 3]


def test_build_adjacency_list_directed():
    edges = [(0, 1), (0, 2), (1, 2)]
    adj = build_adjacency_list(edges, directed=True)
    assert adj[0] == [1, 2]
    assert adj[1] == [2]
    assert 2 not in adj                             # 2는 나가는 간선 없음 → 키 자체가 없다

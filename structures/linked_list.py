"""연결 리스트 — 노드와 포인터로 데이터를 직접 잇는 그릇. (B-2)

배열(파이썬 리스트)은 원소를 메모리에 한 줄로 빽빽이 붙여 둬서 인덱싱이 O(1)인
대신, 맨 앞이나 가운데에 끼우고 빼면 뒤 원소를 전부 한 칸씩 밀어야 해 O(n)이다.
연결 리스트는 정반대다. 원소(노드)를 메모리 여기저기 흩어 두고 '다음 노드 주소
(포인터)'로 이어 둔다. 그래서 '어느 노드 뒤에 끼우기/빼기'는 포인터 몇 개만
고쳐 O(1)이지만, n번째 원소를 찾으려면 머리부터 한 칸씩 따라가야 해 O(n)이다.

핵심 트레이드오프:
  배열        : 인덱싱 O(1)  /  중간 삽입·삭제 O(n)
  연결 리스트  : 인덱싱 O(n)  /  (노드를 알 때) 삽입·삭제 O(1)

직접 구현으로 포인터가 어떻게 도는지 본 뒤, 실전 코테에선 보통 파이썬 list나
collections.deque로 충분하다(연결 리스트를 손으로 짜는 건 LeetCode처럼 ListNode가
문제로 주어질 때다). 그래도 한 번은 손으로 이어 봐야 트리·그래프(노드+포인터)가
와닿는다.
"""


# ── 단일 연결 리스트 ─────────────────────────────────────────────────────────
class Node:
    """단일 연결 리스트의 노드: 값 하나와 '다음 노드'를 가리키는 포인터 하나."""

    def __init__(self, val, next=None):
        self.val = val
        self.next = next        # 다음 노드(없으면 None) — 이게 '포인터'다


class SinglyLinkedList:
    """머리(head)에서 시작해 next로 한 칸씩 이어진 단일 연결 리스트.

    꼬리 포인터를 따로 두지 않아 append는 끝까지 따라가느라 O(n)이다(꼬리 포인터를
    두면 O(1)로 만들 수 있다). 맨 앞 삽입(push_front)과 '노드를 알 때'의 삽입·삭제는
    포인터만 고치면 되므로 O(1)이다.
    """

    def __init__(self):
        self.head = None
        self._size = 0

    def push_front(self, val):
        """맨 앞에 새 노드를 끼운다. 새 노드의 next를 옛 head로 두면 끝. O(1)."""
        self.head = Node(val, self.head)
        self._size += 1

    def append(self, val):
        """맨 끝에 새 노드를 잇는다. 꼬리를 모르면 끝까지 따라가야 해 O(n)."""
        node = Node(val)
        if self.head is None:
            self.head = node
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.next = node
        self._size += 1

    def find(self, val):
        """값이 같은 첫 노드를 찾아 돌려준다(없으면 None). 머리부터 훑어 O(n)."""
        curr = self.head
        while curr is not None:
            if curr.val == val:
                return curr
            curr = curr.next
        return None

    def insert_after(self, node, val):
        """주어진 노드 '바로 뒤'에 새 값을 끼운다. 포인터 둘만 고쳐 O(1).

        새 노드의 next를 node.next로 두고, node.next가 새 노드를 가리키게 한다.
        (노드를 '찾는' 비용은 O(n)이지만, 찾은 뒤 '끼우는' 비용 자체는 O(1)이다.)
        """
        node.next = Node(val, node.next)
        self._size += 1

    def delete_after(self, node):
        """주어진 노드 '다음 노드'를 떼어낸다. node.next를 건너뛰게 이어 O(1).

        다음 노드가 없으면 아무 일도 하지 않는다.
        """
        if node.next is not None:
            node.next = node.next.next
            self._size -= 1

    def to_list(self):
        """머리부터 끝까지 값들을 파이썬 리스트로 펼친다. 순회라 O(n)."""
        result = []
        curr = self.head
        while curr is not None:
            result.append(curr.val)
            curr = curr.next
        return result

    def __len__(self):
        return self._size


# ── 더미(sentinel) 헤드: 맨 앞 예외를 없애는 한 칸 ───────────────────────────
def remove_all_naive(head, target):
    """값이 target인 노드를 모두 제거한다 — 더미 헤드 없이.

    맨 앞 노드가 target이면 head 자체를 옮겨야 해, '가운데를 지우는 로직'과 별개로
    앞쪽 while 분기가 따로 필요하다. head부터 끝까지 한 번 훑어 O(n).
    """
    # ① 맨 앞이 target인 동안 head를 다음으로 옮긴다 (이 분기가 따로 필요)
    while head is not None and head.val == target:
        head = head.next
    # ② 가운데~끝: curr.next가 target이면 건너뛰게 잇는다
    curr = head
    while curr is not None and curr.next is not None:
        if curr.next.val == target:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head


def remove_all_dummy(head, target):
    """같은 일을, 더미(sentinel) 노드를 앞에 세워 head 예외 없이 한다.

    진짜 head 앞에 가짜 노드(dummy) 하나를 두면, '맨 앞 노드'도 '가운데 노드'와
    똑같이 'curr.next를 지운다' 한 가지 로직으로 처리된다. 앞쪽 특수 분기가 사라진다.
    끝에 dummy.next가 새 head다. O(n).
    """
    dummy = Node(0, head)        # 가짜 머리 — 진짜 head 앞 한 칸
    curr = dummy
    while curr.next is not None:
        if curr.next.val == target:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return dummy.next


# ── 이중 연결 리스트: 양방향 포인터 (deque의 속) ─────────────────────────────
class DoublyNode:
    """이중 연결 리스트의 노드: 값 + 이전(prev)·다음(next) 두 방향 포인터."""

    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next


class DoublyLinkedList:
    """앞뒤로 잇는 이중 연결 리스트. 머리(head)·꼬리(tail)를 다 들고 있다.

    collections.deque의 속이 바로 이 구조에 가깝다. 양 끝에 넣고 빼기
    (append/appendleft/pop/popleft)가 전부 O(1)이고, '노드를 알 때' 그 노드를
    지우는 것(delete)도 prev를 알기에 O(1)이다(단일 리스트는 앞 노드를 따로 찾아야 했다).
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, val):
        """꼬리 쪽에 잇는다. tail을 들고 있어 O(1)."""
        node = DoublyNode(val, prev=self.tail)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def appendleft(self, val):
        """머리 쪽에 끼운다. O(1)."""
        node = DoublyNode(val, next=self.head)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.head.prev = node
            self.head = node
        self._size += 1

    def pop(self):
        """꼬리를 떼어 값을 돌려준다. 비었으면 IndexError. O(1)."""
        if self.tail is None:
            raise IndexError("pop from empty list")
        node = self.tail
        self.tail = node.prev
        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None
        self._size -= 1
        return node.val

    def popleft(self):
        """머리를 떼어 값을 돌려준다. 비었으면 IndexError. O(1)."""
        if self.head is None:
            raise IndexError("popleft from empty list")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None
        self._size -= 1
        return node.val

    def delete(self, node):
        """주어진 노드를 떼어낸다. 양옆(prev·next)을 직접 이어 O(1).

        앞 노드를 따로 찾을 필요가 없다 — node.prev가 이미 가리키고 있으니까.
        이게 단일 연결 리스트의 delete_after(앞 노드가 있어야 함)와 갈리는 지점이다.
        """
        prev, nxt = node.prev, node.next
        if prev is not None:
            prev.next = nxt
        else:
            self.head = nxt
        if nxt is not None:
            nxt.prev = prev
        else:
            self.tail = prev
        self._size -= 1

    def to_list(self):
        """머리부터 꼬리까지 값들을 파이썬 리스트로. O(n)."""
        result = []
        curr = self.head
        while curr is not None:
            result.append(curr.val)
            curr = curr.next
        return result

    def __len__(self):
        return self._size


# ── 시연·테스트용 헬퍼: 파이썬 리스트 ↔ 노드 사슬 ────────────────────────────
def from_list(values):
    """파이썬 리스트로 단일 연결 리스트(Node 사슬)를 만들고 head를 돌려준다. O(n)."""
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_pylist(head):
    """head부터 끝까지 값들을 파이썬 리스트로 펼친다. O(n)."""
    result = []
    curr = head
    while curr is not None:
        result.append(curr.val)
        curr = curr.next
    return result


# ── 뒤집기: 포인터 방향을 거꾸로 ─────────────────────────────────────────────
def reverse_list(head):
    """단일 연결 리스트를 뒤집는다. 세 포인터(prev·curr·next)로 화살표만 거꾸로.

    한 노드씩 보며 'next 화살표'를 앞 노드 쪽으로 돌린다. 미리 다음 노드를
    nxt에 적어 둬야 사슬이 끊기지 않는다. 한 번 훑으니 시간 O(n), 새 노드를
    안 만들고 포인터만 고쳐 공간 O(1). 새 머리(원래 꼬리)를 돌려준다.
    예: 1->2->3 을 뒤집으면 3->2->1.
    """
    prev = None
    curr = head
    while curr is not None:
        nxt = curr.next        # ① 다음 노드를 먼저 적어 둔다 (안 그러면 사슬이 끊긴다)
        curr.next = prev       # ② 화살표를 앞쪽으로 돌린다
        prev = curr            # ③ 한 칸 전진
        curr = nxt
    return prev                # 끝에 prev가 새 머리(원래 꼬리)


# ── 사이클 검출·가운데 찾기: 빠른/느린 두 포인터 ────────────────────────────
def has_cycle(head):
    """리스트에 사이클(고리)이 있는지. 플로이드의 '토끼와 거북이'. O(n) 시간·O(1) 공간.

    느린 포인터(slow)는 한 칸, 빠른 포인터(fast)는 두 칸씩 간다. 사이클이 없으면
    fast가 먼저 끝(None)에 닿고, 사이클이 있으면 fast가 트랙을 돌다 결국 slow를
    따라잡아 둘이 같은 노드에서 만난다. 방문 기록(set) 없이 포인터 둘로만 O(1) 공간.
    (이 빠른/느린 두 포인터 사고는 뒤에 '투 포인터' 시간에 다시 만난다.)
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next            # 한 칸
        fast = fast.next.next       # 두 칸
        if slow is fast:            # 같은 노드에서 만나면 고리가 있다
            return True
    return False


def find_middle(head):
    """가운데 노드를 한 번의 순회로 찾는다. 빠른/느린 두 포인터. O(n) 시간·O(1) 공간.

    fast가 두 칸씩 가 끝에 닿을 때, slow는 절반만 갔으니 가운데에 선다. 길이가
    짝수면 두 가운데 중 '뒤쪽'을 돌려준다(예: 1->2->3->4 면 3). 길이를 따로
    세어 n//2를 다시 훑는 두 번 순회 대신, 한 번에 끝낸다.
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


if __name__ == "__main__":
    # 단일 연결 리스트: push_front는 O(1), append는 O(n)
    sll = SinglyLinkedList()
    for x in [1, 2, 3]:
        sll.append(x)
    sll.push_front(0)
    print("단일 연결 리스트:", sll.to_list(), "/ 길이:", len(sll))   # [0, 1, 2, 3] / 4

    # 노드를 알 때 끼우기·빼기는 O(1)
    node2 = sll.find(2)
    sll.insert_after(node2, 99)        # 2 뒤에 99 끼우기
    print("2 뒤에 99 끼움:", sll.to_list())                          # [0, 1, 2, 99, 3]
    sll.delete_after(node2)            # 2 다음(99) 빼기
    print("2 다음 빼기:", sll.to_list())                             # [0, 1, 2, 3]

    # 더미 헤드: 맨 앞 노드까지 한 가지 로직으로 제거
    chain = from_list([3, 3, 1, 3, 2])
    print("naive 3 제거:", to_pylist(remove_all_naive(chain, 3)))    # [1, 2]
    chain = from_list([3, 3, 1, 3, 2])
    print("dummy 3 제거:", to_pylist(remove_all_dummy(chain, 3)))    # [1, 2]

    # 이중 연결 리스트: 양 끝이 다 O(1) (deque의 속)
    dll = DoublyLinkedList()
    dll.append(2)
    dll.append(3)
    dll.appendleft(1)
    print("이중 연결 리스트:", dll.to_list())                        # [1, 2, 3]
    print("popleft:", dll.popleft(), "/ pop:", dll.pop(), "/ 남음:", dll.to_list())

    # 뒤집기·사이클 검출·가운데
    print("뒤집기 1->2->3:", to_pylist(reverse_list(from_list([1, 2, 3]))))   # [3, 2, 1]
    print("사이클 없음:", has_cycle(from_list([1, 2, 3])))           # False
    print("가운데(1~5):", find_middle(from_list([1, 2, 3, 4, 5])).val)  # 3

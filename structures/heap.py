"""힙(heap) — 완전 이진트리를 '배열 한 장'에 담아 최솟값을 O(log n)에 뽑는 그릇. (C-2)

C-1의 이진트리는 노드마다 left·right 포인터로 자식을 가리켰다. 힙은 다르다.
'완전 이진트리'(위에서 아래로, 왼쪽에서 오른쪽으로 빈틈없이 채운 트리)라는
규칙적인 모양 덕분에, 포인터 없이 배열 하나에 트리를 통째로 담을 수 있다.

  배열 인덱스 i 에서
    부모       : (i - 1) // 2
    왼쪽 자식   : 2 * i + 1
    오른쪽 자식 : 2 * i + 2

여기에 '힙 속성' 하나를 건다 — 부모는 늘 자식보다 작(거나 같)다(최소 힙).
그러면 가장 작은 값이 언제나 루트(배열의 0번)에 있어 O(1)에 들여다본다.
넣고 뺄 때 흐트러진 순서는 트리 높이(log n)만큼만 위/아래로 밀어 바로잡는다.

  push(삽입) : 맨 끝에 넣고 부모와 비교하며 위로(sift up)    O(log n)
  pop(삭제)  : 루트를 빼고 맨 끝을 올린 뒤 아래로(sift down)  O(log n)
  peek(조회) : 루트(0번)를 그냥 본다                         O(1)

트리를 배열에 담아 균형이 늘 보장되니(완전 이진트리라 높이 ≈ log n), BST와
달리 한쪽으로 치우쳐 O(n)으로 무너지는 최악이 없다. 직접 짜 원리를 본 뒤,
실전 코테에선 C로 구현된 표준 라이브러리 heapq를 쓴다(더 빠르고 버그가 없다).
"""


class MinHeap:
    """최소 힙 — 가장 작은 값이 늘 맨 위(루트)에 오는 자료구조.

    내부는 파이썬 리스트 하나(self.data)가 전부다. 완전 이진트리라 인덱스
    계산만으로 부모·자식을 오갈 수 있어 포인터가 필요 없다.
    """

    def __init__(self):
        self.data = []          # 완전 이진트리를 담은 배열 한 장

    def __len__(self):
        return len(self.data)

    def peek(self):
        """가장 작은 값(루트)을 꺼내지 않고 들여다본다. O(1)."""
        if not self.data:
            raise IndexError("peek from empty heap")
        return self.data[0]

    def push(self, value):
        """값을 넣는다. 맨 끝에 붙이고 힙 속성이 맞을 때까지 위로 올린다. O(log n).

        완전 이진트리를 유지하려면 새 값은 '마지막 자리'(배열 맨 끝)에 와야 한다.
        하지만 그 자리 부모가 새 값보다 클 수 있으니, 부모보다 작으면 부모와
        자리를 바꿔 위로 올린다(sift up). 부모보다 크거나 루트에 닿으면 멈춘다.
        올라가는 길이가 트리 높이라 O(log n).
        """
        self.data.append(value)
        self._sift_up(len(self.data) - 1)

    def pop(self):
        """가장 작은 값(루트)을 빼서 돌려준다. O(log n).

        루트를 그냥 빼면 트리 꼭대기에 구멍이 난다. 그래서 맨 끝 값을 루트로
        옮겨 완전 이진트리 모양을 유지한 뒤, 그 값이 두 자식보다 크면 더 작은
        자식과 자리를 바꿔 아래로 내린다(sift down). 내려가는 길이가 트리
        높이라 O(log n).
        """
        if not self.data:
            raise IndexError("pop from empty heap")
        root = self.data[0]
        last = self.data.pop()          # 맨 끝 값을 뽑아
        if self.data:                   # 아직 남아 있으면 루트에 올리고 내린다
            self.data[0] = last
            self._sift_down(0)
        return root

    def _sift_up(self, i):
        """i번 값을 부모보다 작지 않을 때까지 위로 밀어 올린다. O(log n)."""
        while i > 0:
            parent = (i - 1) // 2
            if self.data[i] < self.data[parent]:
                self.data[i], self.data[parent] = self.data[parent], self.data[i]
                i = parent
            else:
                break                   # 부모가 나보다 작거나 같으면 제자리

    def _sift_down(self, i):
        """i번 값을 두 자식보다 크지 않을 때까지 아래로 밀어 내린다. O(log n)."""
        n = len(self.data)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i
            if left < n and self.data[left] < self.data[smallest]:
                smallest = left
            if right < n and self.data[right] < self.data[smallest]:
                smallest = right
            if smallest == i:           # 두 자식보다 작거나 같으면 제자리
                break
            self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
            i = smallest

    @classmethod
    def heapify(cls, values):
        """리스트를 O(n)에 최소 힙으로 만들어 MinHeap을 돌려준다. O(n).

        한 개씩 push하면 O(n log n)이지만, '마지막 부모부터 루트까지' 거꾸로
        올라가며 각 노드를 sift down하면 O(n)에 끝난다. 아래쪽 노드는 내려갈
        거리가 짧고 잎(전체의 절반)은 손도 안 대기 때문이다. 원본은 복사해 둔다.
        """
        heap = cls()
        heap.data = list(values)                    # 원본 보존을 위해 복사
        for i in range(len(heap.data) // 2 - 1, -1, -1):
            heap._sift_down(i)                      # 마지막 부모부터 루트까지 거꾸로
        return heap


if __name__ == "__main__":
    # 넣은 순서는 뒤죽박죽이라도, 꺼낼 땐 늘 가장 작은 값부터 나온다
    h = MinHeap()
    for x in [5, 3, 8, 1, 4, 7, 9]:
        h.push(x)
    print("가장 작은 값(peek):", h.peek())          # 1

    # 하나씩 다 꺼내면 오름차순 — 이 원리로 정렬도 된다(힙 정렬, D-1에서)
    ordered = [h.pop() for _ in range(len(h))]
    print("전부 꺼낸 순서:", ordered)               # [1, 3, 4, 5, 7, 8, 9]

    # 리스트를 통째로 O(n)에 힙으로 만들기(heapify)
    h2 = MinHeap.heapify([5, 3, 8, 1, 4, 7, 9])
    print("heapify 후 최솟값:", h2.peek())          # 1

"""C-2 힙·우선순위 큐 과제 풀이.

세 과제(더 맵게·K번째 큰 수·스트림 중앙값)의 예시 풀이다. 실전 코테 방식대로
표준 라이브러리 heapq를 쓴다(직접 구현한 MinHeap을 C로 짠 게 heapq다).
각 함수의 빅오는 docstring에 적었고, 테스트가 입력→출력을 보증한다.
(교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""

import heapq


def spicier(scovilles, K):
    """[기초] 모든 음식의 스코빌 지수가 K 이상이 되도록 섞는 최소 횟수. O(n log n).

    가장 안 매운 두 음식을 섞어 '가장 안 매운 것 + 두 번째 * 2'로 만든다. 매번
    '가장 작은 값'과 '두 번째로 작은 값'이 필요하니 최소 힙이 딱이다. heapify로
    O(n) 힙을 만든 뒤, 가장 작은 값이 K 미만인 동안 두 개를 꺼내 섞어 다시 넣는다.
    다 섞어도(하나만 남아도) K를 못 넘기면 -1. 섞는 횟수만큼 pop/push(각 O(log n))라
    시간 O(n log n)·공간 O(n).
    """
    heapq.heapify(scovilles)                    # 제자리 최소 힙, O(n)
    count = 0
    while scovilles[0] < K:
        if len(scovilles) < 2:                  # 하나 남았는데 K 미만 → 불가능
            return -1
        least = heapq.heappop(scovilles)
        second = heapq.heappop(scovilles)
        heapq.heappush(scovilles, least + second * 2)
        count += 1
    return count


def kth_largest(nums, k):
    """[응용] nums에서 k번째로 큰 수. 크기 k인 최소 힙을 유지해 O(n log k).

    전부 정렬하면 O(n log n)이다. 대신 '가장 큰 k개'만 힙에 담아 두면, 그 힙의
    루트(그 k개 중 가장 작은 값)가 곧 k번째 큰 수다. 새 값이 루트보다 크면 루트를
    밀어내고 넣는다(heappushpop). 힙 크기가 늘 k라 O(n log k)로, n이 크고 k가 작을
    때 정렬보다 빠르다. 공간은 O(k).
    """
    heap = []
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heappushpop(heap, x)          # 더 큰 값이 오면 가장 작은 걸 밀어낸다
    return heap[0]


class MedianFinder:
    """[심화] 숫자를 하나씩 흘려 넣으며 지금까지의 중앙값을 O(log n)에 구한다.

    두 개의 힙으로 데이터를 절반씩 나눠 가진다.
      lower : 작은 절반 — '최대 힙'(heapq는 최소 힙뿐이라 -x를 넣는 트릭)
      upper : 큰 절반   — 최소 힙
    lower의 꼭대기(작은 쪽의 최댓값)와 upper의 꼭대기(큰 쪽의 최솟값)가 중앙에서
    맞닿는다. 두 힙 크기 차를 1 이하로 맞춰, 개수가 홀수면 더 많은 쪽 꼭대기가
    중앙값, 짝수면 두 꼭대기의 평균이 중앙값이다.

    add는 push 두어 번이라 O(log n), median은 꼭대기만 보니 O(1)·공간 O(n).
    """

    def __init__(self):
        self.lower = []             # 작은 절반(최대 힙: -x로 저장)
        self.upper = []             # 큰 절반(최소 힙)

    def add(self, num):
        # 일단 작은 절반에 넣고(부호 반전), 그 최댓값을 큰 절반으로 넘겨 정렬을 지킨다
        heapq.heappush(self.lower, -num)
        heapq.heappush(self.upper, -heapq.heappop(self.lower))
        # 큰 절반이 더 많아지면 하나를 작은 절반으로 되돌려 균형(개수 차 ≤ 1)
        if len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))

    def median(self):
        if not self.lower:
            raise ValueError("no numbers added yet")
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        return (-self.lower[0] + self.upper[0]) / 2

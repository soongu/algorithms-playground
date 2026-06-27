"""해시 테이블 — 값 자체로 위치를 계산해 평균 O(1)에 넣고 찾는 그릇. (B-3)

연결 리스트도 배열도, '값으로 원소를 찾기'는 처음부터 하나씩 비교해 O(n)이었다.
해시 테이블은 발상을 바꾼다. 값(키)을 해시 함수에 넣어 '몇 번 칸에 둘지'를 곧장
계산해 그 칸으로 바로 간다. 평균적으로 넣기·찾기·지우기가 모두 O(1)이다.

비밀은 두 가지다.
  1) 해시 함수  : 임의의 키를 0..capacity-1 범위의 정수(인덱스)로 압축한다.
  2) 충돌 처리  : 서로 다른 키가 같은 칸으로 몰릴 때(충돌) 어떻게 푸느냐.
                 - 체이닝(chaining)      : 한 칸에 여러 쌍을 리스트로 매단다(B-2 잇기).
                 - 개방 주소법(open addr) : 칸이 차 있으면 다음 빈 칸을 찾아 간다.

빅오:
  평균(충돌이 고르게 흩어질 때) : 삽입·조회·삭제 O(1)
  최악(모두 한 칸에 몰릴 때)    : O(n)  ← 적재율을 낮게 유지(리사이징)해 평균을 지킨다

실전 코테에선 직접 짜지 않고 파이썬 dict / set / collections.Counter 를 쓴다. 직접
구현은 '왜 평균 O(1)인지, 충돌이 왜 최악 O(n)을 만드는지'를 손으로 보기 위함이다.
"""


# ── 해시 함수: 값을 인덱스로 압축 ────────────────────────────────────────────
def string_hash(text, capacity):
    """문자열을 0..capacity-1 범위의 인덱스로 바꾸는 해시 함수. 시간 O(len(text)).

    각 글자의 아스키 코드(ord)를 자리값과 함께 누적해 골고루 섞은 뒤(다항식 해싱),
    capacity로 나눈 나머지(%)를 취해 칸 번호 범위 안에 가둔다. 같은 문자열은 늘
    같은 값이 나오고(결정성), 서로 다른 문자열은 되도록 다른 칸으로 흩어진다.
    """
    h = 0
    for ch in text:
        h = h * 31 + ord(ch)        # 31: 자리마다 섞어 충돌을 줄이는 흔한 상수
    return h % capacity             # %로 0..capacity-1 범위에 가둔다


# ── 체이닝(분리 연결법): 같은 칸에 리스트로 매단다 ──────────────────────────
class HashTableChaining:
    """체이닝 해시 테이블: 한 칸(버킷)에 (키, 값) 쌍을 리스트로 매단다.

    서로 다른 키가 같은 칸으로 충돌하면 그 칸의 리스트에 이어 붙인다(B-2 연결
    리스트처럼 같은 칸에 줄줄이 잇는 셈). 조회는 그 칸의 리스트만 훑으면 된다.

    빅오: 적재율(원소 수 / 칸 수)을 낮게 유지하면 한 칸의 체인이 짧아 평균 O(1).
          모든 키가 한 칸에 몰리면 그 리스트가 길어져 최악 O(n).
    """

    def __init__(self, capacity=8):
        self._capacity = capacity
        self._size = 0
        self._buckets = [[] for _ in range(capacity)]   # 각 칸 = (키,값) 쌍의 리스트

    def _index(self, key):
        """키를 칸 번호로. 파이썬 내장 hash()를 capacity로 압축. 평균 O(1)."""
        return hash(key) % self._capacity

    def put(self, key, value):
        """키-값을 넣는다(있으면 갱신). 평균 O(1). 적재율 0.75 초과 시 리사이징."""
        bucket = self._buckets[self._index(key)]
        for pair in bucket:                 # 같은 칸의 체인을 훑어 기존 키면 갱신
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])         # 없으면 체인 끝에 새 쌍을 잇는다
        self._size += 1
        if self._size > self._capacity * 0.75:    # 너무 빽빽해지면 칸을 늘려 흩는다
            self._resize(self._capacity * 2)

    def get(self, key):
        """키로 값을 찾는다(없으면 KeyError). 평균 O(1) — 한 칸의 짧은 체인만 훑는다."""
        for pair in self._buckets[self._index(key)]:
            if pair[0] == key:
                return pair[1]
        raise KeyError(key)

    def remove(self, key):
        """키-값을 지운다(없으면 KeyError). 평균 O(1)."""
        bucket = self._buckets[self._index(key)]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                self._size -= 1
                return
        raise KeyError(key)

    def _resize(self, new_capacity):
        """칸 수를 늘리고 모든 쌍을 새 칸 위치로 다시 흩는다(rehash). O(n)."""
        old_pairs = [pair for bucket in self._buckets for pair in bucket]
        self._capacity = new_capacity
        self._buckets = [[] for _ in range(new_capacity)]
        self._size = 0
        for key, value in old_pairs:
            self.put(key, value)

    def __contains__(self, key):
        return any(pair[0] == key for pair in self._buckets[self._index(key)])

    def __len__(self):
        return self._size


# ── 개방 주소법(선형 탐사): 차 있으면 다음 빈 칸으로 ────────────────────────
class HashTableOpenAddressing:
    """개방 주소법(선형 탐사) 해시 테이블: 칸이 차 있으면 다음 칸으로 옮겨 빈 칸을 찾는다.

    체이닝과 달리 모든 (키,값)을 배열 한 칸씩에 직접 담는다. 충돌하면 바로 옆 칸,
    그 다음 칸... 순서로 빈 자리를 찾아 넣는다(linear probing). 조회도 같은 순서로
    훑다가 키를 만나면 반환, 빈 칸(None)을 만나면 '없음'이다.

    삭제가 까다롭다. 칸을 그냥 None으로 비우면, 그 칸을 건너뛰며 넣었던 뒤 키들의
    탐사 경로가 끊겨 못 찾게 된다. 그래서 '삭제됨' 표식(tombstone)을 남겨 탐사는
    계속 잇되 그 칸은 빈 것으로 친다.

    빅오: 적재율을 낮게(보통 0.5 이하) 유지하면 평균 O(1). 빽빽해지면 탐사가 길어져
          최악 O(n). 그래서 절반쯤 차면 칸을 늘려 다시 흩는다(리사이징).
    """

    _EMPTY = None
    _DELETED = object()     # tombstone: '여기 있었지만 지워졌다'는 표식

    def __init__(self, capacity=8):
        self._capacity = capacity
        self._size = 0          # 살아있는 (키,값) 수
        self._used = 0          # 빈칸이 아닌 칸 수(살아있는 것 + 무덤)
        self._slots = [self._EMPTY] * capacity   # 각 칸: None / _DELETED / [키,값]

    def _index(self, key):
        return hash(key) % self._capacity

    def put(self, key, value):
        """키-값을 넣는다(있으면 갱신). 충돌하면 다음 칸으로. 평균 O(1)."""
        if (self._used + 1) > self._capacity * 0.5:    # 절반 넘으면 먼저 늘린다
            self._resize(self._capacity * 2)
        idx = self._index(key)
        first_deleted = -1
        while self._slots[idx] is not self._EMPTY:
            slot = self._slots[idx]
            if slot is self._DELETED:
                if first_deleted == -1:
                    first_deleted = idx         # 재사용할 무덤 자리 기억
            elif slot[0] == key:
                slot[1] = value                 # 기존 키 → 갱신
                return
            idx = (idx + 1) % self._capacity    # 다음 칸으로(끝이면 처음으로 순환)
        if first_deleted != -1:
            self._slots[first_deleted] = [key, value]   # 무덤 재사용
        else:
            self._slots[idx] = [key, value]
            self._used += 1
        self._size += 1

    def get(self, key):
        """키로 값을 찾는다. 탐사 순서대로 훑다 빈 칸(None) 만나면 없음. 평균 O(1)."""
        idx = self._index(key)
        while self._slots[idx] is not self._EMPTY:
            slot = self._slots[idx]
            if slot is not self._DELETED and slot[0] == key:
                return slot[1]
            idx = (idx + 1) % self._capacity
        raise KeyError(key)

    def remove(self, key):
        """키를 찾아 tombstone으로 표시(빈칸 None으로 두지 않는다). 평균 O(1)."""
        idx = self._index(key)
        while self._slots[idx] is not self._EMPTY:
            slot = self._slots[idx]
            if slot is not self._DELETED and slot[0] == key:
                self._slots[idx] = self._DELETED    # 경로를 끊지 않도록 무덤 표식
                self._size -= 1
                return
            idx = (idx + 1) % self._capacity
        raise KeyError(key)

    def _resize(self, new_capacity):
        """칸을 늘리고 살아있는 쌍만 다시 흩는다(무덤은 버린다). O(n)."""
        old_slots = self._slots
        self._capacity = new_capacity
        self._slots = [self._EMPTY] * new_capacity
        self._size = 0
        self._used = 0
        for slot in old_slots:
            if slot is not self._EMPTY and slot is not self._DELETED:
                self.put(slot[0], slot[1])

    def __contains__(self, key):
        try:
            self.get(key)
            return True
        except KeyError:
            return False

    def __len__(self):
        return self._size


# ── 내장 dict / set 활용: 실전 코테의 무기 ──────────────────────────────────
def two_sum(nums, target):
    """합이 target인 두 수의 '인덱스 쌍'을 찾는다(없으면 None). 시간 O(n)·공간 O(n).

    이중 for로 모든 쌍을 보면 O(n^2)다. 대신 '지금까지 본 수 → 인덱스'를 dict에
    기록해 두고, 각 수마다 target - 그 수(보수)를 dict에서 O(1)에 찾으면 한 번의
    순회로 끝난다. 해시의 평균 O(1) 조회가 O(n^2)를 O(n)으로 끌어내린다.
    """
    seen = {}                       # 값 -> 인덱스
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:            # 보수를 이미 봤다면 평균 O(1)에 찾음
            return (seen[need], i)
        seen[x] = i
    return None


def char_frequency(text):
    """글자별 등장 횟수를 dict로 센다. 시간 O(n)·공간 O(서로 다른 글자 수).

    A-2에서 26칸 배열로 알파벳을 세던 것을, 키가 무엇이든 받는 dict로 일반화한다.
    dict.get(ch, 0)으로 '처음 보는 글자면 0부터' 시작해 1씩 더한다.
    """
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

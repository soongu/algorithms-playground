"""D-2 선형·내장 정렬 과제 풀이. (교안 D2-answers 예시답안의 정답 코드)

[기초] most_frequent      — 개수 배열(계수 정렬 아이디어)로 최빈값을 O(n+k)에
[응용] sort_people        — 튜플 key로 나이 오름차순, 동점이면 이름 오름차순
[심화] sort_by_frequency  — 빈도 내림차순·동점이면 값 오름차순(음수 트릭 + 다중키)
"""

from collections import Counter


def most_frequent(nums):
    """0 이상 정수 리스트에서 가장 많이 나온 값을 반환한다(동점이면 작은 값). O(n+k).

    계수 정렬과 같은 발상 — 값을 개수 배열에 세기만 하면 비교 없이 최빈값이 보인다.
    작은 값부터 훑으며 최대 개수를 갱신하니, 동점일 땐 먼저 만난 작은 값이 남는다.
    """
    if not nums:
        return None
    hi = max(nums)
    count = [0] * (hi + 1)                   # 0..hi 개수 배열
    for x in nums:
        count[x] += 1
    best_val, best_cnt = 0, -1
    for v in range(hi + 1):                  # 작은 값부터 → 동점이면 작은 값이 이긴다
        if count[v] > best_cnt:
            best_val, best_cnt = v, count[v]
    return best_val


def sort_people(people):
    """(이름, 나이) 목록을 나이 오름차순, 나이가 같으면 이름 오름차순으로 정렬한다. O(n log n).

    튜플 key로 '나이 먼저, 이름 다음'을 한 번에 건다. 파이썬 튜플 비교는 앞 원소부터
    차례로 견주므로, (age, name) 하나로 다중키 정렬이 끝난다.
    """
    return sorted(people, key=lambda p: (p[1], p[0]))


def sort_by_frequency(nums):
    """빈도 내림차순, 같은 빈도면 값 오름차순으로 정렬한 리스트를 반환한다. O(n log n).

    Counter로 빈도를 센 뒤, key=(-빈도, 값)으로 '빈도는 큰 것 먼저(음수로 뒤집기),
    빈도가 같으면 값은 작은 것 먼저'를 한 번에 건다. 각 값을 빈도만큼 펼쳐 돌려준다.
    """
    freq = Counter(nums)
    return sorted(nums, key=lambda v: (-freq[v], v))

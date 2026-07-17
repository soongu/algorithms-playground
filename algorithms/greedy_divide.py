"""그리디(탐욕법)와 분할정복 — 완전탐색을 피해 가는 두 가지 사고. (E-3)

E-1에서 지름길이 없으면 다 뒤지는 완전탐색(2ⁿ·n!)을 봤고, E-2에서 그래프 위를 걷는
두 걸음걸이를 익혔다. 이번엔 그 폭발을 피해 가는 두 사고법이다.

  그리디(greedy, 탐욕법)
    : 매 순간 '지금 가장 좋아 보이는 것'을 집고 뒤를 돌아보지 않는다. 되돌아가지
      않으니 빠르지만(보통 정렬값 O(n log n)), 그 한 번의 선택이 전체 최적으로
      이어진다는 보장이 없으면 틀린 답을 낸다.
  분할정복(divide and conquer)
    : 문제를 절반으로 쪼개 각각 풀고 합친다. 쪼개는 깊이가 log n이라, 반복으로
      O(n)이던 일이 O(log n)으로 내려앉는다. D-1의 병합 정렬(merge_sort)과 퀵
      정렬(quick_sort)이 이미 이 사고였다 — 여기선 그 뼈대만 꺼내 본다.

그리디에서 진짜 어려운 건 구현이 아니라 '정당성'이다. 코드는 열 줄이면 끝나지만,
"이 기준으로 집어도 최적인가"는 증명해야 한다. 이 파일은 그 양면을 나란히 담는다.

  ① 되는 그리디  : 회의실 배정(greedy_interval_scheduling) — 종료 시각 기준 정렬이면
                  최적이 보장된다. 시작 시각 기준으로 바꾸면 곧장 틀린다.
  ② 안 되는 그리디: 거스름돈(change_making_greedy) — 한국 동전(1·5·10·50·100·500)에선
                  최적이지만, [1,3,4] 같은 체계에선 최적이 아니다. 그 반례를 완전탐색
                  (min_coins_bruteforce)으로 직접 증명한다.
  ③ 분할정복      : 빠른 거듭제곱(power) — 지수를 반씩 접어 O(n)을 O(log n)으로.

②의 완전탐색은 지수 시간이라 금액이 조금만 커져도 무너진다. '겹치는 계산을 기억해
두면 되지 않나'라는 생각이 드는 순간이 바로 동적 계획법(E-4)의 문이다.

(교안에는 이 모듈의 pytest 코드가 아니라, 아래 구현의 발췌와 입력→출력 예시만
인용한다.)
"""


def greedy_interval_scheduling(intervals):
    """서로 안 겹치게 고를 수 있는 최대 구간 수 — 종료 시각이 이른 것부터 집는다. O(n log n).

    회의실 하나에 회의 요청이 (시작, 종료)로 쌓여 있을 때 최대 몇 개를 넣을 수 있나.
    직관은 '짧은 회의부터'나 '일찍 시작하는 것부터'로 가지만 둘 다 틀린다. 정답은
    '먼저 끝나는 것부터' — 빨리 비워 줄수록 남은 시간이 가장 길게 남고, 그 남은 시간은
    다른 어떤 선택지의 남은 시간도 포함한다. 그래서 먼저 끝나는 것을 집어서 손해 보는
    경우가 없다(교환 논법: 어떤 최적해든 첫 회의를 '가장 먼저 끝나는 것'으로 바꿔도
    개수가 줄지 않는다). 이 한 문장이 그리디의 정당성이다.

    끝 시각과 다음 시작 시각이 같으면(예: (1,3)과 (3,5)) 겹치지 않는 것으로 본다 —
    앞 회의가 끝나는 순간 이어서 쓸 수 있기 때문이다. 그래서 조건이 start > last_end가
    아니라 start >= last_end다.

    시간 O(n log n): 정렬이 지배한다(D-2의 내장 sorted — 그리디의 전처리는 거의 늘 정렬).
    정렬 뒤 훑기는 O(n)뿐이다. 공간 O(n): sorted가 새 리스트를 만든다(입력은 보존).
    빈 리스트면 0. 코테의 '회의실 배정'·'강의실 배정' 유형이 이 골격이다.
    """
    count = 0
    last_end = float("-inf")            # 아직 아무것도 안 집었다 — 어떤 시작보다도 이르게
    for start, end in sorted(intervals, key=lambda pair: pair[1]):   # 종료 시각 기준
        if start >= last_end:           # 앞 회의가 끝난 뒤에 시작한다 = 안 겹친다
            count += 1
            last_end = end              # 이 회의가 끝나는 시각이 새 기준선
    return count


def change_making_greedy(amount, coins):
    """거스름돈을 큰 동전부터 집어 만든다 — 그리디. 만들지 못하면 None. O(n log n + k).

    amount원을 거슬러 줄 때 동전을 가장 적게 쓰려면? 그리디는 '가장 큰 동전부터 최대한'
    집는다. 500원으로 최대한 채우고, 남은 걸 100원으로, 그다음 50원으로… 되돌아보지
    않는다. 한국 동전 체계(1·5·10·50·100·500)에선 이 방법이 늘 최적이다 — 큰 동전이
    작은 동전들의 배수로 맞물려 있어서다.

    하지만 그리디가 옳은 건 동전 체계 덕이지 그리디 덕이 아니다. [1,3,4]로 6원을
    거슬러 보면 4를 먼저 집어 [4,1,1] 세 개가 되지만, 진짜 최적은 [3,3] 두 개다.
    한 번 집은 4를 되돌아보지 않는 게 그리디의 속도이자 한계다(min_coins_bruteforce가
    이 반례를 증명한다).

    반환: 사용한 동전 리스트(큰 것부터). 예) 6, [1,3,4] → [4,1,1]. amount가 0이면 [].
    못 만들면 None — 빈 리스트 []는 '0원을 거슬렀다'는 정상 답이라, 실패와 구분하려고
    None을 쓴다. 그리디가 못 만든다고 진짜 불가능한 건 아니다(6원을 [3,4]로 거스를 때,
    그리디는 4를 집고 막혀 None이지만 3+3이면 된다) — 이 역시 그리디의 한계다.

    시간 O(n log n + k): n은 동전 종류 수로 정렬이 O(n log n), 종류마다 divmod로 한 번에
    개수를 구하니 훑기는 O(n)이다. k는 사용한 동전 개수(최대 amount/최소동전)로, 결과
    리스트를 만드는 값이다. 공간 O(n + k). 동전 종류는 보통 열 개 남짓이라 사실상 O(k).
    """
    used = []
    remaining = amount
    for coin in sorted(coins, reverse=True):    # 큰 동전부터 (입력 순서는 상관없다)
        count, remaining = divmod(remaining, coin)   # 이 동전으로 최대 몇 개 + 남은 금액
        used.extend([coin] * count)             # 집은 만큼 담는다 — 되돌아보지 않는다
    if remaining > 0:                           # 1원짜리까지 썼는데도 남았다 = 못 만듦
        return None
    return used


def min_coins_bruteforce(amount, coins):
    """진짜 최소 동전 개수를 재귀 완전탐색으로 구한다. 못 만들면 -1. 지수 시간.

    그리디가 최적인지 따지려면 '진짜 최적'을 알아야 한다. 여기선 영리한 수 없이 전부
    뒤진다 — 남은 금액에서 동전 하나를 뺀 모든 경우로 갈라져 내려가고, 그중 가장 적은
    개수를 고른다. E-1의 subset_sum과 같은 결이다(남은 금액이 음수면 그 가지를 접는다).

    시간은 지수 — 매 호출이 동전 종류 수만큼 갈라지고 깊이가 amount/최소동전까지 가니
    대략 O(len(coins)^(amount/min(coins)))다. amount=6·coins=[1,3,4]는 순식간이지만
    amount가 몇십만 넘어가도 눈에 띄게 느려지고, 백을 넘기면 사실상 끝나지 않는다.
    공간은 재귀 스택으로 O(amount/min(coins)).

    왜 이렇게 느린가? 같은 '남은 금액'을 몇 번이고 다시 계산하기 때문이다. remaining=3을
    1+1+1로 닿든 3으로 닿든 그 아래 탐색은 똑같은데, 매번 처음부터 다시 판다. 이 낭비를
    '한 번 푼 건 적어 두고 다시 쓴다'로 없애는 게 동적 계획법(E-4)이고, 그러면 지수가
    O(amount × len(coins))로 내려앉는다. 지금은 그 대비를 보려고 일부러 순수 재귀로 둔다.

    반환: 최소 동전 개수(int). 예) 6, [1,3,4] → 2 (3+3). amount가 0이면 0.
    못 만들면 -1 (E-2 maze_shortest가 못 닿는 길을 -1로 돌려준 것과 같은 약속).
    """
    def search(remaining):
        if remaining == 0:              # 종료 조건: 딱 맞췄다 — 더 쓸 동전이 없다
            return 0
        if remaining < 0:               # 넘어섰다 — 이 가지는 가망 없다(가지치기)
            return float("inf")
        fewest = float("inf")
        for coin in coins:              # 동전 하나를 쓰는 모든 경우로 갈라진다
            fewest = min(fewest, search(remaining - coin) + 1)
        return fewest

    result = search(amount)
    return -1 if result == float("inf") else result     # 어느 가지로도 못 맞췄다


def power(base, exp, trace=None):
    """base^exp를 분할정복으로 구한다 — 지수를 반씩 접는다. O(log exp) 시간·공간.

    base를 exp번 곱하면 O(exp)다. 하지만 2^10 = (2^5)² 이라는 걸 알면 절반만 구하고
    제곱하면 된다. 그 절반도 또 절반으로… 지수가 매번 반으로 접히니 밑바닥까지 log exp
    걸음이다. 지수가 홀수면 반으로 딱 안 나뉘니(exp = 2×(exp//2) + 1) base를 한 번 더
    곱해 채운다.

    핵심은 power(base, exp//2)를 '한 번만' 부르고 그 값을 제곱하는 것이다. half*half 대신
    power(...)*power(...)로 쓰면 같은 걸 두 번 계산해 호출이 2^(log exp) = exp개로 불어나
    O(log exp)가 도로 O(exp)가 된다 — 분할정복의 이득이 통째로 날아간다.

    시간 O(log exp): 호출마다 지수가 반으로 준다. 2^1000은 곱셈 천 번이 아니라 열한 번
    (1000→500→250→125→62→31→15→7→3→1→0)이면 끝난다. 공간 O(log exp): 재귀 스택 깊이.
    exp가 0이면 1, 1이면 base.

    trace에 리스트를 주면 호출마다 그때의 지수를 적어 준다(반씩 접히는 걸 눈으로 보는 용).
    계산 자체엔 영향이 없다. 실전에선 이걸 직접 짜지 않고 내장 pow(base, exp)나 base ** exp를
    쓴다 — 파이썬 내장이 이미 이 분할정복(제곱 반복법)으로 도니 빅오가 같고 C라 더 빠르다.
    직접 짜는 값어치는 '큰 수를 나눈 나머지'까지 함께 구하는 pow(base, exp, mod)의 원리와
    면접에서 O(log n)을 설명하는 데 있다.
    """
    if trace is not None:
        trace.append(exp)               # 지금 호출의 지수를 기록(반씩 접히는 흔적)
    if exp == 0:                        # 종료 조건: 무엇이든 0제곱은 1
        return 1
    half = power(base, exp // 2, trace)  # 절반만 구한다 — 반드시 한 번만 부른다
    if exp % 2 == 0:
        return half * half              # 짝수: (base^(exp/2))²
    return half * half * base           # 홀수: 반으로 안 나뉜 한 개를 더 곱해 채운다


if __name__ == "__main__":
    # uv run python algorithms/greedy_divide.py

    # ① 되는 그리디 — 회의실 배정. 정렬 기준이 전부다.
    meetings = [
        (1, 4), (3, 5), (0, 6), (5, 7), (3, 9),
        (5, 9), (6, 10), (8, 11), (8, 12), (2, 14), (12, 16),
    ]
    print("회의 11개 중 최대:", greedy_interval_scheduling(meetings))    # 4

    # 종료 정렬이면 2개((1,2)→(3,4)), 시작 정렬이면 (0,10)에 발목 잡혀 1개뿐.
    trap = [(0, 10), (1, 2), (3, 4)]
    print("정렬 기준 함정:  ", greedy_interval_scheduling(trap))         # 2

    # ② 안 되는 그리디 — 거스름돈. 동전 체계가 받쳐 줄 때만 최적이다.
    korean = [1, 5, 10, 50, 100, 500]
    print("1370원(한국):   ", change_making_greedy(1370, korean))
    print("  그리디 개수:", len(change_making_greedy(18, korean)),
          "/ 진짜 최소:", min_coins_bruteforce(18, korean))              # 5 / 5 — 같다

    weird = [1, 3, 4]
    print("6원([1,3,4]):   ", change_making_greedy(6, weird))            # [4, 1, 1]
    print("  그리디 개수:", len(change_making_greedy(6, weird)),
          "/ 진짜 최소:", min_coins_bruteforce(6, weird))                # 3 / 2 — 반례!
    print("5원([3]):       ", change_making_greedy(5, [3]),
          "/ 완전탐색:", min_coins_bruteforce(5, [3]))                   # None / -1

    # ③ 분할정복 — 빠른 거듭제곱. 반씩 접으니 호출이 로그로 준다.
    calls = []
    value = power(2, 1000, calls)
    print("2^1000 == 내장:  ", value == 2 ** 1000)                       # True
    print("  지수가 접힌 자취:", calls)         # [1000, 500, ..., 1, 0]
    print(f"  곱셈 1000번이 아니라 호출 {len(calls)}번으로 끝난다")       # 11번

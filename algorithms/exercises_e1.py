"""E-1 과제 풀이 — 재귀 거듭제곱·부분 수열 합 개수·올바른 괄호. (E-1)

[기초] power             : 종료 조건(지수 0)과 점화(base^exp = base × base^(exp-1))로 재귀
[응용] count_subset_sum  : '쓴다/안 쓴다'의 결과를 더해 올려 합이 target인 부분집합 개수를 센다
[심화] generate_parentheses : 두 가지 가지치기(여는 < n, 닫는 < 여는)로 올바른 괄호만 만든다
"""


def power(base, exp):
    """base의 exp제곱을 재귀로 구한다(exp는 0 이상 정수).

    Step 1 factorial과 같은 골격이다. 종료 조건은 '지수가 0이면 1'(어떤 수의 0제곱은 1),
    점화식은 base^exp = base × base^(exp-1)이다. 호출이 exp번 쌓이니 시간 O(exp), 공간도
    호출 스택 때문에 O(exp)다. 반복이나 ** 없이 재귀만으로 푼다.
    """
    if exp == 0:                    # 종료 조건: 어떤 수의 0제곱은 1
        return 1
    return base * power(base, exp - 1)


def count_subset_sum(nums, target):
    """nums의 부분집합 중 합이 정확히 target인 것의 개수를 백트래킹으로 센다.

    Step 6 subset_sum이 존재하면 True를 냈다면, 여기선 '몇 가지인가'를 센다. 각 원소를
    '쓴다/안 쓴다' 두 갈래로 내려가며, 끝(종료 조건)에 닿았을 때 남은 목표가 0이면 1을,
    아니면 0을 돌려주고, 두 갈래의 결과를 더해 올린다. nums에 음수가 없으면 remaining < 0
    가지치기를 넣을 수 있으나, 개수 세기의 골격을 그대로 보이기 위해 여기선 끝까지 센다.
    시간 최악 O(2ⁿ) — n이 20 근처까지가 '1초 1억' 안에 든다. 공간 O(n)(호출 스택).
    """
    n = len(nums)

    def backtrack(i, remaining):
        if i == n:                              # 종료 조건: 모든 원소를 결정했다
            return 1 if remaining == 0 else 0
        # 가지 1: nums[i]를 쓴다 + 가지 2: 안 쓴다 — 두 갈래의 개수를 더한다
        return backtrack(i + 1, remaining - nums[i]) + backtrack(i + 1, remaining)

    return backtrack(0, target)


def generate_parentheses(n):
    """여는/닫는 괄호 n개씩으로 만들 수 있는 올바른 괄호 문자열을 모두 반환한다.

    완전탐색이라면 2n자리에 괄호를 아무렇게나 늘어놓고(2^(2n)가지) 올바른지 검사하겠지만,
    대부분이 잘못된 괄호라 헛일이다. 두 가지 가지치기로 올바른 것만 만든다.
      ① 여는 괄호는 아직 n개 미만일 때만 더 넣는다 (opened < n)
      ② 닫는 괄호는 지금까지 넣은 여는 괄호보다 적을 때만 넣는다 (closed < opened)
    ②가 '닫는 괄호가 여는 괄호를 앞서는' 잘못된 가지를 원천 봉쇄한다. 올바른 괄호의
    개수는 카탈란 수라, n=3이면 5가지다. 시간·공간은 카탈란 수에 비례한다.
    """
    result = []

    def backtrack(current, opened, closed):
        if len(current) == 2 * n:       # 종료 조건: 2n자리를 다 채웠다
            result.append(current)
            return
        if opened < n:                  # 가지치기 ①: 여는 괄호 여유가 있으면
            backtrack(current + "(", opened + 1, closed)
        if closed < opened:             # 가지치기 ②: 닫을 짝이 남았으면
            backtrack(current + ")", opened, closed + 1)

    backtrack("", 0, 0)
    return result

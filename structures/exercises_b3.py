"""B-3 해시 테이블 과제 풀이.

세 과제(완주하지 못한 선수·두 배열의 공통 원소·애너그램 그룹)의 예시 풀이다.
각 함수의 빅오는 docstring에 적었고, 테스트가 입력→출력을 보증한다.
(교안·답안에는 이 테스트 코드를 인용하지 않는다.)
"""

from collections import Counter


def not_completed(participant, completion):
    """완주하지 못한 한 선수의 이름. 시간 O(n)·공간 O(n).

    Counter로 participant·completion의 이름별 횟수를 센 뒤 빼면, 완주 못 한
    선수만 양수로 남는다. 동명이인이 있어도 횟수로 구분되므로, 단순 set 차집합과
    달리 정확하다(set이면 같은 이름 둘 중 하나만 빠져도 '없음'으로 본다).
    """
    remaining = Counter(participant) - Counter(completion)
    return remaining.most_common(1)[0][0]


def common_elements(a, b):
    """두 배열에 공통으로 등장하는 원소들(중복 없이). 시간 O(n+m)·공간 O(n).

    한쪽을 set으로 만들면 'in' 조회가 평균 O(1)이라, 다른 쪽을 한 번 훑으며
    공통 원소를 모은다. 이중 for(O(n*m))를 O(n+m)으로 끌어내린다.
    """
    seen = set(a)
    return {x for x in b if x in seen}


def group_anagrams(words):
    """서로 애너그램인 단어끼리 묶는다. 시간 O(n*k log k)·공간 O(n*k).

    각 단어를 정렬한 문자열을 키로 삼아 dict에 모은다. 애너그램은 정렬하면
    같은 문자열이 되므로 같은 키로 한 그룹에 쌓인다. n=단어 수, k=단어 최대 길이.
    """
    groups = {}
    for word in words:
        key = "".join(sorted(word))     # 정렬한 문자열이 애너그램들의 공통 키
        groups.setdefault(key, []).append(word)
    return list(groups.values())

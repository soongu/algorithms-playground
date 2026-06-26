"""문자열 처리 — 뒤집기·파싱·아스키 코드. (A-2)

파이썬 문자열은 불변(immutable)이라, 뒤집거나 바꾸면 늘 '새' 문자열이 생긴다.
그래서 문자열 한 번 훑기는 O(n)이고, 한 글자씩 += 로 이어 붙이면 매번 새
문자열을 복사해 O(n^2)이 된다(그래서 join을 쓴다). 문자를 숫자로 보는 통로가
ord/chr이고, 알파벳 26칸 카운팅 배열은 그 응용이다.
"""


def reverse(s):
    """문자열을 뒤집는다. 슬라이싱 한 번. 시간 O(n) · 공간 O(n)."""
    return s[::-1]


def is_palindrome(s):
    """앞뒤가 같은 회문(palindrome)인지. 뒤집어 비교하니 O(n)."""
    return s == s[::-1]


def parse_ints(line):
    """'10 20 30' 같은 한 줄을 정수 리스트로 바꾼다.

    split()으로 공백 기준으로 자르고 각 토큰을 int로. 시간 O(n).
    예: parse_ints("10 20 30") -> [10, 20, 30]
    """
    return [int(token) for token in line.split()]


def caesar(s, shift):
    """소문자를 shift칸 뒤로 미는 시저 암호. 문자를 숫자로 바꿔 계산한다.

    'a'(아스키 97)을 0으로 당겨, shift를 더하고 26으로 나눈 나머지를 다시
    'a'부터 매긴다. 소문자가 아닌 글자는 그대로 둔다. 시간 O(n).
    예: caesar("abc", 2) -> "cde",  caesar("xyz", 3) -> "abc"
    """
    result = []
    for ch in s:
        if "a" <= ch <= "z":
            shifted = (ord(ch) - ord("a") + shift) % 26
            result.append(chr(shifted + ord("a")))
        else:
            result.append(ch)
    return "".join(result)


def char_count(s):
    """소문자 a~z의 빈도를 26칸 배열로 센다. 인덱스 = ord(ch) - ord('a').

    글자 종류가 26개로 고정이라 공간은 입력과 무관한 O(1)(항상 26칸).
    시간 O(n). (키가 알파벳이 아니라 임의의 값이면 B에서 배울 해시로 넘어간다.)
    예: char_count("banana")[ord('a') - ord('a')] -> 3  ('a'가 3개)
    """
    counts = [0] * 26
    for ch in s:
        if "a" <= ch <= "z":
            counts[ord(ch) - ord("a")] += 1
    return counts


if __name__ == "__main__":
    print("reverse('hello'):", reverse("hello"))
    print("is_palindrome('level'):", is_palindrome("level"))
    print("parse_ints('3 1 4 1 5'):", parse_ints("3 1 4 1 5"))
    print("caesar('abcxyz', 3):", caesar("abcxyz", 3))
    counts = char_count("banana")
    print("banana의 a/b/n 개수:",
          counts[ord("a") - ord("a")],
          counts[ord("b") - ord("a")],
          counts[ord("n") - ord("a")])

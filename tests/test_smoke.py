"""저장소 스캐폴딩이 살아 있는지 확인하는 스모크 테스트.

각 모듈(A-2~F-2)에서 structures/·algorithms/·patterns/ 의 구현을 검증하는
실제 pytest 가 추가된다. 이 파일은 pytest 러너 자체가 도는지만 확인한다.
"""


def test_pytest_runner_is_alive():
    assert 1 + 1 == 2

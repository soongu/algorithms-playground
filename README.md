# algorithms-playground

자료구조·알고리즘 강의(`data-structures-algorithms`)의 학습용 저장소.
각 자료구조를 **직접 구현**해 원리를 보고, 알고리즘을 짜고, 코딩테스트 유형별 풀이 템플릿을 모은다.
특정 프로젝트(인스타 클론 등)를 관통하지 않는 **독립형** 저장소다.

## 환경

- Python 3.14 (`.python-version` 고정)
- uv 0.11.x — `uv run` / `uv add`
- pytest 9.x — 구현 검증

## 디렉터리

```
algorithms-playground/
├── complexity/   # A-1: 복잡도 측정·성장 비교 데모
├── structures/   # B·C: 자료구조 직접 구현 (스택·큐·연결리스트·해시·트리·힙·그래프)
├── algorithms/   # D·E·F: 정렬·탐색·DFS/BFS·DP·그래프 알고리즘
├── patterns/     # 코테 실전: 격자 시뮬레이션·슬라이딩 윈도우·빠른 입출력 템플릿
└── tests/        # pytest — 구현 검증
```

## 실행

```bash
# 복잡도 성장 데모 실행 (A-1)
uv run python complexity/growth_demo.py

# 구현 검증
uv run pytest
```

## 두 트랙

각 자료구조를 `structures/`에서 **한 번은 직접 구현**해 원리(와 빅오가 왜 그렇게 나오는지)를 보고,
실전 풀이에서는 `heapq`·`bisect`·`deque` 같은 **내장 라이브러리를 전략적으로** 쓴다.

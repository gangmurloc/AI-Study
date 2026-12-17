# Mission 0-1 · 스칼라 autograd

스칼라 자동미분 엔진(Value 클래스)을 만들고 손계산·수치미분·backward 세 값을 맞춥니다.

## 조각

1. Value 뼈대: data, `_prev`, `_op`, `__repr__`, `__add__`, `__mul__`
2. grad와 `_backward` (코드 보기 전에 add, mul의 `_backward`를 직접 써 보기)
3. `backward()`: 위상 정렬 후 역순 호출, 출력 grad = 1
4. 연산 확장: tanh, exp, pow, 뺄셈, 나눗셈, `__radd__`, `__rmul__`
5. 검증 스크립트: 중앙차분(h = 1e-6, float64)과 비교

## 통과 조건

- [ ] 손계산, 수치미분, backward 세 값이 모든 leaf에서 상대오차 1e-6 이내
- [ ] 망가뜨리기 5개(`+=`→`=` 두 가지, 위상 정렬 제거, 출력 grad 초기화 삭제, backward 두 번) 중 4개 이상 증상 사전 예측 적중
- [ ] 백지: 한 노드가 여러 곳에 쓰이면 grad가 왜 더해지는지 다변수 연쇄법칙으로 설명

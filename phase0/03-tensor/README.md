# Mission 0-3 · 텐서 확장 (NumPy)

NumPy로 Linear, ReLU, softmax, cross-entropy의 forward와 backward를 만들고 torch.autograd로 검증합니다.

## 조각

1. Linear forward/backward (dW, dX, db shape 예측)
2. ReLU forward/backward
3. softmax(최댓값 빼기) + cross-entropy forward
4. softmax + cross-entropy backward
5. gradient check: torch(float64)와 최대 절대 차이
6. 784 → 128 → 10 MLP로 MNIST 학습

## 통과 조건

- [ ] 모든 파라미터 grad가 torch.autograd와 1e-6 이내 (float64)
- [ ] 백지 유도: dL/dW = Xᵀ dL/dY, softmax+CE gradient = (p − y)/B
- [ ] MNIST 테스트 정확도 97% 이상

## 예측 로그

| 날짜 | 조각 | 예측 | 실제 | 적중 | 틀린 이유 |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## 망가뜨리기 로그

| 날짜 | 바꾼 줄 | 예측한 증상 | 실제 증상 |
| --- | --- | --- | --- |
| | | | |

## 정리 (3~5줄)

-

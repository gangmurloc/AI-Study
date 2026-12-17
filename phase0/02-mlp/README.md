# Mission 0-2 · MLP 학습

0-1의 Value 위에 MLP를 올려 moons 데이터를 분류합니다. 이 미션부터 wandb에 기록합니다.

## 조각

1. Neuron, Layer, MLP 클래스와 parameters() (MLP(2, [16, 16, 1]) 파라미터 수 예측)
2. make_moons(n_samples=100, noise=0.1), 라벨 −1/+1
3. hinge loss + L2 정규화, 정확도
4. 학습 루프 100스텝: forward → zero_grad → backward → 업데이트
5. decision boundary 플롯

## 통과 조건

- [ ] decision boundary의 꺾인 모양을 ReLU 유닛과 연결해 설명
- [ ] 실험 5개(zero_grad 제거, 학습률, 은닉 폭, 활성화 제거, 노이즈) 중 4개 이상 사전 예측 적중
- [ ] zero_grad를 빼면 생기는 일을 0-1의 += 와 연결해 설명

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

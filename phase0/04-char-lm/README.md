# Mission 0-4 · 문자 단위 언어모델

names.txt로 bigram 카운트 → 신경망 bigram → MLP 언어모델까지 만듭니다. 여기부터 PyTorch autograd를 씁니다.

## 조각

1. bigram 카운트 27×27, 정규화, 샘플링
2. 평균 NLL 평가, smoothing
3. 신경망 bigram: one-hot × W → softmax (첫 loss 예측)
4. 카운트 모델과 loss가 같아지는 이유, L2 ↔ smoothing
5. MLP 언어모델: 문맥 3, 임베딩 10, 은닉 200 tanh, train/dev/test 80/10/10
6. 미니배치, 학습률 탐색과 감쇠, 2차원 임베딩 시각화
7. 이름 20개 샘플링

## 통과 조건

- [ ] 신경망 bigram의 첫 loss를 실행 전에 수식으로 예측 (3.30 ± 0.05)
- [ ] MLP 언어모델 dev loss 2.2 미만
- [ ] 라벨 누수 버그의 증상과 원인 설명

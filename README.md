# AI-Study

대학원(2027-03 입학) 전 AI 공부 기록입니다. 기간이 아니라 **통과 조건**을 채우면 다음 미션으로 넘어갑니다.
Phase 1 이후 구성은 확정이 아니며, 진행하면서 바뀔 수 있습니다.

## 진행 표

| Phase | 미션 | 상태 | 통과일 | 예측 적중률 | 배운 점 한 줄 |
| --- | --- | --- | --- | --- | --- |
| 0 | [0-1 스칼라 autograd](phase0/01-autograd) | 진행 중 | | | |
| 0 | [0-2 MLP 학습](phase0/02-mlp) | 대기 | | | |
| 0 | [0-3 텐서 확장 (NumPy)](phase0/03-tensor) | 대기 | | | |
| 0 | [0-4 문자 단위 언어모델](phase0/04-char-lm) | 대기 | | | |
| 0 | [0-5 학습 진단](phase0/05-diagnostics) | 대기 | | | |
| 0 | [졸업 시험](phase0/graduation) | 대기 | | | |
| 1 | Transformer와 사전학습 (GPT 구현, GPT-2 124M 재현) | 예정 | | | |
| 2 | 사후학습 (SFT, LoRA, DPO, GRPO + 평가 하네스) | 예정 | | | |
| 3 | 해석과 분석 (probing, activation, scaling) | 예정 | | | |
| 4 | 논문 재현 2편 (AI 1, 임상 텍스트 1) + ablation | 예정 | | | |
| 5 | 미니 연구 (헬스케어 데이터, 4쪽 초안 + 공개 코드) | 예정 | | | |

## 공부 방식

- 구현은 AI가 30~50줄씩 생성하고, 나는 **예측 → 실행 비교 → 망가뜨리기 → 3~5줄 정리**를 합니다.
- 핵심 코드(forward, loss, 데이터와 라벨, 평가)는 한 줄씩 이해하고, 보일러플레이트는 역할만 파악합니다.
- 핵심 수식(backprop, attention, DPO, policy gradient)은 AI 없이 백지에 유도합니다.
- 통과 조건은 "AI 코드의 버그를 찾았다", "결과를 예측하고 맞혔다"입니다.
- 실험은 wandb에 기록하고, 실패한 시도도 남깁니다.

## 폴더 구조

```
phase0/
  01-autograd/      Value 클래스, 수치미분 검증
  02-mlp/           moons 분류, decision boundary
  03-tensor/        NumPy matmul/softmax/CE forward·backward
  04-char-lm/       bigram → 신경망 bigram → MLP 언어모델
  05-diagnostics/   activation·gradient 히스토그램, BatchNorm, 초기화
  graduation/       졸업 시험 기록
```

각 미션 폴더의 `README.md`에 미션 목표, 통과 조건, 예측 로그, 망가뜨리기 로그, 정리를 적습니다.

## 환경

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

코드는 VS Code에서 `.py` 파일로 진행합니다. 핵심 구현(예: Value 클래스)은 셀 없는 `.py`에 두고,
예측·실험은 `# %%` 셀로 나눈 `.py`에서 한 칸씩 실행합니다(Python, Jupyter 확장 필요).
망가뜨리기 실험 전에는 인터랙티브 창 커널을 재시작해서 숨은 상태가 없게 합니다.

Phase 0은 맥북 CPU로 충분하고, GPU 서버(A5000 x2)는 Phase 1부터 씁니다.

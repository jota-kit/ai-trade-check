# ai-trade-check — "AI로 벌었다" 숫자 검증기

"AI 트레이딩으로 10시간 만에 +110%", "18승 0패". 이런 숫자를 믿기 전에 11칸 점검표와 계산기 하나로 다시 따져 봅니다.
검증만 합니다. 종목·거래소를 추천하지 않고, 수익을 약속하지 않습니다.

Before you believe "+110% in 10 hours with an AI trading bot", run it through an 11-point checklist and a net-profit recalculator. Verification only; no picks, no promises.

## 설치 / Install

Claude Code에서:
```
/plugin marketplace add jota-kit/ai-trade-check
/plugin install ai-trade-check@jota-trade-check
```
그다음 쇼츠 제목·설명란·고정 댓글을 붙여 넣고 "이거 검증해 줘"라고 말하면 `claim-check` 스킬이 점검표를 채우고 숫자를 다시 계산합니다.

Claude Code 없이(파이썬 표준 라이브러리만):
```
python scripts/netpnl.py --claim 110 --trades 18 --wins 18 --leverage 20 --roundtrip-cost 0.12 --days 1
```
```
- 거래 비용: 약 43.2%p (왕복 0.12% x 18번 x 배율 20)
- 배율 20배: 가격이 반대로 약 4.5%만 가도 증거금 전액 손실(청산)
- 배율 없이 같은 매매였다면 대략 +5.5%
- 동전 던지기로 18번 중 18번 이상 이길 확률: 약 262,144분의 1
  낮다 → (1) 실제 실력 (2) 진 거래를 닫지 않고 버팀 (3) 잘된 구간만 골라 보여 줌, 셋 중 무엇인지는 전체 거래 기록 없이 구분할 수 없음
```

점검표만 보려면 [CHECKLIST.md](CHECKLIST.md).

## 직접 검증까지 / Verify it yourself: AI Trading Lab

남의 숫자가 아니라 **내 전략·내 AI 신호**를 검증하고 싶다면 유료판 **AI Trading Lab**:
- 내일 가격을 엿보면 멈추는 선견 차단 백테스트
- 수수료·스프레드·슬리피지·매도세·AI 사용료를 뺀 순수익, 그냥 들고 있기와 비교, 앞·뒤 절반 비교
- AI 모델 학습 시점 이전 구간 경고
- 진 거래까지 남고 고치면 티 나는 모의투자 공개 원장
- TradingAgents(다중 에이전트) 판단을 신호로 받아 검증하는 연결 스크립트와 설치 안내
- 모의 계산 전용, 주문 코드 없음

[AI Trading Lab — $19](PAID_LINK)

Look-ahead-safe backtests, net profit after every cost, buy-and-hold comparison, training-cutoff warnings, a tamper-evident public paper ledger and a TradingAgents adapter. Paper only.

투자 자문이 아닙니다. Not investment advice.

## 라이선스 / License

MIT

# ai-trade-check — "AI로 벌었다" 숫자 검증기

"AI 트레이딩으로 10시간 만에 +110%", "18승 0패". 이런 숫자를 믿기 전에 11칸 점검표와 계산기 하나로 다시 따져 봅니다.
검증만 합니다. 종목·거래소를 추천하지 않고, 수익을 약속하지 않습니다.

> 내 전략이나 AI 신호를 직접 검증하는 확장판 **AI Trading Lab** (29,000원, 모의 계산 전용·주문 코드 없음·투자 권유 아님): https://www.postype.com/@jota-kit/post/23805170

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

점검표만 보려면 [CHECKLIST.md](CHECKLIST.md). 이 도구를 만든 이유: ["AI 증권사" 쇼츠들을 검증해 봤다](docs/AI증권사_쇼츠_검증.md).

## 직접 검증까지 / Verify it yourself

내 전략·내 AI 신호를 미래 엿보기 차단 백테스트, 비용을 뺀 순수익, 고칠 수 없는 모의투자 원장으로 검증하는 확장판 **AI Trading Lab** (29,000원): https://www.postype.com/@jota-kit/post/23805170 — 모의 계산 전용이고 주문 코드는 없습니다.

Extended kit (look-ahead-safe backtests, net profit after every cost, a tamper-evident paper ledger, TradingAgents adapter; paper only): https://www.postype.com/@jota-kit/post/23805170 (KRW 29,000).

투자 자문이 아닙니다. Not investment advice.

## 라이선스 / License

MIT

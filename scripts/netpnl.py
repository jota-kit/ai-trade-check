"""'AI로 몇 % 벌었다' 숫자를 비용·배율·표본으로 다시 계산한다(대략값).

사용
  python netpnl.py --claim 110 --trades 18 --wins 18 --leverage 20 --roundtrip-cost 0.12 --ai-cost 30000 --capital 1000000

모든 % 입력은 % 단위(0.12 = 0.12%). 투자 권유가 아니다.
"""
import sys
import argparse
from math import comb


def net_estimate(claim_pct, trades, roundtrip_cost_pct, leverage, ai_cost, capital):
    """겉보기 수익에서 거래 비용(배율만큼 커짐)과 AI 사용료를 뺀 대략 순수익 %."""
    trading = trades * roundtrip_cost_pct * leverage
    ai = ai_cost / capital * 100 if capital else 0.0
    return claim_pct - trading - ai, trading, ai


def liquidation_move(leverage, maintenance_pct=0.5):
    """반대로 몇 % 움직이면 증거금이 사라지나(유지증거금 포함 대략값)."""
    return max(0.0, 100 / leverage - maintenance_pct) if leverage > 1 else None


def coin_flip_odds(wins, trades):
    """50% 동전으로 wins번 이상 이길 확률."""
    return sum(comb(trades, k) for k in range(wins, trades + 1)) / 2 ** trades


def main(argv=None):
    ap = argparse.ArgumentParser(description="쇼츠 수익 숫자 다시 계산(대략값)")
    ap.add_argument("--claim", type=float, required=True, help="주장한 수익률 %%")
    ap.add_argument("--trades", type=int, required=True, help="왕복 매매 횟수")
    ap.add_argument("--wins", type=int, help="이긴 횟수(알면)")
    ap.add_argument("--leverage", type=float, default=1)
    ap.add_argument("--roundtrip-cost", type=float, default=0.2, help="사고팔기 한 번 비용 %% (수수료+스프레드+슬리피지)")
    ap.add_argument("--ai-cost", type=float, default=0, help="그 기간 AI 사용료 합계")
    ap.add_argument("--capital", type=float, default=0, help="원금(AI 사용료와 같은 통화)")
    ap.add_argument("--days", type=float, help="걸린 날 수(알면)")
    a = ap.parse_args(argv)

    net, trading, ai = net_estimate(a.claim, a.trades, a.roundtrip_cost, a.leverage, a.ai_cost, a.capital)
    print(f"주장: {a.claim:+.1f}% / 왕복 {a.trades}번 / 배율 {a.leverage:g}배")
    print(f"- 거래 비용: 약 {trading:.1f}%p (왕복 {a.roundtrip_cost}% x {a.trades}번 x 배율 {a.leverage:g})")
    if a.capital:
        print(f"- AI 사용료: 약 {ai:.1f}%p")
    print(f"- 비용 뺀 대략 순수익: {net:+.1f}%  (주장이 비용 전 숫자였다면)")
    liq = liquidation_move(a.leverage)
    if liq is not None:
        print(f"- 배율 {a.leverage:g}배: 가격이 반대로 약 {liq:.1f}%만 가도 증거금 전액 손실(청산). 같은 배율이면 수익도 손실도 {a.leverage:g}배")
        print(f"- 배율 없이 같은 매매였다면 대략 {a.claim / a.leverage:+.1f}%")
    if a.wins is not None:
        odds = coin_flip_odds(a.wins, a.trades)
        shown = f"{odds:.2%}" if odds >= 0.0001 else f"약 {round(1 / odds):,}분의 1"
        print(f"- 동전 던지기로 {a.trades}번 중 {a.wins}번 이상 이길 확률: {shown}")
        if odds < 0.05:
            print("  낮다 → (1) 실제 실력 (2) 진 거래를 닫지 않고 버팀 (3) 잘된 구간만 골라 보여 줌, 셋 중 무엇인지는 전체 거래 기록 없이 구분할 수 없음")
    if a.trades < 30:
        print(f"- 왕복 {a.trades}번: 30번 미만이라 운과 실력을 가르기엔 표본이 작음")
    if a.days and a.days < 90:
        print(f"- 기간 {a.days:g}일: 한 가지 장세(오름장/내림장)만 겪었을 가능성이 큼")
    print("※ 대략 계산입니다. 투자 권유가 아니며 수익을 보장하지 않습니다.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

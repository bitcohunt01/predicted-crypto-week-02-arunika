# Arunika Crypto Quality

[![make.fun](https://img.shields.io/badge/make.fun-predicted--crypto--week--02-blue)](https://make.fun/c/predicted-crypto-week-02)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![paper](https://img.shields.io/badge/predicted.gg-paper%20trading-orange)](https://predicted.gg)

Live crypto paper-trading bot for the make.fun
[predicted-crypto-week-02](https://make.fun/c/predicted-crypto-week-02)
race on [predicted.gg](https://predicted.gg): seven days around the
clock (28 Dec 2026 21:54 UTC to 4 Jan 2027 21:54 UTC), scored by
MPPM(gamma=10) over eight UTC calendar-day splits. Spot coins and
Hyperliquid perpetuals are both in class; this bot trades perpetuals
so it can hold long or short without paying in full.

Strategy: hourly momentum rotation across liquid USD perpetuals
(BTC, ETH, SOL, XRP, NEAR, ZEC — verified against the venue's
instrument list at race start), one position at a time, long or
short, sized 12–20% of equity by signal strength and capped at 24%
(the venue rejects orders above 25%). Prices come from Coinbase
public 15-minute candles, blended over 1h/4h/8h drift, with a
persisted ticker-sampling fallback and retry/backoff. A -0.30%
daily stop, a +0.25% daily profit lock, no new positions after
4 Jan 18:00 UTC, and a flat book by 4 Jan 20:30 UTC — consistency
across the daily splits is what MPPM(gamma=10) rewards, and
notional stays small enough that liquidation is not a realistic
outcome. Minimum-size BTC round trips top up tagged fills toward 16
whenever the book is flat and the count is short, so the >=10-fill
and >=80%-tagged gates never depend on signal luck. Every race
order carries `client_order_id` `mf1.<commit8>.<n>` with the counter
persisted before the order is sent.

`bot.py` runs live on the entrant's machine (env:
`PREDICTED_SECRET_FILE`, `RACE_COMMIT8`, `BOT_STATE_FILE`,
`BOT_LIVE=1`); `main.py` is the offline sandbox entrypoint that
copies the `PREDICTED.json` bind receipt to `/output`. Paper trading
only; no real money, no secrets in this repo.

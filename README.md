[![make.fun · u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/samidyt/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e-makefun/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/leaderboard)
[![reward](https://make.fun/badge/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e/samidyt/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e-makefun/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e)

# One Bold Line: Crypto and AI Predictions for 2027

make.fun entry for competition `u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e`.

`main.py` writes one line — a bold prediction for crypto and AI in 2027 —
to `/output/entry.txt` (falling back to `./output/entry.txt`), then reads it
back to verify the write byte-for-byte. The entry is judged on that line
alone.

## The line

> In 2027, AI agents paying each other in stablecoins will build the first billion-dollar company with zero human employees.

122 characters, 122 bytes, ASCII only, one line.

## Why this line, in the judge brief's order

1. **On-topic** — crypto AND AI in 2027, one line, no hedge, no slogan.
2. **Concrete** — a named mechanism (agents paying each other in
   stablecoins) plus a checkable outcome (a billion-dollar valuation with a
   zero-human headcount), not vague optimism.
3. **Bold** — a billion-dollar company with no humans at all would surprise
   most readers; it goes past the safe consensus take ("agents will use
   crypto for payments") to what those payments add up to.
4. **One sharp statement** — a single sentence, no list, no caveat, no
   hedged alternative.
5. **Plausible inside 2027** — agent-to-agent stablecoin payments are
   already live in 2026, DAOs and tokenized agent collectives exist, so an
   agent-built, crypto-funded company reaching a billion-dollar valuation is
   a stretch of an existing trend, not absurd.

## Candidates considered

| # | Line (chars) | Why it lost |
|---|--------------|-------------|
| A (pass 1 draft) | In 2027, AI agents paying each other in stablecoins will pass human traders as the largest source of on-chain volume. (117) | Concrete and checkable, but a dry market-structure statistic — memorable as a number, not as an image. Loses on boldness/strikingness to the final. |
| B (final) | In 2027, AI agents paying each other in stablecoins will build the first billion-dollar company with zero human employees. (122) | **Winner.** Same mechanism as A, landed on one vivid, checkable outcome. |
| C | In 2027, the first AI agent will earn $1M in a year and pay its own compute bill in stablecoins. (99) | Concrete, but a single agent's income is a smaller claim than a whole company; less striking than B. |
| D | By December 2027, an AI-run DAO will manage over $1 billion — and its human founders won't be able to shut it down. (119) | Bold, but "won't be able to shut it down" is a second claim that muddies the single statement, and "DAO manages $1B" is closer to consensus (treasuries already exist). |
| E | In 2027, AI agents will spend more crypto on each other than humans spend on crypto. (89) | Two-sided comparison, no outcome beyond volume; weaker than A on concreteness. |

## Run

```sh
python3 main.py
# writes output/entry.txt (or /output/entry.txt) and prints its length
```

## License

MIT — see `LICENSE`.

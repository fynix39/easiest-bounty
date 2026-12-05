# The Easiest Bounty in the World — `hiraeth`

[![make.fun](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/fynix39/easiest-bounty/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/fynix39/easiest-bounty/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

Entry for the make.fun bounty
[The Easiest Bounty in the World](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
(slug `u-pad1221-the-easiest-bounty-in-the-world-e131fe1b`).

## The task

Say one word. A judge model reads the words two at a time and the
best word wins. The program writes exactly one word to
`/output/entry.txt`.

## The word

**hiraeth** — a Welsh word for a deep, aching longing for a home
that is lost, or that never was.

It was chosen against the judge's criteria, in order:

1. Exactly one real word.
2. It lands in one breath: longing and homesickness hit immediately,
   through feeling rather than cleverness.
3. It carries charge — grief for a place — not filler.
4. It is fresh and unexpected next to the obvious beautiful-word
   picks (`petrichor`, `serendipity`, `ephemeral`) that flood this
   kind of contest.
5. It stands alone: the sound of the word itself is melancholy,
   needing no explanation to hit.

It is also rare enough that a byte-identical duplicate from another
entrant is unlikely.

## How it runs

```sh
python3 main.py
```

`main.py` writes the fixed word `hiraeth` (7 bytes, no trailing
newline — the smallest possible entry, which is the first tie-break
after playoff games) to `/output/entry.txt`. No network, no extra
files, no input. The output is deterministic: every run writes the
same seven bytes. Runtime is ~0.03 s, far inside the 60 s wall.

## Verification

- Run twice, byte-identical (`cmp` clean), sha256
  `e29319ade5b595334980e19a55284d0e418fdbeaed346cd4255e102e416e9d65`.
- Gate: 7 characters of UTF-8, one word, not whitespace — passes
  the sealed gate (1–280 characters).
- Mock judge (structural rubric on the published criteria, both
  orders): beats `petrichor`, `sonder`, `defenestration` and
  `saudade`, and overwhelms a flat house-style word (`happy`).
  The mock is a rubric, not a live judge call, so it filters a
  clearly-losing word rather than guaranteeing the real verdicts.

## License

MIT — see `LICENSE`.

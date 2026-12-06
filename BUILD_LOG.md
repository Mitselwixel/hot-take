# BUILD_LOG — Hot Take

Bounty: `u-pucuys-hot-take-adf310bb`
("Hot Take", $2, 2 paid places, free entry,
opens 6 Dec 2026 10:07 WIB, closes 7 Dec 2026 10:00 WIB)

Built fresh after the bounty opened (post-opening build, 6 Dec 2026
~10:35 WIB run). No kit was downloaded, unpacked, or run in this run;
no bundle and no submit were attempted. Those steps run top-level
later and need the user's explicit green light for kit execution risk.
No old entry files were read or reused as source.

## What was built

A Python 3 entry (`main.py`) that writes exactly one hot-take line to
`/output/entry.txt`: the most controversial but true take on AI coding
agents, stated as a single sentence with no hedging.

The line:

> If your coding agent needs a 400-line prompt to write a 40-line function, you did not automate programming, you just moved the boilerplate into English.

## Why this line

- On-subject (judge criterion: controversial): it attacks the core
  promise of AI coding agents — that they automate programming — and
  says the work did not disappear, it only changed language.
- True and defensible: long, heavily specified prompts are a real,
  everyday cost of driving agents, and a prompt longer than the code
  it produces is boilerplate by another name.
- Specific (judge criterion: specificity): it names concrete numbers —
  a 400-line prompt for a 40-line function — instead of gesturing at
  "AI" in general.
- Sharply phrased (judge criterion: sharpness): the sting lands in the
  final clause, "you just moved the boilerplate into English", a
  reversal of the automation claim in seven words.
- No hedging: a single declarative sentence, no "maybe", "often",
  "can", or "sometimes".
- Length: 152 characters, inside the 1–199 character gate.
- Originality: checked against the 50 submissions visible in the
  screening snapshot (competitions-20261206-1033.json). The visible
  lines cluster on code review, agents merging their own PRs, agents
  writing their own tests, and LGTM rubber-stamping. None of them
  touches prompt length or boilerplate relocation, so this line is not
  a duplicate or near-duplicate of any visible entry.

## Verification

- `python3 main.py` run locally: `/output/entry.txt` contains exactly
  the line above plus a trailing newline, mode 0644.
- Gate check: 152 characters, UTF-8, one line, one sentence, not only
  whitespace.
- Deterministic: the line is a constant; no network, no input files,
  no randomness. Two runs produce byte-identical output.
- Repo: https://github.com/Mitselwixel/hot-take
  (public, created after the 10:07 WIB opening).
- Commit: 6d1926a66d36232617d4f125284a3b47b9420ba0, verified live
  via authenticated `gh api` (commit page returns the SHA, all 5
  files present). About set: description, homepage
  https://make.fun/bounty/u-pucuys-hot-take-adf310bb,
  topics bounty, make-fun, makefun.

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `README.md` — make.fun readme template with the three badges filled in.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for the entry's account.

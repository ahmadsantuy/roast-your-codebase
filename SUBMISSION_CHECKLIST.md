# Submission checklist — Roast Your Codebase v2

## Entry
- Line: "A function called validateUser has approved 10,000 logins, including an empty string, a picture of a cat, and the word 'admin'."
- Length: 127 characters (verified programmatically), one sentence, inside the 1–180 gate.
- The line was specified in the build brief; it was not picked from a tournament in this session.

## Judge-brief fit
- Specific mess: a validator function, `validateUser`, approving logins it should reject.
- Exact detail: 10,000 logins; three absurd approvals (an empty string, a picture of a cat, the word 'admin').
- Real flaw, not a vague insult: the validator's approve-everything behavior.
- One sentence, no filler; clean phrasing, controlled punctuation.

## Files
- main.py — writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt, byte-length gate check, chmod 0644.
- README.md — three make.fun badges plus a link to make.fun, included from the start.
- LICENSE — MIT.

## Tests
- Grader-style run from /tmp with MAKEFUN_OUTPUT_DIR set: exit 0.
- Two runs byte-identical; no entry.txt leaked into the working directory.
- entry.txt: 127 characters + newline (128 bytes).

## Submission
- Repo: https://github.com/ahmadsantuy/roast-your-codebase
- Bounty: https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2
- Referral: wsp2r65s

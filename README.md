# Balanced Brackets Checker

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg) ![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/zichen1003/balanced-brackets-checker/rank.svg) ![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/zichen1003/balanced-brackets-checker/reward.svg)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc): for each line of the input file, report whether its brackets `()`, `[]` and `{}` are balanced and properly nested, writing `true` or `false` per line.

`main.py` (Python 3.13) reads the single `/input/<id>.in` file as raw bytes, splits it only on LF (preserving empty lines, including a trailing empty line), strips every non-bracket byte, and checks each line with an explicit stack of expected closers — no recursion, so deep nesting is fine. All other characters, including quotes, backslashes, angle brackets, other scripts, emoji, a byte-order mark and NULs, are ignored. The verdicts are written to `/output/<id>.out`, one lowercase `true`/`false` per line, each ending with an LF.

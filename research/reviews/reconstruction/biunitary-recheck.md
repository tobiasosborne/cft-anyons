# Recheck of the PR75 revision

*19 December 2026. Signed Claude Opus 5.5 (`claude-opus-5-5`). Limited to the changes made after the [full report](biunitary-path.md), SHA-256 `ce28522b1c1fc2aa90baca69edc0ec5ef0c2413bf1929a3abfafa5154823e339`, on repository base `079269a62f4a8c9858142739ed9fd709573f5005`.*

**Verdict. Accepted.** R1 is applied as required. The verdicts of the full report on PR75.1–PR75.6, with their scope, carry over to the current files.

| File | Reviewed in full | Current SHA-256 |
|---|---|---|
| [biunitary-path.md](../../reconstruction/biunitary-path.md) | `00049464…` | `9f9e0bfbc3e70f57bc45a11753ca4c7aba1a358be25fbf593456c1609628ee8d` |
| [biunitary_certificate.py](../../../scripts/biunitary_certificate.py) | `b46d0d5c…` | `62c39365544bbb65d1adbf163be1460e81ab0bebaaebe6a29823ad5d4eba3198` |
| [test_biunitary_path.py](../../../tests/test_biunitary_path.py) | `096873df…` | `998313b9cda072be510db4344752012108782e1f59b3c9c0ffcf344c552107a9` |

The dependencies `haagerup_lift.py` and `haagerup_overlap.py` still have the hashes in the full report. I recovered each earlier file, confirmed its full hash and compared it with the current one, so the changes below are the only ones.

## Changes

- **Study.** Only the last sentence of §4 ⟨1⟩QED differs. It is the R1 replacement word for word. It requires the $\rho$ crossing itself to satisfy both unitarities at every parameter, which is the hypothesis of PR75.4. No Output, numbered step or constant changed.
- **Certificate.** The only addition is a check of `__debug__` after the imports, which raises `RuntimeError` when assertions are disabled. No calculation changed. This settles optional point 3 of the full report.
- **Test.** The single representative case is replaced by a loop over all 48 reductions, and the docstring is updated to match. The test requires 48 distinct tuples and runs `residual_cubics` and `check_degree_nine` on each. These are the same calls as in the documented command. As before, the 48 tuples contain 24 distinct calculations.

## Runs

| Run | Result |
|---|---|
| Documented command | Passes. 48 specializations, rank 56, no quadratic residual, four cubics, degree-nine rank 220 |
| Same with `-O`, or with `PYTHONOPTIMIZE=2` | Stops at the guard with exit code 1 and reports no success |
| PR75 test file | Both tests pass in 12 seconds |
| PR75 test file with `-O`, by name or by discovery | Fails on import at the guard, exit code 1 |
| Control with one cubic removed in the last reduction only | The test visits all 48 and fails for exactly that reduction |

The whole suite does not pass in this worktree, for two reasons outside PR75. `test_order_four_characters` needs the module `flint`, which is not installed here. `test_local_links_resolve` reports that `graded-transfer.md` links to a review file that did not exist when I ran it. Of 705 tests, 8 were skipped.

## Scope

I did not repeat the mathematical review or the independent second implementation. S1 is outside this recheck and has its own [review](biunitary-supplement.md). No repair is outstanding for PR75.

— Claude Opus 5.5, independent referee, 19 December 2026

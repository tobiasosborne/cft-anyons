# Which Haagerup computations have we actually reproduced?

*16 December 2026. HJ9, computational record by GPT-6.3 Astra. [Scope and checks](reviews/haagerup-replay.md).*

**Question.** How far can the public supplemental computations behind [HJ4](haagerup-annulus.md) and [HJ7](haagerup-names.md) be checked in a clean environment?

**Diagnostic.** The regenerated weight-three basis, weight-four membership calculation and Zhu rewriting system passed the checks below. So did the specified Article II and III replays. The inputs were the author's published archives and the runs used the supplied mathematical implementations. Reproducing these computations leaves the mathematical interpretation of the files, the proofs connecting them and the analytic theorems as external inputs. This record supplies **no independent proof** of complete rationality, the list of sectors or the braided equivalence.

## 1. Inputs

Use the numbered releases of [Article I](https://github.com/cedricarhancet/haagerup-c8/releases/tag/article-I-v14-supplements-v01), [Article II](https://github.com/cedricarhancet/haagerup-c8/releases/tag/article-II-v14-supplements-v03) and [Article III](https://github.com/cedricarhancet/haagerup-c8/releases/tag/article-III-v10-supplements-v01). For the last, the calculations archive is version 11 and the Zhu archive version 7. The following SHA-256 digests agreed with the release asset metadata before extraction.

| Archive | SHA-256 |
|---|---|
| `Haagerup-c8-article-I-v14-supplements-v01.zip` | `6b68aba299fdca14518a0e85ec41ac5ef9f2f2013fc5c0abb18b61243616148a` |
| `Haagerup-c8-article-II-v14-supplements-v03.zip` | `29086379698ebc337c28102c80c4727aa186004c320e5a217a8e95494f00c300` |
| `Calculs-III-A1-A4-C3-v11.zip` | `6c50921d8acc158f0694b14260957e6fd671c7c09020d71c8397c0b494e3dd1a` |
| `Certificats-Zhu-III-v07.zip` | `bac5992d0fc315b3e5ec4f45dcf0120041c90f73874a5ac87ae7a54d0cd0b177` |

The four `verify_manifest.py` checks passed, covering respectively 945, 310, 343 and 144 files. The runs used Python 3.12.3 with gmpy2 2.3.2, python-flint 0.9.0, NumPy 2.3.5, SymPy 1.14.0 and mpmath 1.3.0. Driver invocation used `python -I -X utf8 -B`, assertions enabled. Executable code and pickled files were processed in disposable isolated environments with no network or access to the project, a read-only release tree and a separate writable working area. The paths below denote locations **inside** that environment. No supplemental code or caches are part of the lattice test suite.

## 2. Generation in Article I

Compare [I, Theorem 10.21, pp. 40–41](https://arxiv.org/pdf/2611.01618v2#page=40) and [the certificate index, p. 70](https://arxiv.org/pdf/2611.01618v2#page=70). The nine checks in `reproduce.py --group quick --output /work/quick-I14` passed. They include the closure coverage, analytic identities, modular certificates, current moments, independent modes, generators, lattice ball and simple-current word.

For weight three we copied the archive's `calculs-sources/generation-forte` into the working area and ran the deliverable `rerun_w3.py` there. The regenerated basis of size 956 agreed with the archived input. For weight four the entry point is `checks/certificates/deliverable/run_f4_verification.py --regenerate --output /work/F4`. The final strict checks gave

| Quantity | Recomputed |
|---|---:|
| Pivot words | 6,010 |
| Cartan blocks | 131 |
| Family inputs including 174 zeros | 18,368 |
| Product inputs including 712 zeros | 9,800 |
| Zeros separately re-evaluated | 886 |
| Reported errors | 0 |

**Interruption and recovery.** This was not an uninterrupted run of the wrapper. After interruptions we checked the source hashes against the deliverable manifest and resumed generation by input class. We used the first four completed test groups $e,x,(0,4),(1,1)$ and the six groups $(1,3),(1,5),(1,7),(2,2),(2,6),(3,3)$ generated in the second working copy. A partial duplicate was excluded. On the combined inputs the release's `verify_f4_strict.py`, `run_zero_products_portable.py` and `aggregate_f4.py` passed. The resulting `COMPLETE-F4.json` had SHA-256 `42878d60026918ee6ba05abf98cca5e77d87b1e0544eb579c699268ea1224760`. This is a digest of this run's output, not a requirement on platform-dependent logs.

## 3. Articles II and III

For the material used in [II, Theorem 5.6, p. 30](https://arxiv.org/pdf/2611.03560v2#page=30) and [III, Theorems 2.1–3.1, pp. 5–8](https://hexagonmath.org/pdf/2611.00164v1#page=5), the scopes are as follows.

* Article II's `verify_completed_diagnostics.py` checked the archived diagnostic records for 15 commands, 1,740 pairs and 5,220 mode checks. The new replay `reproduce.py --group all --output /work/all` passed 42 commands. The wrapper's extended group encountered a local import failure in isolated mode. The supplied entry point `extended_replay.py --output /work/direct --workers 1 --seconds-per-command 21600` passed all five groups.
* The calculations archive for III was run with `replay.py --group quick` using its `--zhu`, `--II`, `--artI` and `--artIII` inputs from the pinned releases and documentary sources. Fourteen commands passed. Its `verify_results.py` separately checked the published records, including 320 detailed A4 checks and the original-reference comparison. These records and the new executions are distinct evidence.

## 4. Zhu algebra in Article III

The Zhu archive's `check_exported_data.py` gave twelve tops, corner dimension 762 and full dimension 36,625. For the arithmetic behind this export we ran both regeneration and verification. The principal release commands are `run_hj.py regenerate /work/replay --jobs 2 --rebuild-rules` and `run_hj.py verify /work/verify`.

1. Regenerated the highest vectors and 120-dimensional lowering basis, the 120 product rows, the exact relations and the reductions. All 19,981 projected exact rows agreed with the archive.
2. After an interrupted rewrite, rechecked the relation files and rows by equality with the archived objects. The final generator run used a working copy of `z4x.py` with a checkpoint at the completion-stage boundary. It started at stage zero, wrote the checkpoint and completed without reloading it. The calculation went from 5,105 rules and 55,444 unresolved pairs to 5,659 rules with no unresolved pairs. The rebuilt `upper_exact.pkl` agreed by object equality.
3. The separate exhaustive verifier checked 131,698 overlapping ambiguities and 151 inclusion ambiguities with zero failures. The live-vertex count 12 and nonempty word counts $239,506,5,0$ give $12+239+506+5=762$. Forward reduction and the integrality checks passed. Reverse containment was checked on the two killed vertices, 46 live eliminations, 5,105 initial rules and 554 completion rules.
4. An interruption during the special-fibre stage led to running the two remaining groups separately via `run_hj.py weights /work/weights` and `run_hj.py fibre /work/fibre`. Both passed, including every listed root of the exact central polynomial, both lattice branchings against all three candidate partitions, the regenerated reduction, split blocks and weights.

**Limits of the replay.** This is a selected replay with recovered runs, not an audit of every auxiliary computation in the releases. It neither derives a Zhu algebra from first principles nor independently verifies the operator-algebraic steps of [III, Theorems 5.1 and 6.1](https://hexagonmath.org/pdf/2611.00164v1#page=23). The assignment of the two ambiguous sector names and the existence and effectiveness of the lattice embeddings are separate questions. The earlier reviews describe what their respective referees checked.

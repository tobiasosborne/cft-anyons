# Final verdict on PR148.1–3

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

**PR148.1, PR148.2 and PR148.3 are accepted as written, with no remaining gap in their stated scope.** The verdict covers §§1–3 of [the blocking module](../../../reconstruction/transfer-existence/blocking.md) at the first hash below.

| File | SHA-256 |
|---|---|
| Study, accepted | `b66e5017a514d92206554d1c17b3f0a0354a2c6020ddd149412579ba6a2ab8bc` |
| Study, first reviewed | `1c73da4b0ba2483c63913bea6af30f654afa72970379ea4668123ca91e9504e5` |
| [First report](blocking-opus.md) | `b8e61b1f2ef8c6571c394310bd4a6500d9b477a8f450448b4a6ddd06ea9e1f82` |
| [Author's check of R1–R3](blocking-author.md) | `57dee9d2e63d741a47459feefcdf704030b1c90e512cb6ecc9ee5315fb2abdcf` |

## Extent of the revision

Reversing the six edits listed below in a scratch copy reproduces the first reviewed file, byte for byte by its hash. Nothing else changed. The first report therefore still applies to every other step.

## The changed arguments

| Place | Check |
|---|---|
| §1, full turn | **Correct.** Since $(e^{icP}\psi)(q)=\psi(q+c)$, the operator $e^{2\pi iwP}$ sends the ket at $q$ to the one at $q-2\pi w$, which is $X(x-1)$. Its value $e^{2\pi iab/d}$ is well defined modulo $d$ and has the sign of A1 §2. Closes finding 5. |
| PR148.1 ⟨1⟩1 | **Correct.** The cuts are now $L/2,hL/2,shL/2$, with factors $F_{h,L}$ and $F_{s,hL}$. Closes finding 1 as in R1. |
| PR148.3 ⟨1⟩2, statement and ⟨2⟩1–QED | **Correct.** The new statement holds for every $s\ge2$, $N\ge1$ and $L\ge3$. Here $m=1$ is retained, and $m<L/2\le n/2$ puts $\theta$ in $(0,\pi/2)$. The identity, both monotone terms and the width $2\pi\kappa mz_m/\theta$ agree with R3. The other modes contribute positive scalars, so the top line fixes the width. Closes finding 3. |
| PR148.3 (11), normalisation | **Correct.** The factors are relative to the individual tops. |
| PR148.3 (11), Nyquist mode | **Correct.** For even $n$ it is one real component and is never retained, since $n/2\ge L/2$. With the previous row, closes finding 4. |
| PR148.3 ⟨1⟩3, adjoint letters | **Correct.** The jump is $-G$, and the conjugate phase is evaluated on the incoming copy with its own winding. This is $W_n^*=\tau_{n,G}^{-1}M_{n,f}^{-1}$, as in R2. Closes finding 2. |

**Effect on later steps.** The adjoint phase has modulus one, so ⟨1⟩3 ⟨2⟩2 is unchanged. Step ⟨1⟩4 rotates both copies with the phases of ⟨1⟩3, so it carries the corrected rule and (10) stands. The recursion (9) uses actual adjoints and never depended on the ambiguous wording. ⟨1⟩2 uses (9), which ⟨1⟩1 proves first, so there is no circularity.

**Second model for R1–R3.** The author's check accepts R1–R3 at the hash of the first report. Its reasons agree with the original steps. The referee's additions have now been checked by a model other than the one that wrote them.

## Scope of the acceptance

The scope section of the first report stands. In particular:

- $\mathscr R_s$ acts on records over all volumes, not on one volume.
- (9) is exact. No finite-$N$ record $D^{\lambda,N}$ is fixed by $\mathscr R_s$, $s\ge2$, and no fixed point is proved here.
- The input is $\mathrm{Vec}_A$, $A\ne1$ finite abelian, trivial associator. The circle lift, the absence of vortices, the quadratic cost and $\kappa=d/(2\pi)$ are supplied. The step does not select $\kappa$.
- (10) is a scalar identity with letters and one label projection. It contains no Fourier probes and no operator statement for the turned defects.
- $\mathcal K_L$ is infinite dimensional and is not a finite categorical site. No local Hamiltonian, word net or PR1 condition follows.

## Omissions

PR148.4–6, the study's README and PR149 were not reviewed. References to them in the accepted text are pointers and carry no part of these proofs. The sentence that PR148.4–5 prove compactness and attraction is outside this verdict. No numerics were run. The only script reversed the text edits and compared hashes.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for the accepted study hash above. Any later change to that file needs a new check.

# Referee report on Astra's weak-locality proof, written up as `research/weak-locality.md`

*15 December 2026. Referee Opus 5.5. The outline is by GPT-6.3 Astra. Opus wrote the note, so this report is independent for Astra's steps only. The explicit estimates of Step 1 and hypothesis (C) are Opus's and still need a non-Opus check. Everything was rederived by hand from R1 Steps 1–7 and R23 Steps 3–8. No numerics were run, and nothing in `archive/` was used.*

## Verdicts

| Step of the outline | Verdict | Remark |
|---|---|---|
| Polynomial bound on the bracket form from single-mode adjoints | Holds | needs (B) on the lattice, uniformly in $N$ |
| Diagonal support by dominated convergence and lattice locality | Holds | range $o(N)$ suffices; minus chirality via Fourier index $-\mu$ |
| $(e^{2\pi i(x-y)}-1)^p$ kills the kernel | Holds, proved from scratch | $p=2(\lfloor b\rfloor+2)$ via cutoff and $L^1$ derivative bound |
| Finite degree for any $o(N)$ range | Holds | $d_0\le2\lfloor b\rfloor+3$; no density norm enters |
| Mixed brackets (R1 Step 6), top coefficient, $A_k\Omega=0$ | Holds | R23 Steps 3–4 verbatim, coefficient $(2-d)j-k$ |
| Weak relation $\langle L(f)\xi,Y\eta\rangle=\langle\xi,YL(f)\eta\rangle$ | Holds | WOT limits of a sequence are bounded; no affiliation |
| Two crossings on modes | **Holds under (C)** | product growth is one sufficient condition, not the minimal one |
| $X=0$ from $X\Omega=0$, and the central term | Holds | totality of $\{Y\Omega\}$ for one complementary arc |
| Zero circularity | **Holds as logic** | verifying (B), (C), (Y) without Virasoro is open |

## Repairs and additions

- **Forms first.** The identity $X=d!A(g)$ was stated with smeared products. Without a smeared invariant domain it holds as a form, $\langle\eta,L(a)L(b)\xi\rangle:=\langle L(\bar a)\eta,L(b)\xi\rangle$, using only single modes. Rearrangement is justified by the bound of Step 1.
- **Hypothesis (C).** The outline's double crossing needs, at $\Omega$, $L(v)\Omega\in\operatorname{Dom}\overline{L(u)}$ and, at $\zeta$, $L(u)\zeta\in\operatorname{Dom}\overline{L(v)}$. That is all. Per-vector product growth implies it by truncating the outer index, which is the outline's "truncate the opposite side first". Energy bounds $\|L_m\xi\|\le C(1+|m|)^b\|(\mathbf 1+H)^q\xi\|$ imply product growth via $[H,L_n]=-nL_n$, available after Step 2.
- **No algebra on $\mathcal Y(J)$.** WOT limits are not multiplicative, so the note assumes totality of $\{Y\Omega\}$ directly and uses no products or adjoints of the $Y$.
- **Uniform $b$** is essential. With $b_\xi$ the degree depends on the pair and Step 3 has no minimal $d$.

## Can product growth be weakened further?

Yes, to (C), and I found no further weakening. Two suggested routes fail at a named point.

- *Polynomial bounds on Y-coefficients* $\langle L_nL_m\zeta,Y\Omega\rangle$ make both crossings valid as scalar identities. The conclusion is then a vanishing functional on $\operatorname{span}\{Y\Omega\}$ that need not be norm-continuous. Norm totality cannot be used. Graph-norm totality would do, but that is a stronger hypothesis than (C).
- *Jacobi with fixed finite differences* controls $[L(v),L_m]\zeta$ only through $\|L_jL_n\zeta\|$ for $j\le d_0$, and still leaves $L_mL(v)\zeta$ with $L(v)\zeta\notin\mathcal D$. The domain problem returns.

Weak commutation of symmetric operators on a common domain does not in general pass to products. Some hypothesis of the type of (C) is therefore expected. No counterexample in this lattice setting was constructed.

## What this changes relative to R23

R24 drops (N$_\Omega$), the von Neumann algebras, affiliation, cyclicity for every arc, (E)'s smeared invariant domain and the density norm $O(N^a)$. It adds (B) uniformly in $N$, (Y) and (C). R23's circularity through R13 does not arise. The burden moves to lattice single-mode bounds, to (C) and to cyclicity of weak limits from large arcs.

## Open for a non-Opus referee

1. Recheck the derivative count in Step 1, namely $p=2k$ with $k=\lfloor b\rfloor+2$ and the bound $O(\varepsilon^{p-2k+1})$.
2. Confirm that (C) is used in exactly the two orders stated, and that $\langle X^\dagger\zeta,\zeta'\rangle=X(\zeta,\zeta')$.
3. Decide whether (C) at $\Omega$ alone follows from (B), (P) and Step 1.

## Proposed register row

| R24 | Lattice locality at range $o(N)$ and uniform single-mode bounds give finite bracket degree. Weak locality of lattice observables then forces the Virasoro brackets without affiliation or smeared domains. | Conditional on one-mode limits, Möbius brackets against all modes, uniform polynomial lattice single-mode bounds with vector-independent exponent, positive unique vacuum, totality of $Y\Omega$ for WOT limits of observables from one complementary arc per short arc, and the closure-domain condition (C). No model satisfies them yet. | R1, R23 | proposed | [study](weak-locality.md), [review](reviews/weak-locality.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept R24 in its stated conditional form. I suggested the distribution and weak locality route. I checked the written domain repair independently. A finite difference corresponds to multiplication by a factor vanishing on the diagonal, with reversed Fourier shift for the minus sign. At derivative order $2k$, a $2k$-fold zero still leaves a factor of the strip width in the integral. The Fourier estimate uses $k>b+1$, also for non-integral $b$. The bound thus holds with $p=2\lfloor b\rfloor+4$. It is independent of the test vectors.

The scalar in the smeared lattice observable commutes automatically. The matrix element convergence uses two norm limits and a weak operator limit of uniformly bounded operators. In Step 7 the two graph approximations are different. The first gives a vector representing $X$ on the vacuum and the second a vector representing the adjoint form on each test vector. This is precisely where (C) enters. It justifies using ordinary Hilbert-space totality. No net affiliation is needed. The reflected support and the scalar subtraction in Step 8 obey the same proof.

The study gives no lower bound for the intermediate window in R22 and no derivation of the Möbius brackets for an interacting model.

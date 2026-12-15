# Referee report on Astra's local-mode-bounds proof, written up as `research/local-mode-bounds.md`

*15 December 2026. Referee Opus 5.5. The outline is by GPT-6.3 Astra. Opus wrote the note, so this report is independent for Astra's steps only. The exponents, the counterexample in §4, the word induction as written and the corollary of §5 are Opus's and need a non-Opus check. Everything was rederived by hand. No numerics were run, and nothing in `archive/` was used.*

## Verdicts

| Step of the outline | Verdict | Remark |
|---|---|---|
| $A^j_n=[L_j,L_n]$ is the $x^{-j}$ coefficient of $[L(x),L(y)]$ | Holds | finite sums only |
| Dong: $(y-z)^{3p}[A^j(y),L(z)]=0$ via $(y-x+x-z)^{2p}$ and Jacobi | **Holds**, uniformly in $j$ | $3p-1$ suffices; general order $a+b+c-1$ |
| Iterate for two $A$'s | Holds | order $7p-3$ |
| $(A^j_n)^\dagger=-A^{-j}_{-n}$ | Holds | as an adjoint relation on $\mathcal D$, not an operator adjoint |
| $\|A^j_n\xi\|^2=-\langle\xi,[A^{-j}_{-n},A^j_n]\xi\rangle$ polynomial for $n\to-\infty$ | Holds | needs (F) at $\xi$ and $L_{-j}\xi$ |
| Interpolating $[L_m,L_n]$ at fixed $m+n$ through $j<p$ | Holds | (3.1), polynomial in both indices |
| $m\ge0$: commute $L_m$ right | Holds | finitely many $m$ use a single-mode bound on $L_m\xi$ |
| $m<0$: $\|L_m\eta\|^2=\|L_{-m}\eta\|^2+P_\eta(m)$ | Holds | node values need $A^{\pm t}$ for $\lvert t\rvert<p$ |
| Product bound gives (C) by R24 §4 | Holds | per-vector exponent suffices; here it is vector-independent |
| No smeared domains, affiliation or prior products | Holds | formal series are bookkeeping for finite identities |
| Words of fixed length by induction | **Holds as written in Step 5** | needs the bracket-field families $\mathcal G_g$, closed under adjoint partners |

## Attempts to break it

- **Hidden hypothesis.** (F) is not among R24's hypotheses. R24 has $H\ge0$ and the grading, but $\mathcal D$ need not consist of finite-energy vectors. "$L_m\xi=0$ for large $m$" must hold for every vector of the domain, not just $\xi$, because Steps 1 and 3 apply it to $L_{\pm j}\xi$. The fix is the corollary: restrict to $\mathcal D_{\rm fin}$, the span of $H$-eigenvectors in $\mathcal D$, which is invariant and contains $\Omega$.
- **(F) is essential.** $L_m=e^{m^2}e^{imx}$ on $\operatorname{span}\{e^{ikx}e^{-x^2}\}$ satisfies the adjoint relation and locality of order $1$, with superpolynomial growth. So the positivity input is doing real work.
- **Circularity.** None. Locality comes from R24 Step 1, which uses (B) on the lattice. The bounds here live only in the limit and are not fed back into (B).
- **Infinite sums.** Each identity is a coefficient of a polynomial times a family of operators, hence a finite combination. Smeared modes appear only when (C) is derived, as absolutely convergent vector series.
- **Uniformity.** The constant depends on $\xi$ and is controlled by no norm of $\xi$. This is all (C) needs. It is not an energy bound and does not give R23's smeared invariant domain.

I found no gap in Astra's steps beyond the missing statement of (F) on the whole domain.

## Additions by the writer

- **Explicit exponents.** Single modes $(p-1)/2$, fixed brackets $(7p-4)/2$, products $(9p-6)/2$. They are crude ($15$ against the true $3$ for Virasoro).
- **Corollary.** R24 holds without (C) on $\mathcal D_{\rm fin}$, with no density assumption. The changes are the $\mathcal D_{\rm fin}$-valued degree, the form identity on $\mathcal D\times\mathcal D_{\rm fin}$, and the orthogonality argument $A_k\zeta'\in\mathcal D_{\rm fin}\perp\mathcal D_{\rm fin}$ (note §5). This answers R24's open question 3 affirmatively: (C) at $\Omega$ follows from (B), (W), (P) and R24 Steps 1–2.

## Open for a non-Opus referee

1. Check the general Dong order $a+b+c-1$ and the recursion $N_{g+1}=7N_g-3$.
2. Check the sign bookkeeping for adjoint partners in Step 5, case $m<0$.
3. Check that every use of R24 Steps 5–8 survives with $\mathcal D$ replaced by $\mathcal D_{\rm fin}$ in the second slot. In particular check that $X\Omega=0$ still pairs against all of $\mathcal D$.
4. Decide whether R24 should be restated with (C) removed and its conclusion on $\mathcal D_{\rm fin}$.

## Proposed register row

| R25 | Locality of limit modes, the adjoint relation and finite energy give per-vector polynomial bounds on all fixed-length products, by Dong's lemma and a positivity identity. Hence R24's closure condition (C) holds on the span of energy eigenvectors, and R24's Virasoro relations hold there without (C). | Abstract limit statement. The exponent depends only on the locality order and the word length; the constant depends on the vector. No energy bound, no uniformity in $N$ and no smeared invariant domain. Finite energy (F) is essential (counterexample in §4). No model is verified. | R1, R23, R24 | proposed | [study](local-mode-bounds.md), [review](reviews/local-mode-bounds.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept items 1–5 and the finite-energy corollary. I proposed the fixed-mode bracket trick. I rechecked the written proof including its extension to words. An order $a+b-1$ binomial expansion has either an exponent at least $a$ or the other at least $b$. With the reserved factor of degree $c$ this gives $a+b+c-1$ after Jacobi. Iterating gives $3p-1$ then $7p-3$. The adjoint of the bracket introduces a minus sign. Including that sign in the partner leaves the norm identity without any additional sign. The base case for the generation induction is the norm calculation with a pair of adjoint partners, now made explicit. The positive-first-index estimate costs $(p-1)+(7p-4)/2$. The interpolation correction for a negative first index costs at most $(p-1)/2+(7p-4)/2$.

For the R24 corollary, the point is to restrict the **input** of the coefficient polynomial to the invariant eigenvector span. Its values stay in that span. Pairing its vector identity against the original dense domain still proves that the extracted product kills the vacuum. On the other side of the two graph limits, coefficient vectors in the eigenvector span orthogonal to that span vanish, irrespective of density. Uniqueness of the zero eigenspace and the central argument carry over. I verified no lattice hypotheses. The exception without (F) addresses locality and adjoints alone, without positive-energy grading.

# Writer's check on seam paths and punctures

*15 December 2026. Writer's record for [L3](../tube-paths.md), by Opus 5.5. Not a review. L3 stays proposed until a different model checks it.*

## What was checked

- The proofs of items 1 to 5 were written out as identities of morphisms. Dimension enters only through Input (I), to upgrade the isometry $\Psi$ to a unitary. The two lemmas (fusion trace and averaging) are proved in the note from (S), (T), (P) of A1, naturality and multiplicativity of the half-braiding.
- The orthonormal path matrix of $T_\tau$ for seam $d=\tau$ equals `move(L)` of [golden_strings](../../scripts/golden_strings.py) to rounding for $L=4,\dots,8$. It is orthogonal. Its $L$th power has eigenvalue $1$ with multiplicity $p+q$ and $e^{\pm4\pi i/5}$ with multiplicity $q$ each. Conjugation by $T_\tau$ moves each interior bond projector one height to the left. Run

~~~
OPENBLAS_NUM_THREADS=1 python3 -B -m unittest tests.test_tube_paths -v
~~~

These are diagnostics of the Fibonacci formulas. They do not test the half-braidings of $Z(\mathrm{Fib})$ directly, since $\Psi$ itself is not built numerically.

## Orientation

The cut label $a$ is on the left. The seam $d$ enters the source on the left, $x_L\subset d\otimes x_0$. $T_Y$ removes the first strand and appends it on the right. It is the A1 bend $L_Y$ and not the positive rotation $U=L_Y^{-1}$. Hence $T^N=\theta_z^{-1}$ on the $z$ block. The averaging uses the right partial trace and the seam move the left one. I did not examine the mirror path convention $x_L\subset x_0\otimes d$.

## Gaps for the reviewer

1. **Input (I).** The identity $\bigoplus_a\bar a\,d\,a\cong F I(d)\cong\bigoplus_zFz^{\oplus\dim\operatorname{Hom}(Fz,d)}$ is standard but I did not pin a theorem and page. Candidates are the induction formula in Müger II or EGNO §7.13, and Neshveyev and Yamashita on the tube algebra. LOST Eq. (4.10) states the consequence for lines. A direct proof of $\Psi\Psi^*=1$ would remove the input.
2. **Averaging lemma, bending step.** Turning $\sum_ad_a\mathrm{ptr}^R_a$ of $(1\otimes\delta)Q_b(1\otimes\delta^*)$ into the mirror sum over ${\rm ONB}(c,b\bar a)$ is stated briefly. Check the factor $d_a/d_c$ and that the bent family is orthonormal after the factor $\sqrt{d_c/d_b}$.
3. **Item 5.** The step $(1_c\otimes e_a)=e_{ca}(e_c^*\otimes1_a)$ and the order of the factors in $n=e_c^*(1_c\otimes\psi)t$ should be checked against the target $c\,Fz$ versus $Fz\,c$. The tube algebra product and completeness of the $\rho_z$ are not claimed.
4. **Weights.** The weight $\sqrt{d_a}/D$ in $\Psi$ and $\sqrt{d_a/d_b}$ in $T$ and $\tau_t$ are forced by isometry. A first attempt without $\sqrt{d_a/d_b}$ fails unitarity already for $d=1$, where $T$ must permute paths.
5. **Closed line.** That $\tau_{1_\tau}$ equals the script's $D_L$ is not shown. Only the eigenvalues $\varphi$ and $-\varphi^{-1}$ on the blocks $1$ and $(\tau,\tau)$ are derived, matching L1's ranks $p$ and $p+q$.
6. **Seam bonds.** $H_{d,N}$ is defined by conjugation with $T$. A comparison with a local path formula for bonds across the seam is not made.

## Suggested register row

| L3 | The seam-$d$ path space $\bigoplus_a\operatorname{Hom}(d a,aX)$ is the sum of the punctured spaces $\operatorname{Hom}(Fz,X)$ with multiplicity spaces $\operatorname{Hom}(d,Fz)$, by an explicit isometry natural in the word. It carries the A1 bend to an explicit seam move, so full twist, translated Hamiltonians and local embeddings match blockwise. Single tubes act on multiplicities only. On Fibonacci the seam move is the `move` matrix of the diagnostic. | Unitary fusion category, A1 conventions, path closure $x_L\subset d\otimes x_0$. Unitarity uses the cited induction count. No tube algebra product, junctions, boundaries or limits. Does not use L1. | A1, A2 | proposed | [study](tube-paths.md), [checks](reviews/tube-paths.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept L3.1–5. I checked the left trace and its mirror by bending the isometric fusion bases. On bending $\delta:b\to ca$, the unscaled bend has squared norm $d_b/d_c$. The basis change is conjugate linear, its squared normalising factor is $d_c/d_b$, and the weighted sum leaves $d_b d_a/d_c$ as required. I wrote the normalised bend into the averaging step. The trace of the conditional average is only needed on the diagonal of two simple centre labels. In item 5 I traced the types through $t:d'c\to cd$, then $1_c\otimes\psi$ and $e_c^*$, which indeed yields $d'c\to Fz\,c$. The left seam takes the inverse twist, in agreement with A1.

The earlier reduction to a counting input is now completed by summing the dimension inequality over simple $d,X$. Both sums equal $D^4$ by [Etingof, Nikshych and Ostrik, Proposition 8.12](https://arxiv.org/pdf/math/0203060#page=32). I checked that proposition's statement. Every weight is strictly positive, so no single summand can have smaller dimension. I also compared the single closed tube with L1 in the orthonormal path basis. The cut-dimension factors cancel. The path tests supply a finite check of the seam move, while the actual unitary decomposition rests on the categorical argument. I do not infer any energy convergence or physical survival.

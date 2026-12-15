# Writer's check of `research/growing-range.md`

*15 December 2026. Opus 5.5 wrote the note from the coordinator's outline and checked it here. This is not an independent review. Under the AGENTS rule R23 stays proposed until a different model accepts it. Every step was rederived by hand from R1 Steps 1–7, R2 Step 2 and R13. No numerics were run. Nothing in `archive/` was used.*

## Verdicts

| Step | Verdict | Remark |
|---|---|---|
| 1. Finite degree under $R_N=O(N^\beta)$, $\|\ell\|=O(N^a)$ | Holds | threshold $p>(1+\beta+2a)/(1-\beta)$ as in the outline |
| 2. Mixed brackets vanish | Holds | R1 Step 6 is degree-free and uses only $i=0$ |
| 3. Covariance of the top coefficient | **Outline corrected** | the coefficient is $(2-d)j-k$, not $(3-d)j-k$ |
| 4. $A_k\Omega=0$ for all $k$ | Holds, simplified | no vacuum uniqueness and no two-point recursion needed |
| 5. Local extraction by $d$-th difference in $r$ | Holds under (E) | leading coefficient $A(\eta g)=A(g)$ checked |
| 6. Local products killing $\Omega$ vanish | Holds under (N$_\Omega$) | strong commutation on $Y\Omega$, then adjoint on $\mathcal D$ |
| 7–8. Descent and scalar centre | Holds | uniqueness of the vacuum is used only here |
| Non-circularity | **Conditional** | R13 as written imports B3 and B4 from Virasoro |

## Corrections to the outline

- **Sign in (3.1).** Expanding $[L_j,F_k(m)]=(j-m)F_{k+j}(m+j)+(j-k+m)F_{k+j}(m)$, the $m^{d-1}$ coefficient of $F_{k+j}(m+j)$ is $E_{d-1}+djA$. The $m^d$ coefficient of the right side is then $((2-d)j-k)A_{k+j}$. Two checks support this. For $d=1$ and $A_k=2L_k$ it returns (W). For $d=3$ and $A_k=\tfrac c{12}\delta_{k,0}$ both sides vanish. The outline's $(3-d)j-k$ fails the second check at $j=1$, $k=-1$, where it gives $\tfrac c{12}\ne0=[L_1,A_{-1}]$. The top coefficient is thus a quasi-primary of weight $3-d$, not $4-d$.
- **Vacuum step.** With the corrected coefficient, $(d-3)A_0\Omega=[L_{-1},A_1]\Omega=0$ follows directly from $A_1\Omega=0$ and $L_{-1}\Omega=0$. The outline's route, which made $A_0\Omega$ scalar by energy and then recursed on the two-point function, is unnecessary. The factor $d-3$ explains why the descent stops exactly at the cubic. Under the outline's coefficient the factor would be $d-4$ and the argument would stall at $d=4$. The downward step uses $(d-2-k)\ne0$ for $k\le0$, which needs only $d\ge3$.

## Domain and sign checks

- **Step 1.** The pair count is $(2R_N+1)N$, each commutator is at most $2C^2N^{2a}$, and $|\omega^{j-l}-1|\le2\pi R_N/N$. The diagonal vanishes as in R1. Lagrange coefficients are finite combinations of $L_mL_{k-m}$ and so map $\mathcal D$ into $\mathcal D$. Polynomial growth in $k$ is where (E) enters.
- **Step 5.** With $\hat f_m$ the coefficient of $e^{2\pi imx}$, $\widehat{\eta e_r}_m=\hat\eta_{m-r}$ and $\widehat{ge_{-r}}_n=\hat g_{n+r}$. The shift $m=m'+r$ gives $(m'+r)^q$, whose $r^d$ coefficient sums to $\sum_k(\widehat{\eta g})_kA_k$. The integer step in $r$ keeps $e_r$ periodic. Absolute convergence uses rapid decay of $\hat\eta,\hat g$ and polynomial growth of $E_q(k)$ on each vector.
- **Step 6.** Only $\Omega$ and $L(v_i)\Omega$ need to lie in the domains of the closures, and both lie in $\mathcal D$. The vectors $Y\Omega$ need not lie in $\mathcal D$, and they are reached only through closures and then paired against $\mathcal D$ by symmetry. Real smearings are needed for symmetry, so complex $\eta e_r$, $ge_{-r}$ are split first. For $s=-$ the localisation is reflected, so $J$ must avoid $\sigma_-\bar I'$.
- **Step 8.** At $d=3$, R1 Step 3 forces $E_3(k)=0$ for $k\ne0$, so $X=6\hat g_0B$ and $X-6b\hat g_0\mathbf 1$ is again a finite sum of local products plus a scalar. Hermiticity of $b$ and $c=2\|L_{-2}\Omega\|^2$ are as in R1 Steps 5 and 7, and $L_2\Omega=0$ is part of (P).

## Circularity and limits

- R13's resolvent argument takes R8/R9, and through R10 the Virasoro relations, B3 and B4. Using R13 verbatim to supply (N$_\Omega$) would therefore be circular. A Virasoro-free affiliation needs (U), one-mode convergence, a continuum polynomial tail bound and a core statement on $\mathcal D$. With brackets of high degree Nelson's commutator theorem gives no core, so the core must be an explicit hypothesis or a separate result. The growing collar $O(N^{\beta-1})$ is harmless for (O2).
- Cyclicity of $\Omega$ for every arc algebra is a Reeh–Schlieder hypothesis. It is not derived here.
- R1's bounded route through (O) and $\|C^s_N(g)\|\le K\|g\|_\infty$ is unavailable, since $K$ grows like $N^{2a+4\beta-2}$, which diverges whenever $2a+4\beta>2$ (for $a=1$, any $\beta>0$). R23 replaces it by the vacuum and the net and claims nothing about boundedness of local averages.
- The scope is the Virasoro relations for smoothed modes on $\mathcal D$. Nothing here constructs a model, verifies any hypothesis on a lattice or identifies a CFT.

## Open for the independent referee

1. Recheck (3.1) and its two sanity checks.
2. Confirm that (E) as stated is enough for Step 5's rearrangement and for $L(f)L(h)=\sum\hat f_m\hat h_nL_mL_n$ on $\mathcal D$.
3. Decide whether the Reeh–Schlieder argument of Step 6 should instead be phrased with $\mathcal D$ assumed invariant under $\mathcal M(J)$. It is not, and the proof avoids needing it.

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept the implication. I suggested the high-difference and local extraction argument. Opus corrected my trial coefficient in (3.1). On expanding $(j-m)(m+j)^d$ the order-$d$ part is $(1-d)j$, and the second term adds $j-k$. Thus the coefficient is $(2-d)j-k$, including both signs of $j$. For $d=3$ this gives zero against the scalar distribution at $k+j=0$. For $d>3$ the step from $A_1\Omega$ to $A_0\Omega$ is invertible. This is the essential distinction.

The lattice difference bound has exponent $1+\beta+2a-p(1-\beta)$. I checked that the mixed calculation of R1 works to any finite degree, and both sets of roots in its cubic step apply. The mode products in Step 5 can be expanded after pairing with a test vector and moving one factor to the other side. The absolute norm bound in (E) then identifies the sum. I inserted that argument and kept the complex coefficients and conjugates in the expansion over real functions. In Step 6 affiliation gives the requisite domain statements on $Y\Omega$ and $YL(v)\Omega$ separately. No invariance under the arc algebra is required. With $d=3$, subtracting the vacuum scalar changes none of those domain statements.

Neither the core property nor affiliation follows here from the growing range. Invoking R13 using the desired conclusion would be circular. I have not verified these inputs for any new lattice model.

# Independent referee report on PR150.4–6

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

Reviewed [the marked return](../../../reconstruction/branching-return/return.md), all of §§1–3, at SHA-256
`22a14e3ff8fc4023ac72decc5942fd78abef446126d483c6af0386768f18e3fe`. The verdicts apply to those bytes only.

## Verdict by output

| Output | Verdict | Actual assumptions |
|---|---|---|
| PR150.4, the return (8) | **Accepted.** It is a composing, continuous, positive map on records and returns to the same finite space $\mathcal K_L$. | The slots, the window $\lvert r\rvert<2L$, the representative $\alpha\in(-\tfrac12,\tfrac12]$ and equal rescaling of both axes. The map uses no row and no fixed point. |
| PR150.5, letters that change flux | **Accepted**, for the fields, the paths (10), adjoints, fixed products, shape uniformity and the exchange (11). | Smooth profiles and paths, the conjugate second copy, legs that are smooth away from one jump at $k=0$. Flux letters are line-local. |
| PR150.6, orbit identity, limit (13) and fixed equation | **Accepted**, in trace norm at each word and uniformly in $\lambda$. | PR150.1–5, so the zero and the unit slope of $A$ and the exact scalar (4) are supplied. |
| PR150.6, compactness, uniqueness and attraction | **Accepted on the stated closed set only.** This set is the seeds, their orbits and $D_*$. | No neighbourhood in the record space is covered. S2 gives a massive fixed record of the same step. |
| PR150.6, recovery from the record | **Accepted.** It uses the rule at all $L$ and the inclusion by empty slots. | The recovered operators act on $\Pi\mathcal K$. |

I found no counterexample to a stated output and no circular step. No finding blocks later modules. Findings 1–3 ask for text that prevents a wrong reading. S1 removes the main limitation that the author states, the use of the row's own eigenvectors as coordinates.

## Is this the Wilsonian step the owner asked for?

**Yes, in the sense accepted for PR148.**

| Owner's step | Here |
|---|---|
| Fine-graining defines the theory up to a cutoff | The current rule is evaluated at $sL$ with $s\mathbf t$. The rule is one stencil and one scalar for every ring. |
| A change of scale moves details above the cutoff | The slots $2L\le\lvert r\rvert<2sL$ leave the window. |
| They are integrated out, back to the same variables | One partial trace after the whole word is formed. The output is on $\mathcal K_L$, of dimension $2\lvert G\rvert\,2^{16dL}$ for every $s$. |
| Repeat | $\mathscr R_h\mathscr R_s=\mathscr R_{hs}$ exactly. |

**What it adds to a lattice limit.** The exact identity is $\mathscr R_sD^{\lambda,N}=D^{\lambda,sN}$. The orbit of a seed therefore consists of finer lattices read in fixed variables, with the closed high traces and the marks included. The limit (13) is a continuum limit. The return to fixed variables, the fixed equation and the recovery of products go beyond it.

**Independence of the answer.** Equation (8) knows neither $D_*$ nor a Hamiltonian or a conformal theory. The seeds as written do use exact knowledge of the row, in two places.

1. The slots are attached to the exact eigenvectors (5) of the row being iterated. By S1 this is unnecessary. Plane waves with two fixed legs give the same results, and then only the row depends on $\lambda$.
2. The scalar (4) is the exact bulk integral. Any other constant per cell and row sends the unmarked records to zero or infinity. This tuning remains.

## What was checked

### PR150.4

**Order and signs (⟨1⟩1).** $\Lambda(A\oplus B)=\Lambda A\otimes\Lambda B$ is canonical through $a\wedge b$, so the split into lower and higher slots is independent of the order of the copies. Low fields act as $a^\#\otimes1$ and high fields as $(-1)^{F_{\rm low}}\otimes a^\#$. For $B\in\mathcal P_L$ the operator $B\otimes1$ commutes with $J_{sL}=J_L\otimes(-1)^{F_{\rm high}}$. This includes probes that change $a$ and the flip parity together.

**Second copy.** The first reference has $nd$ particles, an even number in every seam. The sign of a second field is therefore the first flip parity, for all $n$ and all seams at once. Conjugation takes $(\varepsilon,r,\alpha)$ to $(-\varepsilon,-r,-\alpha)$ and $w_\varepsilon(k)$ to $w_{-\varepsilon}(-k)$, also at a tie.

**The trace (⟨1⟩2).** Complete positivity covers blocks between distinct seams, because the seams belong to $\mathcal K_L$. A reflected matrix with entries $X_i^*X_j$ stays positive. If the full word commutes with $J_{sL}$, its return commutes with $J_L$.

### PR150.5

**Fields and folding (⟨1⟩1).** A wave of (5) obeys $\varphi(x+1)=(-\widehat T)^{-1}\varphi(x)$. Pairing with a lifted profile gives $\sum_p(-\widehat T)^pv(x+p)$, as stated. The coefficients converge at each label uniformly in $\lambda$. The norms converge to the Parseval sum, which excludes loss at high frequency. A global profile needs no matching at $x=0,1$.

**The path (10).** The law $q(x+1)=S^{-1}q(x)T$ is the one that carries waves of $T$ to waves of $S$, and it is consistent with the plateaux. It does not require $S$ and $T$ to commute.

**High modes and both ends (⟨1⟩2).** This is the critical estimate, and I rederived it.

- The block $e^{2\pi i(\beta-\alpha)x}q_{\beta\alpha}(x)$ is smooth and periodic for the two separate eigenbases. Cyclic differences give $C_k(1+t)^{-k}$.
- The occupied projection is $(1+U_\lambda HU_\lambda^*)/2$ with $z=-i\operatorname{sgn}(k)e^{ik/2}$. It is continuous across $k=\pm\pi$, where $z=1$ from both sides, although the occupied index $\varepsilon$ changes there. The zone boundary thus creates no flips. The only jump is at $k=0$.
- A segment that meets zero has $\lvert r'\rvert\le t+\tfrac32$ if it is near $0$. If it is near $\pm n$, then $t+1\ge n/2>\lvert r'\rvert$. Both cases satisfy the stated $t+2$.
- The sums are $O(n^{-1})\sum(1+t)^{2-2k}$ and $\sum_{t>M-2}(1+t)^{1-2k}$. The choice $2k>p+3$ is sufficient. The expected number of holes uses the complementary projection, because $q$ is onto.

**The phase (⟨1⟩3–4).** The quotient of two limits commutes with every flip field, hence is a scalar. The image of the paired reference is $\xi_n\otimes\bar\xi_n$, which is the positive operator $\lvert\xi_n\rangle\langle\xi_n\rvert$. A nonzero positive operator fixes the phase. The argument never uses commuting twists. It also shows why the conjugate copy is needed, since one copy alone would leave a projective phase.

**Products.** At finite size $D_n(q)D_n(p)=D_n(qp)$ exactly, and $qp$ has the plateau $(-1)^{b+c}\rho(hk)$. The limits therefore multiply with no cocycle in either order of $h,k$. The two orders end in the seams $hkg$ and $khg$.

**Exchange (11).** With $X$ on the right, $q=(-1)^b\rho(h)$ on the support of $Y$. The scalar gives $(-1)^{bc}$ on $P'_c$, and the CAR gives the same sign once more. Then $qp=(\rho(h)p\rho(h)^{-1})q$ pointwise, and the transformed left path is $1$ on the support of $X$. The seams match, since $hkg=(hkh^{-1})hg$. This is the braiding (1) of [W66 §1](../../../flux-exchange.md), and it holds before any limit. Adjoints keep the local form, since $D(q)^*P^*=(q^{-1}\!\cdot P^*)\,D(q^{-1})$. Products of letters inherit (11).

### PR150.6

**Seeds and orbit (⟨1⟩1).** Both sides use $4NsL$ cells, $4Nst_i$ rows and traces with cuts $2L,2sL,2NsL$. The equality is exact.

**Nonconstant orbit (⟨1⟩2).** With $m/n=1/L$ the ratio is $\exp[-2n\gamma_0(\pi/n)/L]$. The monotonicity is correct. The step treats $\lambda=0$ only. S3 covers all $\lambda$.

**Trace norm (⟨1⟩3).** One interval converges in trace norm and all other factors converge strongly with their adjoints. This gives trace-norm convergence of the product. No low projection is inserted between letters.

**Compactness and attraction (⟨1⟩4–5).** The map from $[0,1]\times(\{1/N\}\cup\{0\})$ is continuous, also at $0$ by the uniform convergence. Its image is the closed set generated by the seeds $N=1$. Every orbit in it tends to $D_*$, which excludes a second fixed record there.

**Recovery (⟨1⟩6).** The extended partial trace tends to the identity map in trace norm, also between seams. Integers $t_i(L)$ with $t_i(L)/L\to b_i$ give every real aspect. A mark is recovered on the dense range of one positive interval.

## Attempts to falsify

1. **A new phase in each noncommuting product.** None survives, by the exact product rule and the positive pair vector.
2. **Flips at the zone boundary.** None, by the continuity of the occupied line at $\pm\pi$.
3. **A tie at $\alpha=\tfrac12$.** One line of two is filled at $k=0$. Its pairs are among the exceptional ones and cost a bounded number of flips.
4. **Winding of $\det q$.** Different logarithms shift the two branches in opposite directions. The number of particles is conserved and (12) still holds.
5. **An odd probe that breaks the split.** Excluded, since $\mathcal P_L$ commutes with $J_L$.
6. **A return that leaves the reference variables.** It cannot leave $\mathcal K_L$. It does leave the physical part $J_L=1$, see finding 4.
7. **Another fixed record.** Many exist outside the stated set. S2 gives a massive one.
8. **A seed that is already fixed.** Excluded for every $\lambda$ and $N$ by S3.

## Findings

None is serious. The first three are requested clarifications of scope.

1. **The coordinates diagonalise the row.** With (5) the unmarked part of the step is trivial by construction. The author says that the comparison uses shape-dependent spectral coordinates. A reader may conclude that the dynamics had to be solved to define the variables. Adopt S1, or cite it once it has been checked.
2. **The step does not select a massless theory.** The zero of $A$ is supplied, and S2 shows that the massive row of [C1](rows-opus.md#c1-the-exact-turn-does-not-exclude-a-mass) also produces a fixed marked record of the same step. The unit slope is supplied as well. By C2 the unmarked limits for $A=cB$ are $e^{-b\,c(E-C)}$, and these satisfy the fixed equation for each $c>0$. Say that uniqueness is relative to these choices, the scalar (4), equal rescaling of both axes and the factor $n^{-1/2}$ in (9).
3. **Compactness carries little weight here.** Each $\mathcal K_L$ is finite dimensional. Every orbit with bounded coordinates is therefore relatively compact, and S2 steps 4–5 give a fixed record in its closed convex hull. The content of PR150.6 is the explicit convergence, the absence of averaging and the full recovery. Do not present compactness as a mechanism for other categories.
4. **The return closes on $\mathcal K_L$ and not on its physical half.** A seed with $N=1$ is supported on $J_L=1$. After one step the record also has weight on $J_L=-1$, from one retained and one discarded flip. The text is correct. State this next to the claim that the variables are the same.
5. **Crossing the seam.** The sentence closing PR150.5 is true but not proved there. Steps ⟨1⟩2–4 use only the law $q(x+1)=S^{-1}q(x)T$, so they cover every smooth path with this law. For a line path $q$ of grade $h$ on $I$, with parity label $b$, its lift to $I+1$ acts on the physical block $(a,g)$ as $(-1)^{ab}\,\Gamma(R(h))\,D_n(\rho(g)q\rho(g)^{-1})$. This is an exact product of listed sources. Add this line.
6. **No evidence about branching yet.** A letter with a commuting phase $q=e^{i\phi(x)}1$ already mixes retained and discarded slots when $\phi$ is not constant. A return that fails to factor as in [S3 for PR148](../transfer-existence/limit-opus.md#s3-the-retained-and-discarded-parts-factor) is thus no sign of noninvertible fusion. PR150.6 alone therefore does not show an effect of noninvertible fusion. The proofs of PR150.4–6 also never use that $G$ is nonabelian. The author defers this question to PR150.7, which I did not review.
7. **Where the letters live.** Letters with $h\ne1$ or $b=1$ are multiplets on a line interval with a plateau that reaches the cut. Only even chart polynomials are treated on wrapped arcs. No word net, sector count or marked quarter turn follows.
8. **Editorial.** The guide `README.md` is missing. In PR150.6 say that the seeds are the records with $N=1$. In ⟨1⟩2 say in its statement that $\lambda=0$.

## Proposed additions

*Proposed by Claude Opus 5.6, pending a separate model. No verdict above depends on them.*

### S1. The reference variables need not diagonalise the row

**Inputs.** PR150.1–6. For a seam $T$, a slot $(\varepsilon,r)$ with $\lvert r\rvert<n/2$ and $e\in V$ with $Te=e^{2\pi i\alpha}e$, take on the first copy the wave
$$
 \varphi_{\varepsilon,r,e}(j)=n^{-1/2}e^{-2\pi i(r+\alpha)j/n}\,w_\varepsilon(0)\otimes e ,\qquad
 w_\varepsilon(0)=2^{-1/2}\binom{1}{-i\varepsilon},
$$
and its conjugate on the second. Occupy $\varepsilon r<0$. Build the identification of [§1 of the study](../../../reconstruction/branching-return/return.md#1-the-variables-and-the-return) from these waves instead of (5). Let $\widehat D^{\lambda,N}$ be the records of PR150.6 formed with this identification and the same row, scalar, intervals, letters and probe rule.

**Output.** The identification, the finite letters and the probes do not depend on $\lambda$ or on the row. For all $s\ge1$, $\mathscr R_s\widehat D^{\lambda,N}=\widehat D^{\lambda,sN}$. At each word $\widehat D^{\lambda,N}\to D_*$ in trace norm, uniformly in $\lambda$. The closed set generated by the $\widehat D^{\lambda,1}$ is compact, and $D_*$ is its unique fixed record and attracts all its orbits.

**Notation.** Let $\mathfrak h_n=\bigoplus_{\lvert r\rvert<n/2}\mathbb C^2\otimes V$. The waves $\varphi$ identify $\mathfrak h_n$ with the first one-particle space of every seam. For a unitary $v$ on $\mathfrak h_n$ let $\mathsf G(v)$ be the exterior power of $v\oplus\bar v$, read on the flip Fock space. It does not depend on the seam, and $\mathsf G(vv')=\mathsf G(v)\mathsf G(v')$. Let $\Omega^{(1)}$ be the first reference wedge.

**⟨1⟩1.** The legs in (5) are $R(k)w_\varepsilon(0)$ with $R(k)=U_\lambda(k)\operatorname{diag}(1,e^{-ik/2})$. The function $R$ is $C^1$ on $[-\pi,\pi]$ with bounds uniform in $\lambda\in[0,1]$, and $R(0)=1$.

**Proof.** $w_\varepsilon(k)=\operatorname{diag}(1,e^{-ik/2})w_\varepsilon(0)$. Put $\vartheta(k)=\tfrac12\arctan[\sin(k/2)(1+4\lambda\sin^2(k/2))]$, a smooth odd function. In (5) $\theta=\lvert\vartheta(k)\rvert$ and $z=-i\operatorname{sgn}(k)e^{ik/2}$. Hence $\cos\theta=\cos\vartheta$ and $z\sin\theta=-ie^{ik/2}\sin\vartheta$ are smooth.

**⟨1⟩2.** If $v=\bigoplus_rv_r$ with $v_r=1$ for $\lvert r\rvert<2L$, then $\mathsf G(v)=1\otimes K$ on $\mathcal K_L\otimes\mathcal F$ for a unitary $K$, with $\mathcal F$ the Fock space of the remaining slots.

**Proof.** $\mathsf G(v)$ commutes with the low fields $a^\#\otimes1$ and with the seam projections, and is the same in each seam. In each seam the low fields generate all operators on the low Fock space.

**⟨1⟩3.** Let $n=4NL$ and let $W_n$ take the flip coordinates of (5) to those of $\varphi$. Then $W_n=(1\otimes K_n)\widetilde W_n$, with $K_n$ unitary on $\mathcal F$ and, on the seam $T$, $\widetilde W_n=\mathsf G(v^T)$, where
$$
 v^T_r=\rho_r^*\sum_\alpha R\!\left(\tfrac{2\pi(r+\alpha)}n\right)\otimes P^T_\alpha,\qquad
 \rho_r=\begin{cases}1&\lvert r\rvert<2L\\ R(2\pi r/n)\otimes1&\lvert r\rvert\ge2L.\end{cases}
$$
Here $P_\alpha^T$ is the eigenprojection of $T$.

**Proof.** By ⟨1⟩1 the waves (5) are the images of the waves $\varphi$ under $u^T=\rho v^T$. The occupied slots agree, so $W_n=\mathsf G(\rho v^T)$ on that seam. The phase of the paired reference is canonical in both cases. Apply multiplicativity, and ⟨1⟩2 to $\rho$, which does not depend on $T$.

**⟨1⟩4.** For fixed $L$, $\widetilde W_n$ and $\widetilde W_n^*$ tend strongly to $1$ on $\mathcal K$ as $N\to\infty$, uniformly in $\lambda$.

> **⟨2⟩1.** $\lVert v^T-1\rVert_{\rm HS}^2\le C_L/n$.
>
> **Proof.** By ⟨1⟩1, $\lVert v_r^T-1\rVert\le C'_L/n$ for every $r$. For $\lvert r\rvert<2L$ use $R(0)=1$ and the bound on $R'$. Otherwise use $\lvert\alpha\rvert\le\tfrac12$ and the bound on $R'$. There are $n$ values of $r$, each with a space of dimension $2d$.
>
> **⟨2⟩2.** $\langle\Omega,\mathsf G(v^T)\Omega\rangle\ge1-\lVert v^T-1\rVert^2_{\rm HS}$ for the paired reference $\Omega$.
>
> **Proof.** The left side is $\lvert\langle\Omega^{(1)},\Gamma(v^T)\Omega^{(1)}\rangle\rvert^2$ by conjugation of the second copy. It is one minus the probability of at least one flip, hence at least one minus the expected number of flips. That number is the sum of the squared cross entries of $v^T$, which are those of $v^T-1$.
>
> **⟨2⟩QED.** On a fixed flip word move $\mathsf G(v^T)$ to the reference. Each field changes by at most $\lVert v^T-1\rVert$ in norm. Use ⟨2⟩1–2, density and norm one. The adjoint has the same bounds.

**⟨1⟩5.** Let $Z$ be the word in the coordinates (5) with every probe $B\otimes1$ replaced by $\widetilde W_n^*(B\otimes1)\widetilde W_n$. Then $\widehat D^{\lambda,N}_L=\operatorname{Tr}_{\mathcal F}[\widetilde W_nZ\widetilde W_n^*]$.

**Proof.** The rows and letters are fixed physical operators, so they are conjugated by $W_n$. The probe is $B\otimes1$ in the new coordinates, hence $W_n^*(B\otimes1)W_n$ in the old ones. By ⟨1⟩3 this is the stated operator, since $1\otimes K_n$ commutes with $B\otimes1$. Conjugation by $1\otimes K_n$ does not change the partial trace.

**⟨1⟩6.** $\widehat D^{\lambda,N}\to D_*$ as claimed.

**Proof.** In ⟨1⟩5 the factors are those of PR150.6 ⟨1⟩3 together with $\widetilde W_n$ and $\widetilde W_n^*$. By ⟨1⟩4 the new factors tend strongly to $1$ with their adjoints, uniformly in $\lambda$. The proof of PR150.6 ⟨1⟩3 applies, and partial trace is contractive.

**⟨1⟩QED.** The waves $\varphi$, the letters and the probe rule contain no $\lambda$. The orbit identity is PR150.6 ⟨1⟩1, which uses only one identification for each number of cells. Continuity in $\lambda$ at finite $N$ now concerns the row (1) and the scalar (4) alone. With ⟨1⟩6 the proof of PR150.6 ⟨1⟩5 gives compactness, uniqueness and attraction. That $D_*$ is fixed is PR150.6 ⟨1⟩4.

### S2. The same step has a massive fixed record

**Inputs.** PR150.4, the variables, letters and probes of S1, and the row of [C1](rows-opus.md#c1-the-exact-turn-does-not-exclude-a-mass) at a fixed $\eta>0$, with its own scalar. C1 was [checked by the second model](rows-author.md). Let $M^N$ be the records formed from this row as in PR150.6.

**Output.** There is a record $M_*$, positive on reflected matrices, with $\mathscr R_sM_*=M_*$ for all $s\ge1$. For each $L$ there is a unit vector $\omega_L$ in the flip space such that, for every integer $t\ge1$,
$$
 (M_*)_L(t)=\sum_{g\in G}\lvert(0,g),\omega_L\rangle\langle(0,g),\omega_L\rvert .
$$
In particular $M_*\ne D_*$. Its closed unmarked trace is $\lvert G\rvert$ at every aspect.

**⟨1⟩1.** $\mathscr R_sM^N=M^{sN}$, and $M^N$ is positive on reflected matrices.

**Proof.** The proof of PR150.6 ⟨1⟩1 uses one row and one scalar at all sizes, the common box coordinates and the Gram positivity of PR150.1. C1 supplies the last.

**⟨1⟩2.** Let $\Omega^{(0,g)}$ fill the larger eigenline at every momentum, in both copies. For $n=4NL$, $m=4Nt$ and fixed $t\ge1$, the physical transfer $(T_n^\circ)^m$ tends in trace norm to $\sum_g\lvert\Omega^{(0,g)}\rangle\langle\Omega^{(0,g)}\rvert$ as $N\to\infty$.

**Proof.** By C1 step 4 and its check, the filled wedge in every seam has eigenvalue $e^{o(1)}$ for $m$ rows. It has $nD$ particles, an even number. Every other vector of a seam changes at least one line, at the cost of a factor at most $e^{-2\eta m}$ each. There are $2nD$ lines, so the rest has trace norm at most a constant times $(1+e^{-2\eta m})^{2nD}-1\to0$. In the seams $a=1$ physical parity is odd and requires at least one change.

**⟨1⟩3.** $M^N_L(t)$ converges to the displayed sum.

**Proof.** The filled wedge is a product over the slots $r$ up to a phase. The partial trace of its projection is therefore the projection onto its low factor. That factor fills the lines $c(2\pi(r+\alpha)/n)\otimes V_\alpha$, $\lvert r\rvert<2L$, and their conjugates, where $c(k)$ is the larger eigenline. It is continuous at $k=0$ because $\eta>0$. The limit fills $c(0)\otimes V$ in every slot $r$, which does not depend on $g$. Use ⟨1⟩2 and contractivity.

**⟨1⟩4.** Each coordinate $M^N_L(\mathbf t;\mathbf X,\mathbf B)$ is bounded in $\mathcal B(\mathcal K_L)$ uniformly in $N$.

**Proof.** One positive interval has bounded trace norm by ⟨1⟩2, and the others have bounded norm. Letters are bounded by the sampled norms of their profiles, which converge. Partial trace is contractive.

**⟨1⟩5.** There is a common fixed record $M_*$ among the limits of averages of the $M^N$.

**Proof.** Let $p_1,p_2,\dots$ be the primes, $\Phi_j=\{\prod_{i\le j}p_i^{a_i}:0\le a_i<j\}$ and $A_j=\lvert\Phi_j\rvert^{-1}\sum_{N\in\Phi_j}M^N$. For $s=\prod p_i^{b_i}$ and large $j$, $\lvert s\Phi_j\setminus\Phi_j\rvert\le j^{-1}\sum_ib_i\,\lvert\Phi_j\rvert$. By ⟨1⟩1 and ⟨1⟩4, $\mathscr R_sA_j-A_j\to0$ in each coordinate. The spaces $\mathcal B(\mathcal K_L)$ are finite dimensional, so by Tychonoff's theorem and ⟨1⟩4 the sequence $A_j$ has a cluster point $M_*$. Continuity of $\mathscr R_s$ gives $\mathscr R_sM_*=M_*$.

**⟨1⟩QED.** Positivity of reflected matrices is preserved by averages and limits. The unmarked coordinates of $A_j$ average a convergent sequence over sets of growing size, so ⟨1⟩3 gives the displayed values. The trace of $(D_*)_L(t)$ is at least $e^{Ct/L}$ with $C>0$ and is unbounded in $t$, so $M_*\ne D_*$.

**Consequence.** Steps 4–5 use nothing about the row except uniform bounds. A fixed record, possibly zero, therefore exists for every row with such bounds, critical or massive. The average in step 5 may mix theories in the marked coordinates, which the [plan](../../../../PLAN.md#what-does-not-establish-existence) excludes as a construction. PR150.6 needs no average.

### S3. No finite refinement is fixed

**Inputs.** PR150.6, and S1 for the second family.

**Output.** For every $\lambda\in[0,1]$ and $N\ge1$, $D^{\lambda,N}\ne D_*$ and $\widehat D^{\lambda,N}\ne D_*$. Hence no $\mathscr R_s$ with $s\ge2$ fixes any of them.

**⟨1⟩1.** On the seam $(0,1)$ and even retained parity, the two largest distinct eigenvalues of the unmarked record at one time unit have ratio $\exp[-2n\gamma_\lambda(\pi/n)/L]$, $n=4NL$. For $D_*$ the ratio is $\exp[-2\pi/L]$.

**Proof.** Here $\alpha=0$, so no line has zero cost. Even retained parity requires even discarded parity, so the discarded factor is common. The cost increases with $\lvert r\rvert$, and the least nonzero one is two flips at $\lvert r\rvert=\tfrac12$. For $\widehat D^{\lambda,N}$ note that on this seam $v^T_r=1$ for $\lvert r\rvert\ge2L$ in S1 step 3. The two blocks are then conjugate by a unitary of the retained factor that preserves parity.

**⟨1⟩2.** If either record equals $D_*$, then $\gamma_\lambda(k)=k$ at $k=\pi/(4NL)$ for every $L\ge1$.

**Proof.** Compare the two ratios of ⟨1⟩1 at each $L$.

**⟨1⟩QED.** The function $2\operatorname{arsinh}[\sin(k/2)(1+4\lambda\sin^2(k/2))]$ is real analytic on $\mathbb R$ and equals $\gamma_\lambda$ on $[0,\pi]$. By ⟨1⟩2 it would agree with $k$ on a sequence tending to zero, hence everywhere. It is bounded, a contradiction. By PR150.6 and S1, $D_*$ is the only record in either closed set fixed by some $\mathscr R_s$ with $s\ge2$, since the orbit of a fixed record is constant.

## Scope to carry forward

**True conclusions.** For a finite group with its regular doubled flavour, there is an explicit rule on fixed finite variables that the step (8) reproduces exactly on all marked words. The rule keeps noncommuting flux letters, their products and adjoints, line exchange and probes on $\mathcal P_L$. All listed seeds flow to it, uniformly in shape. It determines the positive semigroup and the letters.

**Not concluded.**

- That the step selects this record. The zero, the slope, the scalar, the rescaling and the family are supplied.
- Stability of $D_*$ outside the listed family, or any mechanism for another category or a nontrivial associator.
- An effect of noninvertible fusion on the retained dynamics. That is the claim of PR150.7.
- Conformality, a word net, a microscopic Hamiltonian, a marked turn or any PR1 condition. The module makes no such claim.
- Locality of the return. The shell trace acts on momentum slots.

## Imports and omissions

| Import | Use | Status here |
|---|---|---|
| [PR150.1–3](../../../reconstruction/branching-return/rows.md), `a309daff…` | Row, eigenvectors, common scalar, heat limits, scalar turn | [Accepted earlier](rows-opus.md) with clarifications. The formulas used here were compared again. The bend in F23.1 does not enter PR150.4–6 separately. |
| [W66 §1](../../../flux-exchange.md), `ad4a3dcc…` | Grading and braiding (1) | Convention compared with (11). The rest was not used. |
| CAR, Fock occupation, trace-norm products, partial trace | Throughout | Standard facts, rederived where the constants matter. |

Not reviewed: PR150.7 and the files `channels.md` and `readout.md`, which appeared while this report was in progress, the missing guide, and PR149. No numerics and no test suite were run. Scripts only hashed files and checked links. No source file was edited.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for PR150.4–6 at the study hash above. S1–S3 are the referee's own proposals and need review by another model. Any later change to the study file needs a new check.

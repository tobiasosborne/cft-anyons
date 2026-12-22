# Does a small ring already see the vacuum of every larger ring?

**PR146 · 22 December 2026.** By Claude Opus 5.6. **Proposed and unreviewed.** Closed early, on the owner's decision to put the existence of a conformal transfer fixed point first. **Auxiliary only.** Everything here is conditional on a supplied interaction with the turn hypothesis (R) of [PR10](../pressure.md). It selects no interaction and does not address PR0.

The assignment was the conjecture in [PR136, part II §5](../scale-selection/vacuum.md#5-open), which passes the vacuum energy law from short scales to the size of the ring. **The conjecture is not proved.** This note keeps two things.

- **A comparison of vacua, §1.** On a segment shorter than half of a ring of $n$ cells, the vacuum of every larger ring has the same expectations as a reflection average of one state on the $n$ ring. That state has energy at most a fixed constant above the ground. Its proof is short and uses (R) alone.
- **A correction, §2.** The constant $4\pi^2m$ claimed there for the logarithmic mean of $a_n$ does not follow from the structure used to motivate it. It should not be relied on.

## 1. Comparison of vacua

**Inputs.** The setting and notation of [PR10 §§1–2](../pressure.md), with (R) only. All ring sizes are even and sufficiently large.

- $K_{1,n}$ is the unit puncture on $n$ cells and $L_n$ acts on it. Its top there is $\Lambda_n$ by T-A. Put $D_n=n(\Lambda_n-L_n)$.
- $f,K$ are the constants of T-B (3), and $a_n=n(\Lambda_n-nf)$, so $|a_n|\le K$.
- $\omega_n$ is the normalised trace on the top eigenspace of $L_n$ in $K_{1,n}$.
- $k$ is even and $2k\le n\le m$. $I$ is a segment of cells inside a band of $k$ cells, with the fixed padding of [PR11 W1](../windows.md#1-a-quantitative-change-of-circumference) step 2. $I^{\rm r}$ is its mirror image in the adjacent band. The two bands have $2k$ cells, and are placed in the same way on both rings.
- A word on $I$ is an element $X$ of the word algebra of $I$. Its reflection $X^{\rm r}=(X^*)^\vee$ is a word on $I^{\rm r}$. On self-adjoint words $X\mapsto X^{\rm r}$ is real linear.
- For a self-adjoint operator $Z$ on $K_{1,n}$, $\operatorname{top}(Z)$ is its largest eigenvalue.

**Output J.**

1. For every self-adjoint word $X$ on $I$, of any norm,
$$
 \operatorname{top}(L_m-X-X^{\rm r})-mf\ \le\ \operatorname{top}(L_n-X-X^{\rm r})-nf .          \tag{1}
$$
   In particular $a_n\ge0$.
2. For every state $\varphi$ on $K_{1,m}$ there is a state $\rho$ on $K_{1,n}$ with $\rho(X+X^{\rm r})=\varphi(X+X^{\rm r})$ for all self-adjoint words $X$ on $I$, and $nf-\rho(L_n)\le mf-\varphi(L_m)$.
3. There is a state $\rho$ on $K_{1,n}$, depending on $m$, with
$$
 \omega_m(X)=\tfrac12\rho(X+X^{\rm r})\ \text{ for all self-adjoint words $X$ on $I$},\qquad \rho(D_n)\le a_n-\tfrac nm a_m\le K .   \tag{2}
$$
4. Let $b>0$ and let $0\le X\le1$ be a word on $I$ with $\tau=\operatorname{Tr}_{K_{1,n}}(e^{-bD_n}X)\in(0,1)$. Then for **every** even $m\ge n$
$$
 \omega_m(X)\le2\tau^{1/2}+\frac{4bK}{\log(1/\tau)} .                                              \tag{3}
$$

**⟨1⟩1.** Fix $T>0$ and a self-adjoint word $X$. For each sufficiently fine mesh there are matrices $S_w=S_w^*$ and $V_w$ in the turned punctures $w$, independent of $l$, such that for every even $l\ge2k$, as the mesh is removed,
$$
 \sum_w\frac{d_w}{\mathcal D}\operatorname{Tr}\big(S_w^{\,l-2k}V_w^*V_w\big)\longrightarrow
   \Phi_l:=e^{-Tfl}\operatorname{Tr}_{K_{1,l}}e^{T(L_l-X-X^{\rm r})} .                              \tag{4}
$$

> **⟨2⟩1.** Insert $1-\epsilon X$ on $I$ and $1-\epsilon X^{\rm r}$ on $I^{\rm r}$ once in each of the $M$ periods of T-A step 1, at one fixed cut of the period, $\epsilon=T/M$. The forward traces on $K_{1,l}$, times $e^{-Tfl}$, tend to $\Phi_l$.
>
> **Proof.** A period is $1+\epsilon(L_l-X-X^{\rm r})+O_l(\epsilon^2)$ in norm at fixed $l,T,X$. Telescope as in T-A step 1.
>
> **⟨2⟩2.** The first band of $k$ columns reads as one turned matrix $V_w$ and the mirrored band as $V_w^*$. The other $l-2k$ columns read as $S_w^{\,l-2k}$, with $S_w=e^{-Tf}R_w$ from T-A.
>
> **Proof.** This is PR11 W1 step 2, ⟨2⟩1–⟨2⟩2, with one coupon in every period in place of a single one. The coupons lie strictly between the two split columns bounding the band. They sit at $M$ separate times, and the seam of the turned circle is put at a time between two of them. Composition of strips is matrix composition by [A52.1](../../turned-ring.md). The adjoint reflects each coupon at unchanged time, and $(1-\epsilon X)^{\rm r}=1-\epsilon X^{\rm r}$ since $X=X^*$ and $\epsilon$ is real.
>
> **⟨2⟩QED.** Apply the row of $C^{-1}$ at the unit, which is $d_w/\mathcal D$ by the inputs of PR10 §1.

**⟨1⟩2.** For every sufficiently large even $l$ there is $c_l<\infty$ independent of $T,X,w$ with $\limsup_{\rm mesh}\|S_w\|\le(c_l\,e^{TK/l})^{1/l}$.

**Proof.** $S_w$ is Hermitian and $l$ is even, so $\|S_w\|^l\le\operatorname{Tr}S_w^l$. Its mesh limit is $e^{-Tfl}G_w(l,T)\le C\,e^{-Tfl}F_1(l,T)$ by the entry bounds on $C$ and $F_z\le d_zF_1$ in T-A. This is at most $C\dim(K_{1,l})\,e^{T(\Lambda_l-fl)}$. Use T-B (3).

**⟨1⟩3.** Item 1 holds.

**Proof.** $m-n$ and $n-2k$ are even and nonnegative, so $0\le S_w^{\,m-2k}\le\|S_w\|^{m-n}S_w^{\,n-2k}$. Take the trace against $V_w^*V_w\ge0$, sum over $w$ and remove the mesh by steps 1–2. This gives $\Phi_m\le(c_le^{TK/l})^{(m-n)/l}\,\Phi_n$. At fixed $m,n,l,X$ take $T^{-1}\log$ and let $T\to\infty$. The left side of (1) is at most its right side plus $(m-n)K/l^2$. Now let $l\to\infty$. For $X=0$, (1) reads $a_m/m\le a_n/n$, and $a_m/m\to0$ as $m\to\infty$ by T-B (3).

**⟨1⟩4.** Item 2 holds.

> **⟨2⟩1.** Let $\mathcal W$ be the real space of self-adjoint words on $I$. The set $\mathcal K\subset\mathcal W^*\times\mathbb R$ of pairs $(q,t)$, for which some state $\rho$ on $K_{1,n}$ has $q(X)=\rho(X+X^{\rm r})$ on $\mathcal W$ and $t\ge nf-\rho(L_n)$, is convex and closed.
>
> **Proof.** The state space is convex and compact, and the conditions are affine and continuous in $\rho$.
>
> **⟨2⟩2.** Suppose the pair $(q_\varphi,t_\varphi)$ given by $\varphi(X+X^{\rm r})$ and $mf-\varphi(L_m)$ is not in $\mathcal K$. Then for some $X\in\mathcal W$
> $$
>  \min_\rho\,\rho\big(nf-L_n+X+X^{\rm r}\big)>\varphi\big(mf-L_m+X+X^{\rm r}\big).
> $$
> **Proof.** Separate strictly by a functional $(q,t)\mapsto q(X)+st$. Since $t$ is unbounded above on $\mathcal K$, $s\ge0$. If $s=0$, the strict inequality persists for small $s>0$, as $nf-\rho(L_n)$ is bounded on states. So take $s>0$ and divide by $s$, replacing $X$ by $X/s$.
>
> **⟨2⟩QED.** The left side is $nf-\operatorname{top}(L_n-X-X^{\rm r})$ and the right side is at least $mf-\operatorname{top}(L_m-X-X^{\rm r})$. This contradicts (1).

**⟨1⟩5.** For every word $X$ on $I$, every even $l\ge2k$ and $T>0$, $\operatorname{Tr}_{K_{1,l}}(e^{TL_l}X^{\rm r})$ is the complex conjugate of $\operatorname{Tr}_{K_{1,l}}(e^{TL_l}X)$. If $X=X^*$ then the two are equal, and $\omega_l(X^{\rm r})=\omega_l(X)$.

**Proof.** With one insertion, W1 step 2 gives matrices $V'_w$ for $X$ and $V_w'^*$ for $X^{\rm r}$. The traces are the limits of $\sum_w(d_w/\mathcal D)\operatorname{Tr}(S_w^{\,l-k}V'_w)$ and of the same with $V_w'^*$, up to one real factor. For $X=X^*$ the first trace is real. Divide by the partition function and let $T\to\infty$.

**⟨1⟩6.** Item 3 holds.

**Proof.** Apply step 4 to $\varphi=\omega_m$ and use step 5 at $l=m$. Then $\rho(D_n)=a_n+n\big(nf-\rho(L_n)\big)\le a_n+n(mf-\Lambda_m)=a_n-\frac nma_m$. Use $a_m\ge0$ from step 3.

**⟨1⟩QED.** Item 4 holds.

**Proof.** Let $E>0$ and $P=1_{[0,E]}(D_n)$. For $0\le X\le1$, $X\le2PXP+2(1-P)$. By (2), $\rho(1-P)\le K/E$. Also $\rho(PXP)\le\operatorname{Tr}(PX)\le e^{bE}\operatorname{Tr}(e^{-bD_n}X)=e^{bE}\tau$. The same holds for $X^{\rm r}$, since $0\le X^{\rm r}\le1$ and it has the same $\tau$ by step 5. Hence $\omega_m(X)\le2e^{bE}\tau+2K/E$. Take $E=\log(1/\tau)/(2b)$. ∎

**What J says.** Take words $X_j$ on fixed proportions below one half of rings $n_j\to\infty$. If their thermal weight $\tau$ on the $n_j$ ring tends to zero, then so does their expectation in the vacuum of all rings $m\ge n_j$, uniformly in $m/n_j$. The [comparisons at bounded ratio](../sparse-wave/transfer.md) of PR138 SW1 have constants and exponents which depend on the ratio. Here there is no loss as $m/n\to\infty$, at the price of a logarithmic modulus.

**What J does not say.** It gives no converse, from the large ring to the small one. It concerns the unit puncture and ground states only. It is not shown that the limiting vacuum is faithful on the visible part of the local algebra. The heat bound (H) is not used, and without it (3) can be empty because $\tau$ need not stay bounded.

**Step for a referee to check first.** Step 1 ⟨2⟩2 extends the turned reading of PR11 W1 from one inserted coupon to one in every period.

## 2. Correction to the conjectured constant

This section corrects an open claim. It is a structural check in the continuum and no lattice example.

**The claim.** PR136 part II §5 conjectures, for profiles tending to one component $m\delta_u$, that the logarithmic means of $a_n$ and $c_n$ both tend to $4\pi^2m$.

**What the algebra allows.** Suppose that on the limiting ring the first two mode responses have the form $s_1=\Gamma+r$, $s_2=4\Gamma+r$ with $\Gamma=4\pi^2m$. This is what a wave law together with a local commutator would give. Then $c=(s_2-4s_1)/3=-r$. If also $c=a$, then
$$
 s_1=4\pi^2m-a\ \ge0 .                                                                             \tag{5}
$$
So $c=a$ and $a=4\pi^2m$ are different statements. The second needs in addition that the first mode response vanishes.

**Why it can fail.** Let $J$ be a current with $[J_p,J_q]=p\,\delta_{p+q,0}$ and $[L_p,J_q]=-qJ_{p+q}$, and let $\alpha$ be real. The modes $L'_p=L_p+i\alpha pJ_p$ satisfy
$$
 [L'_p,L'_q]=(p-q)L'_{p+q}+\Big(\frac c{12}(p^3-p)+\alpha^2p^3\Big)\delta_{p+q,0},\qquad (L'_p)^*=L'_{-p},\quad L'_0=L_0 .
$$
Changing the energy density by the derivative of a current thus leaves the Hamiltonian and its Casimir energy alone. It raises the coefficient of $p^3$, which the short-distance law reads, from $c/12$ to $c/12+\alpha^2$. It also gives $\|L'_{-1}\Omega\|^2=\alpha^2\ne0$. The wave law at speed $u$ and the equality $c=a$ survive, in agreement with (5). A symmetry of the interaction which excludes the term, such as a charge conjugation reversing $J$, or the absence of a level at momentum $\pm1$ and energy $2\pi u$ in the units of $D_n$, would remove it. Neither is among (R), (H), (G). I have not constructed an interaction with (R) that shows this term, so the conjecture is unsupported in its constant and not refuted on the lattice.

**Replacement, open.** Under the same hypotheses the logarithmic mean of $c_n-a_n$ tends to zero, that of $a_n$ is at most $4\pi^2m$, and $4\pi^2m-a_n$ equals the first mode response $s_{1,n}$ in mean. The application to drift in PR136 E uses only the first of these. None of them is proved.

## 3. Where the attempt stopped

The intended route was to show that the defect $(\partial_\tau^2+u^2\partial_x^2)h$, which has no weight in the vacuum far below the ring size, vanishes as a local operator on the ring. J supplies the comparison of vacua. The following steps were **not** done.

1. **Faithfulness.** Show that an element of a local algebra annihilating the limiting large-ring vacuum also vanishes on the visible part $QH$ of [PR137.7](../charged-recovery/component.md). J makes that vacuum a small perturbation at bounded energy and does not make it faithful. This is the main gap.
2. **Zero frequency.** PR136 H does not see energies $o(|k|)$. One more time derivative of the defect should remove them, and (G) should restore the statement on the ring ground.
3. **Range of scales.** PR136 H assumes $n\varepsilon/\log(1/\varepsilon)\to\infty$. The iterated limit, first $n\varepsilon$ fixed and then large, needs its own finite speed estimate.
4. **Local commutator.** The argument of [PR4 Q2–Q4](../wave.md) would have to be repeated without its hypothesis on the modes $\pm1$, and the constant in the bracket fixed from the large-ring vacuum.
5. **Hidden part.** Energy density on $1-Q$ is not controlled.

**Use for the transfer programme.** Step 3 of the proof of J uses only the column matrices $S_w,V_w$ at a fixed mesh, through $\operatorname{Tr}(S^{m-2k}V^*V)\le\|S\|^{m-n}\operatorname{Tr}(S^{n-2k}V^*V)$. That inequality needs a Hermitian column transfer and even lengths, and no Hamiltonian. Whether it helps with a transfer fixed point has not been examined.

**Diagnostics.** None were run. No numerical check of (1)–(3) was made.

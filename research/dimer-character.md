# The heat trace of the penalised dimer ring

*15 December 2026. W37. Argument by GPT-6.3 Astra, written by Sonnet 5.5 and checked independently by Opus 5.5. The estimates include the single short projector in the W31 corollary. See the [review](reviews/dimer-character.md).*

**Question.** [W31](dimer-spectrum.md) shows that the penalised ring is exactly free on the stable dimer labels and has a diverging scaled gap on their complement. That gives norm convergence of the compressed heat. The full heat operator on $K_{1,n}=\mathrm{Hom}(1,Y^{\otimes n})$ is a different object, because the word spaces $M_p=\mathrm{Hom}(1,B^{\otimes p})$ have dimension of order $d^p$, which is exponential in the number of sites. Is the discarded part small in trace norm, so that the lattice partition function $\mathrm{Tr}\,e^{-tK_n}$ converges, and to what?

**Answer in brief.** Yes (W37), for every fixed $t>0$. Three lower bounds on $H_n-E_n$ are averaged. They are hopping alone, the uniform gap off the dimer lines and the cost of ordered words. The three right sides commute and split over the blocks $(p,\lambda)$ into an orbital factor and a word factor. Eigenvalue order, not operator monotonicity of the exponential, turns the operator bound into a trace bound. The orbital factor is bounded uniformly in $n$, $p$ and the twist, since the one-body spectrum has a sine lower bound. For the word factor one keeps only the penalties inside disjoint blocks of a fixed length $l$ and passes to the categorical trace, which factorises. The two open ends of a dimer pattern bound the kernel of a block by $1+d^2$ in categorical dimension, whatever $l$. So the entropy per site is at most $\log(2+d^2)/l$, and one chooses $l$ so large, for the given $t$, that the gap beats it. On the two dimer bands the unstable words are dominated by a product at $t/2$. The result is
$$\big\|e^{-tK_n}-T_ne^{-tK}T_n^*\big\|_1=O_t(n^{-2}).$$
Consequently $\mathrm{Tr}\,e^{-(t-is)K_n}U_n^{r_n}$ converges, for rotations by multiples of four sites, to an explicit joint character. It is a parity-projected product over half-integer modes in the Neveu–Schwarz sector plus $2e^{-(t-is)/4}$ times a product over integer modes in the Ramond sector. The same convergence holds in the direct limit of [W32](dimer-tower.md). All of this holds both for the block penalties of [W28](dimer-gap.md) and for the single short penalty of the W31 Corollary, which is the preferred Hamiltonian there. Nothing is claimed uniformly as $t\to0$. No modular property of the limit is claimed or used.

## 1. Setting

*Category, ring and Hamiltonian* are those of W31 §1, with the trivial puncture. So $Y=1\oplus B$ with $B$ simple and self-dual, $d=d_B>1$, $K_{1,n}\cong\bigoplus_p\Lambda^p\mathbb C^n\otimes M_p$ through the unitary $\Theta$, and $n=4L$. The bend $C$ on $M_p$ has $C^p=1$ and spectral projections $\pi_\lambda$. On the block $(p,\lambda)$ one has $U_n=\Lambda^p(s_\gamma)\otimes1$ and $H^{\rm hop}_n=d\Gamma(h^\gamma)\otimes1$ with $\gamma=(-1)^{p-1}\lambda$ and $h^\gamma=-(s_\gamma+s_\gamma^*)$. The one-body eigenvalues are $\varepsilon_k=-2\cos k$ on the $n$ points $k\in\frac{2\pi}n(\alpha+\mathbb Z)$ with $\alpha$ fixed by $\gamma$.

*The penalty.* Let $S_k=\mathrm{ran}\,v^{(k)}_0\vee\mathrm{ran}\,v^{(k)}_1\subseteq B^{\otimes k}$ be the dimer subobject and $q_k=1-S_k$, as in [W28′](dimer-range.md) §1 and W28. Fix $b\ge4$ with $d^{\lfloor(b-1)/2\rfloor}>21.98$, the range of W28 item 5, and put $p_0=b^2-b$. The list of widths $\mathcal K$ is one of two.

- *Block list.* $\mathcal K=\{2b,2b+1,2b+2\}$, the penalties of W28 with every translate charged.
- *Short list.* $\mathcal K=\{r\}$ with $r=3$ if $d>\sqrt2$ and $r=4$ if $d=\sqrt2$, the single penalty of W28′ and of the W31 Corollary. By W28′ item 2 no other $d>1$ occurs.

Put $\ell=\max\mathcal K\le p_0$. For half-$E_8$ with $B=x$ one may take $b=7$, $p_0=42$ and $r=3$. For couplings $\mu_k>0$ put
$$F_n^\mu=\sum_{k\in\mathcal K}\mu_k\sum_{y=0}^{n-1}U^y(\pi_k\otimes1)U^{-y},\qquad\pi_k=i_B^{\otimes k}q_k\,i_B^{*\otimes k},\qquad H_n=H^{\rm hop}_n+F^\mu_n,$$
and $K_n=\frac n{4\pi}(H_n-E_n)$ with $E_n=-2\csc\frac\pi n$. Let $\mu_{\min}=\min_k\mu_k$ and $\mu_*=\min\{1,\mu_{\min}\}$ and let $F_n=F_n^{\mu=1}$.

*Words.* For $p\ge\ell$ and $i\in\mathbb Z_p$ let $q_k^{[i]}=C^{i-1}(q_k\otimes1)C^{1-i}$ and
$$T_p=\sum_{k\in\mathcal K}\sum_{i\in\mathbb Z_p}q_k^{[i]}\ \ge0,\qquad A_1=\bigoplus_{p\ge p_0}1\otimes T_p .$$
For $i\le p-k+1$ the term $q_k^{[i]}$ is $q_k$ on the letters $i,\dots,i+k-1$. Let $K_p=\mathrm{span}\{\eta_p,\zeta_p\}$ for even $p$, $K_p=0$ for odd $p$, with projection $\Pi_p$. Put $P=\bigoplus_{p\ge p_0}1\otimes\Pi_p$ and $P=0$ for $p<p_0$. Then $\Theta\,\mathrm{ran}\,P=D_n$ of W31, since $\mathrm{span}\{\chi_p^+,\chi_p^-\}=K_p$ by (N).

*Labels and limit operators.* The partial isometry $T_n$, the label space $\mathcal H$, the energy $K$ and the rotations $U_n^{r_n}$ with $4\mid r_n$ are those of W31 §1. To avoid a clash with the projection $P$ above, the limit momentum of W31 is written $\mathsf P$ here, with $\mathsf Pe_\lambda=\sum_{(\varepsilon,j)\in S}\varepsilon|j|\,e_\lambda$. The reference energies are $\delta_+=0$ and $\delta_-=\frac14$, and the label energy is $E(\lambda)=\delta_\sigma+E_0(\lambda)$ with $E_0=\sum|j|$.

*Categorical trace.* $\mathrm{tr}$ is the trace of the standard spherical structure of the unitary fusion category, so $\mathrm{tr}(Z)=\sum_cd_c\mathrm{Tr}_{\mathrm{Hom}(c,X)}Z$ for $Z\in\mathrm{End}(X)$, $\mathrm{tr}(Z_1\otimes Z_2)=\mathrm{tr}Z_1\,\mathrm{tr}Z_2$ and $\mathrm{tr}\,1_{B^s}=d^s$. These are standard and were not source-checked.

**Inputs.** Nothing else is assumed.

- **(N)** and the kernel statements of W28 items 2, 4 and 6, with W28′ items 1 to 3. For the short list also W28′ item 7 and the passage after it.
- **(W30)** The theorem of [W30](hopping-gap.md) for the list $\{q_k\}_{k\in\mathcal K}$, whose hypothesis (G) is checked in Lemma 0 below.
- **(W31)** Items 1 and 2 of W31, which use (N) and the kernel inclusion only. Its hypothesis (T) is not needed, since W30 item 3 replaces it.

## 2. Results

**Lemma 0 (the hypothesis (G) of W30).** For $p\ge p_0$ one has $\ker T_p=K_p$ and $T_p\ge a(1-\Pi_p)$, with $a=1-2\varepsilon_{28}$ for the block list and $a=\frac{c'}2(1-2\varepsilon_{28})$ for the short list, with $c'$ the constant $c$ of W28′ item 5. Hence the theorem of W30 applies to $\{q_k\}_{k\in\mathcal K}$ with $\ell\le p_0$, and so do items 1 and 2 of W31.

**Lemma A (orbital sums).** Let $\theta>0$ and let $\gamma\in U(1)$ be any twist. Then
$$\mathrm{Tr}_{\Lambda(\mathbb C^n)}e^{-\theta(d\Gamma(h^\gamma)-E_n)}\le\Big[2\prod_{i\ge1}\big(1+e^{-8\theta i/n}\big)\Big]^4 .$$
With $\theta=tn\kappa_3$ the right side is $\Xi_t$ below and does not depend on $n$, $p$ or $\gamma$.

**Lemma B (blocks).** Let $l\ge\ell$ and $\Phi_l=\sum_{k\in\mathcal K}\sum_{i=0}^{l-k}1_{B^i}\otimes q_k\otimes1_{B^{l-k-i}}\in\mathrm{End}(B^{\otimes l})$.

1. $\ker\Phi_l=S_l$ and $\mathrm{tr}\,S_l\le1+d^2$, whatever $l$.
2. The least non-zero eigenvalue $c_l$ of $\Phi_l$ is positive and depends only on $\mathcal C$, $B$, $b$ and $l$.
3. For $p\ge l$ and $\vartheta\ge0$,
$$\mathrm{Tr}_{M_p}e^{-\vartheta T_p}\le d^{\,l-1}\big(1+d^2+d^{\,l}e^{-c_l\vartheta}\big)^{\lfloor p/l\rfloor},$$
and $\mathrm{Tr}_{M_p}1\le d^p$ for every $p$.

**Lemma C (unstable dimer words).** For each band $\sigma$ the words of $D_n^\sigma$ with some flipped mode at distance at least $\frac{3\pi}8$ from $\pm\frac\pi2$ carry
$$\mathrm{Tr}_{D_n^\sigma\ominus\mathcal S_n^\sigma}e^{-tK_n}\le\Xi'_t\,e^{-tn/14}.$$

**Theorem W37.** Assume (N), W28, W28′ and the W30 theorem. Let $\kappa_1=\frac{\mu_*C_*^{-2}}{12\pi}$, $\kappa_2=\frac{\mu_*c}{12\pi}$ and $\kappa_3=\frac1{12\pi}$, with $C_*$ and $c$ of W30 for the list $\{q_k\}$. Put
$$\Xi_t=\Big[2\prod_{i\ge1}\big(1+e^{-\frac{2ti}{3\pi}}\big)\Big]^4,\qquad\Xi'_t=\Big[2\prod_{i\ge1}\big(1+e^{-\frac{ti}\pi}\big)\Big]^4 .$$
Fix $t>0$ and choose an integer $l\ge p_0$ with $\log(2+d^2)\le\frac12\kappa_2tl$. For all large $n=4L$ the following hold.

1. *Domination.* On $K_{1,n}$, with commuting operators $A_1$, $A_2=1-P$ and $A_3=H^{\rm hop}_n-E_n$,
$$K_n\ \ge\ n\,(\kappa_1A_1+\kappa_2A_2+\kappa_3A_3).$$
2. *Discarded heat.* The space $\mathcal S_n^\perp=\mathrm{ran}(1-T_nT_n^*)$ reduces $K_n$, and once $d^le^{-c_l\kappa_1tn}\le1$
$$\mathrm{Tr}_{\mathcal S_n^\perp}e^{-tK_n}\ \le\ (n+1)\,\Xi_t\,d^{\,l}\,e^{-\kappa_2tn/2}+2\,\Xi'_t\,e^{-tn/14}.$$
3. *Trace norm.* With $\Gamma_t=t\sum_\lambda\big(\tfrac14+\tfrac{2\pi^2}3E(\lambda)^3\big)e^{-0.78\,tE_0(\lambda)}<\infty$,
$$\big\|e^{-tK_n}-T_ne^{-tK}T_n^*\big\|_1\le\frac{\Gamma_t}{n^2}+(n+1)\Xi_td^le^{-\kappa_2tn/2}+2\Xi'_te^{-tn/14}.$$
4. *Character.* For $t>0$, $s,x\in\mathbb R$ put $u_\pm=e^{-(t-is)\mp ix}$ and $u_\pm^r=e^{-r((t-is)\pm ix)}$. Then $\mathrm{Tr}_{\mathcal H}e^{-(t-is)K-ix\mathsf P}=\chi_++\chi_-$ with
$$\chi_+=\tfrac12\Big[\prod_{r\in\mathbb N-\frac12}(1+u_+^r)^2(1+u_-^r)^2+\prod_{r\in\mathbb N-\frac12}(1-u_+^r)^2(1-u_-^r)^2\Big],$$
$$\chi_-=2\,e^{-(t-is)/4}\prod_{m\ge1}(1+u_+^m)^2(1+u_-^m)^2 .$$
5. *Lattice traces.* If $4\mid r_n$ and $2\pi r_n/n\to x$, then for every $s$ and $x$
$$\mathrm{Tr}_{K_{1,n}}\,e^{-(t-is)K_n}U_n^{r_n}\longrightarrow\chi_+(t,s,x)+\chi_-(t,s,x),$$
and $\|e^{-(t-is)K_n}U_n^{r_n}-T_ne^{-(t-is)K-ix\mathsf P}T_n^*\|_1\to0$.
6. *Direct limit.* Assume the hypotheses of [W32](dimer-tower.md). Then along $n_j$, $\|J_ne^{-(t-is)K_n}U_n^{r_n}J_n^*-We^{-(t-is)K-ix\mathsf P}W^*\|_1\to0$, so the compressed lattice heat converges in trace norm in $\mathcal K$. For the $I_0$ choice of [W32′](dimer-complement.md) the limit heat vanishes on an infinite-dimensional complement.
7. *Normalisations.* With $e_\infty=-\frac2\pi$ one has $\frac n{4\pi}(E_n-e_\infty n)\to-\frac1{12}$, and the same quantity for the Ramond reference energy $-2\cot\frac\pi n$ tends to $\frac16$. Their difference is $\delta_n^-\to\frac14$. So the extensively subtracted operator $\frac n{4\pi}(H_n-e_\infty n)$ equals $K_n$ plus a constant tending to $-\frac1{12}$. That constant is not part of the theorem.

**Jacobi products** (a change of notation, not needed in the proof). Use [DLMF 20.5.1–4](https://dlmf.nist.gov/20.5#i) at $z=0$, with nome $e^{i\pi\tau}$, and [DLMF 23.15.9](https://dlmf.nist.gov/23.15#E9) for the eta function. The first product differentiated at zero gives $\eta(\tau)=e^{i\pi\tau/12}\prod_{m\ge1}(1-e^{2\pi im\tau})$. With $\tau=\frac{-x+it}{2\pi}$, $s=0$ and the Jacobi functions $\vartheta_\nu$ and $\eta$ of $\tau$,
$$\chi_+=e^{-t/12}\frac{|\vartheta_3|^2+|\vartheta_4|^2}{2|\eta|^2},\qquad\chi_-=e^{-t/12}\frac{|\vartheta_2|^2}{2|\eta|^2}.$$
The first coefficients at $x=s=0$ are, in powers of $q=e^{-t}$, for $\chi_+$ the numbers $1,6,17,38,84,172,325,594$ at $q^0,\dots,q^7$ and, for $\chi_-$, $q^{1/4}$ times $2,8,20,48,102,200,380,688$.

## 3. Proofs

**Weyl step.** If $A\ge B$ on a finite-dimensional space then $\lambda_k(A)\ge\lambda_k(B)$ for all $k$ by Courant–Fischer, so $\mathrm{Tr}\,e^{-A}\le\mathrm{Tr}\,e^{-B}$. The operator inequality $e^{-A}\le e^{-B}$ can fail. The same holds on a subspace reducing both.

**Lemma 0.** For the block list fix a split of $p$ into blocks of $b$ and $b+1$ (W28 item 1). The $q^{(i)}$ of W28 are $q_{l_i}$ with $l_i\in\mathcal K$ placed at distinct windows, so each is a distinct term of $T_p$ and $T_p\ge G_p=\sum_iq^{(i)}$. W28 item 4 gives $G_p\ge(1-2\varepsilon_{28})(1-\Pi_p)$ and item 2 gives $\ker G_p=K_p$. By W28 item 6 every $C^{i-1}(q_k\otimes1)C^{1-i}$ kills $K_p$, so $\ker T_p\supseteq K_p$, hence $\ker T_p=K_p$ and $T_p\ge a(1-\Pi_p)$. Then $p_0=b^2-b\ge2b+2$, and (G) holds. Items 1 and 2 of W31 need only $\eta_p,\zeta_p\in\ker T_p$ and (N). For the short list W28′ item 7 with the passage gives $\ker T_p=K_p$ and $T_p\ge\frac{c'}2(1-2\varepsilon_{28})(1-\Pi_p)$ for $p\ge\max(p_0,2b)=p_0$. This is W30 item 5. $\square$

**Lemma A.** The negative-sea shift gives $\mathrm{Tr}\,e^{-\theta(d\Gamma-E_n)}=e^{\theta(E_n-E_\gamma)}\prod_k(1+e^{-\theta|\varepsilon_k|})$ with $E_\gamma=\sum_{\varepsilon_k<0}\varepsilon_k\ge E_n$ by W30 Lemma 1. Assign each of the $n$ points $k$ to a nearest zero $z$ of $\cos$, that is $\pm\frac\pi2$. Then $|k-z|\le\frac\pi2$ and $|\varepsilon_k|=2\sin|k-z|\ge\frac4\pi|k-z|$. On one side of $z$ the assigned points lie in a progression of spacing $\frac{2\pi}n$ starting at a non-negative offset, so the $i$th smallest, counted from $i=0$, has $|k-z|\ge\frac{2\pi i}n$ and $|\varepsilon_k|\ge\frac{8i}n$. There are four classes, two zeros and two sides, which gives the bound. $\square$

**Lemma B.** *Item 1.* By W28′ Step 5, $N_l=\bigwedge_iS_k^{[i]}$ has $N_k=S_k$ and $N_{l+1}=(N_l\otimes B)\wedge(B\otimes N_l)$. For $l+1\ge5$ this equals $S_{l+1}$ by W28′ item 1, so $N_l=S_l$ for every width $k\ge4$, and in particular for the three widths of the block list. For the short list $N_l=S_l$ for $l\ge r$ is W28′ item 3, which needs $d>\sqrt2$ when $r=3$. A sum of positive operators has the meet of the kernels as its kernel, so $\ker\Phi_l=S_l$. Next $\mathrm{Hom}(c,S_l)=v_0\mathrm{Hom}(c,B^{s_0})+v_1\mathrm{Hom}(c,B^{s_1})$ with $s_0=l\bmod2$ and $s_1=2-s_0$. Multiply the dimensions by $d_c$ and sum, which gives $\mathrm{tr}S_l\le d^{s_0}+d^{s_1}\le1+d^2$. *Item 2.* $\Phi_l$ lies in a finite-dimensional algebra and does not involve $n$. *Item 3.* Choose $m=\lfloor p/l\rfloor$ consecutive blocks of $l$ letters and let $r'=p-ml<l$. Every term of $\Phi_l$ placed in a block is an ordered term of $T_p$, and these terms are distinct and positive, so $T_p\ge X=\sum_\beta\Phi_l[\beta]$ on $M_p$. By the Weyl step $\mathrm{Tr}_{M_p}e^{-\vartheta T_p}\le\mathrm{Tr}_{M_p}e^{-\vartheta X}$. The block terms act on disjoint tensor factors in $\mathrm{End}(B^p)$, so $e^{-\vartheta X}=e^{-\vartheta\Phi_l}\otimes\cdots\otimes e^{-\vartheta\Phi_l}\otimes1_{B^{r'}}$. For $Z\ge0$ one has $\mathrm{Tr}_{M_p}Z\le\mathrm{tr}Z$, since $d_1=1$ and the other terms are non-negative. So the trace factorises into $\mathrm{tr}(e^{-\vartheta\Phi_l})^m\,d^{r'}$. Since $\Phi_l\ge c_l(1-S_l)$,
$$\mathrm{tr}\,e^{-\vartheta\Phi_l}\le\mathrm{tr}S_l+e^{-c_l\vartheta}\,\mathrm{tr}(1-S_l)\le1+d^2+d^le^{-c_l\vartheta}.$$
The last claim is $\mathrm{Tr}_{M_p}1\le\mathrm{tr}\,1_{B^p}=d^p$. $\square$

**Lemma C.** By W31 item 1, on $D_n^\sigma$ the operator $K_n$ is free hopping on $\Lambda^{\rm even}$, and every plane-wave word is an eigenvector. A word is a subset $S$ of the $n$ grid points, with energy $\delta^\sigma_n+\sum_{m\in S}\epsilon_m$ and $\epsilon_m=\frac n{4\pi}|\varepsilon_m|=\frac n{2\pi}|\sin\frac{2\pi j}n|$, by the proof of W31 item 2. An unstable subset contains a point at distance $\ge\frac{3\pi}8$ from the Fermi points, with cost $\ge\frac n{2\pi}\sin\frac{3\pi}8>\frac n7$. So its energy is at least $\frac n{14}+\frac12\sum_S\epsilon_m$. Hence
$$\sum_{S\ \rm unstable}e^{-t\,E_n(S)}\le e^{-tn/14}\prod_m\big(1+e^{-\frac t2\epsilon_m}\big)\le e^{-tn/14}\,\Xi'_t,$$
where the last product is bounded as in Lemma A, now with $\epsilon_m\ge\frac{2i}\pi$ and $\frac t2$ in place of $t$. $\square$

**Theorem, item 1.** $F_n^\mu\ge\mu_{\min}F_n$ and $H^{\rm hop}_n\ge E_n$ (W30 item 1) give $H_n-E_n\ge\mu_*(H^{\rm hop}_n+F_n-E_n)$. By W30 items 4 and 3, $H^{\rm hop}_n+F_n-E_n$ is at least $C_*^{-2}A_1$ and at least $c\,A_2$, and by $F_n\ge0$ it is at least $A_3$. Averaging the three lower bounds gives $H_n-E_n\ge\frac13(\mu_*C_*^{-2}A_1+\mu_*cA_2+A_3)$. The operators commute because $T_p$ and $\Pi_p$ commute with $C$, hence with each $\pi_\lambda$, and $A_3$ acts on the first tensor factor only. $\square$

**Item 2.** $K_n$ reduces $D_n$ (W31 item 1), and so does $\mathcal S_n$. So $\mathcal S_n^\perp=(D_n\ominus\mathcal S_n)\oplus D_n^\perp$ with $D_n^\perp=\Theta\,\mathrm{ran}(1-P)$. On $D_n^\perp$ both sides of item 1 reduce, so by the Weyl step and $A_2=1$ there,
$$\mathrm{Tr}_{D_n^\perp}e^{-tK_n}\le e^{-\kappa_2tn}\sum_{p=0}^n\sum_\lambda\mathrm{Tr}_{\Lambda^p}e^{-tn\kappa_3(d\Gamma(h^{\gamma_\lambda})-E_n)}\ \mathrm{Tr}_{M_{p,\lambda}}e^{-tn\kappa_1T_p},$$
with $T_p=0$ for $p<p_0$. By Lemma A each orbital factor is at most $\Xi_t$, and $\sum_\lambda\mathrm{Tr}_{M_{p,\lambda}}=\mathrm{Tr}_{M_p}$. For $p<l$ Lemma B gives $\mathrm{Tr}_{M_p}\le d^l$. For $p\ge l$ take $\vartheta=tn\kappa_1$ and $n$ so large that $d^le^{-c_l\vartheta}\le1$. Then the trace is at most $d^{l-1}(2+d^2)^{p/l}\le d^le^{\kappa_2tn/2}$, by the choice of $l$ and $p\le n$. Summing the $n+1$ values of $p$ gives the first term. The second term is Lemma C for the two bands. $\square$

**Item 3.** On $\mathcal S_n$ the operator is diagonal, with entries $e^{-tE_n(\lambda)}-e^{-tE(\lambda)}$ over the stable labels. By $|e^{-a}-e^{-b}|\le|a-b|e^{-\min(a,b)}$ and W31 item 2, which gives $\min\ge0.78E_0$ and $|E_n(\lambda)-E(\lambda)|\le n^{-2}(\frac14+\frac{2\pi^2}3E(\lambda)^3)$, each entry is at most $tn^{-2}(\frac14+\frac{2\pi^2}3E^3)e^{-0.78tE_0}$. The sum over all labels is finite because $\sum_\lambda e^{-sE_0(\lambda)}$ is bounded by a product of the type in Lemma A for every $s>0$. On $\mathcal S_n^\perp$ the operator is $e^{-tK_n}\ge0$, so its trace norm is its trace, bounded by item 2. $\square$

**Item 4.** The labels are the finite subsets $S$ of modes of even cardinality, with weight $\prod_{m\in S}w_m$ and $w_{(\varepsilon,j)}=e^{-(t-is)|j|-ix\varepsilon|j|}$, times the offset $e^{-(t-is)\delta_\sigma}$. Restriction to even cardinality is $\frac12[\prod(1+w)+\prod(1-w)]$, and $\sum|w|<\infty$ for $t>0$. In the NS sector $j\in\mathbb Z+\frac12$, and for each $\varepsilon$ and each $r=|j|$ there are two modes $j=\pm r$. In the R sector $j\in\mathbb Z$. For $m\ge1$ the modes are two per $\varepsilon$, and $j=0$ gives two modes of weight $1$. The signed product contains the factor $(1-1)^2=0$, so the projection is half of the unsigned product, which is $4\prod_{m\ge1}$. This gives $2\prod$ in $\chi_-$. $\square$

**Item 5.** The operator $e^{-(t-is)K_n}U_n^{r_n}$ is diagonal on $\mathcal S_n$ with entries $a_n(\lambda)=e^{-(t-is)E_n(\lambda)-i\frac{2\pi r_n}n\mathsf P(\lambda)}$, by W31 item 2 and $4\mid r_n$. It is bounded in modulus by $e^{-tE_n}$ on $\mathcal S_n^\perp$, so $|\mathrm{Tr}_{\mathcal S_n^\perp}|\le\mathrm{Tr}_{\mathcal S_n^\perp}e^{-tK_n}\to0$. Pointwise $a_n(\lambda)\to a(\lambda)$ and $|a_n|\le e^{-0.78tE_0}$, which is summable, so dominated convergence gives the convergence of the sum over stable labels to $\chi_++\chi_-$ and of $\sum_\lambda|a_n(\lambda)-a(\lambda)|$ to $0$. The trace norm of a block diagonal operator is the sum of those of its blocks, and the block on $\mathcal S_n^\perp$ has trace norm at most the discarded heat. $\square$

**Item 6.** The vectors $J_nT_ne_\lambda$ and $J_n\tilde T_ne_\lambda$ differ by a phase and span the same rank-one operator. Item 5 and the bound $\||u\rangle\langle u|-|v\rangle\langle v|\|_1\le\|u-v\|(\|u\|+\|v\|)$ give a sum over $\lambda$ of terms tending to $0$ and dominated by $2e^{-0.78tE_0}$, because $J_n\tilde T_ne_\lambda\to We_\lambda$ by W32 item 4. The $\mathcal S_n^\perp$ part is the discarded heat of item 2, and $J_n$ is an isometry. $\square$

**Item 7.** $\csc x=x^{-1}+\frac x6+O(x^3)$ gives $\frac n{4\pi}E_n=\frac n{4\pi}e_\infty n-\frac1{12}+O(n^{-2})$. Likewise $\cot x=x^{-1}-\frac x3+O(x^3)$ gives $\frac n{4\pi}(-2\cot\frac\pi n)=\frac n{4\pi}e_\infty n+\frac16+O(n^{-2})$. $\square$

## 4. Scope and what is not claimed

- *Conditional.* The theorem rests on W28, W28′, W30 and W31 items 1 and 2, each read by a model other than its writer. Item 6 also needs W32 and through it W20. Their register status is the coordinator's to set.
- *The penalty.* $q_k=1-S_k$ for the widths of one of the two lists, with positive couplings. Other positive contractions are not covered, since the block kernel is used. For $d=\sqrt2$ the short list is width $4$, because $q_3=0$ there.
- *Constants.* $c_l$ is positive and not estimated. The choice $l=l(t)$ grows like $1/t$, so $n_t$ and the bounds degenerate as $t\to0$. Nothing is claimed for $t=0$, for real time alone or for any statement uniform in $t$.
- *Trace norm and real time.* Real time $e^{isK_n}$ and rotations are unitary and have no trace-norm limit alone. The statements are for $e^{-tK_n}$ times a unitary with $t>0$.
- *Range of $W$.* Item 6 compresses to $\mathrm{ran}\,J_n$. It does not decide whether $W$ is onto, since high-energy vectors orthogonal to $\mathrm{ran}\,W$ would carry no heat at fixed $t>0$.
- *Rotations.* Only $4\mid r_n$. The generator $U_n$ has phases $\mp i$ on the two lowest Ramond states, which differ.
- *Characters.* The formulas are counting statements for the lattice labels. No identification of $K$ and $\mathsf P$ with Virasoro generators, no sector recovery and no modular property is claimed. The shift $\frac1{12}$ of item 7 is an arithmetic fact about the ground energies and does not identify a central charge.
- *Ground normalisation.* $K_n$ subtracts $E_n$ exactly, so the NS vacuum has $K=0$. The cylinder normalisation would add $-\frac1{12}$ at the NS vacuum and $\frac16$ at the R reference. The two must not be mixed, and only the first enters the theorem.
- *Only the trivial puncture* and the full space $K_{1,n}$. Other punctures and other charge sectors are not treated.
- *Standard facts used without a source check.* Courant–Fischer, $\mathrm{Tr}_{\mathrm{Hom}(1,X)}Z\le\mathrm{tr}Z$ for $Z\ge0$, multiplicativity of $\mathrm{tr}$ and Jordan's inequality.

## Diagnostics

Scratch scripts, not committed, and not evidence for the proofs.

- *Characters.* For $n=16,\dots,256$ the exact free-fermion traces, with parity projection and all $p$, were compared with the product formulas at $(t,s,x)=(1,0,0),(1,0.3,0),(1,0,0.7),(0.7,0.4,1.1)$, with $x_n=2\pi r_n/n$ and $r_n=4\lfloor nx/8\pi\rfloor$. The errors in both sectors fall by a factor of about $4$ to $5$ per doubling of $n$, for instance $0.518,0.116,0.028$ at $n=64,128,256$ for $(1,0,0)$. In the Ramond sector at $n=256$ the error would be $3.5$ with offset $0$ in place of $\frac14$ and $6.2$ with zero-mode multiplicity $1$ in place of $2$.
- *Rewriting.* The theta forms agree with the products to $10^{-14}$ at three values of $(t,x)$. The series coefficients were computed by multiplying out the products.
- *Lemma A.* Over a grid of $201$ twists and $n=16,\dots,1024$ the orbital sum was below $\Xi_t$ at $t=0.1,0.5,1,3$, by a margin of at least a factor $10$.
- *Lemma C.* The sum over unstable subsets, evaluated as a product times an $\mathrm{expm1}$ to avoid cancellation, was below $\Xi'_te^{-tn/14}$ for $n=16,\dots,512$, $t=0.5,1,2$ and both twists $\alpha=0,\frac12$, by a factor of at least $470$.
- *Item 7.* $\frac n{4\pi}(E_n+\frac{2n}\pi)=-0.08371,-0.083357,-0.0833348$ at $n=16,64,256$, and the Ramond value $0.16710,0.166693,0.166668$.
- *Block model.* For $B=\mathbb C^2$ in the representation category of $SU(2)$, so $d=2$ and $\mathrm{tr}$ is the ordinary trace on tensor powers, $\dim S_l=5$ for even $l\ge4$ and $4$ for odd $l\ge3$. The kernel of $\Phi_l$ for the widths $\{4\}$ and $\{4,5,6\}$ has exactly this dimension for $6\le l\le12$. The least non-zero eigenvalue $c_l$ falls slowly with $l$, from $0.67$ to $0.47$ for width $4$. For $p=12,14$ with widths $\{4,5,6\}$, $l=6,7$ and the cyclic shift as $C$, the chain $\mathrm{Tr}_{M_p}e^{-\vartheta T_p}\le\mathrm{Tr}_{M_p}e^{-\vartheta X}\le\mathrm{tr}(e^{-\vartheta\Phi_l})^m2^{r'}$ held at $\vartheta=0.1,0.5,1,3$ and the ordered eigenvalues of $T_p$ dominated those of $X$. The kernel of $T_p$ on singlets was two-dimensional. This checks Lemma B in one vector model and nothing categorical.
- *Not tested.* The constants of W30, any categorical instance with $d<2$, the trace bound of item 2 at a stage where it bites, and anything for W32.

## Open

- An explicit $c_l$, or a bound uniform in $l$, which would make $n_t$ explicit and show how the estimate degenerates as $t\to0$.
- Whether the trace of $e^{-tK_n}$ stays controlled uniformly as $t\to0$ at rate fixed by a scaling law. This is the regime where any modular statement would have to enter.

## Dependencies

- [W28](dimer-gap.md) items 1, 2, 4 and 6, and [W28′](dimer-range.md) items 1 to 3 and Step 5, for Lemma 0 and Lemma B. W28′ items 2, 5 and 7 with the passage for the short list.
- [W30](hopping-gap.md) Lemma 1 and the theorem items 1 to 4, for item 1, and item 5 for the short list.
- [W31](dimer-spectrum.md) items 1 and 2 and the proof of item 4, for the reduction and the energies. [W27](dimer-local.md) item 1 for (N). [W11](hopping.md) items 1 to 3 for the blocks.
- [W32](dimer-tower.md) items 4 and 5, for item 6 only.

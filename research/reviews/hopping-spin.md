# Review of `research/hopping-spin.md`

*Referee Opus 5.5, 15 December 2026. The coordinating agent supplied the proof idea for W26 in a brief. The referee checked the cited pages of Ng and Schauenburg, tried to break each step, repaired it and wrote the study, so this is a referee pass on the idea and not an independent review of the written proof. Consulted were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W11](../hopping.md) and its review, [A1–A2](../annulus-lattice.md), [A3](../annulus-test.md), [W21](../fermi-dynamics.md) and its review, and [arXiv:0806.2493v3](https://arxiv.org/pdf/0806.2493v3) pp. 5–13, 20–23 and 28–29. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| W26.1–2 | **Proposed, sound.** Conditional on the identification $L_X=E^{(m,1)}_{z,X}$ in Step 4 of A1, which is reviewed. |
| W26.3 | **Proposed, sound,** with the sharper error $\epsilon_pd^{p/2}/p+d^{p/3}$. The constant depends on $\mathcal C$ only. |
| W26.4 | **Proposed, sound.** The padding preserves the parity of $p$, a point the brief left implicit. |
| W26.5 | **Proposed, sound,** for $n\equiv0\bmod4$ and the uniform hopping of W11.3. |
| W26.6–7 | **Proposed, sound,** under the stated hypotheses on the limit, which are assumptions and not results. |

**W26 must stay proposed until a model other than Opus reads the study.**

## What was checked

- *Sources.* $E^{(m,l)}_{X,V}$ on p. 10 acts on $\mathcal C(X,V^m)$ and its trace is $\nu^X_{m,l}(V)$ by (2.1). Lemma 2.5, (2.4) on p. 11, gives $E^{(m,l)}=(E^{(m,1)})^l$ for $m\ne0$ and every $l$. Lemma 2.7, (2.6) on p. 12, gives $E^{(m,m)}(f)=f\theta_X^{-1}$, consistent with $L_B^p=\theta_z^{-1}$. Definition 5.1 and the action (5.1) are on p. 20, with $\tilde g$ in (5.2)–(5.3). Theorem 5.4 on p. 21 reads $I_V((m,l)g,z)=I_V((m,l),\tilde gz)$ for all $g\in SL_2(\mathbb Z)$, with row vectors. The proof of Corollary 5.5 on p. 23 records $\nu^X_{1,0}(V)=\dim\mathcal C(X,V)$. Theorem 6.7 on p. 29 puts $\Gamma(N)$ in the kernel of the canonical representation. The base field is algebraically closed of characteristic zero by §1.3 on p. 6.
- *Orientation.* $L_B$ bends the first strand to the end through $\sigma_z(\bar B)$, which is $E^{(p,1)}$ with $\mathrm{db}_{-1}=R_B$ and $\mathrm{ev}_1=\mathrm{ev}_B$. So $C^{-r}=E^{(p,r)}$. The opposite orientation would replace $r$ by $-r$ in item 1 and change nothing else.
- *Identity at $l=0$.* $D_{X,0}$ and $J_{h,0}$ are identities, so $I_B((h,0),[w])=\dim\mathrm{Hom}(Fw,B^{\otimes h})$. This agrees with Lemma 5.3(ii) and Corollary 5.5.
- *Fusion bound.* $\dim\mathrm{Hom}(Fw,V)\le d_wd_V$ uses $d_c\ge1$ and $N_c(V)d_c\le d_V$.
- *Divisor count.* $\#\{0<r<p\colon\gcd(p,r)=p/e\}=\varphi(e)$ and $\sum_{e\mid p}\varphi(e)=p$. Only $e=2$ gives the exponent $p/2$, once and only for even $p$.
- *Hopping algebra.* $\sum_ue^{2\pi iu/n}=\sin(\pi p/n)/\sin(\pi/n)$ over half-integers $|u|<p/2$. At $p=n/2$ this is $\csc(\pi/n)$. $\sum q_t=J$. $K_n=\frac n\pi\csc\frac\pi n\sin^2\frac{2\pi J}{n^2}$ and $n^2K_n\to4J^2=n^2J^2/p^2$.
- *Polygon.* For even $n$ the $n$ points split into antipodal pairs, so the positive half is $n/2$ consecutive points and sums to $e^{i\psi}\csc(\pi/n)$. Equality forces the symmetric half-integer set, $\gamma=-1$, $\lambda=1$ and $\theta_z=1$.
- *Compression.* $\mu_k(J^*TJ)\le\mu_k(T)$ by min–max, then Weyl. $\|J(A)J^*\|=\|A\|$ makes the two compressed forms equivalent.
- *Survival.* $\|J_n^*\psi-\psi_n\|\le\|\psi-J_n\psi_n\|$ transfers weak operator limits to the moving vectors. Jensen replaces exact eigenvectors by $\langle K_n\rangle\to0$.

## Corrections to the brief

1. *Equivariance step.* The brief maps $(h,0)$ to $(p,r)$. This is right. The identity $E^{(h,0)}=\mathrm{id}$ is by definition and needs no further lemma.
2. *Finite image.* Theorem 6.7 gives $\Gamma(N)\subset\ker\rho$, hence a finite image and a finite $c_{\mathcal C}$. The study does not use unitarity of $\rho$, which would give $c_{\mathcal C}\le1$ but was not checked in a source.
3. *Sharper error.* The error is $\epsilon_pd^{p/2}/p+d^{p/3}$, so odd $p$ already has $O(d^{p/3})$.
4. *Parity in padding.* Padding by $\mathrm{Hom}(1,B^{\otimes2i})$ keeps $p\equiv r\bmod2$. The brief's "some even $r$" covers even $p$ only. Half-$E_8$ covers both parities because $x\subset x^2$, and $x^{\otimes3}$ already contains every simple, giving $\dim M_p\ge d^{p-4}/\dim\mathcal C$ for $p\ge4$.
5. *Self-duality.* It is used only in the Cauchy lower bound. The trace identity needs none.
6. *Ground rank.* $E_n$ is reached only when $\theta_z=1$, in block $(n/2,1)$, and only if $m_1\ne0$. The neutral ground rank is $m_1$ when $m_1\ne0$. Otherwise the neutral ground energy lies above $E_n$ and A2 subtracts a different constant. For half-$E_8$ item 3 gives $m_1>0$ for large $n$ only.
7. *Compactness.* The obstruction needs a hypothesis on the target, a finite-rank spectral projection of the heat near $1$. With it the norm distance is at least $1-\nu$ in the limit, and tends to $1$ for compact heat.
8. *Survival.* One heat time and one rotation angle with $e^{i\phi J}\ne1$ suffice, both as weak limits. The brief's $D\ge|J|$ is stated as $D\ge|P|$ for commuting $D,P$.

## Attempts to break it

- *Reducible $Fz$.* Theorem 5.4 is linear in $z$, and the fusion bound holds for reducible $Fw$. Nothing changes.
- *The term $r=0$.* $h=p$, $g=1$ and the formula returns $\dim M_p$. Consistent.
- *Wrong orientation.* The $\mathrm{Rep}(S_3)$ diagnostic matched exactly for one orientation of the direct model and failed by up to $5.2$ for the other, so item 1 is not vacuous in its sign conventions.
- *$n\equiv2\bmod4$.* Then $p=n/2$ is odd, $\gamma=\lambda$, and $\gamma=-1$ would need $\lambda^p=-1\ne1$. The neutral ground energy is then above $E_n$. The study restricts to $4\mid n$.
- *Strong convergence.* Exponential degeneracy is compatible with strong convergence, because escaping packets contribute nothing to strong limits. The study says this and claims only the norm statement.
- *Vectors spread over many blocks.* Item 7 needs only a fixed rotation eigenvalue and energy expectation tending to zero, so superpositions within one spin are covered.
- *Spin zero.* Item 7 is empty at $J=0$. The degeneracy at spin zero is handled only by item 6.

## Diagnostics, not proofs

Scratch scripts, not committed, as listed in the study. Item 1 was compared with direct traces on all eight simples of $Z(\mathrm{Rep}\,S_3)$ for $p\le7$. Items 2–3 were checked for integrality, sum and the bound for $p\le12$. The half-$E_8$ fusion counts and the hopping energies of item 5 were checked for $n=8,12,16$.

## Not checked

- A1's identification $L_X=E^{(m,1)}$ was taken from its reviewed Step 4 and not re-derived beyond the orientation reading above.
- No modular data of the centre of half-$E_8$, hence no exact $m_\lambda$ for it.
- Items 6 and 7 were not tested numerically. They are short operator arguments.
- Unitarity of the canonical modular representation.

---

## Second review

*Sonnet 5.5, 15 December 2026. This is a review by a model other than the writer. I read AGENTS, the README, the overview, the register, [W11](../hopping.md), [A1](../annulus-lattice.md), [W21](../fermi-dynamics.md), [W22](../fermi-routing.md) and the study as it stood. I downloaded [arXiv:0806.2493v3](https://arxiv.org/pdf/0806.2493v3) into scratch and read every cited page. I rechecked the proofs by hand, tried to break them and edited only the study and this file. Nothing in `archive/` was used. Nothing was delegated, staged or committed.*

### Verdict

**Accepted, with the repairs below.** Items 1 to 7 are sound under their stated hypotheses. The spin arithmetic is right. One claim was too strong. The abstract said that every $p$th root occurs, while the proof gives occurrence only where the lower bound beats the error. I made short repairs to the study. They are the only text that no third model has read.

### Ng and Schauenburg, page by page

- *p. 6, §1.3.* The field is algebraically closed of characteristic zero, so $\mathbb C$ is allowed.
- *p. 8.* The canonical modular representation of $Z(\mathcal C)$ is $s\mapsto S/\dim\mathcal C$, $t\mapsto T$. This matches (5.1) on p. 20.
- *pp. 9 and 10.* $D_{X,l}$, $J_{m,l}$, $E^{(m,l)}_{X,V}$ and (2.1). For $l=0$ both $D$ and $J$ are identities, so $E^{(m,0)}=\mathrm{id}$.
- *p. 11, Lemma 2.5.* $E^{(m,k+l)}=E^{(m,k)}E^{(m,l)}$ for $kl\ge0$ or $m\ne0$, hence $E^{(m,l)}=(E^{(m,1)})^l$ for $m\ne0$. This is what item 1 uses with $m=p\ge1$.
- *p. 12, Lemma 2.7.* $E^{(m,m+l)}=E^{(m,l)}\theta^{-1}$, which agrees with $L_B^p=\theta_z^{-1}$.
- *pp. 20 and 21.* Definition 5.1, (5.2) and (5.3) with $\tilde g=jgj^{-1}$, Lemma 5.3, and Theorem 5.4 in the form $I_V((m,l)g,z)=I_V((m,l),\tilde gz)$ with row vectors. The first row of $g$ is $(g_{11},g_{12})$, so $(h,0)g=(hg_{11},hg_{12})=(p,r)$ for the choice in item 1.
- *p. 23, Corollary 5.5.* $\nu^X_{1,0}(V)=\dim\mathcal C(X,V)$ for simple $X$.
- *p. 29, Theorem 6.7.* The kernel of $\rho_{Z(\mathcal C)}$ is a congruence subgroup of level $N$, so it contains $\Gamma(N)$ and the image is finite.

For an independent partial check of the mechanism I evaluated the formula (5.4) of Corollary 5.6 for $\mathrm{Rep}(S_3)$ with $B$ the two-dimensional irrep and $z=1$, using only twists, dimensions and induced characters of the eight simples. It gave $\nu_{p,1}(B)=\frac16\big[2+3(1+(-1)^p)+2(\zeta^p+\zeta^{2p})\big]$ with $\zeta=e^{2\pi i/3}$, which equals $\frac1{|G|}\sum_g\chi_B(g^p)$ for every $p\le12$. This tests $r=1$ at the trivial puncture only. It does not test the orientation for other punctures or $r>1$, which rest on the writer's check and on Theorem 5.4.

### Spin arithmetic

- $\lambda_J^p=e^{2\pi iJ}=\theta_z$ if and only if $J\in s_z+\mathbb Z$, and $\gamma=-\lambda_J=e^{2\pi i(\frac12+J/p)}$ for even $p$.
- The labels $q_t=u+J/p$ with $u$ running over the half-integers in $(-p/2,p/2)$ give $\sum q_t=J$, so $U=e^{2\pi iJ/n}$. With $p/n=\frac12$, $\sum_ue^{2\pi iu/n}=\csc\frac\pi n$.
- $K_n=\frac n\pi\csc\frac\pi n\sin^2\frac{2\pi J}{n^2}\le\frac{2\pi J^2}{n^2}$ and $n^2K_n\to4J^2$.
- Numerically, for $n\in\{8,12,16,40\}$ and $J\in\{0,0.3,1,-2.4,3\}$ the closed form agreed with the direct sum of one-body energies to $10^{-9}$, the upper bound held, and $n^2K_n$ approached $4J^2$. For $n=8,12$ and $200$ twists the least sum over all fillings equalled $E_n$ and occurred only at twist $\frac12$.
- In item 7 the phase of $U^{l_n}$ on a spin-$J$ vector is $e^{2\pi il_nJ/n}\to e^{i\phi J}$.
- Equality in item 5(c) forces a symmetric block of $n/2$ points with no point on the boundary of the half-plane, since removing the two boundary points leaves a sum of modulus $\cot\frac\pi n<\csc\frac\pi n$. So $\gamma=-1$, $p=n/2$, $\lambda=1$ and $\theta_z=1$ for $4\mid n$.

### Attempts to break the rest

- *Equidistribution.* Divisor count rechecked. $\varphi(2)=1$ occurs only for even $p$ and all other $e\ge3$ give $\gcd\le p/3$ with $\sum\varphi(e)\le p$. The fusion bound $\dim\mathrm{Hom}(Fw,V)\le d_wd_V$ holds for reducible $Fw$ and uses $d_c\ge1$.
- *Lower bounds.* For self-dual simple $B$ the object $B^{\otimes q}$ is self-dual, so $\dim\mathrm{Hom}(1,B^{2q})=\dim\mathrm{End}(B^q)\ge d^{2q}/\dim\mathcal C$ by Cauchy–Schwarz. The padding map $f\otimes g\mapsto f\otimes g$ is injective by the dual basis argument. For half-$E_8$ the cases $p=4,5,6$ are covered, and the odd case loses one power of $d$ as stated.
- *Items 6 and 7.* Weyl's inequality needs only $\mu_{R+1}(T)\le\nu$, which holds for finite rank $R$ of the spectral projection on $(\nu,1]$ with $T$ not compact. Transfer of weak limits to the moving vectors needs only $\|\Xi_n^*\psi-\psi_n\|\to0$. The Jensen step replaces exact eigenvectors by $\langle K_n\rangle\to0$. The conclusion $P\psi=0$ uses $D\ge|P|$, which is an assumption on the limit.
- *Sign of $r$.* Flipping the orientation sends $r\mapsto-r$ in item 1 and leaves items 2 to 7 unchanged, as the study says.

### Repairs to the study

1. *Every root.* The abstract said that every $p$th root occurs. It now says that a root is guaranteed to occur once $\dim M_p/p$ exceeds the error, which holds for all large $p$ in half-$E_8$ and is not claimed for small $p$ or for other categories. Item 4 now states the consequence $m_\lambda\ge1$ for $p\ge p_0(\mathcal C)$, and a scope bullet records that $M_p$ can vanish for every $p$ of one parity when $B$ lies in a graded component.
2. *Exponential multiplicity.* The abstract now ties it to $\dim M_p\ge\kappa d^p$.
3. *Overreach.* The annulus bullet said that a pass at nonzero spin is evidence against a CFT limit. It now says only that such a pass would not carry over in norm to a limit satisfying the hypotheses of item 7.
4. *Notation.* The embeddings $J_n$ clashed with the spin $J$. They are now $\Xi_n$ throughout.

### Not checked

- A1's identification $L_B=E^{(p,1)}$, taken from its reviewed Step 4. I did not rederive it.
- The orientation and the trace formula at punctures other than $z=1$ in $\mathrm{Rep}(S_3)$. The writer's script was not available to me.
- The modular data of the centre of half-$E_8$, so no exact $m_\lambda$ for it.
- Unitarity of $\rho$. It is not used.
- Items 6 and 7 numerically.

### Recommendation

Register W26 as reviewed with the repairs above. The scope of the study is unchanged. Free hopping only, norm statements on the full spaces, and a spin-zero conclusion under hypotheses on the limit that are assumptions and not results.

# Refinement that creates and annihilates pairs

*14 December 2026. [Independent review](reviews/pair-wavelet.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5. Sonnet 5.5 rechecked items 1, 2 and 4 to 7 in the [review of W16′](reviews/pair-density.md#referee-of-w16). A second review rederived every item and repaired the pairing rule of item 4, the citations of item 3 and the scope.*

**Question.** [A7](annulus-vacuum.md) shows that refinements which keep the occupied count cannot carry vacua to vacua. Particles may annihilate into the vacuum and be created in pairs, so refinement itself should generate a density. Is there a local, reversible and charge-preserving gate that does this, and what count law does a refinement built from it produce?

**Answer in brief.** Yes (W16). A two-cell rotation between the empty pair and one neutral pair is a unitary morphism of the category. Its count change is an explicit operator with an interference term. Rotating the inserted empty details in adjacent pairs, before a number-preserving bank, adds $2\,\mathrm{Bin}(P,\sin^2\theta)$ particles whatever the input. This is an extensive and fluctuating density. Gates placed after the bank act on occupied cells too. Their mean change fills an explicit interval and cannot be positive on every vector.

## 1. Setting

$\mathcal C$ is a unitary fusion category and $Y=1\oplus B$ a site with vacancy $i\colon1\to Y$ and inclusion $j\colon B\to Y$. For algebra embeddings $Y$ carries a unitary half-braiding $e$ with central vacancy, as in [K11](generator.md). Put $p_k=ii^*$ at cell $k$ and $n=\sum_k(1-p_k)$. The coarse space is $\mathrm{Hom}(z,Y^{\otimes N})$, the fine one $\mathrm{Hom}(z,Y^{\otimes M})$, with $N\le M$, $K=M-N$ and $P=\lfloor K/2\rfloor$.

A **neutral pair** is $b\colon1\to B\otimes B$ with $b^*b=1$. It exists if and only if $B$ contains a simple $a$ together with $\bar a$. For self-dual $a$ take $b=(\iota_a\otimes\iota_a)\mathrm{coev}_a/\sqrt{d_a}$, unique up to phase when $a$ occurs once. For $a\ne\bar a$ one must choose an order or a normalised superposition. When $B$ has no such pair, as for $\mathrm{Vec}_{\mathbb Z_3}$ with $B=g$, block $k$ cells. Then $Y^{\otimes k}=1\oplus B_k$. If $Y$ generates with index $b_0$, then $B_{b_0}$ contains a nonunit $a\subset B$ and also $\bar a$, so a pair exists after blocking $b_0$ cells.

Put $\varepsilon=i\otimes i$ (the brief's $e$, renamed to avoid the half-braiding) and $\beta=(j\otimes j)b$. Both are isometries $1\to Y\otimes Y$ with $\varepsilon^*\beta=0$. For $\theta,\varphi\in\mathbb R$, $c=\cos\theta$ and $s=\sin\theta$,
$$R=\exp\theta\big(e^{i\varphi}\beta\varepsilon^*-e^{-i\varphi}\varepsilon\beta^*\big)\in\mathrm{End}_{\mathcal C}(Y\otimes Y).$$

## 2. Result

**W16.** Let $\Pi=\varepsilon\varepsilon^*+\beta\beta^*$ and $C=e^{i\varphi}\beta\varepsilon^*+e^{-i\varphi}\varepsilon\beta^*$.

1. *Gate.* $R=1-\Pi+c\,\Pi+s(e^{i\varphi}\beta\varepsilon^*-e^{-i\varphi}\varepsilon\beta^*)$ is unitary, with $R^{-1}=R^*=R|_{-\theta}$. Also $R\varepsilon=c\varepsilon+e^{i\varphi}s\beta$ and $R\beta=c\beta-e^{-i\varphi}s\varepsilon$, and $R$ fixes $(1-\Pi)$. Padded to any adjacent cells, it acts on each $\mathrm{Hom}(z,Y^{\otimes M})$ by postcomposition, so total charge is kept. No braiding enters.
2. *Count change.* On the gated cells
$$R^*nR-n=2s^2(\varepsilon\varepsilon^*-\beta\beta^*)+\sin2\theta\,C .$$
The empty pair gains $2s^2$ and the pair $\beta$ loses $2s^2$, so both directions occur. Moreover
$$R^*z^{n}R=z^{n}(1-\Pi)+(c^2+z^2s^2)\varepsilon\varepsilon^*+(s^2+z^2c^2)\beta\beta^*+(z^2-1)cs\,C .$$
3. *Circuits.* Let $W$ be any product of layers $\Gamma(U)=\Gamma^{\rm ord}(U)$ of finite propagation $\le r$ and layers of gates $R$ (each with its own $\theta,\varphi$) on disjoint adjacent pairs. Layers may overlap, as in a brickwork. Let $J_0$ insert $i$ at $K$ fine cells and $\alpha_0$ be its embedding. Then $V=WJ_0$ is an isometry, and $\alpha(T)=W\alpha_0(T)W^*$ is a unital injective $*$-homomorphism with $\alpha(T)V=VT$. Each gate layer adds spread $1$ and each $\Gamma(U)$ layer at most $9r$. The inverse circuit $W^*$ reverses the order, with $R|_{-\theta}$ and $\Gamma(U^*)$.
4. *Pair bank.* Number the inserted cells $k_1<\dots<k_K$ in fine order and pair $k_{2m-1}$ with $k_{2m}$ for $m\le P$. Each pair must be two adjacent fine cells. If $K$ is odd, $k_K$ is a single and stays empty. Let $L$ be the product of the gates on the pairs, $\Gamma(U)$ any number-preserving bank of [W10](anyon-bank.md) and $V_1=\Gamma(U)LJ_0$. For every input $f$ the count law of $V_1f$ is that of $f$ convolved with $2\,\mathrm{Bin}(P,s^2)$. The added count has mean $2Ps^2$ and variance $4Ps^2c^2$, and $\Pr\big(|n_{\rm add}-2Ps^2|\ge2tP\big)\le2e^{-2Pt^2}$.
5. *Uniform placement.* Insert pair $m=1,\dots,P$ after coarse cell $q_m=\lfloor mN/P\rfloor$ and the single at the end. Consecutive pairs are separated by at most $\lceil N/P\rceil$ coarse cells, and consecutive coarse cells by at most $\lceil P/N\rceil$ pairs. For $M/N=\lambda>1$ fixed both bounds are $O(1)$, and any fine window of length $\ell$ holds $\ell(1-1/\lambda)/2+O(1)$ pairs. For $K<2$ there is no gate and $V_1=\Gamma(U)J_0$.
6. *Gates after the bank.* Let $V_2=L'\Gamma(U)J_0$, where $L'$ gates disjoint fine pairs $t$ that straddle a retained and an inserted position. Put $\psi=\Gamma(U)J_0f$ and, for pair $t$, $a_t=\langle\psi,(\varepsilon\varepsilon^*)_t\psi\rangle$, $b_t=\langle\psi,(\beta\beta^*)_t\psi\rangle$ and $w_t=\langle\psi,(\beta\varepsilon^*)_t\psi\rangle$. With $A,B,W$ their sums and $D=A-B$, the law is $E z^{n(V_2f)}=\langle\psi,z^{n_{\rm rest}}\prod_tM_t(z)\psi\rangle$, where $M_t(z)$ is item 2 on pair $t$. The mean change is
$$2s^2D+2\sin2\theta\,\mathrm{Re}(e^{i\varphi}W).$$
Over one common $(\theta,\varphi)$ it fills exactly $[D-\rho,D+\rho]$ with $\rho=\sqrt{D^2+4|W|^2}$. The phase $\varphi=\pi/2-\arg W$, or $\theta=\pi/2$, removes the interference.
7. *No uniform pump.* $\mathrm{Tr}(L'^*nL'-n)=0$ on every $\mathrm{Hom}(z,Y^{\otimes M})$, so no gate layer raises the count on every vector unless it keeps it. If $a_t=0$ for every gated $t$, for instance when $\psi$ has count at least $M-1$, which on the range of $\Gamma(U)J_0$ needs $K\le1$, then the mean change is $-2s^2B\le0$ for all $(\theta,\varphi)$.

## 3. Proof

**(1, 2).** Put $G=e^{i\varphi}\beta\varepsilon^*-e^{-i\varphi}\varepsilon\beta^*$. Orthonormality gives $G^2=-\Pi$ and $G\Pi=G$, which yields the closed form and the action. The fixed range of $1-\Pi$ follows. $R$ is built from morphisms and their adjoints, so it is a morphism. The count on the two cells is $n_2=2-p\otimes1-1\otimes p$, so $n_2\varepsilon=0$, $n_2\beta=2\beta$, and $n_2$ commutes with $\Pi$. Cells outside the pair commute with $R$. Then $R^*\beta=c\beta+e^{-i\varphi}s\varepsilon$ and $R^*\varepsilon=c\varepsilon-e^{i\varphi}s\beta$, and expanding $R^*(\varepsilon\varepsilon^*+z^2\beta\beta^*)R$ gives item 2. The count change is its $z$-derivative at $z=1$.

**(3).** Disjoint gates commute by the interchange law, and each gate meeting an interval $I$ lies in $\mathcal A_{I^{+1}}$. The bound $9r$ is [W7 (a)](lift.md), which holds for $Y$ by K11. On the finite chain apply it to $U\oplus1$ on the line, which preserves the configurations vacant outside $[1,M]$, and compress the vacant cells at the two ends. The map $\alpha_0$ is the refinement of [W10](anyon-bank.md) item 3 for the slot word retained/inserted with $U=1$, where $V_{i_b}=J_0$. It is the shuffle of [Lemma C](lift.md) with parity replaced by the two colours, and centrality of the vacancy gives $\alpha_0(T)J_0=J_0T$. Then $\alpha(T)V=W\alpha_0(T)J_0=VT$, and conjugation by the unitary $W$ keeps $\alpha$ a unital injective $*$-homomorphism.

**(4).** On empty adjacent cells $LJ_0$ inserts $g=R\varepsilon=c\varepsilon+e^{i\varphi}s\beta$, a morphism out of $1$, between tensor factors. Expand the product over pairs as $\sum_S c^{P-|S|}(e^{i\varphi}s)^{|S|}J_Sf$, where $J_S$ inserts $\beta$ on $S$ and $\varepsilon$ elsewhere. Only adjacency of each pair is used. Inserting a morphism $h\colon1\to Y^{\otimes2}$ scales inner products by the scalar $h^*h$, so $\langle J_Sf,J_{S'}f'\rangle=\delta_{SS'}\langle f,f'\rangle$. Also $nJ_S=J_S(n+2|S|)$. Hence for every function $h$
$$\langle LJ_0f,h(n)LJ_0f\rangle=\sum_Sc^{2(P-|S|)}s^{2|S|}\langle f,h(n+2|S|)f\rangle ,$$
and $\Gamma(U)$ commutes with $n$ by W10 item 2. Hoeffding's inequality applied to $P$ independent Bernoulli variables gives the tail.

**(5).** $q_{m+1}-q_m\le\lceil N/P\rceil$, and $\#\{m:q_m=k\}\le\lceil P/N\rceil$. Counting is the usual Beatty estimate.

**(6).** Disjoint gates commute, so item 2 applies factor by factor. For the interval, put $x=2\theta$. The mean is $D(1-\cos x)+2|W|\sin x\cos(\varphi+\arg W)$, and the maximum and minimum over $\varphi$ and $x$ are $D\pm\rho$.

**(7).** $\varepsilon\varepsilon^*-\beta\beta^*$ and $C$ have trace zero, so $L'^*nL'-n$ is a traceless self-adjoint operator. It is therefore positive only if it vanishes. Cauchy–Schwarz gives $|w_t|^2\le a_tb_t$, so $a_t=0$ forces $w_t=0$. With at most one empty cell no pair is doubly empty. $\square$

## 4. Scope

- *Strings.* For partners at cells $k<l$ separated by retained cells $W$, the gate is $R_{kl}=(e_W\otimes1)^*(1_W\otimes R)(e_W\otimes1)\in\mathcal A_{[k,l]}$. It is still unitary and local, with the same count law, since $p$ is a central endomorphism. On empty partners its pair term is $(e_W^*\otimes1)(1_W\otimes\beta)$. One leg of the created pair crosses $W$, and the result depends on the crossing data. Rotating in the detail register of [W1](wavelets.md) and then interleaving produces such straddling partners. Pairing details that land far apart gives a nonlocal gate. Item 4 avoids both, because each pair is two adjacent inserted cells.
- *Positions.* The determinant law $\det U_{J'J}$ of $\Gamma(U)$ holds only inside number-preserving layers. A gate changes $p$ and inserts the label pair of $b$ with its fusion channel. For $\mathrm{sVec}$ the gate is a Bogoliubov rotation of fermions, but no Gaussian law is claimed in general.
- *Dynamics.* No Hamiltonian is proposed. Nothing is claimed about interacting dynamics.
- *Calibration against A7.* Item 4 matches the mean when $s^2=(M\nu_M-N\nu_N)/2P\in[0,1]$, with $\nu_N$ the vacuum occupied fraction of A7. [W16′](pair-density.md) proves that the fractions converge to $\nu_\infty\in[(1-d^{-1})/2,(1-d^{-2})/2]$ at rate $O(1/N)$, and that this $s^2$ lies within $O(1/P)$ of $\nu_\infty$ uniformly in $N$ and $M$. Item 4 only adds particles, so it needs $M\nu_M\ge N\nu_N$. Item 6 can also remove them. Matching the mean is necessary only. Overlap with the vacuum is not claimed. Before the bank the added pairs are a product over pairs, and the vacuum count variance is not known.
- Gates and laws are local and hold on any finite chain. The bank and $\alpha_0$ are on the line. W16′ item 5 reaches the rings of A7 by cutting them, for count laws only. No rotation-covariant bank is constructed, and the seam bond has no local image.

## 5. Half-$E_8$

Here $B=x$ is self-dual, $N_{xx}^1=1$ and $d_x=[3]\approx2.956$. So $b=\mathrm{coev}_x/\sqrt{d_x}$ is the unique neutral pair up to a phase, which $\varphi$ absorbs. No blocking is needed. By [H10](generator.md), $(2,1)$ is the only central simple over $x$, so it is self-dual. Then $\mathrm{Hom}_{Z(\mathcal C)}(1,(2,1)^{\otimes2})\ne0$ fills the one-dimensional $\mathrm{Hom}(1,x\otimes x)$, so $b$ is central and $R$ commutes with the half-braiding of the pair. This moves an adjacent gate as a block but does not remove the strings of §4. With the A7 bounds, the mean match asks for $\sin^2\theta\approx\nu_\infty\in[0.2486,0.3736]$, that is $\theta\in[29.9^\circ,37.7^\circ]$.

## Checks

A private script verified items 1, 2 and the interval of item 6 for a random plane in $\mathbb C^7$ to $10^{-10}$. In the second review a scratch script took $\mathrm{Vec}_{\mathbb Z_2}$ with $N=3$, $M=7$, two adjacent detail pairs and a random unitary bank $U$ on $\mathbb C^7$ acting by ordered minors. The count law of $V_1f$ for a random charge-one $f$ matched the convolution of item 4 to $2\cdot10^{-16}$. Nothing is a repository test.

## Open

- Whether a calibrated pair bank, with correlations added, brings embedded vacua into norm overlap.
- A rotation-covariant version on the ring, with local images of operators across the seam.

## References

- [A7](annulus-vacuum.md) items 1 and 2. [W1](wavelets.md) for details. [W7](lift.md) (a), (b) and Lemma C. [W10](anyon-bank.md) items 1 to 3. [K11 and H10](generator.md). [W16′](pair-density.md) for the calibration.
- Hoeffding's inequality and the trace argument are standard. No source was consulted.

# The vacuum channel of a colliding pair in half-$E_8$

*14 December 2026. [Review and scope](reviews/half-e8-channel.md). [Explore the two-particle calculation](../notes/wavelets.html).*

**Question.** A double braid on an occupied pair is a possible gate in the shifted wavelet layer. What does it do in the neutral channel for the two-label site $Y=1\oplus x$ and for the four-label site $X=1\oplus x\oplus y\oplus t$?

## 1. Setting and trusted inputs

Let $\mathcal C=\mathrm{Ad}(E_8)$ be the standard unitary even part with simples $1,x,y,t$, all self-dual, $H=x\oplus y\oplus t$ and $X=1\oplus H$. Let $F\colon Z(\mathcal C)\to\mathcal C$ forget the half-braiding. The following are taken as given.

- **(Z)** $Z(\mathcal C)\simeq\mathrm{Ad}(D_{16})\boxtimes\mathrm{Fib}^{\rm rev}$ as braided categories [EM, Lemma 3.3]. Here $\mathrm{Ad}(D_{16})$ is the category of local $(V_0\oplus V_{28})$-modules in $SU(2)_{28}$, with simples $(j)$ for $j=0,2,\dots,12$ and $14^\pm$. We write $(j,1)$ and $(j,t)$ for the simples of the product.
- **(T)** In $SU(2)_{28}$ the twists are $\theta_j=\exp\!\big(2\pi i\,j(j+2)/120\big)$ [Bi, p. 8], and local modules inherit them [KO, Thm 1.17(2)]. Since $\theta_{28}=1$, the class $(j)$ has twist $\theta_j$.
- **(F)** $F(12,1)=x+y+t$, and $F(c)$ contains $1$ exactly for $c\in\{(0,1),(10,1),(6,t),(12,t)\}$, once each [H3 table](half-e8-lifts.md). Put $L=(12,1)$.

*Orientation.* A Drinfeld centre has multiplicative central charge $1$ [DMNO, p. 28, citing Müger]. With the twists (T) on the first factor this forces the Fibonacci factor to carry $\theta_t=e^{-4\pi i/5}$, which is $\mathrm{Fib}^{\rm rev}$. The reversed centre conjugates every phase below. Neither orientation is a braiding on $\mathcal C$, which has none (H4).

## 2. The two-label site

**Worked example of H6.** By [H10](generator.md) the only lift of $Y$ is $\mathbb 1\oplus K$ with $K=(2,1)$. The even labels in $V_2\otimes V_2$ are $0,2,4$, each once. They stay distinct under the free functor to local modules and forget to $1,x,y$ respectively. Hence the double braid acts diagonally on the three channels of $x\otimes x$. By balancing its phase on label $j$ is
$$\theta_j\theta_2^{-2}=\exp\left(2\pi i\frac{j(j+2)-16}{120}\right).$$
The phases in turns are $-2/15,-1/15,1/15$. In particular the neutral pair acquires $\eta=e^{-4\pi i/15}$, a clockwise rotation by $48$ degrees. The same one-path calculation as in H6(4) gives amplitude $\eta/4$ at $(2j+1,2j+2)$ from adjacent coarse sites $j,j+1$, with probability $1/16$. The three channels describe occupied pairs. The empty pair is a separate vector of total charge $1$.

## 3. The four-label site

**H6.** *Assume (Z), (T) and (F), and let $U=F(c_{L,L}^2)\in\mathrm{End}_{\mathcal C}(H\otimes H)$.*

1. *$\theta_L=\theta_{12}=e^{4\pi i/5}$, and $L$ is self-dual. On the line $\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,L\otimes L)$ the monodromy is $\theta_L^{-2}=e^{2\pi i/5}$.*
2. *$U$ acts on the whole space $\mathrm{Hom}_{\mathcal C}(1,H\otimes H)\cong\mathbb C^3$ as the scalar $e^{2\pi i/5}$.*
3. *$U$ is unitary and not a scalar. Its eigenvalues are $\theta_c\,\theta_L^{-2}$ over the simples $c$ of $L\otimes L$, namely $e^{2\pi i r}$ with*
$$r=\tfrac15\ \ (c=0,10),\quad \tfrac4{15}\ \ (2),\quad \tfrac25\ \ (4),\quad \tfrac35\ \ (6,12),\quad \tfrac{13}{15}\ \ (8),\quad \tfrac1{15}\ \ (14^\pm).$$
*None equals $1$.*
4. *In the four-tap synthesis of [collisions.md](collisions.md) with every $U_{n,k}=U$, let adjacent coarse particles at $j,j+1$ fuse along the line $F\,\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,L\otimes L)$. They reach fine sites $2j+1,2j+2$ with amplitude $e^{2\pi i/5}/4$ times the same labels and fusion vector, of squared modulus $1/16$. By item 2 the same holds on every pair channel of trivial charge.*

*Proof.* (1) $12(12+2)/120=7/5$ gives $\theta_{12}=e^{4\pi i/5}$, and the Fibonacci unit contributes $1$. The self-dual $V_{12}$ gives a self-dual local module, and $\mathrm{Hom}(\mathbb 1,L\otimes L)$ is a line. Balancing reads $c_{L,L}^2=\theta_{L\otimes L}(\theta_L^{-1}\otimes\theta_L^{-1})$ [Ki, (216)], so on the unit channel $c_{L,L}^2=\theta_{\mathbb 1}\theta_L^{-2}=e^{-8\pi i/5}=e^{2\pi i/5}$.

(2) The [branching table](half-e8-lifts.md) makes the three channels visible. The second component of $L^2$ is the Fibonacci unit. Thus only $(0,1)$ and $(10,1)$ can contribute a copy of the vacuum after forgetting. The fusion rule in (3) supplies one copy of the first and two of the second, from $j=10,18$. Both twists are one, since $10\cdot12/120=1$ and $18\cdot20/120=3$. Balancing therefore gives the same scalar $\theta_L^{-2}$ on all three lines. One can check the dimension directly since each of $x,y,t$ is self-dual.

(3) $F$ is faithful and the decomposition of $L\otimes L$ into simple summands $c$ splits $U$ into $\theta_c\theta_L^{-2}\,\mathrm{id}_{F(c)}$. In $SU(2)_{28}$, $V_{12}\otimes V_{12}=V_0\oplus V_2\oplus\dots\oplus V_{24}$, and the free functor sends $V_k$ to $(k)$ for $k\le12$, $V_{14}$ to $14^+\oplus14^-$ and $V_k$ to $(28-k)$ for $k\ge16$. The values of $r$ follow from (T). A unitary centre has unitary braiding, so $U$ is unitary.

(4) Under the first layer the particle at $2j$ reaches $2j+1$ with amplitude $\sin\frac\pi{12}$ and the one at $2j+2$ stays with $\cos\frac\pi{12}$. Their product is $\frac14$ and no other path reaches this pair. The second layer then applies $U$ to the occupied pair $(2j+1,2j+2)$, which by (1) is the scalar $e^{2\pi i/5}$ on the distinguished line and by (2) on the whole trivial channel. $\square$

The phase changes while the squared amplitude remains $1/16$. For the four-label site, by W5 and W6 the limits for $U$ and $U=\mathrm{id}$ are canonically equivalent. The phase is therefore a finite-scale effect unless a dynamics detects it.

## 4. A continuum comparator (H7)

**H7 (source, conditional comparator).** Bischoff realises the quantum double of every subfactor of index below $4$ as the representation category of a completely rational conformal net [Bi, Prop. 4.6 and Cor. 4.7]. For $E_8$ the net is $\mathcal A_{D_{16}}\otimes\mathcal A_{F_4,1}$, the $\mathbb Z/2$ simple-current extension of $SU(2)_{28}$ tensored with $(F_4)_1$ [Bi, Cor. 4.7 and Ex. 4.12]. Since $\mathrm{Rep}(\mathcal A_{G_2,1})\simeq\mathrm{Rep}(\mathcal A_{F_4,1})^{\rm rev}$ [Bi, p. 8], its twists $e^{2\pi ih}$ match the orientation of §1.

*Benchmark.* Take $c=c_{28}+c_{F_4,1}=\tfrac{14}5+\tfrac{26}5=8$, with $c_k=3k/(k+2)$ [Bi, p. 8]. The level-one $F_4$ term is $52/(1+9)$ by the [Sugawara calculation](https://arxiv.org/pdf/2612.08221#page=8), Proposition 7. Let $L_n=L_n^{D_{16}}+L_n^{F_4}$, $L_n^*=L_{-n}$, $L_n\Omega=0$ for $n\ge-1$ and $\|\Omega\|=1$. Then
$$\|L_{-2}\Omega\|^2=\langle\Omega,[L_2,L_{-2}]\Omega\rangle=\langle\Omega,(4L_0+\tfrac c2)\Omega\rangle=\tfrac c2=4.$$

The value $c=8$ belongs to this realisation. Intrinsic modular data determine only its residue modulo eight. The norm is a conditional benchmark for a normalised chiral vacuum if we aim at this specific net. We have no derivation of this net or its central charge from the lattice.

## Exact checks

[The wavelet test](../tests/test_wavelets.py) fixes the positive sign of the contact amplitude. [The half-$E_8$ test](../tests/test_half_e8.py) checks the phase exponents as rational numbers in turns, including the three occupied channels of total vacuum charge.

## References

- [EM] C. Edie-Michell, *The Brauer–Picard groups of fusion categories coming from the ADE subfactors*, [arXiv:1709.04721](https://arxiv.org/pdf/1709.04721#page=12), Lemma 3.3 on PDF p. 12. His conventions for $q$ and the braiding are on PDF pp. 7–11 and were not used for the orientation.
- [Bi] M. Bischoff, *A remark on CFT realization of quantum doubles of subfactors. Case index $<4$*, [arXiv:1506.02606](https://arxiv.org/pdf/1506.02606#page=8). Twists, dimensions and $c_k$ of $SU(2)_k$, Prop. 3.7, Ex. 3.9 and $\mathrm{Rep}(\mathcal A_{G_2,1})\simeq\mathrm{Rep}(\mathcal A_{F_4,1})^{\rm rev}$ on PDF p. 8. Prop. 4.6 on PDF p. 10. Cor. 4.7 on PDF pp. 10–11. Ex. 4.12 on PDF p. 12.
- [KO] A. Kirillov Jr., V. Ostrik, [arXiv:math/0101219](https://arxiv.org/pdf/math/0101219#page=13), Thm 1.17 on PDF p. 13.
- [DMNO] A. Davydov, M. Müger, D. Nikshych, V. Ostrik, [arXiv:1009.2117](https://arxiv.org/pdf/1009.2117#page=28), Lemma 5.26 and the proof of Lemma 5.27 on PDF p. 28.
- [Ki] A. Kitaev, *Anyons in an exactly solved model and beyond*, [arXiv:cond-mat/0506438](https://arxiv.org/pdf/cond-mat/0506438#page=82), (211)–(215) on PDF p. 82 and (216) on PDF p. 83.

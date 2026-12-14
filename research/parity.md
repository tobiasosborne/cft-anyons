# One fine step on the odd $E_8$ chain

*14 December 2026. [Independent review](reviews/parity.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5.*

**Question.** On the cyclic chain of $2N$ odd strands $u$ of the $E_8$ fusion category, the shift by one fine edge exchanges the even and odd sectors. Is the ground state of $S=-\sum_iU_i$ in the even sector nevertheless invariant under that shift, on every Temperley–Lieb word?

**Answer in brief.** Yes (H14). The even ground state is unique by Perron–Frobenius. Left multiplication by $u$ commutes with every $U_i$, including the seam, and is invertible because $u^8-7u^6+14u^4-8u^2+1=0$ in the fusion ring. Its unitary polar part, composed with the shift, is a unitary on the even sector that moves every $U_i$ one step. The fold of [R16] needs exactly this invariance.

## 1. Setting

Let $\mathcal B=\mathcal B_A$ be the unitary rank-8 $E_8$ fusion category of [half-e8.md](half-e8.md), §1. Its simples are the vertices of the $E_8$ graph, with $1$ at the end of the long arm and $u=F_A(V_1)$ its neighbour. Then $d=d_u=2\cos(\pi/30)$ and $u\otimes u=1\oplus x=Y$. All eight simples are self-dual, because their dimensions are distinct, so the fusion ring is commutative. Tensoring with $u$ on either side is the adjacency $M$ of $E_8$, which is multiplicity free. A simple is even or odd by the parity of its distance from $1$, and the even ones form half-$E_8$.

Fix $L=2N\ge2$ and indices in $\mathbb Z/L$. For every ordered pair $b\sim a$ of neighbours choose a unit vector $w_{ba}\in\mathrm{Hom}(a,b\otimes u)$, with the inner product $f^*g=\langle f,g\rangle 1_a$. The Hilbert space $K$ has orthonormal basis $e_\gamma$, one for each closed walk $\gamma=(a_0,\dots,a_{L-1})$ on $E_8$, and $e_\gamma$ stands for the string of steps $w_{a_{j-1}a_j}$. Let $K_{\rm even}$ and $K_{\rm odd}$ be spanned by the walks with $a_0$ even and odd. As a vector space $K_{\rm even}=\bigoplus_{a\in\text{half-}E_8}\mathrm{Hom}(a,a\otimes Y^{\otimes N})$.

Let $P$ be the orthogonal projection of $u\otimes u$ onto its unit summand. The operator $U_i$ acts on the two steps at edges $i,i+1$, viewed in $\mathrm{Hom}(a_{i+1},a_{i-1}\otimes u\otimes u)$, by post-composition with $1\otimes dP$, and as the identity on all other steps. The rule is the same at every $i$, the seam included. The shift $R e_{(a_0,\dots,a_{L-1})}=e_{(a_1,\dots,a_{L-1},a_0)}$ is a permutation of the basis, so it is unitary, it maps $K_{\rm even}$ onto $K_{\rm odd}$, and $R^*U_iR=U_{i+1}$.

## 2. Result

**H14 (proposed result).** Put $S=-\sum_{i\in\mathbb Z/L}U_i$.

1. The lowest eigenvalue of $S$ on $K_{\rm even}$ is simple. For a suitable choice of the $w_{ba}$ its eigenvector $\Omega$ has strictly positive coordinates.
2. There is a unitary $W$ on $K_{\rm even}$ with $W^*U_iW=U_{i+1}$ for every $i$.
3. Hence $\langle\Omega,U_{i_1}\cdots U_{i_k}\Omega\rangle=\langle\Omega,U_{i_1+1}\cdots U_{i_k+1}\Omega\rangle$ for every word.

Item 2 does not use the sign of $S$. Item 3 therefore holds for every simple eigenvalue of $\pm\sum_iU_i$ on $K_{\rm even}$. Nothing is claimed about $W^L$, the gap or a continuum limit.

## 3. Proof

**Step 1 (signs).** Fix a simple $b$. The image of $1_b\otimes P$ in $\mathrm{Hom}(b,b\otimes u\otimes u)$ is one-dimensional, because $b$ is simple and $u\otimes u$ contains $1$ once. Let $v_b$ be a unit vector in it and expand $v_b=\sum_{a\sim b}c_{b,a}(w_{ba}\otimes1_u)w_{ab}$. On the span of walks with $a_{i-1}=a_{i+1}=b$ and the other labels fixed, $U_i$ is $d\,|v_b\rangle\langle v_b|$. It vanishes on walks with $a_{i-1}\ne a_{i+1}$, since $\mathrm{Hom}(a_{i+1},a_{i-1})=0$.

Each $c_{b,a}$ is nonzero. Indeed $(w_{ba}^*\otimes1_u)v_b=c_{b,a}w_{ab}$ by orthonormality, and the left side is the image of $w_{ba}^*\ne0$ under the Frobenius reciprocity map $\mathrm{Hom}(b\otimes u,a)\to\mathrm{Hom}(b,a\otimes u)$, $g\mapsto(g\otimes1_u)(1_b\otimes\mathrm{coev}_u)$, rescaled by $d^{-1/2}$ up to a phase. Rigidity makes this map bijective.

Now remove the phases. Replacing $w_{ba}$ by $e^{i\varphi_{ba}}w_{ba}$ multiplies $c_{b,a}$ by $e^{-i\psi_{ab}}$ with $\psi_{ab}=\varphi_{ab}+\varphi_{ba}$, and replacing $v_b$ by $e^{i\alpha_b}v_b$ multiplies every $c_{b,\cdot}$ by $e^{i\alpha_b}$ and leaves $U_i$ unchanged. With $\theta_{ba}=\arg c_{b,a}$ we need $\theta_{ba}+\alpha_b=\psi_{ab}=\theta_{ab}+\alpha_a$ on every edge. That is $\alpha_a-\alpha_b=\theta_{ba}-\theta_{ab}$, a condition on edges only. As $E_8$ is a tree, put $\alpha_1=0$ and propagate outwards, then read off $\psi_{ab}$ and take $\varphi_{ab}=\varphi_{ba}=\psi_{ab}/2$. Every $c_{b,a}$ is then positive. Since the rule for $U_i$ is local and the gauge depends only on the oriented edge, $R$ is still the basis permutation.

Two distinct walks give a nonzero entry of $S$ exactly when they differ at one position $i$ with $a_{i-1}=a_{i+1}=b$, and then only $U_i$ contributes, with entry $-d\,c_{b,a'}c_{b,a}<0$. So $S$ is real symmetric with nonpositive off-diagonal entries. Each $U_i$ preserves $K_{\rm even}$, since the new label $a_i'$ and the old one are both neighbours of $a_{i-1}$.

**Step 2 (connectivity).** Let $\ell(a)$ be the distance from $1$ and $\Lambda(\gamma)=\sum_j\ell(a_j)$. Suppose $\max_j\ell(a_j)\ge2$, attained at $i$. Neighbours differ in $\ell$ by exactly one, so maximality forces $\ell(a_{i\pm1})=\ell(a_i)-1$. In a tree a vertex off the root has a single neighbour nearer the root, so $a_{i-1}=a_{i+1}$ is the parent $p$ of $a_i$. Since $\ell(p)\ge1$, $p$ has a parent $g\ne a_i$, and flipping $a_i$ to $g$ lowers $\Lambda$ by $2$. After finitely many flips every label lies in $\{1,u\}$, and the walk alternates. Fixing the parity of $a_0$ leaves one such walk. Flips are reversible, so the flip graph on each sector is connected. Hence $c\mathbf 1-S$ is a nonnegative irreducible matrix on $K_{\rm even}$ for large $c$, and Perron–Frobenius gives item 1.

**Step 3 (left multiplication).** For an object $w$ and walks $\gamma,\gamma'$ put
$$\langle e_{\gamma'},T_we_\gamma\rangle=\sum_{(\alpha_j)}\prod_{j\in\mathbb Z/L}\big\langle w_{a'_{j-1}a'_j},\,(\alpha_{j-1}^*\otimes1_u)(1_w\otimes w_{a_{j-1}a_j})\alpha_j\big\rangle ,$$
where $\alpha_j$ runs over an orthonormal basis of $\mathrm{Hom}(a'_j,w\otimes a_j)$ and the indices close cyclically. The morphism inside lies in $\mathrm{Hom}(a'_j,a'_{j-1}\otimes u)$, which is spanned by $w_{a'_{j-1}a'_j}$ or is zero.

(a) *Choices.* Each $\alpha_j$ enters linearly once and antilinearly once, so a unitary change of basis at one vertex cancels.

(b) *Ring.* $T_1=\mathbf 1$. A basis for $w\oplus w'$ is the union of bases, and mixed terms vanish because $1_{w\oplus w'}$ is diagonal, so $T_{w\oplus w'}=T_w+T_{w'}$. For $T_wT_v$, write the middle factor $X_j=(\alpha_{j-1}^*\otimes1)(1_v\otimes w_{a_{j-1}a_j})\alpha_j$ as $\langle w_{a'_{j-1}a'_j},X_j\rangle w_{a'_{j-1}a'_j}$. Summing over the middle walk then yields the defining sum for $w\otimes v$ with $\gamma_j=(1_w\otimes\alpha_j)\beta_j$. These form an orthonormal basis of $\mathrm{Hom}(a''_j,w\otimes v\otimes a_j)$ because $\sum\alpha\alpha^*=1_{v\otimes a_j}$. So $T_wT_v=T_{w\otimes v}$.

(c) *Locality.* Fix $i$ and the outer labels $a_{i\pm1},a'_{i\pm1}$. Contracting the inner index with $\sum_{a'_i,\alpha_i}\alpha_i\alpha_i^*=1_{w\otimes a_i}$ shows that $T_w$ acts on the two-step block $Z\in\mathrm{Hom}(a_{i+1},a_{i-1}\otimes u\otimes u)$ as $Z\mapsto(\alpha_{i-1}^*\otimes1_{u\otimes u})(1_w\otimes Z)\alpha_{i+1}$. By the interchange law this commutes with post-composition by $1\otimes dP$. The definition is cyclic, so the argument applies at the seam as well, and $[T_w,U_i]=0$ for every $i$.

(d) *Parity.* Every summand of $u\otimes a$ has the parity opposite to $a$, so $T_u$ exchanges $K_{\rm even}$ and $K_{\rm odd}$.

**Step 4 (the unitary).** By (b), $w\mapsto T_w$ is a unital homomorphism from the complexified fusion ring. Left multiplication by $u$ on the ring has matrix $M$, whose characteristic polynomial is $p(z)=z^8-7z^6+14z^4-8z^2+1$. Cayley–Hamilton applied to the class of $1$ gives $p(u)=0$, so $p(T_u)=0$. Writing $p(z)=zq(z)+1$ gives $T_u^{-1}=-q(T_u)$. Let $T_u=V|T_u|$ be the polar decomposition. Then $V$ is unitary, and it exchanges the sectors because $T_u$ and $T_u^*$ do. Each $U_i$ is self-adjoint and commutes with $T_u$, so it commutes with $T_u^*$, with $|T_u|^{-1}$ and with $V$. Put $W=VR|_{K_{\rm even}}$, a unitary of $K_{\rm even}$. Then $W^*U_iW=R^*V^*U_iVR=U_{i+1}$, which is item 2. Thus $W$ commutes with $S|_{K_{\rm even}}$ and fixes its one-dimensional ground space, so $W\Omega=\lambda\Omega$ with $|\lambda|=1$. Inserting $WW^*$ between the letters of a word gives item 3. $\square$

## Open

- The positive sign $+\sum_iU_i$. Item 2 applies, but uniqueness of its ground state in $K_{\rm even}$ is not proved.
- Other inputs. The proof uses that the fusion graph of $u$ is a tree (Steps 1 and 2) and has no zero eigenvalue (Step 4). For Ising, with graph $A_3$, $T_\sigma$ is singular and Step 4 fails as written. For the negative sign [the disk argument](disk.md) proves item 3 on all trees, including this case.
- Whether $W$ is a polynomial in $T_u$ times $R$ with a closed form, and its order, are not examined.

## Diagnostics

A scratch script, not committed, built $K$ from the Perron dimensions in the positive gauge with $c_{b,a}=\sqrt{d_a/(d\,d_b)}$. These moduli are the standard ones and were not rederived here, and by Step 1 only the moduli matter on a tree. For $L=4,6,8$ each sector has dimension $21,73,269$. The two sectors have the same lowest eigenvalue and gap, as $T_u$ predicts, and the six words tested agree under every shift to $10^{-10}$. The characteristic polynomial and $\det M=1$ were checked exactly. These are checks, not part of the proof.

## References

- [half-e8.md](half-e8.md), §1 and H1, for $\mathcal B_A$, the $E_8$ adjacency and the dimensions. These rest on [KO] A. Kirillov Jr., V. Ostrik, [arXiv:math/0101219v3](https://arxiv.org/pdf/math/0101219v3#page=28), Thm 6.1, p. 28, and p. 30.
- The Perron–Frobenius theorem for irreducible nonnegative matrices and the polar decomposition are standard. No source was consulted.
- [R16] The fold that consumes item 3 is studied elsewhere and was not read here.

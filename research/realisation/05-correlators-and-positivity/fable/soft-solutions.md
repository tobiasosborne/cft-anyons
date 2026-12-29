# Soft solutions

**Question.** Which of the conditions on a correlator system can be met for every category without knowing a conformal field theory, and which combination holds the problem?

**Answer.** Each of positivity, braided locality and positive energy can be dropped at no cost, for every category. All four conditions together still have cheap solutions with charged sectors whenever the category has a commutative Frobenius algebra, and the centre of a fusion category always has one. What separates a theory from these is uniqueness of the vacuum in every sector, which is neither closed nor convex.

Status: proposed, unreviewed. Fable prover, pair 5, 29 December 2026. Definitions and conditions (P), (B), (S), (C) are in [formulation.md](formulation.md). F1 is the result of that note, G1 the result of [gaussian-no-go.md](gaussian-no-go.md).

## 0. One more condition

**(V) Vacuum.** In the sector spaces $\mathcal H_\beta$ of [formulation.md §1](formulation.md#1-definitions), on which translations act unitarily by $t\otimes f\mapsto t\otimes\tau_af$, the vectors fixed by all translations are $\mathbb C\Omega$ for $\beta=\mathbf 1$ and $0$ for simple $\beta\ne\mathbf 1$.

## 1. Summary

| System | (P) | (B) | (S) | (C) | (V) | Exists for | Proof |
|---|---|---|---|---|---|---|---|
| trivial $\varepsilon$ | yes | yes | yes | yes | yes, support $\{\mathbf 1\}$ | every $\mathcal M$, $X$ | F1 |
| planar Gaussian $W^{\rm pl}$ | yes | **no** | yes | yes | not examined | every unitary fusion category, no braiding needed | S1 |
| two-point only $W^{(2)}$ | **no** | yes | yes | yes | undefined | every $\mathcal M$, $X$ | S2 |
| condensate $W^L$ | yes | yes | yes | yes, $D=0$ | **no** | every commutative C*-Frobenius algebra $L$ | S3 |
| categorical white noise | yes | yes | **no** | yes | not examined | every $\mathcal M$, claimed by my buddy | [`../opus/`](../opus/README.md), unreviewed |

No system is known for an arbitrary $\mathcal M$ that has (P), (B), (S), (V) and a charged sector in its support.

## 2. S1, the planar Gaussian

**Inputs.** $\mathcal M$ a unitary fusion category, $(X,r)$ a real object. $\mu$ a positive tempered measure on $[0,\infty)$, $D(\xi)=\int e^{-ip\xi}d\mu(p)\in\mathcal S'(\mathbb R)$, and $\langle f,g\rangle_D=\iint D(x-y)\overline{f(x)}g(y)\,dx\,dy=\int\overline{\check f(p)}\check g(p)\,d\mu(p)$ with $\check f(p)=\int f(x)e^{ipx}dx$. $K$ is $\mathcal S(\mathbb R)$ with this positive semidefinite form.

**Construction.** For an object $\alpha$ let $\mathcal F(\alpha)=\bigoplus_{k\ge0}\operatorname{Hom}(\alpha,X^k)\otimes K^{\otimes k}$ (algebraic). For $A=s\otimes F\in\mathcal F(\alpha)$ and $B=t\otimes G\in\mathcal F(\beta)$ of the same level $k$ put $\langle\!\langle A,B\rangle\!\rangle=s^\dagger t\,\langle F,G\rangle_{K^{\otimes k}}\in\operatorname{Hom}(\beta,\alpha)$, and $0$ for different levels. For $f\in\mathcal S(\mathbb R)$ define $\Lambda(f)\colon\mathcal F(\alpha)\to\mathcal F(X\otimes\alpha)$ on $A=s\otimes(g_1\otimes\dots\otimes g_k)$ by

$$\Lambda(f)A=(1_X\otimes s)\otimes(f\otimes g_1\otimes\dots\otimes g_k)+\langle\bar f,g_1\rangle_D\,\bigl((r^\dagger\otimes1_{X^{k-1}})(1_X\otimes s)\bigr)\otimes(g_2\otimes\dots\otimes g_k),$$

the second term absent for $k=0$. Put $V_0=1\in\mathcal F(\mathbf 1)$, $V_n(f_1,\dots,f_n)=\Lambda(f_1)V_{n-1}(f_2,\dots,f_n)\in\mathcal F(X^n)$, and let $W^{\rm pl}_n(f_1\otimes\dots\otimes f_n)\in\operatorname{Hom}(X^n,\mathbf 1)$ be the level-zero component of $V_n(f_1,\dots,f_n)$.

**Outputs.**

1. $W^{\rm pl}$ is a correlator system with (P) and (S). $W^{\rm pl}_2=D(x_1-x_2)\,r^\dagger$ and $W^{\rm pl}_4=A+B$ in the notation of [gaussian-no-go.md §1](gaussian-no-go.md#1-statement) with $w=D\,r^\dagger$.
2. If $d\mu=p^{2d-1}dp/\Gamma(2d)$ with $d>0$, so $D(\xi)=(i(\xi-i0))^{-2d}$, then (C) holds with $D_X=d\,1_X$.
3. In the case of output 2, and for any unitary braiding on $\mathcal M$, (B) fails at $n=4$, $j=2$.

**Proof.**

⟨1⟩1. Each component of $V_n(f_1,\dots,f_n)$ is a finite sum of terms $s\otimes\prod_{(i,j)\in\pi}\langle\bar f_i,f_j\rangle_D\cdot(f_{k_1}\otimes\dots\otimes f_{k_l})$, with $\pi$ a set of disjoint pairs $i<j$, $k_1<\dots<k_l$ the unpaired indices and $s$ a morphism not depending on the $f_i$.
**Proof.** Induction on $n$ from the definition of $\Lambda$.

⟨1⟩2. $W^{\rm pl}_n$ extends to a continuous map on $\mathcal S(\mathbb R^n)$, translation invariant.
**Proof.** By ⟨1⟩1 it is a finite sum of morphisms times $\prod_{(i,j)\in\pi}D(x_i-x_j)$, a tensor product of tempered distributions in linearly independent coordinates.

⟨1⟩3. **Adjunction.** For $A\in\mathcal F(X^m)$, $B\in\mathcal F(X^n)$: $\ \langle\!\langle\Lambda(f)A,B\rangle\!\rangle=\bigl(1_X\otimes\langle\!\langle A,\Lambda(\bar f)B\rangle\!\rangle\bigr)(r\otimes1_{X^n})$.

⟨2⟩1. For $A=s\otimes(F_1\otimes F')$ of level $k$ and $B=t\otimes(g_1\otimes G')$ of level $j$: $\langle\!\langle A,\Lambda(\bar f)B\rangle\!\rangle=\delta_{k,j+1}\,s^\dagger(1_X\otimes t)\langle F_1,\bar f\rangle_D\langle F',G\rangle+\delta_{k,j-1}\,\langle f,g_1\rangle_D\,s^\dagger(r^\dagger\otimes1)(1_X\otimes t)\langle F,G'\rangle$.
**Proof.** Definition of $\Lambda(\bar f)$ and of the form, with $\langle\bar{\bar f},g_1\rangle_D=\langle f,g_1\rangle_D$.

⟨2⟩2. $\langle\!\langle\Lambda(f)A,B\rangle\!\rangle=\delta_{k+1,j}\,(1_X\otimes s^\dagger)t\,\langle f,g_1\rangle_D\langle F,G'\rangle+\delta_{k-1,j}\,\langle F_1,\bar f\rangle_D\,(1_X\otimes s^\dagger)(r\otimes1)t\,\langle F',G\rangle$.
**Proof.** Definition, and $\overline{\langle\bar f,F_1\rangle_D}=\langle F_1,\bar f\rangle_D$.

⟨2⟩3. **QED.** Apply $Y\mapsto(1_X\otimes Y)(r\otimes1_{X^n})$ to ⟨2⟩1. The first term becomes $(1_X\otimes s^\dagger)(1_{X^2}\otimes t)(r\otimes1)=(1_X\otimes s^\dagger)(r\otimes1)t$, the second term of ⟨2⟩2. The second becomes $(1_X\otimes s^\dagger)(1_X\otimes r^\dagger\otimes1)(r\otimes1_X\otimes1)(1_X\otimes t)=(1_X\otimes s^\dagger)t$ by the zigzag identity, the first term of ⟨2⟩2. Extend bilinearly.

⟨1⟩4. On product test functions, $G_{m,n}(f_1\otimes\dots\otimes f_m,\,g_1\otimes\dots\otimes g_n)=\langle\!\langle V_m(f_1,\dots,f_m),V_n(g_1,\dots,g_n)\rangle\!\rangle$.
**Proof.** Apply ⟨1⟩3 $m$ times to move $\Lambda(f_1),\dots,\Lambda(f_m)$ to the right. The result is $\bigl(1_{X^m}\otimes\langle\!\langle V_0,V_{m+n}(\bar f_m,\dots,\bar f_1,g_1,\dots,g_n)\rangle\!\rangle\bigr)(r_m\otimes1_{X^n})$, with the nested $r_m$ of the conventions because each step inserts $r$ inside the previous one. $\langle\!\langle V_0,\cdot\rangle\!\rangle$ is the level-zero component, and $(f_1\otimes\dots\otimes f_m)^*=\bar f_m\otimes\dots\otimes\bar f_1$. This is the definition of $G_{m,n}$.

⟨1⟩5. For $A_k\in\mathcal F(X^{n_k})$ and $t_k\in\operatorname{Hom}(\beta,X^{n_k})$, $\sum_{k,l}t_k^\dagger\langle\!\langle A_k,A_l\rangle\!\rangle t_l\ge0$.
**Proof.** The sum is $\langle\!\langle C,C\rangle\!\rangle$ for $C=\sum_kA_k\circ t_k\in\mathcal F(\beta)$, with $(s\otimes F)\circ t=st\otimes F$. Levels are orthogonal. At one level $C=\sum_iu_i\otimes F_i$ and $\langle\!\langle C,C\rangle\!\rangle=\sum_{i,i'}u_i^\dagger u_{i'}\langle F_i,F_{i'}\rangle$. The matrix $\langle F_i,F_{i'}\rangle$ is positive semidefinite, so it is $\sum_a\bar v_{ai}v_{ai'}$, and the sum is $\sum_a(\sum_iv_{ai}u_i)^\dagger(\sum_iv_{ai}u_i)\ge0$.

⟨1⟩6. (P) holds.
**Proof.** For finite sums of product test functions by ⟨1⟩4 and ⟨1⟩5. These are dense in $\mathcal S(\mathbb R^n)$, the expression in (P) is continuous in the $f_k$ by ⟨1⟩2, and the positive cone of $\operatorname{End}(\beta)$ is closed.

⟨1⟩7. (S) holds.
**Proof.** Translation invariance is ⟨1⟩2. $V_n(\tau_ag_1,\dots,\tau_ag_n)=U(a)V_n(g_1,\dots,g_n)$ with $U(a)=1\otimes\tau_a^{\otimes k}$ on level $k$, since $\langle\overline{\tau_af},\tau_ag\rangle_D=\langle\bar f,g\rangle_D$. By ⟨1⟩4, $G_{m,n}(f,\tau_ag)$ is a finite sum of morphisms times $\langle F,\tau_a^{\otimes k}G\rangle=\int e^{ia(p_1+\dots+p_k)}\overline{\check F}\check G\,d\mu^{\otimes k}$, with $p_1+\dots+p_k\ge0$. Integrating against $\chi$ gives $\hat\chi(-(p_1+\dots+p_k))=0$ when $\operatorname{supp}\hat\chi\subset(0,\infty)$. Extend from products by continuity.

⟨1⟩8. $W^{\rm pl}_2=D(x_1-x_2)r^\dagger$ and $W^{\rm pl}_4=A+B$.
**Proof.** $V_1(f_4)=1_X\otimes f_4$. $V_2(f_3,f_4)=1_{X^2}\otimes(f_3\otimes f_4)+\langle\bar f_3,f_4\rangle_Dr^\dagger$. The level-one part of $V_3(f_2,f_3,f_4)$ is $\langle\bar f_2,f_3\rangle_D(r^\dagger\otimes1_X)\otimes f_4+\langle\bar f_3,f_4\rangle_D(1_X\otimes r^\dagger)\otimes f_2$. Applying the second term of $\Lambda(f_1)$ gives $\langle\bar f_1,f_4\rangle_D\langle\bar f_2,f_3\rangle_D\,r^\dagger(1_X\otimes r^\dagger\otimes1_X)+\langle\bar f_1,f_2\rangle_D\langle\bar f_3,f_4\rangle_D\,(r^\dagger\otimes r^\dagger)$.

⟨1⟩9. Output 2.
**Proof.** $D$ is homogeneous of degree $-2d$ and by ⟨1⟩1 each term of $W^{\rm pl}_n$ has $n/2$ factors $D$.

⟨1⟩10. Output 3.
**Proof.** For $\xi<0$, $D(\xi)=e^{i\pi d}|\xi|^{-2d}$, and for $\xi>0$, $D(\xi)=e^{-i\pi d}|\xi|^{-2d}$. On $x_1<x_2<x_3<x_4$ all factors are smooth and (B) at $j=2$ would read $A(x)+B(x)=\bigl(A(s_2x)+B(s_2x)\bigr)c_2$. Let $x_2\downarrow x_1$ with $x_1,x_3,x_4$ fixed. $A(x)=D(x_1-x_2)D(x_3-x_4)(r^\dagger\otimes r^\dagger)$ is unbounded, since $r^\dagger\otimes r^\dagger\ne0$. The other three terms involve $D$ at $x_1-x_4$, $x_2-x_3$, $x_1-x_3$, $x_2-x_4$, $x_3-x_2$, which stay away from $0$, so they stay bounded. Contradiction.

⟨1⟩11. **QED.** Outputs 1, 2, 3 are ⟨1⟩6 to ⟨1⟩8, ⟨1⟩9, ⟨1⟩10.

## 3. S2, the two-point system

**Inputs.** $\mathcal M$ a unitary braided fusion category, $(X,r)$ real.

**Output.** There are $d>0$ and $u\ne0$ in $\operatorname{Hom}(X\otimes X,\mathbf 1)$ such that $W^{(2)}$ with $W_0=1$, $W_2=(i(x_1-x_2-i0))^{-2d}\,u$ and $W_n=0$ otherwise satisfies (B), (S) and (C) with $D_X=d\,1_X$. It violates (P).

**Proof.**

⟨1⟩1. $u\mapsto u\,c_{X,X}$ is a unitary operator on the nonzero Hilbert space $\operatorname{Hom}(X\otimes X,\mathbf 1)$ with $\langle u,v\rangle=v\,u^\dagger$. Let $u$ be an eigenvector, $u\,c_{X,X}=e^{i\alpha}u$, and choose $d>0$ with $2\pi d\equiv\alpha$ modulo $2\pi$.
**Proof.** $c_{X,X}$ is unitary, and $r^\dagger\ne0$.

⟨1⟩2. (B) holds.
**Proof.** Only $n=2$ is not $0=0$. With $w(\xi)=(i(\xi-i0))^{-2d}u$, for $\xi<0$: $w(\xi)=e^{i\pi d}|\xi|^{-2d}u=e^{2\pi id}w(-\xi)=w(-\xi)\,c_{X,X}$.

⟨1⟩3. (S) and (C) hold.
**Proof.** $G_{m,n}$ involves $W_{m+n}$ only, so only $m+n=2$ matters. $G_{1,1}(f,\tau_ag)$ is a morphism times $\int e^{iap}\overline{\check f}\check g\,p^{2d-1}dp$ over $p\ge0$, as in S1 ⟨1⟩7. $G_{0,2}$ and $G_{2,0}$ do not depend on $a$, and $\hat\chi(0)=0$. (C) by homogeneity.

⟨1⟩4. **QED.** (P) fails by F1 output 4: $W_2\ne0$ forces $W_4\ne0$.

**Remark.** Without (P) the conditions (B), (S), (C) are linear and do not couple different $n$. The solution of the Riemann–Hilbert problem named on the card would supply nonzero $W_n$ for each $n$ separately. That is more than S2 and no closer to a theory. Positivity is the only condition that relates $W_n$ for different $n$.

## 4. S3, condensates

**Inputs.** $\mathcal M$ a unitary braided fusion category. $(L,m,\eta)$ a commutative C*-Frobenius algebra in $\mathcal M$: $m\colon L\otimes L\to L$ associative with unit $\eta\colon\mathbf 1\to L$, $m\,c_{L,L}=m$, the Frobenius identities $(m\otimes1_L)(1_L\otimes m^\dagger)=m^\dagger m=(1_L\otimes m)(m^\dagger\otimes1_L)$, and $\eta^\dagger\eta=1$. Put $r=m^\dagger\eta$, and $m^{(0)}=\eta$, $m^{(1)}=1_L$, $m^{(n+1)}=m(1_L\otimes m^{(n)})$.

**Outputs.**

1. $(L,r)$ is a real object and $W^L_n(f)=\bigl(\int f\bigr)\,\eta^\dagger m^{(n)}$ is in $\mathsf S_C(\mathcal M,L)$ with $D=0$. So it has (P), (B), (S), (C).
2. The sector space $\mathcal H_\beta$ of $W^L$ is isomorphic to the image of $m^{(n)}$-composition in $\operatorname{Hom}(\beta,L)$, it equals $\operatorname{Hom}(\beta,L)$, and translations act trivially on it. So the support of $W^L$ is the set of simple constituents of $L$, and (V) fails as soon as $L$ has a simple constituent other than $\mathbf 1$.
3. The support of a system in $\mathsf S$ need not be closed under fusion.

**Proof.**

⟨1⟩1. $(r^\dagger\otimes1_L)(1_L\otimes r)=1_L=(1_L\otimes r^\dagger)(r\otimes1_L)$.
**Proof.** $(\eta^\dagger m\otimes1)(1\otimes m^\dagger\eta)=(\eta^\dagger\otimes1)m^\dagger m(1\otimes\eta)=(\eta^\dagger\otimes1)m^\dagger=(m(\eta\otimes1))^\dagger=1$ by the first Frobenius identity and the unit law. The other by the second.

⟨1⟩2. $m^{(n)}c_j=m^{(n)}$ and $m^{(m+n)}=m(m^{(m)}\otimes m^{(n)})$.
**Proof.** Associativity and $m\,c_{L,L}=m$.

⟨1⟩3. $(1_{L^k}\otimes m^{(k)})\,r_k=((m^{(k)})^\dagger\otimes1_L)\,r$ for $k\ge1$.
**Proof.** $k=1$ is trivial. For $k=2$: $(1\otimes m)(m^\dagger\eta\otimes1)=m^\dagger m(\eta\otimes1)=m^\dagger$ by the second Frobenius identity, so $(1_{L^2}\otimes m)(1\otimes r\otimes1)r=(1\otimes m^\dagger)m^\dagger\eta=(m^\dagger\otimes1)m^\dagger\eta$ by coassociativity. Induction on $k$ with the same two steps.

⟨1⟩4. $G_{k,n}(f,g)=\overline{\textstyle\int f}\,\int g\;(m^{(k)})^\dagger m^{(n)}$.
**Proof.** $\int f^*\otimes g=\overline{\int f}\int g$. By ⟨1⟩2, $\eta^\dagger m^{(k+n)}=r^\dagger(m^{(k)}\otimes m^{(n)})$. So $(1_{L^k}\otimes\eta^\dagger m^{(k+n)})(r_k\otimes1_{L^n})=(1_{L^k}\otimes r^\dagger)\bigl((1_{L^k}\otimes m^{(k)})r_k\otimes1_L\bigr)m^{(n)}=(1_{L^k}\otimes r^\dagger)\bigl(((m^{(k)})^\dagger\otimes1_L)r\otimes1_L\bigr)m^{(n)}$ by ⟨1⟩3, and this is $(m^{(k)})^\dagger m^{(n)}$ by ⟨1⟩1.

⟨1⟩5. (P), (B), (S), (C) hold.
**Proof.** (P): by ⟨1⟩4 the sum is $E^\dagger E$ with $E=\sum_k(\int f_k)\,m^{(n_k)}t_k$. (B): ⟨1⟩2 and $\int f\circ s_j=\int f$. (S): $\int\tau_af=\int f$, so $G_{k,n}(f,\tau_ag)$ is constant in $a$ and $\hat\chi(0)=0$. (C): $\int\delta_sf=\int f$. $W_0=\eta^\dagger\eta=1$.

⟨1⟩6. Output 2.
**Proof.** By ⟨1⟩4 the form on $\mathcal V_\beta$ is $\langle t\otimes f,t'\otimes f'\rangle=\overline{\int f}\int f'\,(m^{(k)}t)^\dagger(m^{(n)}t')$. So $t\otimes f\mapsto(\int f)\,m^{(n)}t\in\operatorname{Hom}(\beta,L)$ is isometric with dense range, and onto because $n=1$ already gives every $t\in\operatorname{Hom}(\beta,L)$. Translation leaves $\int f$ fixed.

⟨1⟩7. **QED.** Output 1 is ⟨1⟩1 and ⟨1⟩5. Output 2 is ⟨1⟩6. For output 3 it is enough that some $\mathcal M$ has a commutative C*-Frobenius algebra whose simple constituents are not closed under fusion. This last point is recalled for Lagrangian algebras of centres and is not checked in a source here, so output 3 is **conditional on that recollection**.

**Consequences, as remarks.**

- For $L=\mathbf 1$ this is the c-number field $\phi(f)=\int f$. It is not $\varepsilon$, and its support is $\{\mathbf 1\}$. So $W\ne\varepsilon$ is the wrong notion of a nontrivial solution. The right one is a charged sector in the support.
- For $\mathcal M=Z(\mathcal C)$ a Lagrangian algebra is a commutative C*-Frobenius algebra with charged constituents (recollection: Davydov, Müger, Nikshych and Ostrik, and the Longo–Rehren construction; not read here). Granting it, **for the centre form UR0 all four conditions always have a solution with charged sectors, with no conformal field theory behind it**. Its observable net is trivial and all its energy is zero.
- The same objects appear on the lattice line. By [PR168](../../../reconstruction/coexisting-vacua/README.md) a second vacuum of a local rule is a connected étale algebra in the centre, and it is not excluded there either. The link is by analogy only. Nothing of PR168 is used.
- (V) removes condensates. (V) is not closed: by F1 output 3 every theory converges to $\varepsilon$ under rescaling, and a limit of systems with (V) can acquire invariant vectors. (V) is not convex: a mixture of two systems with (V) has a two-dimensional space of invariant vectors in $\mathcal H_{\mathbf 1}$.

## 5. What is left as the core

Open, stated as a question. Does every unitary modular $\mathcal M$ admit a generating real $X$ and a $W\in\mathsf S(\mathcal M,X)$ with (V) whose support contains every simple object? By [dictionary.md](dictionary.md) this is expected to be UR1 up to regularity and one exactness condition.

(C) is not listed in the core. For a system with (P), (B), (S), (V) the scale and conformal covariance of the net it generates are expected to follow from Borchers' theorem and Wiesbrock's theorem on half-sided modular inclusions, as my buddy also notes. Not proved here and not read in the source.

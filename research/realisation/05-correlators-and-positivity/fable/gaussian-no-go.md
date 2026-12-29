# No quasi-free solution

**Question.** Can a positive solution be obtained for an arbitrary category by choosing a two-point function and taking the Gaussian functional it generates?

**Answer.** No. A solution whose four-point function is the sum over the three pairings sees only a symmetric fusion subcategory. For a modular category other than $\mathrm{Vec}$ it never sees a generating object.

Status: proposed, unreviewed. Fable prover, pair 5, 29 December 2026. Definitions and the conditions (P), (B), (S) are in [formulation.md](formulation.md). F1 is the result of that note.

## 1. Statement

**Inputs.**

- $\mathcal M$ a unitary braided fusion category, $(X,r)$ a real object, $W$ a correlator system for $(\mathcal M,X)$.
- (T2) $W_2$ is translation invariant. So there is $w\in\mathcal S'(\mathbb R)\otimes\operatorname{Hom}(X\otimes X,\mathbf 1)$ with $W_2(x_1,x_2)=w(x_1-x_2)$.
- (B2) Condition (B) for $n=2$: $w(\xi)=w(-\xi)\,c_{X,X}$ on $\xi<0$.
- (B4) Condition (B) for $n=4$, $j=1$, on test functions supported in $\mathbb R^4_{\ne}=\{x:x_i\ne x_j\ \text{for}\ i\ne j\}$.
- (F) **Free form.** On $\mathbb R^4_{\ne}$, $W_4=A+B+C$ with
  $$A(x)=w(x_1-x_2)\otimes w(x_3-x_4),\qquad B(x)=w(x_1-x_4)\bigl(1_X\otimes w(x_2-x_3)\otimes1_X\bigr),$$
  $$C(x)=\bigl(w(x_1-x_3)\otimes w(x_2-x_4)\bigr)\,c_2^{\,\epsilon(x_2,x_3)},\qquad c_2=1_X\otimes c_{X,X}\otimes1_X,$$
  where $\epsilon(x_2,x_3)=+1$ for $x_2<x_3$ and $-1$ for $x_2>x_3$. The three terms are tensor products of $w$ in independent linear coordinates, times a locally constant function on $\mathbb R^4_{\ne}$.

**Notation.** $a(h)=(1_X\otimes w(h))(r\otimes1_X)\in\operatorname{End}(X)$ for $h\in\mathcal S(\mathbb R)$. $\mathcal A=\{a(h):h\in C_c^\infty(\mathbb R\setminus\{0\})\}$. $p\in\operatorname{End}(X)$ is the right support of $\mathcal A$, the projection onto the orthogonal complement of $\bigcap_{a\in\mathcal A}\ker a$. $X_p$ is its image, with isometry $\iota\colon X_p\to X$, $\iota\iota^\dagger=p$. $\langle X_p\rangle$ is the full subcategory of subobjects of direct sums of tensor powers of $X_p$.

**Outputs.**

- **G1.** Assume (T2), (B2), (B4), (F) and that $\mathcal A$ is closed under $\dagger$. Then $c_{X_p,X_p}^2=1$, and $c_{V,U}\,c_{U,V}=1$ for all $U,V$ in $\langle X_p\rangle$. So $\langle X_p\rangle$ is symmetric.
- **G2.** Assume $W\in\mathsf S(\mathcal M,X)$ and (F). Then G1 applies, $a(h)(1-p)=0$ for every $h\in\mathcal S(\mathbb R)$, and for every $n$ and $j$ the distribution $W_n\,(1_{X^{j-1}}\otimes(1-p)\otimes1_{X^{n-j}})$ vanishes on $\mathbb R^n_{\ne}$.
- **G3.** If moreover $\mathcal M$ is modular and $X_p$ generates $\mathcal M$, then $\mathcal M\simeq\mathrm{Vec}$.

In words: away from coincident points a quasi-free solution is a correlator system of a symmetric category, that is, of bosons and fermions with a compact gauge group in the sense of Doplicher and Roberts. That last identification is recollection and is not used.

## 2. Proof of G1

⟨1⟩1. For $u,v\in\operatorname{Hom}(X\otimes X,\mathbf 1)$, with $c_1=c_{X,X}\otimes1_{X^2}$:

- (I1) $(v\otimes u)\,c_2c_1=u\,(1_X\otimes v\otimes1_X)$ and $(v\otimes u)\,c_2^{-1}c_1^{-1}=u\,(1_X\otimes v\otimes1_X)$.
- (I2) $u\,(1_X\otimes v\otimes1_X)\,c_1=(v\otimes u)\,c_2^{-1}$ and $u\,(1_X\otimes v\otimes1_X)\,c_1^{-1}=(v\otimes u)\,c_2$.

**Proof.** Naturality of the braiding in $v\colon X\otimes X\to\mathbf 1$ and the hexagon $c_{X,X\otimes X}=(1_X\otimes c)(c\otimes1_X)$ give (N+) $(v\otimes1_X)(1_X\otimes c)(c\otimes1_X)=1_X\otimes v$. The same for the braiding $c^{-1}$ of the reversed category, with $c_{X\otimes X,X}^{-1}=(1_X\otimes c^{-1})(c^{-1}\otimes1_X)$, gives (N−) $(v\otimes1_X)(1_X\otimes c^{-1})(c^{-1}\otimes1_X)=1_X\otimes v$. (I1) is $u$ applied to (N±) tensored with $1_X$ on the right. Multiply (N−) on the right by $c\otimes1_X$ to get $(1_X\otimes v)(c\otimes1_X)=(v\otimes1_X)(1_X\otimes c^{-1})$; tensor with $1_X$ on the right and apply $u$ for the first identity of (I2). The second follows in the same way from (N+).

⟨1⟩2. On $\Omega_+=\{x\in\mathbb R^4_{\ne}:x_1<x_2<x_3\}$, $\ \bigl(w(x_1-x_3)\otimes w(x_2-x_4)\bigr)(c_2-c_2^{-1})=0$.

⟨2⟩1. On $\Omega_+$, $W_4(x)=W_4(s_1x)\,c_1$.
**Proof.** (B4), since $x_1<x_2$.

⟨2⟩2. On $\Omega_+$, $A(s_1x)\,c_1=A(x)$.
**Proof.** $A(s_1x)c_1=\bigl(w(x_2-x_1)\,c\bigr)\otimes w(x_3-x_4)$ and $w(x_2-x_1)\,c=w(x_1-x_2)$ by (B2), since $x_1-x_2<0$.

⟨2⟩3. On $\Omega_+$, $C(s_1x)\,c_1=B(x)$.
**Proof.** $s_1x=(x_2,x_1,x_3,x_4)$ and $x_1<x_3$, so $C(s_1x)=\bigl(w(x_2-x_3)\otimes w(x_1-x_4)\bigr)c_2$. Apply the first identity of (I1) with $v=w(x_2-x_3)$, $u=w(x_1-x_4)$, coefficientwise in a basis of $\operatorname{Hom}(X^2,\mathbf 1)$.

⟨2⟩4. On $\Omega_+$, $B(s_1x)\,c_1=\bigl(w(x_1-x_3)\otimes w(x_2-x_4)\bigr)c_2^{-1}$.
**Proof.** $B(s_1x)=w(x_2-x_4)\bigl(1_X\otimes w(x_1-x_3)\otimes1_X\bigr)$. Apply the first identity of (I2) with $u=w(x_2-x_4)$, $v=w(x_1-x_3)$.

⟨2⟩5. **QED.** On $\Omega_+$, $x_2<x_3$, so $C(x)=\bigl(w(x_1-x_3)\otimes w(x_2-x_4)\bigr)c_2$. By (F) and ⟨2⟩1 to ⟨2⟩4, $0=W_4(x)-W_4(s_1x)c_1=C(x)-B(s_1x)c_1$, which is the claim.

⟨1⟩3. On $\Omega_-=\{x\in\mathbb R^4_{\ne}:x_3<x_2<x_1\}$, $\ \bigl(w(x_1-x_3)\otimes w(x_2-x_4)\bigr)(c_2^{-1}-c_2)=0$.
**Proof.** As ⟨1⟩2 with all inequalities reversed. (B4) gives $W_4(x)=W_4(s_1x)c_1^{-1}$. (B2) on $\xi>0$ reads $w(\xi)=w(-\xi)c^{-1}$ and gives $A(s_1x)c_1^{-1}=A(x)$. $x_1>x_3$ gives $C(s_1x)=(\dots)c_2^{-1}$ and the second identity of (I1) gives $C(s_1x)c_1^{-1}=B(x)$. The second identity of (I2) gives $B(s_1x)c_1^{-1}=(w(x_1-x_3)\otimes w(x_2-x_4))c_2$. And $C(x)=(w(x_1-x_3)\otimes w(x_2-x_4))c_2^{-1}$ since $x_2>x_3$.

⟨1⟩4. For all $h,k\in C_c^\infty(\mathbb R\setminus\{0\})$, $\ \bigl(w(h)\otimes w(k)\bigr)\bigl(1_X\otimes(c-c^{-1})\otimes1_X\bigr)=0$.
**Proof.** Let $T(u,v)=(w(u)\otimes w(v))(c_2-c_2^{-1})$, a distribution on $\mathbb R^2$. By ⟨1⟩2 its pull-back under $x\mapsto(x_1-x_3,x_2-x_4)$ vanishes on $\Omega_+$. Given $u_0<0$ and $v_0\ne0$ put $x_3=0$, $x_1=u_0$, choose $x_2\in(u_0,0)\setminus\{v_0,v_0+u_0\}$ and $x_4=x_2-v_0$. This point is in $\Omega_+$ and maps to $(u_0,v_0)$. $\Omega_+$ contains a product neighbourhood of it in the coordinates $(u,v,x_2,x_3)$. Testing with $\varphi(u,v)\psi(x_2,x_3)$, $\int\psi=1$, gives $T(\varphi)=0$ for $\varphi$ supported near $(u_0,v_0)$. So $T=0$ on $\{u<0,v\ne0\}$. By ⟨1⟩3 in the same way $T=0$ on $\{u>0,v\ne0\}$. A partition of unity gives $T(h\otimes k)=0$.

⟨1⟩5. $w(h)=r^\dagger(1_X\otimes a(h))$ and $w(h)=r^\dagger(a'(h)\otimes1_X)$, where $a'(h)=(w(h)\otimes1_X)(1_X\otimes r)$. Moreover $a'(h)=a(h)^\vee$ with $b^\vee=(r^\dagger\otimes1_X)(1_X\otimes b\otimes1_X)(1_X\otimes r)$, and $b\mapsto b^\vee$ is a linear bijection of $\operatorname{End}(X)$ with $(bb')^\vee=b'^\vee b^\vee$ and inverse ${}^\vee b=(1_X\otimes r^\dagger)(1_X\otimes b\otimes1_X)(r\otimes1_X)$.
**Proof.** Each identity is one application of the two zigzag identities of $r$ and the interchange law.

⟨1⟩6. The map $\operatorname{End}(X\otimes X)\to\operatorname{Hom}(X^4,\mathbf 1)$, $T\mapsto(r^\dagger\otimes r^\dagger)(1_X\otimes T\otimes1_X)$, is injective.
**Proof.** $T=(1_X\otimes F\otimes1_X)(r\otimes1_{X^2}\otimes r)$ for $F$ the image of $T$, by the two zigzag identities.

⟨1⟩7. For all $h,k\in C_c^\infty(\mathbb R\setminus\{0\})$, $\ (a(h)\otimes a(k)^\vee)\,(c_{X,X}^2-1)=0$ in $\operatorname{End}(X\otimes X)$.
**Proof.** By ⟨1⟩5, $w(h)\otimes w(k)=(r^\dagger\otimes r^\dagger)(1_X\otimes a(h)\otimes a(k)^\vee\otimes1_X)$. Insert in ⟨1⟩4 and use ⟨1⟩6 to get $(a(h)\otimes a(k)^\vee)(c-c^{-1})=0$. Multiply on the right by $c$.

⟨1⟩8. Let $p'$ be the right support of $\mathcal A^\vee=\{a^\vee:a\in\mathcal A\}$, with image $X_{p'}$. Then $c_{X_{p'},X_p}\,c_{X_p,X_{p'}}=1_{X_p\otimes X_{p'}}$.
**Proof.** Pick $a_1,\dots,a_N$ spanning $\mathcal A$. $P=\sum_ia_i^\dagger a_i$ has kernel $\bigcap\ker a_i$, so $p=QP$ for the inverse $Q$ of $P$ on its range. Likewise $p'=Q'\sum_j(a_j^\vee)^\dagger a_j^\vee$. By ⟨1⟩7, $(p\otimes p')(c^2-1)=(Q\otimes Q')\sum_{i,j}(a_i^\dagger\otimes(a_j^\vee)^\dagger)(a_i\otimes a_j^\vee)(c^2-1)=0$. With isometries $\iota,\iota'$ onto the images, naturality gives $c_{X,X}^2(\iota\otimes\iota')=(\iota\otimes\iota')\,c_{X_{p'},X_p}c_{X_p,X_{p'}}$. Apply $\iota^\dagger\otimes\iota'^\dagger$ to $(p\otimes p')(c^2-1)(\iota\otimes\iota')=0$.

⟨1⟩9. There are an object $E$ isomorphic to $X_{p'}$ and morphisms $\mathrm{ev}\in\operatorname{Hom}(E\otimes X_p,\mathbf 1)$, $\mathrm{coev}\in\operatorname{Hom}(\mathbf 1,X_p\otimes E)$ with $(1_{X_p}\otimes\mathrm{ev})(\mathrm{coev}\otimes1_{X_p})=1_{X_p}$.

⟨2⟩1. The left support of $\mathcal A$ is $p$.
**Proof.** $\mathcal A$ is closed under $\dagger$ by hypothesis, and the left support of $\mathcal A$ is the right support of $\mathcal A^\dagger$.

⟨2⟩2. $\bigcap_{a\in\mathcal A}\ker a^\vee=\ker e$ for the idempotent $e=p^\vee$.
**Proof.** For $v\colon\beta\to X$, $a^\vee v=\bigl(r^\dagger(v\otimes a)\otimes1_X\bigr)(1_\beta\otimes r)$, and $g\mapsto(g\otimes1_X)(1_\beta\otimes r)$ is injective on $\operatorname{Hom}(\beta\otimes X,\mathbf 1)$ by the zigzag identity. So $a^\vee v=0$ if and only if $r^\dagger(v\otimes a)=0$. By ⟨2⟩1, $p=\sum_ia_ib_i$ for some $b_i\in\operatorname{End}(X)$ and $a=pa$ for $a\in\mathcal A$. So $r^\dagger(v\otimes a)=0$ for all $a\in\mathcal A$ if and only if $r^\dagger(v\otimes p)=0$, if and only if $p^\vee v=0$. $e$ is idempotent by ⟨1⟩5.

⟨2⟩3. Let $E$ be the image of $e$, with $\sigma\colon E\to X$, $\pi\colon X\to E$, $\pi\sigma=1_E$, $\sigma\pi=e$. Then $\pi\iota'\colon X_{p'}\to E$ is an isomorphism.
**Proof.** By ⟨2⟩2, $p'$ projects onto $(\ker e)^\perp$, so $e=ep'$. If $\pi\iota'v=0$ then $e\iota'v=0$, so $\iota'v$ lies in $\ker e$ and in its orthogonal complement, and $v=0$. And $\pi=\pi e=\pi ep'=(\pi\iota')\iota'^\dagger$ is epic, so $\pi\iota'$ is epic. $\mathcal M$ is semisimple.

⟨2⟩4. **QED.** Put $\mathrm{ev}=r^\dagger(\sigma\otimes\iota)$ and $\mathrm{coev}=(\iota^\dagger\otimes\pi)r$. Then $(1_{X_p}\otimes\mathrm{ev})(\mathrm{coev}\otimes1_{X_p})=\iota^\dagger\,{}^\vee e\,\iota=\iota^\dagger p\iota=1_{X_p}$, since ${}^\vee(p^\vee)=p$ by ⟨1⟩5.

⟨1⟩10. **Lemma D.** Let $A,B,E$ be objects, $\mathrm{ev}\in\operatorname{Hom}(E\otimes B,\mathbf 1)$, $\mathrm{coev}\in\operatorname{Hom}(\mathbf 1,B\otimes E)$ with $(1_B\otimes\mathrm{ev})(\mathrm{coev}\otimes1_B)=1_B$. If $c_{E,A}c_{A,E}=1$ then $c_{B,A}c_{A,B}=1$.

⟨2⟩1. $(\mathrm{ev}\otimes1_A)(1_E\otimes c_{A,B})(c_{A,E}\otimes1_B)=1_A\otimes\mathrm{ev}$.
**Proof.** Naturality of $c_{A,-}$ in $\mathrm{ev}$ and the hexagon for $c_{A,E\otimes B}$.

⟨2⟩2. $(\mathrm{ev}\otimes1_A)(1_E\otimes c_{B,A}^{-1})(c_{E,A}^{-1}\otimes1_B)=1_A\otimes\mathrm{ev}$.
**Proof.** Naturality of $c_{-,A}$ in $\mathrm{ev}$ gives $\mathrm{ev}\otimes1_A=(1_A\otimes\mathrm{ev})\,c_{E\otimes B,A}$, and $c_{E\otimes B,A}=(c_{E,A}\otimes1_B)(1_E\otimes c_{B,A})$.

⟨2⟩3. $(\mathrm{ev}\otimes1_A)(1_E\otimes c_{A,B})=(\mathrm{ev}\otimes1_A)(1_E\otimes c_{B,A}^{-1})$.
**Proof.** The hypothesis gives $c_{E,A}^{-1}=c_{A,E}$. Compare ⟨2⟩1 and ⟨2⟩2 and cancel the invertible $c_{A,E}\otimes1_B$.

⟨2⟩4. **QED.** For $T\in\operatorname{Hom}(A\otimes B,B\otimes A)$, $\bigl(1_B\otimes(\mathrm{ev}\otimes1_A)(1_E\otimes T)\bigr)(\mathrm{coev}\otimes1_{A\otimes B})=T$ by the hypothesis on $\mathrm{ev},\mathrm{coev}$. So ⟨2⟩3 gives $c_{A,B}=c_{B,A}^{-1}$.

⟨1⟩11. $c_{X_p,X_p}^2=1$.
**Proof.** By ⟨1⟩8 and ⟨2⟩3 of ⟨1⟩9 and naturality, $c_{E,X_p}c_{X_p,E}=1$. Apply ⟨1⟩10 with $A=B=X_p$ and the data of ⟨1⟩9.

⟨1⟩12. If $c_{B_i,A}c_{A,B_i}=1$ for $i=1,2$ then the same holds for $B_1\otimes B_2$, for $B_1\oplus B_2$ and for every subobject of $B_1$. The relation is symmetric in $A$ and $B$.
**Proof.** $c_{B_1\otimes B_2,A}\,c_{A,B_1\otimes B_2}=(c_{B_1,A}\otimes1)(1\otimes c_{B_2,A}c_{A,B_2})(c_{A,B_1}\otimes1)$ by the two hexagons. Sums and subobjects by naturality. Symmetry by conjugating with $c_{A,B}$.

⟨1⟩13. **QED.** By ⟨1⟩11 and ⟨1⟩12 applied first in one variable and then in the other, $c_{V,U}c_{U,V}=1$ for all $U,V\in\langle X_p\rangle$.

## 3. Proof of G2

⟨1⟩1. For $W$ with (P), $\mathcal A$ is closed under $\dagger$: $a(h)^\dagger=a(h^\sharp)$ with $h^\sharp(\xi)=\overline{h(-\xi)}$.
**Proof.** (P) with $\beta=X$ and the family $(1_X,f),(z1_X,g)$, $z\in\mathbb C$, makes $G_{1,1}(f,f)+zG_{1,1}(f,g)+\bar zG_{1,1}(g,f)+|z|^2G_{1,1}(g,g)$ self-adjoint for all $z$, so $G_{1,1}(g,f)=G_{1,1}(f,g)^\dagger$. And $G_{1,1}(f,g)=a(h_{f,g})$ with $h_{f,g}(\xi)=\int\overline{f(x+\xi)}g(x)\,dx$, and $h_{g,f}=h_{f,g}^\sharp$. The span of the $h_{f,g}$ is dense in $\mathcal S(\mathbb R)$, because their Fourier transforms are the products of two Schwartz functions, and $a$ is continuous. $\sharp$ preserves $C_c^\infty(\mathbb R\setminus\{0\})$.

⟨1⟩2. G1 applies.
**Proof.** (S) contains (T2). (B) contains (B2) and (B4). ⟨1⟩1 gives the closure under $\dagger$.

⟨1⟩3. The Fourier transform of the $\operatorname{End}(X)$-valued tempered distribution $h\mapsto a(h)$ is supported in a closed half-line.
**Proof.** $G_{1,1}(f,\tau_ag)=a(h_{f,g}(\cdot+a))$. So (S) for $m=n=1$ says $a(\psi)=0$ whenever $\hat\psi(k)=\hat h_{f,g}(k)\hat\chi(-k)$ with $\operatorname{supp}\hat\chi\subset(0,\infty)$. Here $\hat h_{f,g}(k)=\hat g(-k)\overline{\hat f(-k)}$. Every $\hat\psi\in C_c^\infty((-\infty,0))$ is of this form: take $\hat g(-k)=\hat\psi(k)$, and $\overline{\hat f(-k)}$ and $\hat\chi(-k)$ in $C_c^\infty((-\infty,0))$ equal to one on the support of $\hat\psi$. So $a(\psi)=0$ for all such $\psi$.

⟨1⟩4. $a(h)(1-p)=0$ for all $h\in\mathcal S(\mathbb R)$.
**Proof.** By definition of $p$, the distribution $h\mapsto a(h)(1-p)$ vanishes on $C_c^\infty(\mathbb R\setminus\{0\})$, so it is supported in $\{0\}$. Its Fourier transform is then a polynomial (textbook input E1 below). By ⟨1⟩3 that polynomial vanishes on an open half-line, so it is zero.

⟨1⟩5. $W_n\,(1_{X^{n-1}}\otimes(1-p))=0$ for all $n\ge1$.
**Proof.** By ⟨1⟩4, $(1-p)G_{1,1}(g,g)(1-p)=0$. F1 step ⟨1⟩6 with $v=1-p$ gives $G_{m,1}(f,g)(1-p)=0$ for all $m$, and the zigzag identity for $r_m$ returns $W_{m+1}$.

⟨1⟩6. **QED.** On $\mathbb R^n_{\ne}$, (B) writes $W_n(x)=W_n(x')\,b$ with $x'$ the configuration in which $x_j$ is moved to the last place and $b$ a product of factors $c_i^{\pm1}$ carrying strand $j$ to the last strand. By naturality $b\,(1_{X^{j-1}}\otimes(1-p)\otimes1_{X^{n-j}})=(1_{X^{n-1}}\otimes(1-p))\,b$, and ⟨1⟩5 applies.

## 4. Proof of G3

⟨1⟩1. If $X_p$ generates $\mathcal M$ then $\langle X_p\rangle=\mathcal M$, so by G1 every object centralises every object.
⟨1⟩2. **QED.** $\mathcal M$ modular means that a simple object centralising all objects is $\mathbf 1$. So every simple object is $\mathbf 1$.

## 5. External inputs

- **E1.** A distribution on $\mathbb R$ supported in one point is a finite linear combination of derivatives of the delta function. Textbook distribution theory. Cited from memory, source not opened in this session. The referee should confirm the reference. Used only in G2 step ⟨1⟩4.
- Density of products in $\mathcal S(\mathbb R)$, partitions of unity for distributions, the support projection in a finite-dimensional C*-algebra: used as standard.

No result on conformal nets, no result on a particular category and no computation enters.

## 6. Remarks, not results

- **Why the hypothesis is the natural one.** The first two terms of (F) are the planar pairings. Clustering forces the first. (B) at $j=2$ carries the first term to the third, and that fixes the braiding in $C$. So (F) is the quasi-free ansatz compatible with (B) at $j=2$. The theorem uses (B) at $j=1$, which the ansatz does not respect unless the monodromy is trivial.
- **The exception is sharp.** G1 leaves a two-point function supported at coincident points unconstrained, since then $\mathcal A=0$. My buddy's categorical white noise in [`../opus/`](../opus/README.md) is exactly of this kind: braided, positive, covariant, ultralocal, and it violates (S). G2 says that (S) removes the exception. So white noise is the only quasi-free braided solution, and it has no positive energy.
- **Scope.** (F) is assumed at $n=4$ only. Nothing is assumed about clustering or covariance beyond translations of $W_2$.
- **What it closes.** Any proposal that picks the scaling dimensions, writes $w(\xi)=(\xi-i0)^{-2D}$ and completes by Wick's rule. Also any proposal in which the charged fields are generalised free with a braided Fock space.

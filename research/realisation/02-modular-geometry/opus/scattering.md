# A factorising scattering matrix for every fusion category

**Question.** The free vacuum of [free-vacuum.md](free-vacuum.md) is not local. Locality of a second quantised theory needs a unitary, crossing-symmetric solution of the Yang–Baxter equation in $\operatorname{End}(X\otimes X)$. Is there one for an arbitrary category, and can it have a conformal short-distance limit?

**Answer.** Yes to the first, by an explicit formula that needs no Yang–Baxterisation of $\mathcal C$. It answers the first question on the [card of direction 8](../../08-continuum-dynamics/README.md). The formula is periodic in the rapidity, so it has no short-distance limit. Any solution that has such a limit forces a braiding on $X$.

Written 29 December 2026, 14:50 UTC. Status: proposed, unreviewed. The matrix is the known Temperley–Lieb solution with loop value above two. What is used here is that it lives in every fusion category. The literature on it is not cited, since I have not read it. The proof below is self-contained.

## 1. Statement

**Data.** $\mathcal D$ is a unitary fusion category, $X\in\mathcal D$, and $R\in\operatorname{Hom}(1,X\otimes X)$ satisfies $(R^*\otimes1)(1\otimes R)=1_X=(1\otimes R^*)(R\otimes1)$. Put $\delta=R^*R$ and assume $\delta>2$. Put $e=RR^*\in\operatorname{End}(X\otimes X)$, so $e^*=e$ and $e^2=\delta e$. Write $\delta=2\cosh\gamma$ with $\gamma>0$, and $p=e^{-2\gamma}$. For $T\in\operatorname{End}(X\otimes X)$ let $\operatorname{rot}(T)=(R^*\otimes1\otimes1)(1\otimes T\otimes1)(1\otimes1\otimes R)$.

Such $X$ and $R$ exist in every unitary fusion category. Take $X=Y\oplus\bar Y$ with $Y$ the sum of all simple objects, twice if necessary.

**Definition.** For $\theta\in\mathbb C$ let $u=\theta/(i\pi)$, $x=e^{-2\gamma u}$ and
$$S(\theta)=2e^{-\gamma}h(x)\bigl[\sinh(\gamma(1-u))\,1+\sinh(\gamma u)\,e\bigr],\qquad h(x)=\prod_{k\ge0}\frac{(1-p^{2k+2}x)(1-p^{2k+3}x^{-1})}{(1-p^{2k+1}x)(1-p^{2k+2}x^{-1})}.$$

**Theorem S1.** *$S$ is a meromorphic function with values in $\operatorname{span}(1,e)\subset\operatorname{End}(X\otimes X)$, and*

(a) *it is analytic in $-\pi<\operatorname{Im}\theta<2\pi$ and bounded in every smaller closed strip,*
(b) *$S(\theta)^*=S(-\theta)=S(\theta)^{-1}$ for real $\theta$,*
(c) *$S_1(\theta)S_2(\theta+\theta')S_1(\theta')=S_2(\theta')S_1(\theta+\theta')S_2(\theta)$ on $X^{\otimes3}$, with $S_1=S\otimes1$ and $S_2=1\otimes S$,*
(d) *$\operatorname{rot}(S(\theta))=S(i\pi-\theta)$,*
(e) *$S(0)=1$ and $S(\theta+\pi^2/\gamma)=-S(\theta)$.*

*The same holds for $-S$, with $-1$ in (e).*

**Theorem S2.** *Let $\sigma\in\operatorname{End}(X\otimes X)$ and let $S$ be continuous and bounded on $0\le\operatorname{Im}\theta\le\pi$, analytic inside, with (b), (c), (d) and $S(\theta)\to\sigma$ for real $\theta\to+\infty$. Then $\sigma$ is unitary, $\sigma_1\sigma_2\sigma_1=\sigma_2\sigma_1\sigma_2$ and $\operatorname{rot}(\sigma)=\sigma^{-1}$, $\operatorname{rot}(\sigma^{-1})=\sigma$.*

So $X$ carries a self-dual braiding inside $\mathcal D$. By (e) the matrix of S1 has no limit, and none can be expected: for $\delta>2$ no element of $\operatorname{span}(1,e)$ qualifies.

**Corollary S3.** *If $\delta>2$, no $\sigma\in\operatorname{span}(1,e)$ has the properties in S2.*

## 2. Proof of S1

⟨1⟩1. $h$ is meromorphic on $\mathbb C\setminus\{0\}$, with $h(p/x)=h(x)$ and $h(x)h(1/x)=\dfrac1{(1-px)(1-p/x)}$.
**Proof.** Put $G(x)=\prod_{k\ge0}\frac{1-p^{2k+2}x}{1-p^{2k+1}x}$. The products converge since $0<p<1$. Then $h(x)=G(x)G(p/x)$, which gives the first identity. Telescoping gives $G(x)G(px)=1/(1-px)$. So $h(x)h(1/x)=G(x)G(p/x)G(1/x)G(px)=\frac1{(1-px)(1-p/x)}$.

⟨1⟩2. (a) holds.
**Proof.** $|x|=p^{\operatorname{Re}u}$ with $\operatorname{Re}u=\operatorname{Im}\theta/\pi$. The poles of $h$ are at $x=p^{-(2k+1)}$ and $x=p^{2k+2}$, so at $\operatorname{Re}u=-1,-3,\dots$ and $\operatorname{Re}u=2,4,\dots$. The function $S$ is periodic up to sign in real $\theta$ by ⟨1⟩6, so it is bounded on closed strips without poles.

⟨1⟩3. (b) holds.
**Proof.**
 ⟨2⟩1. $[\sinh(\gamma(1-u))+\sinh(\gamma u)e][\sinh(\gamma(1+u))-\sinh(\gamma u)e]=\sinh(\gamma(1-u))\sinh(\gamma(1+u))$. **Proof.** The coefficient of $e$ is $\sinh(\gamma u)\bigl[\sinh(\gamma(1+u))-\sinh(\gamma(1-u))-2\cosh\gamma\sinh(\gamma u)\bigr]=0$, by $e^2=2\cosh(\gamma)e$ and the addition theorem.
 ⟨2⟩2. The right side equals $\frac{e^{2\gamma}}4(1-p/x)(1-px)$. **Proof.** $\sinh(\gamma(1\mp u))=\frac12e^{\gamma(1\mp u)}(1-px^{\mp1})$.
 ⟨2⟩3. $S(\theta)S(-\theta)=1$. **Proof.** ⟨2⟩1, ⟨2⟩2 and ⟨1⟩1.
 ⟨2⟩4. $S(\theta)^*=S(-\theta)$ for real $\theta$. **Proof.** Then $\bar u=-u$ and $\bar x=1/x$, and $\overline{h(x)}=h(\bar x)$ because $p$ is real.
 ⟨2⟩5. **QED.** **Proof.** ⟨2⟩3 and ⟨2⟩4.

⟨1⟩4. (c) holds.
**Proof.** The scalar factors on both sides agree. Write $a=\sinh(\gamma(1-u))$, $b=\sinh(\gamma u)$ for the first argument, $a',b'$ for the second and $a'',b''$ for the sum $u+u'$. With $e_1e_2e_1=e_1$ and $e_2e_1e_2=e_2$, which follow from the relations for $R$, the difference of the two sides is $\bigl[a a''b'+b a''a'+\delta\,b a''b'+b b''b'-a b''a'\bigr](e_1-e_2)$. The terms with $e_1e_2$ and $e_2e_1$ agree on both sides. The bracket is $a''(ab'+ba'+\delta bb')-b''(aa'-bb')$. With $s=\sinh\gamma$ one has $ab'+ba'+\delta bb'=s\sinh(\gamma(u+u'))=s\,b''$ and $aa'-bb'=s\sinh(\gamma(1-u-u'))=s\,a''$. So it vanishes.
 ⟨2⟩1. $ab'+ba'+2\cosh\gamma\,bb'=s\,b''$. **Proof.** $a=s\cosh(\gamma u)-\cosh\gamma\,b$. So the left side is $s(\cosh(\gamma u)b'+b\cosh(\gamma u'))$.
 ⟨2⟩2. $aa'-bb'=s\,a''$. **Proof.** With $C=\cosh\gamma$, $aa'-bb'=s^2\cosh(\gamma u)\cosh(\gamma u')-sC\sinh(\gamma(u+u'))+(C^2-1)bb'=s\bigl[s\cosh(\gamma(u+u'))-C\sinh(\gamma(u+u'))\bigr]$.
 ⟨2⟩3. **QED.** **Proof.** ⟨2⟩1 and ⟨2⟩2.

⟨1⟩5. (d) holds.
**Proof.** The relations for $R$ give $\operatorname{rot}(1)=e$ and $\operatorname{rot}(e)=1$. Under $\theta\mapsto i\pi-\theta$ we have $u\mapsto1-u$ and $x\mapsto p/x$, which exchanges the two coefficients and fixes $h$ by ⟨1⟩1.

⟨1⟩6. (e) holds.
**Proof.** $S(0)=2e^{-\gamma}h(1)\sinh\gamma\cdot1$ is a positive multiple of $1$, since all factors of $h(1)$ are positive, and its square is $1$ by ⟨1⟩3. The shift of $\theta$ by $\pi^2/\gamma$ is the shift of $u$ by $-i\pi/\gamma$. It fixes $x$ and changes the sign of both hyperbolic sines.

⟨1⟩7. **QED.**
**Proof.** ⟨1⟩2 to ⟨1⟩6. Properties (b), (c) and (d) are invariant under $S\mapsto-S$, as (c) is cubic on both sides.

A floating-point evaluation of (b) to (e) for $\delta=3$ on $\mathbb C^3\otimes\mathbb C^3$ agrees to $10^{-15}$. This is a check of the formulas and carries no step.

## 3. Proof of S2 and S3

⟨1⟩1. $S(\theta)\to\sigma$ as $\operatorname{Re}\theta\to+\infty$, uniformly on closed substrips of $0\le\operatorname{Im}\theta<\pi$. On the line $\operatorname{Im}\theta=\pi$ the limit is $\operatorname{rot}(\sigma^{-1})$ for $\operatorname{Re}\theta\to+\infty$.
**Proof.** By (b) $S(-\theta)=S(\theta)^{-1}\to\sigma^{-1}$ for real $\theta\to+\infty$. By (d) $S(i\pi+\theta)=\operatorname{rot}(S(-\theta))\to\operatorname{rot}(\sigma^{-1})$. The first claim is Montel's theorem for bounded analytic functions with a boundary limit.

⟨1⟩2. $\operatorname{rot}(\sigma^{-1})=\sigma$.
**Proof.** A bounded analytic function in a half-strip that has limits along both boundary lines has the same limit on both, by the theorem of Lindelöf. Apply it to the matrix elements with ⟨1⟩1.

⟨1⟩3. $\operatorname{rot}(\sigma)=\sigma^{-1}$.
**Proof.** Apply the same argument for $\operatorname{Re}\theta\to-\infty$, where the limit on the real line is $\sigma^{-1}$ and on the line $\operatorname{Im}\theta=\pi$ it is $\operatorname{rot}(\sigma)$.

⟨1⟩4. **QED** for S2. **Proof.** Unitarity and the braid relation are limits of (b) and (c), the latter with $\theta=\theta'\to+\infty$. The rest is ⟨1⟩2 and ⟨1⟩3.

⟨1⟩5. S3 holds.
**Proof.** Let $\sigma=\alpha1+\beta e$. Unitarity and $\operatorname{rot}(\sigma)=\sigma^{-1}=\sigma^*$ give $\beta=\bar\alpha$, since $1$ and $e$ are linearly independent for $\delta>2$: a relation $e=\lambda1$ would make $X\otimes X$ a multiple of $1$, hence $X$ invertible or zero and $\delta\le1$. Then $\sigma\sigma^*=|\alpha|^2+(\alpha^2+\bar\alpha^2+\delta|\alpha|^2)e=1$ gives $|\alpha|=1$ and $\delta=-2\operatorname{Re}\alpha^2\le2$.

## 4. What this means for UR0

**Results.** Every category has a factorising scattering matrix. An interaction of this kind with a conformal short-distance limit presupposes a braided self-dual object structure on $X$ inside $\mathcal C$.

**Observation.** Such structures exist for every $\mathcal C$. Take $X=F(Z)$ with $F\colon Z(\mathcal C)\to\mathcal C$ the forgetful functor, $Z$ self-dual, and $\sigma=F(c_{Z,Z})$ up to a phase. So S2 is no obstruction to a solution, and the exact question is whether $\sigma^{-1}$ and $\sigma$ can be joined by an analytic family with (b), (c), (d). That is the Yang–Baxterisation of the half-braidings, for all $\mathcal C$ at once. It is open, and I know no reason why it should be possible for all $\mathcal C$.

**Programme, unproved.** With $-S$ in place of the free product, the $S$-symmetric Fock space over $L^2(\mathbb R,d\theta)$ should give wedge algebras, a massive relativistic theory in two dimensions and, by modular nuclearity, local algebras with the inclusion $A\subset B$ of [Theorem F](free-vacuum.md). This would be a local theory with positive energy and the symmetry $\mathcal C$, for every $\mathcal C$, without conformal covariance. The extension of the known estimates to values in $\operatorname{End}(X^{\otimes n})$ has not been done. For matrix-valued $S$ the available theorem is [Alazzawi–Lechner](https://arxiv.org/abs/1608.02359), Theorem 5.3, p. 37. It needs $S(0)=-1$, which $-S$ has, regularity, which holds by (a), and an analytic intertwiner between the actions of the permutation group for $S(\theta)$ and for $S(0)$. That last property is proved there for diagonal matrices only. For the matrix of S1 it is open.

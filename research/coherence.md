# Local refinements without charge control

*Working study, 14 December 2026. Statement K8 was drafted by Sonnet from an Astra argument and refereed by Opus ([review](reviews/coherence.md)), so it counts as accepted. The conditions (L) and (Q) and the notation are those of [kinematics.md](kinematics.md#refinement-and-unital-embeddings).*

## Question

Proposition A of [kinematics.md](kinematics.md#refinement-and-unital-embeddings) shows that (L) and (Q) together force $[F]=k[X]$. What does (L) alone allow, for unital $*$-homomorphisms $\alpha_n\colon\mathrm{End}(X^n)\to\mathrm{End}(F^n)$ with $\alpha_{p+q}(S\otimes T)=\alpha_p(S)\otimes\alpha_q(T)$?

Refining two neighbouring sites separately differs from refining them as one by a unitary $m\colon Y(a)Y(b)\to Y(ab)D$. The only constraint is that this defect compose consistently over three sites,
$$(m_{ab,c}\otimes1)(1\otimes m_{1,c})(m_{a,b}\otimes1)=(m_{a,bc}\otimes1)(1\otimes m_{b,c}).\tag{\star}$$

## Statement

Associators and unitors are suppressed (see the hypotheses below). Let $X$ have full support, so that $1\subset X$ and every simple object is a summand of every $X^n$, and let $F\neq0$.

A **datum** consists of a linear additive $*$-functor $Y\colon\mathcal C\to\mathcal C$ with $D:=Y(1)$, a unitary $u\colon Y(X)\to F$, and unitaries $m_{a,b}\colon Y(a)Y(b)\to Y(ab)D$ natural in $a$ and $b$ with $m_{a,1}=1$, such that $(\star)$ holds. Here each $1$ is the identity of the evident remaining factor. Write $\beta_b:=m_{1,b}\colon DY(b)\to Y(b)D$. A **gauge** from $(Y,u,m)$ to $(Y',u',m')$ is a unitary natural $\lambda\colon Y\to Y'$ with
$$(\lambda_{ab}\otimes\lambda_1)\,m_{a,b}=m'_{a,b}\,(\lambda_a\otimes\lambda_b),\qquad u'\lambda_X=u.$$

**Theorem K8.**
(i) A datum gives a family obeying (L) by $\alpha_n(T)=W_n^*\,(Y(T)\otimes1_{D^{n-1}})\,W_n$, where $W_n\colon F^n\to Y(X^n)D^{n-1}$ is $(u^*)^{\otimes n}$ followed by the reduction $\rho$ of Step 2. Every family obeying (L) arises in this way.
(ii) Two data give the same family iff they are related by a gauge, and such a gauge is unique.
(iii) In every datum $D\neq0$, $Y(a)\neq0$ for each simple $a$, every $\alpha_n$ is injective, and $d(Y(a))=d(a)\,d(D)$.

## Proof

**Step 1. Necessity.** Let $\mathcal P$ have objects $n\ge1$, $\mathrm{Hom}(n,n)=\mathrm{End}(X^n)$ and no other morphisms, with $n\otimes n'=n+n'$. By (L) the family $\alpha$ is a strict monoidal functor $n\mapsto F^n$. Splitting matrix idempotents in $\mathcal P$ gives $\bigoplus_{n\ge1}\mathcal C$ with $(r,a)\otimes(s,b)=(r+s,ab)$, because each $(n,a)$ is a retract of a finite sum of copies of $X^n$. Morphisms between distinct degrees vanish. Taking ranges of $\alpha_n\otimes1_k$ on projections extends $\alpha$ to $*$-functors $Y_n\colon\mathcal C\to\mathcal C$ with $Y_n(X^n)=F^n$. The canonical unitaries $\mathrm{ran}\,p\otimes\mathrm{ran}\,q\cong\mathrm{ran}(p\otimes q)$ give natural associative tensorators $\varphi^{a,b}_{r,s}\colon Y_r(a)Y_s(b)\to Y_{r+s}(ab)$ equal to $1$ at $(X^r,X^s)$. Two such extensions differ by a unique unitary monoidal isomorphism that is $1$ on every $X^n$. A natural transformation of additive functors on $\mathcal C$ is fixed by its components at $X^n$, and the same holds for the two sides of the monoidal square, which agree at $(X^r,X^s)$.

Put $Y=Y_1$ and $D=Y(1)$. Transporting along unitary natural isomorphisms $\theta_n\colon Y_n\to YD^{n-1}$, built from the inverses of $\varphi^{a,1}_{r,1}\colon Y_r(a)D\to Y_{r+1}(a)$, gives inductively $Y_n(a)=Y(a)D^{n-1}$ and $\varphi^{a,1}_{r,1}=1$. Put $m=\varphi_{1,1}$, so $m_{a,1}=1$. Associativity on degrees $(r,s,1)$ and objects $(a,b,1)$ reads $\varphi^{a,b}_{r,s+1}=\varphi^{a,b}_{r,s}\otimes1_D$. On degrees $(1,r-1,1)$ and objects $(a,1,b)$ it reads
$$\varphi^{a,b}_{r,1}=(m_{a,b}\otimes1_{D^{r-1}})(1_{Y(a)}\otimes\varphi^{1,b}_{r-1,1}),\qquad \varphi^{1,b}_{r,1}=(\beta_b\otimes1)(1_D\otimes\varphi^{1,b}_{r-1,1}).$$
So every $\varphi_{r,s}$ is forced. It moves $r-1$ copies of $D$ right through $Y(b)$ by $\beta_b$ and then applies $m$. Associativity on degrees $(1,1,1)$ is $(\star)$, since $\varphi^{a,bc}_{1,2}=m_{a,bc}\otimes1_D$ and $\varphi^{ab,c}_{2,1}=(m_{ab,c}\otimes1_D)(1\otimes\beta_c)$. Finally $\varphi^{X^p,X^q}_{p,q}=1$ before transport means $W_n:=\theta_n|_{X^n}$ satisfies $W_1=1$ and $W_{p+q}=\varphi_{p,q}^{X^p,X^q}(W_p\otimes W_q)$ after it, and $\alpha_n(T)=W_n^*(Y(T)\otimes1)W_n$ by naturality of $\theta_n$.

**Step 2. Reduction.** A *word* is a string of letters. An *active* letter is $Y(a)$ for an object $a$. A *passive* letter is $D$. Allow two moves in any context.
- *Merge.* $Y(a)Y(b)\to Y(ab)D$ by $m_{a,b}$, the new $D$ being passive.
- *Shift.* $D\,Y(b)\to Y(b)D$ by $\beta_b$.

Merging lowers the number of active letters. Shifting keeps it and lowers by one the number of pairs with a passive letter left of an active one. So the pair of numbers decreases lexicographically and every path ends. A word with an active letter is terminal iff it is $Y(x)D^k$, since otherwise two actives are adjacent or a passive stands left of an active. Here $x$ is the product of the labels and $k$ is fixed by the length.

Moves on disjoint letters commute by the interchange law. Overlaps occur only in $Y(a)Y(b)Y(c)$, where the two completions are the two sides of $(\star)$, and in $D\,Y(b)Y(c)$, where they are the two sides of $(\star)$ with $a=1$,
$$(m_{b,c}\otimes1)(1\otimes\beta_c)(\beta_b\otimes1)=(\beta_{bc}\otimes1)(1\otimes m_{b,c}).$$
Given two first moves out of $w$, the overlap identity supplies paths to a common word with equal composites. Induction on the measure at the two successors then shows that **all paths from $w$ to its terminal word have the same composite $\rho_w$.** The map $\rho_w$ is unitary and natural in the labels, because $m$ is.

**Step 3. Converse and gauge.** From a datum put $\varphi^{a,b}_{r,s}:=\rho$ of $Y(a)D^{r-1}Y(b)D^{s-1}$ with all $D$ passive. Both sides of associativity are composites of reduction paths from the same word, hence equal $\rho$. Also $\varphi^{a,1}_{r,1}=1$, since $\beta_1=m_{1,1}=1$ and $m_{a,1}=1$. Put $W_n=\rho\,(u^*)^{\otimes n}$. By confluence $W_{p+q}=\varphi_{p,q}^{X^p,X^q}(W_p\otimes W_q)$, and naturality of $\varphi$ gives $\varphi^*\,Y_{p+q}(S\otimes T)\,\varphi=Y_p(S)\otimes Y_q(T)$. Therefore $\alpha_{p+q}(S\otimes T)=\alpha_p(S)\otimes\alpha_q(T)$. With Step 1 this proves (i).

A gauge commutes with both moves, the shift being the case $a=1$ of the gauge relation. So $\Lambda_n=\lambda_{X^n}\otimes\lambda_1^{\otimes(n-1)}$ satisfies $\Lambda_nW_n=W'_n$, using $\lambda_Xu^*=u'^*$, and naturality of $\lambda$ gives the same $\alpha$. Conversely, if two data give the same $\alpha$, the uniqueness in Step 1, applied to the extensions $YD^{n-1}$ and $Y'D'^{n-1}$ normalised by $W_n$ and $W'_n$, yields a unitary monoidal isomorphism $\Lambda$ with $\Lambda_{X^n}=W'_nW_n^*$. Monoidality at degrees $(r,1)$ and objects $(a,1)$ gives $\Lambda_n=\lambda_a\otimes\lambda_1^{\otimes(n-1)}$ with $\lambda:=\Lambda_1$. At $(1,1)$ it is the gauge relation, and at $n=1$ it gives $\lambda_X=u'^*u$. Any gauge $\lambda$ yields such a $\Lambda$ by the first half, so it is the degree-one part of the unique $\Lambda$ and is itself unique. This proves (ii).

**Step 4. Consequences.** Since $F\ne0$ we have $d(F)>0$, so $F^2\cong Y(X^2)D$ is nonzero and $D\neq0$. For simple $a$ we have $1\subset a\bar a$, so $Y(a)Y(\bar a)\cong Y(a\bar a)D\supseteq D^2\neq0$ and $Y(a)\neq0$. On a block of $\mathrm{End}(X^n)$ attached to a simple $w$, the map $Y$ is $T\mapsto T\otimes1_{Y(w)}$, which is injective, and $-\otimes D^{n-1}$ is faithful by semisimplicity and positivity of $d$. So $\alpha_n$ is injective. Put $\delta(a)=d(Y(a))/d(D)$. It is additive, non-negative on simples, and $\delta(1)=1$. It is multiplicative because $m$ gives $d(Y(a))d(Y(b))=d(Y(ab))d(D)$. By uniqueness of the non-negative character ([EGNO, Prop. 3.3.6(3)](https://math.mit.edu/~etingof/egnobookfinal.pdf#page=70), as used in [kinematics.md](kinematics.md#setting-and-the-extra-choices)) we get $\delta=d$. $\square$

**Checks.** $(\star)$ is empty when $b=1$ or $c=1$, because $m_{a,1}=1$ and $m_{1,1}=1_{DD}$. For $b=1$ both sides equal $(m_{a,c}\otimes1_D)(1_{Y(a)}\otimes\beta_c)$, and for $c=1$ both equal $m_{a,b}\otimes1_D$. For $a=1$ it says that $\beta$ is compatible with $m$. Naturality and additivity reduce $m$ and $(\star)$ to simple $a,b,c$.

## Illustration

Let $D$ carry a unitary half-braiding $\sigma_b\colon Db\to bD$ with $\sigma_{bc}=(1_b\otimes\sigma_c)(\sigma_b\otimes1_c)$ and $\sigma_1=1$. Put $Y(a)=aD$ and $m_{a,b}=1_a\otimes\sigma_b\otimes1_D$. In $(\star)$ both sides carry the first $D$ past $b$ and $c$ and the second past $c$, and they agree by $\sigma_{bc}=(1_b\otimes\sigma_c)(\sigma_b\otimes1_c)$ and the interchange law. For $D=1\otimes K$ with the trivial half-braiding this is the refinement of Proposition A. For Fibonacci with $X=1\oplus\tau$, $D=\tau$ and $\sigma$ the braiding, $F=X\tau$ has $[F]=1+2[\tau]$, not a multiple of $[X]$, so (Q) fails while (L) holds.

## Hypotheses and scope

- *Strictification.* The unitary strictification of $\mathcal C$ is used and was not located to a page here. Without it the bracketings of $X^n$ and $F^n$ must be fixed and (L) read with associators.
- *Where each hypothesis enters.* Full support and semisimplicity are used in Step 1 and for uniqueness in (ii). Steps 2 and 3 need only a datum. The hypothesis $F\ne0$ gives $D\neq0$. Rigidity enters only in Step 4. The graded source $\bigoplus_{n\ge1}\mathcal C$ has no unit and no maps between degrees, so no duality on it is used.
- *Exact scope.* K8 concerns one scale. It classifies the coherence of all homogeneous adjacent products $\alpha_{p+q}(S\otimes T)=\alpha_p(S)\otimes\alpha_q(T)$, with every site refined by the same $F$. It says nothing about coherences of arbitrary spatial subdivisions.
- *Not covered.* Splits not matched across neighbours and their association on a forest, iterated refinement across scales, changes of cut on a circle, dynamics and (Q) are not treated.
- *Open.* A classification of solutions of $(\star)$ is not given, and no claim is made that every datum has the form of the illustration or the addendum. No priority is claimed for $(\star)$, which is the associativity of a tensorator transported along the identification $Y_n=YD^{n-1}$.

## Addendum (checked in review, separate from K8)

Let $P,Q$ be objects and let $E=QP$ carry a unitary half-braiding $\sigma$ as above. Put $Y(a)=PaQ$, so $D=PQ$ and $F\cong PXQ$, and
$$m_{a,b}=1_{Pa}\otimes\sigma_b\otimes1_Q\colon\ P\,a\,E\,b\,Q\to P\,ab\,E\,Q.$$
This is unitary, natural, and $m_{a,1}=1$ since $\sigma_1=1$. Write $PaQPbQPcQ=P\,a\,E_1\,b\,E_2\,c\,Q$. The left side of $(\star)$ moves $E_1$ past $b$ and then $c$, and $E_2$ past $c$. The right side moves $E_2$ past $c$ and then $E_1$ past $bc$. They agree by $\sigma_{bc}=(1_b\otimes\sigma_c)(\sigma_b\otimes1_c)$ and the interchange law. Here $D=PQ$ and $E=QP$ need not be isomorphic, so this is not a central spectator, and $P=1$ returns the illustration.

## Appendix. A datum that is not a twisted spectator

*Checked by hand and by direct multiplication in the Grothendieck ring. It refutes only the naive claim that every datum has $Y\cong T(-)\,S$ or $Y\cong S\,T(-)$ for a tensor endofunctor $T$ and a fixed object $S$.*

In $\mathrm{Vec}_{S_3}$ let $U$ be the sum of the six simples, $t=(12)$, $P=U+2e+t$ and $Q=U+2e-t$, which is a genuine object. Then $PQ=QP=10U+3e$, which is conjugation invariant, so $E=QP$ carries a half-braiding (conjugation on the regular summand, trivial on $3e$). The addendum gives a datum with $X=D=10U+3e$, $F=X^2$ and $Y(X)=PXQ=660U+9e\cong F$.

Here $Y(e)=10U+3e$ while $Y((123))=10U+4(123)-2(13)+2(23)-(132)$ has multiplicities $\{8,9,10,10,12,14\}$. A tensor endofunctor sends $(123)$ to an invertible simple $h$, and $hS$ or $Sh$ only permutes the multiplicities of $S=Y(e)$, which are $\{10,10,10,10,10,13\}$.

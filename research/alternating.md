# Alternating words and the Pasquier chain of a bipartite multigraph

*14 December 2026. [Independent review](reviews/alternating.md). Proof by GPT-6.3 Astra, refereed and written up by Sonnet 5.5.*

**Question.** For a general unitary 2-category, are the caps on alternating words $u\bar uu\bar u\cdots$ exactly Pasquier's operators on a bipartite multigraph, with arbitrary multiplicities and cycles? Does the exact compression of [H19](field.md) survive?

**Answer in brief.** Yes, with the spherical data specified below. [G4](graph-circle.md) supplies the ground vector even for graphs with cycles. The graph has Perron–Frobenius value $d=\dim u$ with the dimensions as eigenvector. Reversing each edge by a partial trace makes every cap, the boundary cap included, Pasquier's backtrack operator with positive entries. No tree and no phase gauge is needed. Cutting the circle and closing strands with the categorical trace compresses every arc observable onto the cap algebra. Every unitary fusion category supplies an input by a central site (§4). No novelty is claimed.

## 1. Setting

$\mathcal A$ is a finite unitary rigid C$^*$ 2-category with simple units, and $u\colon A\to B$ is a nonzero 1-morphism with dual $\bar u$. It need not be simple. 1-morphisms compose left to right, so $au$ is $a$ then $u$, and 2-morphisms compose as maps. Fix a standard pair $R\colon1_A\to u\bar u$ and $\bar R\colon1_B\to\bar uu$ with $R^*R=\bar R^*\bar R=d$ and zigzags
$$(1_u\otimes\bar R^*)(R\otimes1_u)=1_u,\qquad(1_{\bar u}\otimes R^*)(\bar R\otimes1_{\bar u})=1_{\bar u}.$$
Even if $u\cong\bar u$ we keep track of the two cups separately. Identifying them prematurely can introduce a Frobenius–Schur sign.

**(D)** The dimension $d_c>0$ is additive and multiplicative with $d_{1_A}=1$ and $d_{\bar c}=d_c$. The trace $\mathrm{Tr}$ on each $\mathrm{End}(w)$ is faithful and cyclic, meaning $\mathrm{Tr}(xy)=\mathrm{Tr}(yx)$ also for $x\colon w\to w'$ and $y\colon w'\to w$. It equals $d_c$ on $1_c$ for simple $c$, and satisfies $\mathrm{Tr}_{wc}(X)=\mathrm{Tr}_w(\mathrm{ptr}_cX)$ for the partial trace $\mathrm{ptr}_cX=(1_w\otimes\rho^*)(X\otimes1_{\bar c})(1_w\otimes\rho)$, with $\rho=R$ for $c=u$ and $\bar R$ for $c=\bar u$.

Put $Y=u\bar u$ and let $\mathcal C\subset\mathrm{End}(A)$ be the full subcategory of sums of summands of the $Y^{\otimes n}$. Since $1\subset Y=\bar Y$, it is a fusion subcategory. The graph $\mathcal G$ has even vertices $\mathrm{Irr}\,\mathcal C$, odd vertices the simples $b\subset au$ with $a$ even, and $m_{ab}=\dim\mathrm{Hom}(b,au)$ edges. Choose orthonormal bases $f_{ab,i}$ of $\mathrm{Hom}(b,au)$, with $f^*f'=\langle f,f'\rangle1_b$. Put
$$g_{ba,i}=\sqrt{d_a/d_b}\,(f_{ab,i}^*\otimes1_{\bar u})(1_a\otimes R)\in\mathrm{Hom}(a,b\bar u).$$
For $N\ge3$ let $\mathcal H_N$ be the space of the cell chain $\bigoplus_{a_0,\dots,a_{N-1}\in\mathrm{Irr}\,\mathcal C}\bigotimes_j\mathrm{Hom}(a_{j+1},a_jY)$ on $\mathbb Z/N$, with arc maps $T\mapsto T_q$ as in [virasoro.md §5](virasoro.md). The caps are $U_{2j-1}=RR^*$ in cell $j$ and $U_{2j}=1_u\otimes\bar R\bar R^*\otimes1_{\bar u}$ across the boundary of cells $j,j+1$.

## 2. Results

**G5.**

1. $\mathcal G$ is a finite connected bipartite multigraph with symmetric adjacency $M$ and $M\psi=d\psi$ for $\psi=(d_v)>0$. So $d=\dim u$ is its Perron–Frobenius value.
2. $\{f_{ab,i}\}$, $\{g_{ba,i}\}$ give a unitary $\mathcal H_N\cong\ell^2$ of closed even-based edge walks of length $2N$.
3. For $k\in\mathbb Z/2N$ let $\bar e$ reverse the edge $e$ (same index). Then
$$U_k\,|\dots,e,e',\dots\rangle=\delta_{e',\bar e}\sum_{e''\,:\,s(e'')=s(e)}\frac{\sqrt{d_{t(e)}d_{t(e'')}}}{d_{s(e)}}\,|\dots,e'',\bar e'',\dots\rangle,$$
at every $k$, the seam included. This is Pasquier's formula for multigraphs, in the reversal gauge, for any multiplicities and cycles. $U_k$ obeys $U_k^*=U_k$, $U_k^2=dU_k$ and the Temperley–Lieb relations.
4. $m=1_u\otimes\bar R^*\otimes1_{\bar u}$ makes $(Y,m,R)$ a Q-system with $mm^*=d$, and the boundary cap is $m^*m$. So $m^*m/d$ is the boundary projection, and $v=RR^*/d$ the internal vacancy. Both lie in $\mathrm{End}_{\mathcal C}$ of one and of two cells.
5. Use [G4](graph-circle.md) for this graph. Let $V$ be the span of the disk vectors of Step 5, $\Pi$ its projection, $q$ an arc of $k<N$ cells, $\mathrm{TL}^{\rm int}_k=\langle U_1,\dots,U_{2k-1}\rangle$ and $E$ the $\mathrm{Tr}$-orthogonal projection of $\mathrm{End}(Y^{\otimes k})$ onto it. Then $\Pi T_q\Pi=\Pi E(T)_q\Pi$ for every $T\in\mathrm{End}(Y^{\otimes k})$, and $\langle\Omega,T_q\Omega\rangle=\langle\Omega,E(T)_q\Omega\rangle$.

**Ground state.** By [G4](graph-circle.md), for $\mathcal G$ as in item 1 and $N\ge3$, the lowest eigenvalue of $-\sum_{k}U_k$ on $\mathcal H_N$ is simple and its vector $\Omega$ lies in $V$.

## 3. Proof

**Step 1 (reversal).** By (D) and Schur, $\mathrm{ptr}_u(ff'^*)=\mathrm{Tr}(ff'^*)/d_a=\langle f',f\rangle\,d_b/d_a\,1_a$. So $g_{ba,i}^*g_{ba,j}=\frac{d_a}{d_b}\mathrm{ptr}_u(f_if_j^*)=\langle f_j,f_i\rangle1_a$. Since $\mathrm{Hom}(au,b)\to\mathrm{Hom}(a,b\bar u)$ is bijective, $\{g_{ba,i}\}$ is an orthonormal basis, and the factor $\sqrt{d_a/d_b}$ is exactly what normalises it.

**Step 2 (graph).** If $b\subset au$ and $b\subset a'u$ then $a'\subset b\bar u\subset aY$, and conversely $a'\subset aY$ gives $\mathrm{Hom}(a'u,au)\ne0$, hence a common $b$. So even vertices are joined when one lies in the other times $Y$, and generation by $Y$ makes $\mathcal G$ connected. Reciprocity gives $\dim\mathrm{Hom}(a,b\bar u)=m_{ab}$, so $M$ is symmetric. Every $a'\subset b\bar u$ lies in $aY\in\mathcal C$, so the odd vertices see all their neighbours. By (D), $\sum_bm_{ab}d_b=d_ad$ and $\sum_am_{ab}d_a=d_bd$. A positive eigenvector of an irreducible nonnegative matrix has the Perron eigenvalue, which proves item 1. The map $f\otimes g\mapsto(f\otimes1_{\bar u})g$ from $\bigoplus_b\mathrm{Hom}(b,au)\otimes\mathrm{Hom}(c,b\bar u)$ to $\mathrm{Hom}(c,aY)$ is isometric by $f^*f'=\delta_{bb'}\langle f,f'\rangle1_b$ and onto by $\sum ff^*=1_{au}$. Iterating gives item 2, and the odd-based pairs are the same with $\bar u,u$ exchanged.

**Step 3 (caps).** Put $F_{ij}^b=(f_{ab,i}\otimes1)g_{ba,j}$. Then
$$(1_a\otimes R^*)F^b_{ij}=\sqrt{d_a/d_b}\,\mathrm{ptr}_u(f_if_j^*)=\delta_{ij}\sqrt{d_b/d_a}\,1_a,$$
and pairs $F$ with distinct outer labels are killed since $\mathrm{Hom}(a',a)=0$. As the $F$ form an orthonormal basis, $F^*(1_a\otimes R)=((1_a\otimes R^*)F)^*$ gives $1_a\otimes R=\sum_{b,i}\sqrt{d_b/d_a}\,F^b_{ii}$, of norm$^2$ $\sum m_{ab}d_b/d_a=d$. Hence $UF^b_{ij}=\delta_{ij}\sum_{b',i'}\sqrt{d_bd_{b'}}/d_a\,F^{b'}_{i'i'}$. For the odd-based pair $G=(g_{ba,i}\otimes1_u)f_{ab',j}$ interchange and the first zigzag give $(1_b\otimes\bar R^*)(g_{ba,i}\otimes1_u)=\sqrt{d_a/d_b}\,f_{ab,i}^*$. So $(1_b\otimes\bar R^*)G=\delta_{bb'}\delta_{ij}\sqrt{d_a/d_b}\,1_b$, and the same expansion gives the same formula with $\bar R\bar R^*$. The rule is local, so it holds at the seam. Other bases of $\mathrm{Hom}(b,au)$ change $f$ by a unitary $W$ and $g$ by $\bar W$, which keeps $\delta_{e',\bar e}$. This is item 3. Self-adjointness and $U^2=dU$ are visible, and $U_kU_{k\pm1}U_k=U_k$ is one zigzag each. Distant caps commute by interchange.

**Step 4 (boundary).** Both products on three cells contract the same two middle pairs. The unit laws are the zigzags, and $mm^*=1_u\otimes\bar R^*\bar R\otimes1_{\bar u}=d$. Moreover $m^*m=1_u\otimes\bar R\bar R^*\otimes1_{\bar u}=U_{2j}$ and $(m^*m)^2=d\,m^*m$. Inserting and then contracting an adjacent dual pair gives the Frobenius identities $(m\otimes1)(1\otimes m^*)=m^*m=(1\otimes m)(m^*\otimes1)$. This proves item 4.

**Step 5 (cut and disk vectors).** Cut at the left end of $q$. Iterating Step 2 gives $\mathcal H_N=\bigoplus_b\mathrm{Hom}(b,bw)$ with $w=(u\bar u)^N$ and $b$ even, and the caps $U_1,\dots,U_{2N-1}$ become post-composition by local caps, while $T_q=1_b\otimes T\otimes1$. For a noncrossing perfect matching $P$ of the $2N$ strands let $\iota_P\in\mathrm{Hom}(1_A,w)$ place $R$ on each chord with odd left end and $\bar R$ on the others. Put $v_P=\bigoplus_bd_b(1_b\otimes\iota_P)$. Step 3 expands each cup, so a walk with $e_q=\bar e_p$ on every chord has coefficient $d_b\prod_{\rm chords}\sqrt{d_{\rm in}/d_{\rm out}}=\prod_{\rm regions}d_{a_R}^{1-\deg R/2}$ and all others vanish. The weight is independent of the cut and agrees with [G4](graph-circle.md) including the edge index of each chord. Put $V=\mathrm{span}\{v_P\}$.

**Step 6 (words).** For $P_0$ pairing $(2j-1,2j)$, $\iota_{P_0}=R^{\otimes N}$. If $P$ has an innermost chord at $(i,i+1)$ and $Q$ is $P$ without it, then $\iota_P=w_P\iota_{P_0}$ with $w_P\in\mathrm{TL}_{2N}=\langle U_1,\dots,U_{2N-1}\rangle$. Induct on $N$ and move the cup of $\iota_Q\otimes R$ from $(2N-1,2N)$ left by $U_{2N-2},\dots,U_i$. Each step is one zigzag, shifts the passed strand by two places and keeps the parities.

**Step 7 (closure).** Since $\mathrm{End}(b)=\mathrm{End}(1_A)=\mathbb C$,
$$\langle v_P,T_qv_Q\rangle=\Big(\sum_bd_b^2\Big)\iota_P^*(T\otimes1)\iota_Q=\Big(\sum_bd_b^2\Big)\mathrm{Tr}_w\big((T\otimes1)K\big),\quad K=\iota_Q\iota_P^*\in\mathrm{TL}_{2N},$$
by traciality and $d_{1_A}=1$. By (D) the matrix element is $(\sum_b d_b^2)\mathrm{Tr}(T\,\mathrm{ptr}(K))$ with $\mathrm{ptr}$ the closure of strands $2k+1,\dots,2N$. The identity $\mathrm{TL}_n=\mathrm{TL}_{n-1}+\mathrm{TL}_{n-1}U_{n-1}\mathrm{TL}_{n-1}$ is the elementary reduction of words. Here $\mathrm{ptr}(x\otimes1)=dx$ and $\mathrm{ptr}(xU_{n-1}y)=xy$, because closing one strand of a cap gives the identity by the conjugate equations. This needs no simplicity of $u$. So $\mathrm{ptr}(K)\in\mathrm{TL}^{\rm int}_k$, and the matrix element depends on $T$ only through $E(T)$. Hence $\Pi T_q\Pi=\Pi E(T)_q\Pi$, and $\Omega=\Pi\Omega$ gives the rest of item 5. $\square$

## 4. Further inputs

**Detection.** If $T=T^*\perp\mathrm{TL}^{\rm int}_k$ then $\|T_q\Omega\|^2=\langle\Omega,E(T^2)_q\Omega\rangle$. At the first such cell length [G1](first-excess.md) gives a positive coefficient on the common-kernel projection. The vacuum weight of that projection is a separate step.

**Fallback for any unitary fusion category $\mathcal C$.** Take a central generating site $(Z,i)$ of [K10](generator.md) with isometric central vacancy $i\colon1\to Z$, and use the one-object 2-category with $A=B$ and $\mathrm{End}(A)=\mathcal C$. Put $u=F(Z)=1\oplus B$ and $Y=u\bar u=F(Z\otimes\bar Z)$. The coevaluation $R=F(\mathrm{coev}_Z)$ is the image of a morphism $1\to Z\otimes\bar Z$ of the centre, so the vacancy of $Y$ is central. Since $1\subset\bar u$, $u\subset Y$, so $Y$ generates, and G5 applies with $\langle Y\rangle$ the whole of $\mathcal C$. In a unitary fusion category (D) holds with $d=\mathrm{FPdim}$ by [kinematics.md](kinematics.md), and $F$ carries the standard solution of $Z$ to a standard one of $u$. Indeed the unitary tensor functor preserves the two conjugate equations and cup norms, and $\mathrm{FPdim}\circ F$ is the unique positive dimension character. Thus both squared norms equal the intrinsic dimension of $u$, the standard normalisation. The chosen vacancy is the isometry $R/\sqrt{d_u}$. The graph is the bipartite double of the fusion graph of $u$, and the route of [K11](generator.md) applies. Here $Y$ may carry extra neutral labels, since $\dim\mathrm{Hom}(1,Y)=\dim\mathrm{End}(u)$, and its dimension is $d_u^2$. No minimality, criticality or continuum limit is claimed.

**Half-$E_8$.** Take $A=B$ with $\mathrm{End}(A)$ the $E_8$ category and $u$ its odd generator. Then $\mathcal C$ is half-$E_8$, $Y=1\oplus x$ is central by [H10](generator.md), and $\mathcal G$ is the $E_8$ tree. G5 recovers [H12](two-edges.md) and the positive gauge of [H14](parity.md) by choosing the two edge orientations as in Step 1.

## Limits and checks

We restrict to the component generated by $Y$. The full path construction on all components of a larger ambient category may have several ground vectors. The choice of arrow, criticality and continuum observables remain separate questions.

[The multigraph tests](../tests/test_general.py) check reconnection, edge indices and the disk Gram form in exact arithmetic. They do not reconstruct the 2-category from a graph.

## References

- [H12](two-edges.md) item 1, [H16](disk.md) Steps 2 to 4 and [H19](field.md) Steps 1 to 6, whose arguments are followed here.
- [Penneys, Definition 4.3](https://arxiv.org/pdf/1808.00323#page=24) describes the two-shaded alternating endomorphism spaces. For the self-dual case compare [Blakeney et al., p. 10 and Appendix A](https://arxiv.org/pdf/2510.19902#page=10). We keep the positive loop convention by alternating the two standard cups.

# The cup vacuum is uniformly faithful on every fixed arc

*14 December 2026. [Independent review](reviews/faithful.md). Proof of W17 by GPT-6.3 Astra, refereed, repaired in three places and written up by Fable 5.2. The explicit form W17′ (contractions in place of spectral projections, no compactness) was supplied by the coordinator's GPT-6.3 Astra prover and checked and written in by Opus 5.5 in a second review, which also rewrote §4. Items marked *(second referee)* were re-derived in a third review by Sonnet 5.5, which corrected the spread arithmetic of §4 instances 1 and 2, stated the Proposition on $K_M$ with arcs through the seam, and added the circuit remark in the last paragraph of §4. A fourth review by Opus 5.5 rechecked the seam Proposition and instance 2. W17 and W17′ are registered as reviewed.*

**Question.** A refinement map with overlapping anyon wavelets and vacancy pair creation leaves, in each fixed window, some local configuration unoccupied. Does the exact vacuum of the negative cup ring give every local configuration a weight bounded below uniformly in the size of the ring?

**Answer in brief.** Yes, with an explicit, doubly exponentially small constant (W17, W17′). Cut the ring into mirror halves. The vacuum becomes a positive operator $X$, and the Hamiltonian becomes left and right multiplication by the internal cups plus $d$ times the two conditional expectations that trace out an end strand. If a local positive contraction $q$ nearly annihilated $X$, the eigenvalue equation paired with $q\,E_k(X)\,q$ would make $q$ nearly annihilate $E_LX$, by positivity and the Pimsner–Popa bound. Then $E_L(q)$, a positive contraction on one strand fewer, nearly annihilates $X$, with an eighth-root loss. After $k$ steps the scalar $d^{-k}\mathrm{Tr}\,q$ nearly annihilates a unit vector. Consequently a vacancy inserted and then moved by any circuit of bounded depth and width leaves a fixed defect, so norm convergence of vacua forces the spread to grow, at least like $\log\log N$.

## 1. Setting

As in [G3](vacuum-circle.md), with its input (P). So $u\ne0$ has standard solutions $R,\bar R$, loop value $d=d_u\ge1$, and $K_N=\mathrm{Hom}(1,(u\bar u)^{N})$ carries the cups $U_1,\dots,U_{2N}$, $L=\sum_iU_i$, with simple top eigenvalue $\rho$ and unit eigenvector $\Omega$. The same holds with $u$ and $\bar u$ exchanged. Every statement below is made for both shadings at once. The ring is periodic: the seam cup $U_{2N}$ is part of $L$, and nothing below concerns open chains.

Let $X_n$ be the alternating word of the first $n$ strands, $A_n=\mathrm{End}(X_n)$ with its unnormalised categorical trace $\mathrm{Tr}$, and $\|Z\|_2^2=\mathrm{Tr}(Z^*Z)$. The last $N$ strands of the ring, read backwards, are $\bar X_N$. Bending them down is a unitary
$$A_N\to K_N,\qquad Z\mapsto(Z\otimes1)\,\mathrm{coev}_{X_N},$$
from $L^2(A_N,\mathrm{Tr})$, where $\mathrm{coev}_{X_N}$ is the nested rainbow built from $R$ and $\bar R$ alternately. Ring strand $j\le N$ is the $j$th upper leg of $Z$ and ring strand $2N+1-j$ its $j$th lower leg. For $T\in A_k$, $k\le N$, acting on strands $1,\dots,k$, this gives $T\cdot Z=(T\otimes1)Z$. Write $T$ for $T\otimes1$. In particular $\|T\Omega\|=\|TX\|_2$ for the representative $X$ of $\Omega$, and the left side does not depend on where the cut is made.

Let $e_1,\dots,e_{N-1}\in A_N$ be the cups of $X_N$ and $h=\sum_ie_i$. For a set $I$ of strands of $X_N$ let $E_I$ be the $\mathrm{Tr}$-preserving conditional expectation of $A_N$ onto $1_I\otimes\mathrm{End}(\text{the rest})$, for $I$ an initial or final segment. Explicitly $E_L=E_{\{1\}}=d^{-1}\,1\otimes\mathrm{ptr}_1$, $E_R=E_{\{N\}}=d^{-1}\,\mathrm{ptr}_N\otimes1$ and $E_k=E_{\{1,\dots,k\}}$. These are unital, positive, bimodule maps over their ranges and contractions in $\|\cdot\|_2$ and in operator norm.

## 2. Result

Put
$$C_j=d\,\big(2(1+4j)\,d^{2j-2}\big)^{1/8},\qquad \kappa_k(d)=\Big(\tfrac23\,d^{-k-6/5}\Big)^{2\cdot8^k}.$$

**W17′ (contractions).** *(second referee)* Let $k\ge1$, $N\ge k$, and let $q$ be a positive contraction, $0\le q\le1$, in the algebra of any arc of $k$ consecutive strands of the ring of $2N$ strands, either shading. Then
$$\|q\,\Omega\|\ \ge\ \Big(\tfrac23\,d^{-k-6/5}\,\mathrm{Tr}\,q\Big)^{8^k}.$$

**W17.** For each $k\ge1$, every $N\ge k$, every arc of $k$ consecutive strands, either shading, and every $q\ge0$ in the arc algebra $A_k$,
$$\langle\Omega,q\,\Omega\rangle\ \ge\ \kappa_k(d)\,\mathrm{Tr}\,q .$$
Equivalently the density of the vacuum on $A_k$ with respect to $\mathrm{Tr}$ is at least $\kappa_k(d)$, which depends on $d$ and $k$ only. Taking $k=N$, $X^2\ge\kappa_N$, so $X$ is invertible.

The constant is useless as a number. For $d=2$, $k=2$ it is about $10^{-146}$, while the floating-point floor in the Diagnostics is about $0.09$. What matters below is its form, $\log\log(1/\kappa_k)=k\log8+O(\log k)$.

**Corollary 1 (path ring).** The same bound holds for the ground state of the periodic path chain of [G5](alternating.md) on arcs of at most $N$ strands, that is $\lfloor N/2\rfloor$ cells, for $N\ge3$.

**Corollary 2 (missed configurations).** Let $\varphi$ be a unit vector with $q\varphi=0$ for a nonzero projection $q$ in a $k$-strand arc algebra. Then
$$|\langle\varphi,\Omega\rangle|^2\le1-\kappa_k,\qquad\|\varphi-\Omega\|^2\ge\kappa_k .$$

**Corollary 3 (growth).** *(second referee)* If $\|\varphi-\Omega\|\le\eta$ with $\varphi$ as in Corollary 2, then
$$8^k\big((k+\tfrac65)\log d+\log\tfrac32\big)\ \ge\ \log(1/\eta).$$
So if $\eta\to0$ along a sequence then $k\to\infty$, and if $\eta\le N^{-\beta}$ with $\beta>0$ and $d$ fixed then $k\ge\big(\tfrac1{\log8}-o(1)\big)\log\log N$ strands.

No energy bound, gap or continuum statement is claimed.

## 3. Proof

**Step 1 (the Hamiltonian after the cut).** For $i<N$ the cup $U_i$ acts on upper legs, so $U_iZ=e_iZ$. The cup $U_{2N-i}$ acts on lower legs $i,i+1$. Sliding it round the rainbow is two zigzags, each pairing $R$ with $\bar R$, so $U_{2N-i}Z=Ze_i$. The cup $U_N$ caps upper leg $N$ against lower leg $N$ and replaces them by the innermost arc of the rainbow, which is $\mathrm{ptr}_N(Z)\otimes1=d\,E_R(Z)$. The seam $U_{2N}$ does the same with the first legs round the outside, which is $1\otimes\mathrm{ptr}_1(Z)=d\,E_L(Z)$ by sphericality. Hence
$$LZ=L_0Z+d\,(E_L+E_R)Z,\qquad L_0Z=hZ+Zh .$$
Only (P) and the zigzags are used. That $d^{-1}\mathrm{ptr}$ is the trace-preserving expectation follows from $\mathrm{ptr}(1)=d$ and $\mathrm{Tr}=\mathrm{Tr}\circ\mathrm{ptr}$, with no simplicity of $u$.

**Step 2 (positive vacuum).** $e^{tL_0}Z=e^{th}Ze^{th}$ and $e^{tdE}=1+(e^{td}-1)E$ preserve the closed cone $A_N^+$. By the Trotter formula so does $e^{tL}$. The identity of $A_N$ is the rainbow vector, and $\langle v_P,\Omega\rangle\ne0$ for every matching by G3 Step 7, since the Perron vector and the Gram entries are positive. As $\rho$ is simple and $L\ge0$, $e^{tL}1/\|e^{tL}1\|_2$ converges to $\pm\Omega$. So $\Omega$ is represented by $X\ge0$ with $\|X\|_2=1$ and
$$(\rho-L_0)X=d\,(S+E_RX),\qquad S=E_LX. \tag{1}$$
Moreover $\langle\Omega,T\Omega\rangle=\mathrm{Tr}(XTX)$ for $T\in A_k$ on the first $k$ strands. An arc elsewhere is brought there by rotating the cut. An odd rotation exchanges the shadings, and the rotated vacuum is the G3 vacuum of the other shading, again positive in its own cut.

**Step 3 (Pimsner–Popa).** For $Z\ge0$ in $\mathrm{End}(u\otimes W)$ one has $1_u\otimes\mathrm{ptr}_u(Z)\ge d^{-1}Z$. Indeed let $G=1_u\otimes R\otimes1_W$, so that $G^*(1_{u\bar u}\otimes Z)G=1_u\otimes\mathrm{ptr}_u Z$. The projection $p=d^{-1}\bar R\bar R^*\otimes1_{uW}$ commutes with $M=1_{u\bar u}\otimes Z\ge0$, so $M\ge pMp$, and $G^*pMpG=d^{-1}Z$ because $pG=d^{-1}\bar R\otimes1_{uW}$ by the zigzag $(\bar R^*\otimes1_u)(1_u\otimes R)=1_u$. The same holds for $\bar u$ with $R$ and $\bar R$ exchanged. Therefore, with $Y=E_kX$,
$$S\ge d^{-2}X,\qquad Y\ge d^{-2(k-1)}S .\tag{2}$$

**Step 4 (two Hilbert–Schmidt facts).** (a) If $0\le A\le B$ then $\|A\|_2\le\|B\|_2$, since $\mathrm{Tr}A^2\le\mathrm{Tr}AB\le\mathrm{Tr}B^2$. (b) If $B\ge0$ and $a=a^*$ then $\|aB\|_2^2\le\|aBa\|_2\|B\|_2$, since $\mathrm{Tr}(Ba^2B)=\mathrm{Tr}\big((B^{1/2}a^2B^{1/2})B\big)$ and $\|B^{1/2}a^2B^{1/2}\|_2=\|aBa\|_2$.

**Step 5 (one strand).** *Let $q\in A_k$ be a positive contraction on the first $k\le N$ strands and $\varepsilon=\|qX\|_2$. Then $e=E_L(q)$ is a positive contraction on strands $2,\dots,k$ and $\|eX\|_2\le C_k\,\varepsilon^{1/8}$.*

Pair (1) with $qYq\ge0$. On the right $\mathrm{Tr}(qYq\,E_RX)\ge0$. By (2), $\mathrm{Tr}(qYqS)=\mathrm{Tr}(Y\,qSq)\ge d^{-2(k-1)}\mathrm{Tr}(qSqS)$, and $\mathrm{Tr}(qSqS)=\|q^{1/2}Sq^{1/2}\|_2^2\ge\|qSq\|_2^2$ because $qSq=q^{1/2}(q^{1/2}Sq^{1/2})q^{1/2}$ and $\|q^{1/2}\|\le1$. So
$$d^{\,3-2k}\,\|qSq\|_2^2\le\langle qYq,(\rho-L_0)X\rangle=\langle(\rho-L_0)(qYq),X\rangle .$$
On the left,
$$(\rho-L_0)(qYq)=q\big((\rho-L_0)Y\big)q-[h,q]\,Yq-qY\,[q,h].$$
Only $e_1,\dots,e_k$ fail to commute with $q$, and $\|q\|\le1$, so $\|[h,q]\|\le2kd$. With $\|Y\|_2\le1$ the last two terms contribute at most $4kd\,\varepsilon$ to the pairing with $X$, because each leaves a factor $qX$ or $Xq$. For the first term write $h=h_\le+h_>$ with $h_\le$ the sum of the $e_i$ with $i\le k$. Since $h_>$ lies in the range of $E_k$, the bimodule property and (1) give
$$(\rho-L_0)Y=d\,E_k(S+E_RX)+E_k(h_\le X+Xh_\le)-(h_\le Y+Yh_\le),$$
of norm at most $2d+4kd$. This is where the eigenvalue $\rho\sim N$ cancels. Its pairing with $qXq$ is at most $(2d+4kd)\varepsilon$, since $\|qXq\|_2\le\|qX\|_2$. Hence
$$\|qSq\|_2^2\le2(1+4k)\,d^{2k-2}\,\varepsilon .$$
By (b), $\|qS\|_2^2\le\|qSq\|_2$. As $S$ lies in the range of $E_L$, $eS=E_L(qS)$ and $\|eS\|_2\le\|qS\|_2$. By (2) and (a), $\|eXe\|_2\le d^2\|eSe\|_2\le d^2\|eS\|_2$, using $\|e\|\le1$. By (b) again $\|eX\|_2^2\le\|eXe\|_2$. Collecting, $\|eX\|_2\le d\,\big(2(1+4k)d^{2k-2}\varepsilon\big)^{1/8}$. $\square$

**Step 6 (iteration, W17′).** *(second referee)* Rotate the cut so that the arc of $q$ is strands $1,\dots,k$. Put $q_k=q$ and $q_{j-1}=d^{-1}\mathrm{ptr}_{\rm first}(q_j)$, so that $E_L(q_j)=1\otimes q_{j-1}$ is a positive contraction on the arc with its first strand removed. Let $a_j=\|q_j\Omega\|$, which is cut-independent by §1. Rotating the cut by one strand puts $q_{j-1}$ on the first $j-1$ strands of a cut of the other shading, with $N\ge j-1$. Step 5 in the cut that starts at the first strand of $q_j$ gives
$$a_{j-1}\le C_j\,a_j^{1/8},\qquad j=1,\dots,k .$$
Since $E_L$ preserves the trace, $q_0=d^{-k}\mathrm{Tr}(q)$ is a scalar and $a_0=d^{-k}\mathrm{Tr}\,q$. Chaining, $a_0\le\Pi_k\,a_k^{8^{-k}}$ with $\Pi_k=\prod_{j=1}^kC_j^{8^{1-j}}$, so
$$\|q\Omega\|=a_k\ge\big(d^{-k}\,\mathrm{Tr}(q)/\Pi_k\big)^{8^k}.$$

**Step 7 (the constant).** *(second referee)* $\log\Pi_k=\sum_{j\le k}8^{1-j}\log d+\sum_{j\le k}8^{-j}\big(\log(2+8j)+(2j-2)\log d\big)$. Now $\sum_{j\ge1}8^{1-j}=\tfrac87$ and $\sum_{j\ge1}(2j-2)8^{-j}=\tfrac2{49}$, and $\tfrac87+\tfrac2{49}=\tfrac{58}{49}\le\tfrac65$. Also $2+8j\le10\,e^{j-1}$, so $\sum_j8^{-j}\log(2+8j)\le\tfrac17\log10+\tfrac1{49}<0.35<\log\tfrac32$. As $d\ge1$, $\Pi_k\le\tfrac32d^{6/5}$ for every $k$, which gives W17′.

For W17, let $p\ne0$ be a projection in $A_k$. It is a sum of minimal projections, each of trace $d_a\ge1$ for a simple $a$, so $\mathrm{Tr}\,p\ge1$. W17′ and $(\mathrm{Tr}\,p)^{2\cdot8^k}\ge\mathrm{Tr}\,p$ give $\langle\Omega,p\Omega\rangle=\|p\Omega\|^2\ge\kappa_k\mathrm{Tr}\,p$. For $q\ge0$ write $q=\sum_i\lambda_ip_i$ spectrally and sum. Both shadings and all arc positions are covered by the rotation in Step 6. $\blacksquare$

The first version of this proof passed to spectral projections of $E_L(q)$ and closed with a compactness argument, giving no constant. It is correct and is superseded by Steps 6 and 7.

**Corollary 1.** By G5 item 5, $\langle\Omega,T_q\Omega\rangle=\langle\Omega,E(T)_q\Omega\rangle$ with $E$ the trace-preserving expectation onto the internal cap algebra. By [G4](graph-circle.md) item 4 and G3 item 3 cap words have the same expectation $l\hat wr/lr$ in both rings. Since G3 item 5 gives the same compression on $K_N$, the two states agree on the arc algebra. G5 allows arcs of up to $N-1$ cells, but the cut of §1 needs the arc inside one half, so the bound is asserted for arcs of at most $N$ strands.

**Corollary 2.** $\|\varphi-\Omega\|\ge\|q(\varphi-\Omega)\|=\|q\Omega\|\ge(\kappa_k\mathrm{Tr}\,q)^{1/2}$ and $\mathrm{Tr}\,q\ge1$. Also $|\langle\varphi,\Omega\rangle|=|\langle\varphi,(1-q)\Omega\rangle|\le(1-\|q\Omega\|^2)^{1/2}$. Both hold for every phase of $\varphi$. $\square$

**Corollary 3.** By Corollary 2, $\eta^2\ge\kappa_k$. Take logarithms twice: $k\log8+\log\big((k+\tfrac65)\log d+\log\tfrac32\big)\ge\log\log(1/\eta)$. With $\eta\le N^{-\beta}$ the right side is $\log\log N+\log\beta$. Either $k\ge\log\log N$, or the second term on the left is $O(\log\log\log N)$. $\square$

## 4. What this says about wavelet banks

*(second referee; replaces the first version of this section)*

Here the cell is $Y=u\bar u$, two strands, and $Y=1\oplus B$ with vacancy $i\colon1\to Y$ any isometry, for instance $\bar R/\sqrt d$, and $j\colon B\to Y$ its complement. Then $B\ne0$ exactly when $d>1$. Arcs of $\ell$ cells are arcs of $2\ell$ strands. The total-unit sector $\mathrm{Hom}(1,Y^{\otimes M})$ is the ring $K_M$, so every morphism $Y^{\otimes N}\to Y^{\otimes M}$ acts $K_N\to K_M$. For half-$E_8$, $u$ is the odd generator of $E_8$ and $Y=1\oplus x$. Other sectors $z\ne1$ are not covered.

**Proposition (inserted vacancy).** Let $J_0\colon K_N\to K_M$ insert $i$ at a nonempty set $D$ of fine cells, in order. Let $W=W_t\cdots W_1$ be unitary on $K_M$, where each $W_s$ is a product of unitaries in the algebras of disjoint arcs of the ring of at most $w_s$ cells. An arc may cross the seam, and its algebra is the rotated copy of $\mathrm{End}(Y^{\otimes\ell})$ of G3 item 5. Put $V=WJ_0$. For $c\in D$ let
$$Q=W\,(jj^*)_c\,W^*=1-W(ii^*)_cW^* .$$
Then $Q$ is a nonzero projection in the algebra of an arc of $\ell\le1+2\sum_s(w_s-1)$ cells, and $QV=0$. If $2\ell\le M$, every unit $\varphi\in\mathrm{ran}\,V$ satisfies $\|\varphi-\Omega_M\|^2\ge\kappa_{2\ell}(d)$. In particular $\|V\Omega_N-\Omega_M\|^2\ge\kappa_{2\ell}$, for every phase.

*Proof.* $QV=W(jj^*)_cJ_0=0$ because $j^*i=0$. Unitaries on arcs disjoint from an arc $I$ commute with $\mathcal A_I$ by interchange, so conjugation by $W_s$ enlarges the support by at most $w_s-1$ cells on each side. For arcs through the seam, rotate the cut off the union of the arcs involved. This union has at most $\ell\le M/2$ cells at every stage, so it is a proper arc. Then all the algebras are linear and interchange applies. $Q$ is a unitary conjugate of $(jj^*)_c\ne0$. Apply Corollary 2 with $k=2\ell$. $\square$

The positive element is $Q$, the occupied projection in the frame moved by $W$. The fine emptiness projector $(ii^*)_c$ itself is not used. In general it neither kills nor fixes $\mathrm{ran}\,V$, because $W$ moves particles onto cell $c$. No half-braiding and no central vacancy enter, and neither does the particle number, so the Proposition also covers maps that create pairs.

**Instances.**

1. *W10 banks.* By [W10](anyon-bank.md) items 2 and 4, $V_S=V_UV_{i_b}=V_Uv_w$, and $v_w$ inserts $i$ at the detail slots. So $J_0=v_w$, $D=\{d_1,\dots,d_K\}$ and $Q=V_U(jj^*)_{d_k}V_U^*=1-V_U(ii^*)_{d_k}V_U^*$. If $U=L_2L_1$ is the two-layer completion assumed in W10 item 6, with blocks of width at most $4r$ on disjoint intervals of the finite line, then $V_U=V_{L_2}V_{L_1}$ by functoriality, and each $V_{L_m}$ is the tensor product of its block maps because the blocks are in slot order (W10 item 2). The first layer contributes only the block containing $d_k$, so $\ell\le4r+2(4r-1)=12r-2$. This uses W9 and Corollary W9.2 of [rectangular.md](rectangular.md), both in the register. The spread bound of W9.3 there gives $12r-1$ and agrees.
2. *W16 pair gates.* For the pair bank $V_1=\Gamma(U)LJ_0$ of [W16](pair-wavelet.md) item 4, the gates act on inserted vacancies at adjacent fine detail cells before the bank. They are a first layer with $w=2$, so $W=\Gamma(U)L$ and $Q$ lies in one gated pair before $\Gamma(U)$ acts. Let $\Gamma(U)$ be a bank of bandwidth at most $R$ on the finite fine chain. By W9.3 it enlarges an arc by at most $3R-1$ cells on each side, so $\ell\le2+2(3R-1)=6R$. W9.3 is stated for the block lift, and its proof applies to $\Gamma(U)=V_U$ because it uses only $V_U=V_{B^*}V_C$ and the tensor product of slot-ordered blocks, which are W10 item 2. The cruder count with two layers of blocks of width at most $2R$ gives $8R-2$. For the completion of W9, $R=2r$, so $\ell\le12r$ and the crude count gives $16r-2$. The bound of W7 (a), which W16 item 3 transfers from the line to the finite chain, is cruder and is not needed. Equivalently $\Gamma(U)L\Gamma(U)^*$ is a local postlayer after the empty-detail bank. Any detail cell may serve as $c$, and for $K=1$ there is no gate.
3. *Postlayers.* Gates after the bank (W16 item 6), the string gates $R_{kl}$ of W16 §4 with $l-k$ bounded, and any fixed number of further layers of arc unitaries add $2(w_s-1)$ cells each.
4. *Local isometric blocks.* *(second referee)* A morphism $v\colon Y^{\otimes a}\to Y^{\otimes b}$ that is an isometry, $b>a$, has the form $W_v(1\otimes i^{\otimes(b-a)})$ with $W_v$ unitary on $Y^{\otimes b}$. Indeed the complements of $\mathrm{ran}\,v$ and of $Y^{\otimes a}\otimes i^{\otimes(b-a)}$ are isomorphic objects by semisimplicity, and polar decomposition makes the isomorphism unitary. A tensor product of such blocks in slot order is then one layer of arc unitaries of width $\max b$ applied after one insertion $J_0$. So refinements built from bounded isometric blocks followed by bounded-depth local circuits are covered.

**Growth.** Combining with Corollary 3: if a sequence of such maps carries $\Omega_N$ to within $N^{-\beta}$ of $\Omega_M$, then $2\ell\ge\big(\tfrac1{\log8}-o(1)\big)\log\log N$ fine strands, so $\ell\ge\big(\tfrac1{2\log8}-o(1)\big)\log\log N$ fine cells. For the two-layer W10 banks of instance 1 this forces $r\ge\big(\tfrac1{24\log8}-o(1)\big)\log\log N$. If the error only tends to zero, $\ell\to\infty$. Where $2\ell>M$ the Proposition is not available, but then $\ell>M/2\ge N/2$ and these lower bounds hold for large $N$ anyway.

**Periodic versus lines.** The vacua are those of the periodic ring, and the proof needs the seam terms $dE_L$ and $dE_R$. Open-chain vacua are not covered. The banks of W10 and W16 are built on the finite line, with ordered slots $1,\dots,M$ and no block across the seam. They act on the periodic spaces $K_N\to K_M$ without respecting rotations. That is allowed, since the Proposition needs only that $Q$ lie in one arc of the fine ring. A rotation-covariant periodic bank would need blocks across the seam. Conjugating a block by the rotation of G3 gives an arc unitary that the Proposition covers. The determinant map $V_S$ of a matrix with blocks that wrap around the seam reorders labels, and it was not checked whether it is of that form. Such a bank is not exempt. Whatever its blocks, the Proposition applies as soon as $Q$ lies in one arc of at most $M/2$ cells, and a block through the seam is one more arc unitary.

*Circuits through the seam.* *(third referee)* Take one initially empty detail inserted at any fine cell, including a cell next to the seam, and any layers of arc unitaries whose arcs may cross the seam. Then $Q=W(jj^*)_cW^*$ lies in an arc of at most $1+2\sum_s(w_s-1)$ cells, and the Proposition applies whenever twice this number is at most $M$. Only $QV=0$ and the support of $Q$ enter. Neither $J_0$ nor $W$ has to commute with rotations, and no embedding of observables is used.

**Not excluded.** Banks with unrestricted, dense or nonlocal detail columns, where $Q$ is not local. Spread that grows with scale, including spread of order $\log\log N$. Maps normalised by a heat collar. Convergence of states on fixed observables, or in a different GNS representation. W17 bounds only the norm distance in $K_M$.

## Later improvement

[W57](seam-derivatives.md) uses Steps 1 to 3 to give a stronger lower bound of $\exp[-C_d k^2\log(k+1)]$ times the trace for $d>1$. It treats all $k$ strands together by differentiating the seam contributions, with no iteration of the eighth root. The explicit estimate here remains available with its stated constant.

## Open

- A realistic constant. The eighth root per strand comes from the square in the pairing and two uses of Step 4 (b), and is probably an artefact. The numerics below suggest a floor of order $10^{-1}$ on two strands, not $10^{-146}$.
- The sharp spread needed for polynomial accuracy. W57 gives a lower bound of order $\sqrt{\log N/\log\log N}$.
- Whether the determinant map of a matrix with blocks that wrap the seam is a circuit of arc unitaries. If it is, the Proposition applies to it.
- The sectors $z\ne1$.
- The positive sign $+L$.

## Diagnostics

For the spin-$\tfrac12$ singlet ring, $d=2$, a floating-point check at $N=2,\dots,5$ confirmed equation (1) to $10^{-14}$, $X>0$, and $S\ge X/4$. The least eigenvalue of the vacuum density on two strands was $0.0943$, $0.0979$, $0.0995$ for $N=3,4,5$, and on three strands $0.0055$, $0.0062$ for $N=4,5$.

*(second referee)* The same ring, $\mathcal C=\mathrm{Vec}$ and $u=\mathbb C^2$, written directly in the cut form $Z\mapsto hZ+Zh+2(E_L+E_R)Z$ on $M_{2^N}$, $N=3,4,5$. For $200$ random positive contractions on each $k\le N$, half of them rank one, the pairing inequality of Step 5, the bound $\|qSq\|_2^2\le2(1+4k)d^{2k-2}\varepsilon$ and $\mathrm{Tr}(qSqS)\ge\|qSq\|_2^2$ held. The ratio $\|E_L(q)X\|_2/(C_k\varepsilon^{1/8})$ never exceeded $0.30$. The sum $\Pi_k$ was evaluated for $d\in[1,100]$ and $k\le20$, and stayed below $0.94\cdot\tfrac32d^{6/5}$. The scripts were scratch and are not in the repository. They prove nothing.

## References

- [G3](vacuum-circle.md) items 1, 3 and 5, Step 7 and the input (P).
- [G4](graph-circle.md) item 4 and [G5](alternating.md) item 5, for Corollary 1.
- [W10](anyon-bank.md) items 2, 4 and 6, [W9](rectangular.md) with Corollary W9.2 and Proposition W9.3, [W16](pair-wavelet.md) items 3, 4 and 6 and §4, [W7](lift.md) (a), for §4. W7, W9, W10 and W16 are registered.
- [G8](construction.md) and [G2](rainbow.md), which bound the weight of the top projection and are recovered qualitatively by W17.
- M. Pimsner and S. Popa, *Entropy and index for subfactors*, Ann. Sci. École Norm. Sup. 19 (1986), Proposition 2.1, for the inequality $E(Z)\ge\lambda Z$. Only the direct proof of Step 3 is used.

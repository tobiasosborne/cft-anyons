# Does the Ising gap survive a Majorana interaction that cannot be removed?

*20 December 2026. PR111, by GPT-6.2 Sol. The Outputs, the short answer, PR111.1 ⟨1⟩5, PR111.2 ⟨1⟩3, PR111.4 ⟨1⟩1 and the repairs adopted from the referee are by Opus 5.5. [Review](../reviews/reconstruction/ising-quartic.md).*

**Short answer.** Add to the solved blocked Ising density $h_0$ a small multiple of the product of four consecutive Majoranas. At each fixed even $n\ge2$ and small nonzero coupling, in an interval that may shrink with $n$, the ring energy on the full NS seam is not unitarily equivalent to any quadratic one. In this sense the interaction cannot be removed. The first-order coefficient of the violation in the lowest scaled energies is $-4\pi^2/n^2+O(n^{-4})$, so nothing here separates the chain from a free one in the limit. The shift by one Majorana forbids a quadratic mass term on both seams, so the argument below uses no mass counterterm. A uniform joint gap at small coupling then follows from one estimate (T) for three partition functions at two temperatures proportional to the inverse ring length. Estimate (T) is checked at first order here. It is proved as PR111.5 in the [second part](ising-trace.md), which draws the unconditional conclusion.

## 1. The interaction and its exact symmetries

**Inputs.** Let $n\ge2$ be even, $L=4n$, and $\{\gamma_j,\gamma_k\}=2\delta_{jk}$ on the full irreducible CAR space of each seam. Extend by $\gamma_{j+L}=\varepsilon\gamma_j$, with $\varepsilon=-1$ for NS and $+1$ for R. Use the parity $P$ and its projected punctures as in [F7.1](../ising-punctures.md#1-the-dictionary-on-the-four-components). Take $h_0$ from [PR95 (11)](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width) with $r_0=1$, so $S_n(h_0)=-i\sum_{j=0}^{L-1}\gamma_j\gamma_{j+1}$, and its free energies from PR95 (13). Put
$$
 q=\sum_{s=0}^3\gamma_s\gamma_{s+1}\gamma_{s+2}\gamma_{s+3},\qquad h_\lambda=h_0+\lambda q,\qquad \lambda\in\mathbb R,
$$
a word on two physical cells. The common unit subtraction is $D_n=n(S_n-e_n)$ of [PR1 §1](principle.md#1-the-underlying-data). The quadratic signed mass is that of [PR108 (1)](refinement-complex.md#1-uniform-control-of-one-ring).

**Output PR111.1.** (i) $q$ is Hermitian and even, and its ring sum $Q$ has pure Clifford degree four. (ii) For every $\lambda$ and $n$ the spectra of $D_n(h_\lambda)$ on $\mathrm R_+$ and $\mathrm R_-$ agree with multiplicity. (iii) The reflection $\gamma_j\mapsto(-1)^j\gamma_{-j}$ is a symmetry on both seams and exchanges the two low-momentum branches. (iv) For each even $n\ge2$ there is $\lambda_n>0$ such that for $0<|\lambda|<\lambda_n$ the operator $S_n(h_\lambda)$ on the full NS seam space is not unitarily equivalent to any quadratic, meaning a real combination of the $i\gamma_x\gamma_y$ plus a scalar. The number $\lambda_n$ may shrink with $n$. (v) A quadratic density whose ring sums are invariant under the shift by one Majorana has $\mu=0$.

**⟨1⟩1.** The two-cell word $q$ is Hermitian and even. Its cyclic sum is the seam-signed $Q=\sum_{j=0}^{L-1}\gamma_j\gamma_{j+1}\gamma_{j+2}\gamma_{j+3}$, of pure Clifford degree four.

**Proof.** Adjoint reverses four distinct factors and makes six transpositions. The product commutes with $P$. With $b_j=-i\gamma_j\gamma_{j+1}$ each quartic is $-b_j b_{j+2}$, including at the seam. The signed translates of these bond words act on all punctures by F7.1 and PR95 (11). The offsets $4a+s$ run over the ring once. On the full seam space the ordered Clifford monomials are trace-orthogonal, by conjugating each nonidentity product by a generator that negates it. The consecutive four-sets are distinct for $L\ge 8$. Consequently the sum has nonzero degree four and no scalar or quadratic representation on the pair of punctures of a seam.

**⟨1⟩2.** The one-position shift commutes with $S_n(h_0)+\lambda Q$ for every $\lambda$. It preserves each NS puncture and exchanges the two R punctures by a unitary, including all eigenspace multiplicities.

> **⟨2⟩1.** Every real orthogonal change of the generators is unitarily implemented on a full seam, and acts on $P$ by its determinant.
>
> **Proof.** The new generators define a unital star automorphism of the full complex matrix algebra by the CAR, hence an inner one. The volume product of an orthonormal list changes by its determinant, by antisymmetrising the product.
>
> **⟨2⟩2.** The shift $\gamma_j\mapsto\gamma_{j+1}$ has determinant $-\varepsilon$ and leaves both uniform sums invariant.
>
> **Proof.** The cyclic permutation has sign $(-1)^{L-1}=-1$ and one wrap carries $\varepsilon$. Shifting all indices just reindexes each sum. Across a full period a degree-two or degree-four term picks up $\varepsilon^2$ or $\varepsilon^4$.
>
> **⟨2⟩3.** In the quadratic theory one-position translation negates the signed mass of PR108.
>
> **Proof.** On the four-dimensional cell Fourier block at momentum zero, translation acts by the four-cycle, of determinant $-1$. Pfaffian congruence reverses the sign and orthogonal conjugation preserves the singular values. Use PR108.1 item 1 to conclude $\mu \mapsto -\mu$. This is a comparison of translated quadratic densities through their ring sums. A translate of a word on $k$ cells is read on $k+1$ cells.
>
> **⟨2⟩QED.**
>
> **Proof.** By ⟨2⟩1–2 the implementer commutes with $S_n(h_\lambda)$ and with $P$ up to the factor $-\varepsilon$. On R it therefore maps each eigenspace in one parity onto the eigenspace of the same energy in the other. Substep ⟨2⟩3 gives its action on the quadratic mass.

**⟨1⟩3.** The reflection $J\gamma_j=(-1)^j\gamma_{-j}$ is a symmetry on both seams. It exchanges the two low-momentum branches and enforces equality of their speed magnitudes if a two-branch scaling description with speeds exists.

**Proof.** Since $L$ is even and $\varepsilon^{-1}=\varepsilon$, $J$ respects the seam relation and is orthogonal. In a bond the staggering gives a minus sign and reversing its factors gives a second minus sign. In a quartic the staggering exponent is $4j+6$, even, and reversing four factors gives sign $+1$. Reindex each sum and apply ⟨2⟩1 of step 2. On modes it sends $k$ to $\pi -k$ modulo $2\pi$, since it negates the momentum and adds $\pi$. This exchanges the neighbourhoods of $0,\pi$ and reverses the offset. The exact equality of reflected dispersion data gives the stated conditional conclusion about slopes. On the index pairs $j,L-j$ the determinant is $-1$ per pair, and at the fixed sites $0,L/2$ the respective signs are $1,\varepsilon$. Thus $\det J=-\varepsilon$ as well.

**⟨1⟩4.** In NS the first-order addition energies have a nonzero connected two-particle term, given by (2) below.

> **⟨2⟩1.** In a free NS occupation vector $A$, put $c_r(A)=(2/L)\sum_{0<k<\pi}(1-2\mathbf{1}_A(k))\sin(rk)$, with $k=2\pi(j+1/2)/L$. Then
> $$
> \langle Q\rangle_A=L[-c_1(A)^2+c_2(A)^2-c_1(A)c_3(A)].                    \tag{1}
> $$
>
> **Proof.** Use $\gamma_j=\sqrt{2/L}\sum_{0<k<\pi}(e^{ikj}a_k+e^{-ikj}a_k^*)$, with increments $4\sin k$, as in PR95 §4. For $r=1,2,3$ the cosine sum is zero by the full signed Fourier grid and $\langle \gamma_j\gamma_{j+r}\rangle_A=-ic_r(A)$. The occupation vector is Gaussian. The three Wick pairings in a quartic have signs $+,-,+$ and give the displayed polynomial. The extended indices take care of the seam.
>
> **⟨2⟩2.** For distinct positive $k,l$ the mixed occupation difference (both, minus each, plus neither) is
> $$
> -\frac{64}{L}\sin k\sin l(\cos k-\cos l)^2.
> \tag{2}
> $$
>
> **Proof.** Adding $k$ changes $c_r$ by $-4\sin(rk)/L$. Take the mixed difference of the quadratic polynomial in ⟨2⟩1. Substitute $\sin(2k)=2\sin k\cos k$ and $\sin(3k)=\sin k(4\cos^2 k-1)$ to obtain (2).
>
> **⟨2⟩3.** Equation (2) is a mixed eigenvalue derivative for $k=\pi/L, l=\pi -\pi/L$.
>
> **Proof.** The even vacuum is unique and the two lowest odd vectors are exactly these two one-particle states by PR95 §4. They have distinct eigenvalues under the unperturbed implementing shift, because the two creation operators carry distinct shift phases. The shift commutes with the perturbation by step 2. The even two-particle vector occupying both is the unique first excited NS+ vector at zero coupling, since both lowest increments occur once each. First-order perturbation theory in these invariant spaces gives the diagonal derivatives in ⟨2⟩1. For the unscaled sum (2) is $-256\pi^2/L^3+O(L^{-5})$, by the sine and cosine expansions. Multiply by $n$ for $D_n$, which gives $-4\pi^2/n^2+O(n^{-4})$.
>
> **⟨2⟩QED.**
>
> **Proof.** Use ⟨2⟩2 and ⟨2⟩3.

**⟨1⟩5.** Item (iv) holds.

> **⟨2⟩1.** For a quadratic with levels $E_1\le E_2\le\ldots$ listed with multiplicity and increments $\epsilon_1\le\epsilon_2\le\ldots$, one has $E_2-E_1=\epsilon_1$, $E_3-E_1=\epsilon_2$, and $E_1+\epsilon_1+\epsilon_2$ is a further entry of the list.
>
> **Proof.** The list is $E_1$ plus all subset sums. Every nonempty subset other than $\{1\}$ contains an index at least two.
>
> **⟨2⟩2.** At $\lambda=0$ the four lowest levels are $E_1+(0,\delta,\delta,2\delta)$ with $\delta=4\sin(\pi/L)$. All others are at least $E_1+4\sin(3\pi/L)>E_1+2\delta$.
>
> **Proof.** The increments are $4\sin k$ on the half grid. Use $\sin3x-2\sin x=\sin x(1-4\sin^2x)>0$ for $0<x\le\pi/8$.
>
> **⟨2⟩3.** The derivative of $E_1+E_4-E_2-E_3$ at $\lambda=0$ is $-(64/L)\sin^2(2\pi/L)\ne0$.
>
> **Proof.** Levels 1 and 4 are simple, and $E_2+E_3$ has the trace of $Q$ on its eigenspace as derivative. Use (2) at $k=\pi/L$, $l=\pi-\pi/L$.
>
> **⟨2⟩QED.**
>
> **Proof.** For small $\lambda\ne0$ exactly four levels lie below a fixed energy between $E_1+2\delta$ and $E_1+4\sin(3\pi/L)$. If the spectrum were that of a quadratic, ⟨2⟩1 would give $E_4=E_1+\epsilon_1+\epsilon_2$, so $E_1+E_4=E_2+E_3$. This contradicts ⟨2⟩3. Equality of spectra is all that was used, so the unitary may mix parities, depend on $n$ or fail to be differentiable in $\lambda$, and the quadratic may depend on $\lambda$.

**⟨1⟩QED.**

**Proof.** Steps 1–3 give (i)–(iii) and step 5 gives (iv). For (v) take the R block at zero momentum. Invariance gives $A=UAU^{\mathsf T}$ for the one-position four-cycle $U$, so $\operatorname{Pf}A=-\operatorname{Pf}A=0$. The identity $|a_+|^2-|a_-|^2=4\operatorname{Pf}A$ in the proof of PR108.1 ⟨1⟩1 holds for every real skew $4\times4$ matrix. Hence $|a_+|=|a_-|$ and $\mu=0$ by PR108 (1), with no restriction to the ball of PR108.

## 2. Four traces at two temperatures bound the gap

**Inputs.** Fix $n$ and a Hermitian density with the common subtraction of §1. For $s>0$ let $Z_\alpha(s)=\operatorname{Tr}_{K_\alpha}e^{-snS_n}$ in the puncture $\alpha$. Put $r=Z_{\mathrm{NS}+}(2s)/Z_{\mathrm{NS}+}(s)^2$, $t_\alpha=Z_\alpha(s)/Z_{\mathrm{NS}+}(s)$ and $t=\max_{\alpha\ne\mathrm{NS}+}t_\alpha$. Suppose $r\ge r_*>1/2$ and $t\le t_*<a=(1+\sqrt{2r_*-1})/2$. The free chain of cell speed $v>0$ is the density $vh_0$, with ratios $r^0,t^0_\alpha$. Step 6 uses $h_\lambda$ of §1.

**Output PR111.2.** $D_n$ has a simple zero in $\mathrm{NS}_+$ and every other joint eigenvalue is at least
$$
g(s,r_*,t_*)=-s^{-1}\log\max\{(1-a)/a,\ t_*/a\}>0.                                       \tag{3}
$$
For $h_\lambda$ the four ratios involve three spin structures only. Let $0<g<\pi/4$ and $4g/\pi<v_-\le1$. There is $s_0(g,v_-)$ such that for each $s\ge s_0$ there is $\eta>0$ with the following property for every even $n\ge2$ and every $v\ge v_-$. If $|r-r^0|\le\eta$ and $|t_\alpha-t^0_\alpha|\le\eta$ for the three nonunit $\alpha$, the joint gap is at least $g$. At $s=4$ the values $r_*=0.99$, $t_*=1/8$ give a gap greater than $1/2$, and the free chain meets them strictly for every even $n\ge2$ and $v\ge0.9$. For abstract spectra, closeness of the ratios to free values at an arbitrary small $s$ does not imply a gap.

**⟨1⟩1.** The largest NS+ Gibbs weight is at least $a$.

**Proof.** The purity is $\sum_i p_i^2=r\le p_{\max}$. Thus the largest weight is greater than $1/2$ and simple. Bounding the sum of squares of all other weights by their squared sum gives $r\le p_{\max}^2+(1-p_{\max})^2$, hence the result.

**⟨1⟩2.** The largest excited-to-ground Boltzmann ratio is bounded by the maximum in (3).

**Proof.** Inside NS+, each excited weight is at most $1-p_{\max}$. Outside NS+, the total of the weights normalised by $Z_{\mathrm{NS}+}(s)$ in any one puncture is at most $t_*$. Divide each bound by $p_{\max}$. The ground energy in this calculation is exactly the common subtraction $e_n$.

**⟨1⟩3.** The numbers $s_0$ and $\eta$ exist.

> **⟨2⟩1.** With $\sigma=2e^{-2vs}/(1-e^{-4vs})$, for every even $n\ge2$,
> $$
> 1-r^0\le\sigma^2,\qquad t^0_{\mathrm{NS}-}\le\sinh\sigma,\qquad t^0_{\mathrm R\pm}\le\exp\Big(-\frac{\pi vs}4+\frac{2e^{-4vs}}{1-e^{-4vs}}\Big).      \tag{4}
> $$
>
> **Proof.** By PR95 §4 and $\sin u\ge2u/\pi$ on $[0,\pi/2]$ the scaled increments are at least $4vp'$, with at most two of each offset $p'$, half-integer in NS and positive integer in R. So the NS weights sum to at most $\sigma$, and their elementary symmetric sums are at most $\sigma^k/k!$. With the free unit subtraction the $\mathrm{NS}_+$ and $\mathrm{NS}_-$ heats are at most $\cosh\sigma$ and $\sinh\sigma$. As the heat at $2s$ is at least one, $1-r^0\le1-\cosh^{-2}\sigma\le\sigma^2$. On R use the bottom $2vn\tan(\pi/8n)\ge\pi v/4$ of PR95 (13), the pairing of PR111.1 and $\log(1+x)\le x$. All $\mathrm{NS}_+$ heats are at least one.
>
> **⟨2⟩2.** There is $s_0(g,v_-)$ such that for $s\ge s_0$ the bounds (4), inserted in (3), satisfy its hypotheses and give a value strictly above $g$, uniformly in $n$ and $v\ge v_-$.
>
> **Proof.** The bounds decrease in $v$, so take $v=v_-$. If $2\sigma^2<1$ then $a\ge1-\sigma^2$, so $(1-a)/a\le2\sigma^2$. Hence $-s^{-1}$ times the logarithms of the three terms in (3) has lower limit at least $4v_-$, $2v_-$ and $\pi v_-/4$ as $s\to\infty$. The smallest exceeds $g$.
>
> **⟨2⟩QED.**
>
> **Proof.** At fixed $s\ge s_0$ the bound (3) is continuous in $(r_*,t_*)$, so it stays above $g$ after lowering $r_*$ and raising $t_*$ by some $\eta(s,g,v_-)>0$. Apply steps 1 and 2.

**⟨1⟩4.** The numbers at $s=4$ are as stated.

**Proof.** At $r_*=0.99$ one has $a>0.9949$, so $(1-a)/a<0.0052$ and $t_*/a<0.1257$, and (3) exceeds $0.518$. For $v\ge0.9$ the bounds (4) give $1-r^0\le3\cdot10^{-6}$ and $t^0\le0.0593$.

**⟨1⟩5.** Proximity at an arbitrary prescribed small $s$ is insufficient as a trace implication.

**Proof.** For all large $n$, the free R heat in either parity, with the free unit subtraction, exceeds one for sufficiently small fixed $s$. Keep just the R bottom and one occupied increment of scaled cost at most $2\pi$, choosing the zero-mode occupation to meet the parity. Keep the two NS spectra and the total R heat in each parity unchanged, but give one state in each R parity Boltzmann weight one and distribute the remaining positive weight over that puncture's other states. These abstract spectra preserve exact R pairing and the prescribed four ratios. The joint zero is no longer simple, or there is a lower level. This refutes the trace inference without a temperature margin, independently of the specific interacting dynamics.

**⟨1⟩6.** Only three spin structures contribute, even at $2s$.

**Proof.** For $b=sn$ or $2sn$, write $F_{\varepsilon,A}=\operatorname{Tr}_\varepsilon e^{-bS_n}$ and $F_{\varepsilon,P}=\operatorname{Tr}_\varepsilon(Pe^{-bS_n})$. The trace with $P$ has periodic fermion time boundary conditions, and the ordinary trace has antiperiodic time boundary conditions, as follows by cycling an odd insertion past the other odd fields in the ordered trace. The R parity trace is zero by PR111.1 step ⟨1⟩2. The four projected traces are $(F_{-,A}\pm F_{-,P})/2, F_{+,A}/2, F_{+,A}/2$.

**⟨1⟩QED.**

**Proof.** Steps 1–2 prove (3), steps 3–5 give its range of use, and step 6 gives the spin structures.

## 3. First order, and why a form bound fails

**Inputs.** Use PR111.1 and PR95 §4 for the ground and occupation basis. Let $\Omega$ be the free $\mathrm{NS}_+$ ground. For $\eta\in\{A,P\}$ let $F_{\varepsilon,\eta}(\beta;\lambda)$ be the trace of $e^{-\beta S_n(h_\lambda)}$ on the full seam $\varepsilon$, with $P$ inserted if $\eta=P$. Fix $s>0$ and $\beta=sn$.

**Output PR111.3.** (i) After any scalar subtraction, $nQ$ admits no two-sided form bound $aD_n(h_0)+b$ on $\mathrm{NS}_+$ with $a,b$ independent of $n$. (ii) At $\lambda=0$ the derivative of $\log F_{\varepsilon,\eta}$ is $\beta L\,16/(3\pi^2)+O_s(1)$ for each of $(-,A),(-,P),(+,A)$. (iii) At $\lambda=0$ the derivative of the scaled joint gap is $8/3+O(n^{-2})$.

**⟨1⟩1.** Before subtraction the free vacuum expectation of $nQ$ is $-64n^2/(3\pi^2)+O(1)$.

**Proof.** At $A=\varnothing$, the sine sum of PR111.1 ⟨1⟩4 is $2\csc(r\pi/L)/L$ for odd $r$, and zero for even $r=2$, by the finite geometric progression. Thus $c_1=2/\pi+O(L^{-2})$ and $c_3=2/(3\pi)+O(L^{-2})$. Insert in (1) and multiply by $nL$.

**⟨1⟩2.** Centering by any scalar leaves an obstruction to the same uniform form bound.

> **⟨2⟩1.** The four-particle component of $Q\Omega$ has norm at least $c\sqrt L$ for large $L$.
>
> **Proof.** For distinct positive Fourier momenta $k_1,\ldots ,k_4$, the coefficient from the Fourier expansion in PR111.1 ⟨1⟩4 is, up to phase and order, $4L^{-1}\det [e^{-irk_j}]_{r=0}^3$ when the sum of the $k_j$ is $2\pi$. The $j$-sum in the local quartic gives this constraint. Take disjoint small intervals about $\pi/5,2\pi/5,3\pi/5,4\pi/5$. Shrink the first three so that $k_4=2\pi -k_1-k_2-k_3$ lies in the fourth. It is on the half grid since three half offsets sum to a half offset. The Vandermonde determinant is uniformly separated from zero on these intervals, and there are at least $c'L^3$ distinct resulting occupation lists. Sum the squared coefficients.
>
> **⟨2⟩2.** Test the normalised four-particle component $\chi$ together with $\Omega$.
>
> **Proof.** Its scaled energy expectation is at most $16n$ by PR95 §4. The two forms on $\Omega\pm n^{-1/2}\chi$ have uniformly bounded free energy and norms. Their difference for $nQ$ after any scalar subtraction is $4\sqrt n\,\operatorname{Re}\langle \chi,Q\Omega \rangle\ge c n$ by ⟨2⟩1 and the choice of phase. A uniform absolute form bound would bound this difference by a constant.
>
> **⟨2⟩QED.**
>
> **Proof.** Step 2 rules out the proposed bound for every scalar. In particular ordinary operator-norm perturbation or a uniform relative bound around the original free vacuum will not prove fixed-coupling stability.

**⟨1⟩3.** On R, in any Gaussian functional diagonal in the positive modes with the zero plane equally weighted, $\langle\gamma_j\gamma_{j+r}\rangle=-ic_r$ for $r=1,2,3$, with $c_r$ summed over the momenta $0<k<\pi$.

**Proof.** Write $\gamma_j=\sqrt{2/L}\sum_{0<k<\pi}(e^{ikj}a_k+e^{-ikj}a_k^*)+L^{-1/2}(g_0+(-1)^jg_\pi)$ with $g_0^2=g_\pi^2=1$. Equal weights give $\langle g_0g_\pi\rangle=0$, so the zero plane contributes $(1+(-1)^r)/L$. The full integer grid has zero cosine sum, so the positive momenta contribute the cosine term $-(1+(-1)^r)/L$. These cancel.

**⟨1⟩4.** In the three nonzero traces the derivative of $\log(F_{\varepsilon,\eta}(\lambda)/F_{\varepsilon,\eta}(0))$ is $\beta L\,16/(3\pi^2)+O_s(1)$ at zero, $\beta=sn$. The bulk coefficient is independent of $s$ and of the spin structure.

**Proof.** Duhamel differentiation and cycling give $-\beta \langle Q\rangle$ with the signed Gaussian expectation if $\eta=P$. Equation (1) holds with $1-2\mathbf{1}_A(k)$ replaced by $\tanh(2\beta\sin k)$ for ordinary traces and $\coth(2\beta\sin k)$ for the NS parity trace, by the one-mode occupation weights, and on R by step 3. For $r=1,2,3$, the error from replacing each thermal factor by one is $O_s(L^{-2})$ in $c_r$: $|\sin(rk)|\le C_r p'/L$ and the factor error is at most $C_s e^{-c s p'}$ for the positive half or whole offsets $p'$ at the nearer node. The zero-temperature sine sum at $r=2$ vanishes on both seams, and the odd sine sums are $2L^{-1}\csc(r\pi/L)$ or $2L^{-1}\cot(r\pi/L)$ in NS or R, respectively. Their common limits differ by $O(L^{-2})$. Insert into (1) and use $\beta/L=s/4$. The same proof applies at $2s$.

**⟨1⟩5.** The first derivative of the scaled joint gap at zero is $8/3+O(n^{-2})$ as $n\to\infty$.

**Proof.** At each free size the R bottoms give the strict lowest energy above the unit by PR95 (13), and are simple within each parity. PR111.1 makes them identical at all couplings. Their common derivative is the mean in the free two-dimensional R ground projector. Use the zero-temperature sums in step 4. For odd $r$, $c_r^{\mathrm{R}}-c_r^{\mathrm{NS}}=-(2/L)\tan(r\pi/(2L))=-r\pi/L^2+O(L^{-4})$. The difference of the Wick polynomials, to order $L^{-2}$, is $32/(3L^2)$, since it is $-(2c_1+c_3)(-{\pi}/{L^2})-c_1(-{3\pi}/{L^2})$. Multiply by $nL=L^2/4$. The free cell-speed change predicted by the odd-NS single-particle derivative of (1) is $v'_0=32/(3\pi)$, by the linear expansion of its increment. The R derivative agrees with $(\pi/4)v'_0$ at leading order.

**⟨1⟩QED.**

**Proof.** Steps 1–2 establish the form-bound failure and steps 3–5 establish the first-order checks, without a uniform bound on the Taylor remainder.

## 4. The remaining estimate and what it gives

**Estimate (T).** This is an assumption here and is proved in [PR111.5](ising-trace.md). For each $s>0$ there are $\lambda_s>0$, $C_s<\infty$, an even $N_s$ and one function $B$, analytic near zero with $B(0)=0$, such that for $u\in\{s,2s\}$, even $n\ge N_s$, $|\lambda|<\lambda_s$ and $(\varepsilon,\eta)\in\{(-,A),(-,P),(+,A)\}$,
$$
\left|\log\frac{F_{\varepsilon,\eta}(un;\lambda)}{F_{\varepsilon,\eta}(un;0)}-(un)(4n)B(\lambda)\right|\le C_s|\lambda|.                  \tag{T}
$$

The logarithm is the branch from zero, so (T) includes that the three traces do not vanish. For real $\lambda$ the traces are real. With $B$ real and $C_s|\lambda|<\pi$ their ratios to the free values are positive.

**Inputs.** Keep §§1–2. Fix $0<g<\pi/4$ and then $s\ge s_0(g)$, the number of PR111.2 with $v_-=1$. Assume (T) at this $s$ for real $\lambda$, with $B$ real on real $\lambda$. Analyticity of $B$ is not used. One real number $b_n(\lambda)$ common to the three traces, with bulk term $u\,b_n(\lambda)$ at $u=s,2s$, is enough.

**Output PR111.4 (conditional on (T)).** There are $\lambda_0>0$ and $n_0$, depending on $g$ and $s$, such that for every real $|\lambda|\le\lambda_0$ and even $n\ge n_0$, $D_n(h_\lambda)$ has a simple zero in $\mathrm{NS}_+$ and all its other joint eigenvalues are at least $g$. The bottoms of the three nonunit punctures are bounded above uniformly in $n$ and $\lambda$. No uniform $g>\pi/4$ is possible, already at $\lambda=0$.

**⟨1⟩1.** The joint gap is at least $g$.

**Proof.** By PR111.2 step ⟨1⟩6 the four traces are $(F_{-,A}\pm F_{-,P})/2$ and $F_{+,A}/2$ twice. Divide each by $e^{unLB(\lambda)}$. By (T) the three $F$ are then within a factor $e^{\pm C_s|\lambda|}$ of their free values. The bulk factor cancels in $Z_\alpha(s)/Z_{\mathrm{NS}+}(s)$, and in $Z_{\mathrm{NS}+}(2s)/Z_{\mathrm{NS}+}(s)^2$ since it is linear in $u$. The scalars $e_n$ cancel in all four ratios. The free ratio $\rho=F_{-,P}/F_{-,A}$ is $\prod\tanh(u\epsilon/2)$ over the scaled NS increments $\epsilon$. It lies between $\prod_{p'}\tanh^2(2up')>0$, over the half-integers $p'$, and $\tanh^2(\pi u/2)<1$. The projected traces therefore have relative errors at most $(e^{C_s|\lambda|}-1)(1+\rho)/(1-\rho)=O_s(|\lambda|)$. Take $n_0\ge N_s$ and choose $\lambda_0<\lambda_s$ so small that the ratios are within $\eta$ of the free ones at $v=1$. Apply PR111.2.

**⟨1⟩2.** Each scaled nonunit bottom is bounded above at fixed $s$, uniformly in $n$ and small enough $|\lambda|$.

**Proof.** Write $H_\alpha(u)=\operatorname{Tr}_{K_\alpha}e^{-uD_n}$ and $t_\alpha(u)=H_\alpha(u)/H_{\mathrm{NS}+}(u)$. Then $H_\alpha(2s)/H_\alpha(s)\le e^{-s\min D_n|_{K_\alpha}}$. The quotient is $[t_\alpha(2s)/t_\alpha(s)][H_{\mathrm{NS}+}(2s)/H_{\mathrm{NS}+}(s)]$. The first factor is bounded below by the trace comparison at both times, since each free puncture has a state of scaled energy at most $\pi$ and the free heats at $s$ are bounded by (4). For the second, the simple unit term gives $H_{\mathrm{NS}+}(2s)\ge1$, and step ⟨1⟩1 of PR111.2 gives $H_{\mathrm{NS}+}(s)\le1/a$. This supplies an upper bound on the bottom.

**⟨1⟩QED.**

**Proof.** Combine steps 1 and 2. The free joint gap tends to $\pi/4$ by PR95 (13).

## 5. Scope

This is one family in which symmetry forbids a quadratic mass term. The symmetry does not by itself exclude a gap produced by its own breaking. Rahmani et al. report such a phase of this chain at strong coupling, and the pairing of $\mathrm R_\pm$ holds there too. Stability for it would not be an interacting version of the [repair theorem](../../PLAN.md#small-implies-near). Open questions for such a theorem are a counterterm for perturbations without the shift symmetry, control at scaled mass of order one, interacting analogues of the speed difference and the improvement coefficient, and local maps with preparation. [PR110](ising-wave.md) proves the role of those two coefficients for quadratic densities only. The bottoms and the gap in PR111.4 are conditional on (T) and use traces only. They give no statement about (I), (II) or (III).

## References

- Giuliani–Mastropietro, *Universal finite size corrections and the central charge in non solvable Ising models*, Theorem 1.1 p. 4 and Appendix A.2 pp. 39–40. A classical Ising torus with a small nonnegative finite-range perturbation, long direction first to infinity. It compares three of the spin structures after a common bulk term cancels. This is the closest precedent. It has no continuous time, no fixed aspect ratio and no two-sided comparison. [Paper](https://arxiv.org/pdf/1211.3030#page=4)
- Antinucci–Giuliani–Greenblatt, *Energy correlations of non-integrable Ising models: the scaling limit in the cylinder*, Theorem 1.1 p. 5. A classical cylinder at fixed aspect ratio. It controls energy correlations and not the partition functions of the torus. [Paper](https://arxiv.org/pdf/2006.04458#page=5)
- Hastings, *The stability of free Fermi Hamiltonians*, Theorem 1 p. 3. It needs a one-body gap independent of size, which fails here. [Paper](https://arxiv.org/pdf/1706.02270#page=3)
- Rahmani–Zhu–Franz–Affleck study this interaction numerically and by formal renormalisation, (1.4) p. 1 and §II.A p. 3. [Paper](https://arxiv.org/pdf/1505.03966#page=3)

## Diagnostics

[Small checks](../../tests/test_ising_quartic.py) use exact matrices on two and four cells for the pairing of the two R spectra, formula (1) at the two bottoms and the violation in PR111.1 ⟨1⟩5. They evaluate (1) and (2) at larger sizes for the slope in PR111.3, and limiting products for the numbers in PR111.2. They say nothing about uniformity in $n$.

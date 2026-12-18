# What remains of the $3^{\mathbb Z_4}$ trial at large field?

*18 December 2026. PR25, by GPT-6.2 Sol. [Independent review](../reviews/reconstruction/strong-channel.md).*

The favored blocks still interact through the fine cup between them. The positive field leaves a simple site and attracts two distinct fusion channels. The negative field leaves two summands per site and gives a matrix on each pair multiplicity. A local estimate controls the energy density and the density of unfavored blocks at large fixed field.

## 1. The two compressed bonds

**Inputs.** Use the $3^{\mathbb Z_4}$ subfactor and resolution in [PR19 §§2–3](testbed.md#2-finite-inputs), and the associated Hamiltonian (2) in [PR20 §1](cut-bonds.md#1-a-fixed-interaction). Recut at the boundaries of its $B$ pairs as in PR20 §2. Write $X=Y^2$, $d=2+\sqrt5$, $\delta=\sqrt{d+1}$, $k=(d-1)^{-1}$ and $Y=1\oplus\rho$. Keep the additive indices $g\in\mathbb Z_4$ and $r_g=\alpha_g\rho$ of PR19. Work in the realization of [Grossman–Izumi, §2.4, eqs. (2.18)–(2.20), pp. 12–14](https://arxiv.org/pdf/1501.07679#page=12) with $A_g(h,k')$ from [Izumi, Theorem 9.2, p. 58](https://arxiv.org/pdf/1609.07604#page=58). It has $\eta_g=1$ and $\epsilon_2(j)=(-1)^j$ by [Izumi, §9.3, pp. 57–59](https://arxiv.org/pdf/1609.07604#page=57). Use $s\in(1,\rho^2)$ and $t_g\in(r_g,\rho^2)$ for the source's orthogonal isometries, with $\alpha_g\rho=\rho\alpha_{-g}$. Use the spherical Q-system multiplication $m$ and the fine cups of [G5 §2, items 3–4](../alternating.md#2-results). For all punctures use the rotations of [A1–A2 §2](../annulus-lattice.md#2-results).

**Output PR25.1.** With the heat sign (the generator is the negative of PR20 (2)), the favored block is $V_+=r_2$ for $\lambda>0$ and $V_-=r_1\oplus r_3$ for $\lambda<0$. Subtract the maximal field contribution and omit the scalar $-N/\delta$ of the heat generator. The compression to all blocks favored is the sum of a positive bond $J_\pm\in\operatorname{End}(V_\pm^2)$ on consecutive sites, using the same seam convention on each puncture. Both $V_\pm^n$ contain all simples for $n\ge3$.

For $V_+$ the bond is
$$
  J_+=\frac1\delta\left(\frac{d+3}{8}1+\frac{d-1}{8}P_1+kP_{r_0}\right),             \tag{1}
$$
where $P_c$ is the projection onto the simple $c$ in $r_2^2$. For $V_-$, in the two allowed ordered pairs for each invertible output $\alpha_0,\alpha_2$, the block of $J_-$ is $(1+k)/\delta$ times the matrix of all ones. On output $r_c$, use four columns indexed by $(g,h)=(1,1),(3,3),(1,3),(3,1)$. Write $a=g-h\in\{0,2\}$, represented by $0$ or $2$, and $\sigma=(-1)^{(a/2)(h+c)}$. The channel matrix is $M_c^*M_c/\delta$, where column $(g,h)$ of $M_c$ is
$$
 \left(\sigma A_h(a,c-g),\quad
      \left[\sqrt{d-1}\,\sigma\,\overline{A_0(g,q)}A_h(a+q,c-g)\right]_{q\in\mathbb Z_4}\right)^{\mathsf t} .           \tag{2}
$$
The multiplicity basis for the column embeds $r_c$ into $r_gr_h=\alpha_a\rho^2$ by $\alpha_a(t_{c-a})$. For an invertible output $\alpha_a$ use $\alpha_a(s)$ instead.

**⟨1⟩1.** The range and compression have the stated categorical form.

> **⟨2⟩1.** The eigenvalues of $Z$ are $2/3,-1/3,0$ on $r_2$, $r_1\oplus r_3$, and their complement, respectively. All three internal cups vanish on the favored ranges.
>
> **Proof.** By PR19 §3 the Jones–Wenzl support is $r_1\oplus r_2\oplus r_3$ and the contrast is the $r_2$ projection minus one third of that support, since all three dimensions equal $d$. PR19 places the support in the common cup kernel.
>
> **⟨2⟩2.** On two favored blocks only the crossed cup remains. Its word before compression is $1_Y\otimes m^*m\otimes1_Y$ on $Y^4$.
>
> **Proof.** Use the block convention in PR20 (2), the preceding substep and G5 §2, item 4. Each $r_g$ for $g\ne0$ appears only in the $\rho^2$ summand of $Y^2$. Its embedding there is $t_g$. Thus the compression of this word determines $J_\pm$, and $0\le J_\pm\le\delta 1$ by G5 §2, item 3.
>
> **⟨2⟩3.** The compression on a puncture $\zeta$ is identified with the cyclic sum of $J_\pm$ on $\operatorname{Hom}(F(\zeta),V_\pm^N)$, where $F$ forgets the half-braiding.
>
> **Proof.** The tensor power of the isometric inclusion $i:V_\pm\to X$ identifies the tensor product of the favored ranges. Under the bend in A1 §1, the evaluation identity (T) in A1 moves $i$ to its transpose. Naturality carries that transpose through the half-braiding and (T) on the final cup moves it back to $i$ on the returning leg. This identifies the rotations before and after the inclusion. Hence the local computation of ⟨2⟩2 also applies at the seam.
>
> **⟨2⟩4.** The powers $V_\pm^n$ have full simple support for $n\ge3$.
>
> **Proof.** The PR19 rule $r_gr_h=\alpha_{g-h}+\sum_j r_j$ shows that both squares contain all $r_j$. Multiplying all of these by a fixed $r_g$ in $V_\pm$ gives all invertibles and all $r_j$ in the cube. For $n\ge3$, any simple $x$ occurs in $b r_g$ for some simple $b$ in $x\bar r_g$, by rigidity, so full support persists.
>
> **⟨2⟩QED.** The four substeps give the favored range, its local compression and the common ring realization.

**⟨1⟩2.** The restriction of $m^*m$ to the $\rho^2$ summand of $Y^2$, compressed back to that summand, is $(d/\delta)ss^*+((d-1)/\delta)t_0t_0^*$.

**Proof.** The Q-system unit from G5 §2, item 4 has norm $\sqrt\delta$. Unitality gives amplitude $\delta^{-1/2}$ when either input is the normalized unit component. In the output channel $1$, the input $1\otimes1$ accounts for squared norm $\delta^{-1}$, and the remaining input lies in $\rho\otimes\rho$. In the output channel $\rho$, the two distinct inputs $1\otimes\rho$ and $\rho\otimes1$ account for $2\delta^{-1}$. On each output, $mm^*=\delta 1$ by G5. The remaining squared norms are respectively $d/\delta$ and $(d-1)/\delta$, and the two embeddings in $\rho^2$ are $s$ and $t_0$.

**⟨1⟩3.** The crossed cup has the stated Gram expressions for both signs.

> **⟨2⟩1.** For a favored ordered pair $(g,h)$ let $C_1=\rho(s^*)t_g r_g(t_h)$ and $C_\rho=\rho(t_0^*)t_g r_g(t_h)$. Its compression between pairs is the sum of the corresponding Gram products with weights $d/\delta$ and $(d-1)/\delta$.
>
> **Proof.** In the endomorphism realization $t_g r_g(t_h)$ is the tensor product of the two isometries $t_g,t_h$. The compressed word in ⟨1⟩2 acts on the two middle $\rho$ factors. The maps to its two output channels are precisely $C_1,C_\rho$. The weights follow from ⟨1⟩2.
>
> **⟨2⟩2.** On output $r_c$ the first map has coefficient $d^{-1/2}\sigma A_h(a,c-g)$ on $t_c$. The second has coefficient $\sigma\overline{A_0(g,q)}A_h(a+q,c-g)$ on $t_qt_{q+c}$ for each $q$ and zero coefficient on the additional vector $s$ when $c=0$.
>
> **Proof.** In every favored pair $a=g-h$ is even. By Grossman–Izumi (2.19)–(2.20) and $g\ne0$,
> $$
> \rho(s^*)t_g=d^{-1/2}t_g^*,\qquad
> \rho(t_0^*)t_g=\sum_q\overline{A_0(g,q)}t_qt_{g+q}^*.
> $$
> Write $r_g(t_h)=\alpha_a(r_h(t_h))$ and expand $r_h(t_h)$ by (2.20). On $t_{c-a}$, the sum in (2.20) gives $\sum_p A_h(p,c-g)t_{h+p}t_{p+c-a}$. The first term of (2.20) kills $t_{c-a}$, and the second gives a multiple of $s$ that both contractions kill. Applying $\alpha_a$ to the two isometries in each surviving term contributes the sign $\epsilon_a(h+c)=\sigma$, since $a$ is even and $\epsilon_a$ is a character. The two contractions require $p=a$ and $p=a+q$ respectively. The Cuntz isometries make the surviving vectors $t_qt_{q+c}$ mutually orthogonal and orthogonal to $s$.
>
> **⟨2⟩3.** On output $\alpha_a$ the first coefficient is $d^{-1/2}\mathbf 1_{a=0}$, and the second is $\epsilon_a(h)\overline{A_0(g,a)}$ on $t_a s$.
>
> **Proof.** The input is $\alpha_a(s)=s$. Only $\alpha_a(t_h ss^*)$ in $r_g(t_h)$ acts on $s$. Apply the two identities of ⟨2⟩2 and $h=g-a=g+a$.
>
> **⟨2⟩QED.** Combine ⟨2⟩1–3. This yields (2) for the odd pairs. For $a=0$, both odd pairs have $A_0(g,0)=-k$. For $a=2$, both have $A_0(g,2)=kz$, where $z$ is Izumi's parameter of modulus $\sqrt d$, and $\epsilon_2(h)=-1$. The Gram coefficient multiplied by $\delta$ is therefore $1+k$ on $\alpha_0$ and $dk=1+k$ on $\alpha_2$, with the same value in every entry of each pointed block.

**⟨1⟩4.** The single even pair $(2,2)$ gives (1).

> **⟨2⟩1.** The coefficient on the unit multiplied by $\delta$ is $1+k$. On $r_c$ the corresponding coefficient is
> $$
>  |A_2(0,c-2)|^2+(d-1)\sum_q |A_0(2,q)|^2\,|A_2(q,c-2)|^2 .
> $$
>
> **Proof.** Take $g=h=2$ in ⟨1⟩3. In the pointed term $A_0(2,0)=-k$.
>
> **⟨2⟩2.** In the order $c=0,1,2,3$ these coefficients are
> $$
> k^2+(2+2d^2)k^3,\quad
> k^2+(1+d)^2 k^3,\quad
> 5k^2+(6+2d)k^3,\quad
> k^2+(1+d)^2 k^3 .
> $$
>
> **Proof.** In Theorem 9.2 the squared moduli in row 2 of $A_0$ are $k^2(1,d,1,d)$. The squared moduli in columns $2,3,0,1$ of $A_2$ are respectively $k^2$ times $(1,d,1,d),(1,d,d,1),(5,1,1,1),(1,1,d,d)$. Substitute in ⟨2⟩1 and use $(d-1)k=1$.
>
> **⟨2⟩QED.** Use $d^2=4d+1$ and $k=(d-3)/4$. The common value for $c=1,2,3$ is $(d+3)/8$, the excess for $c=0$ is $k$, and the excess for the unit is $(d-1)/8$.

**⟨1⟩QED.** Steps 1–4 establish the range, each bond and its realization in every puncture.

## 2. A size-uniform energy estimate

**Inputs.** Keep §1 and take all sufficiently large even $N$. Put $B_N=\sum_{i=1}^{4N}U_i$ on the joint puncture space, with one copy per simple puncture as in [PR10 §1](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Fix a sign and let $a_0=|\lambda|>0$. Write $M_+=2a_0/3$ and $M_-=a_0/3$ for the maximal field contribution per block. In this section use the heat generator
$$
 L_{\lambda,N}=B_N+\sum_{j=1}^N(\lambda Z_j-M_\pm 1).
$$
This is the same generator on all punctures and differs from the negative of PR20 (2) by a scalar. Let $\Lambda_{\lambda,N}$ be its largest eigenvalue, $\Lambda_{\pm,N}$ the largest eigenvalue of the sum of the compressed bonds, and $D_N=\sum_{j=1}^N Q_j$, where $Q_j$ is the projection onto the unfavored part of block $j$. Set $\Delta_+=2a_0/3$, $\Delta_-=a_0/3$, and $\Delta=\Delta_\pm$. Apply [PR10 §2, output T-B and step 4](pressure.md#2-a-local-lower-bound-and-a-bulk-estimate) to the original chain through PR20.1. Use the normalization in PR20 (1) with $A=U_2-\delta^{-1}1$. Write $C_0=4\pi^2\|A\|$.

**Output PR25.2.** At fixed $N$ and fixed puncture the largest $p$ eigenvalues of $L_{\lambda,N}$ converge as $a_0\to\infty$ to the eigenvalues of the compressed sum, where $p=\dim\operatorname{Hom}(F(\zeta),V_\pm^N)$. All other eigenvalues tend to $-\infty$. The limit $f_\pm=\lim_N\Lambda_{\pm,N}/N$ lies in $[0,\delta]$, and $|\Lambda_{\pm,N}-Nf_\pm|\le C_0/N$. Both tops are attained on the unit puncture. For each fixed $\lambda$ with $\Delta\ge28\delta$,
$$
  Nf_\pm-\frac{C_0}{N}\ \le\ \Lambda_{\lambda,N}\ \le\ Nf_\pm+\frac{C_0}{N}+\frac{40\delta^2N}{\Delta}.       \tag{3}
$$
In particular the shifted bulk density $f_\lambda=\lim_N\Lambda_{\lambda,N}/N$ obeys $0\le f_\lambda-f_\pm\le40\delta^2/\Delta$. For any normalized state on the joint space with expectation of $\Lambda_{\lambda,N}1-L_{\lambda,N}$ at most $w\ge0$,
$$
 \frac{\langle D_N\rangle}{N}\ \le\ \frac{160\delta^2}{\Delta^2}+\frac{8C_0}{\Delta N^2}+\frac{4w}{\Delta N}.       \tag{4}
$$
All inequalities use a common zero over the punctures.

**⟨1⟩1.** At fixed $N$ and fixed puncture the stated spectral compression limit holds.

> **⟨2⟩1.** For $P=\prod_j(1-Q_j)$ the field penalty satisfies
> $$
>   \sum_j(\lambda Z_j-M_\pm 1)\le -\Delta D_N\le -\Delta(1-P).
> $$
> Its compression to $P$ is zero.
>
> **Proof.** The three eigenvalues of $Z$ from §1 step 1 give the first inequality and the compression. The projections $Q_j$ commute by disjointness and sum to at least one on the complement of $P$.
>
> **⟨2⟩2.** For $b=4N\delta$ and $\Delta>b$,
> $$
>  L_{\lambda,N}\le PB_NP+\frac{b^2}{\Delta-b}P .
> $$
>
> **Proof.** One has $0\le B_N\le b1$ by G5. Write any vector as $P\psi+(1-P)\psi$ and bound its off-diagonal form by $2b\|P\psi\|\|(1-P)\psi\|$. For $\xi>0$, this is at most $\xi\|P\psi\|^2+(b^2/\xi)\|(1-P)\psi\|^2$. Apply ⟨2⟩1 and take $\xi=b^2/(\Delta-b)$.
>
> **⟨2⟩3.** For $j\le p$ the $j$th descending eigenvalue is between the corresponding eigenvalue of the compression and that eigenvalue plus $b^2/(\Delta-b)$. If $p$ is smaller than the full dimension, the $(p+1)$st eigenvalue is at most $b-\Delta$.
>
> **Proof.** For the lower bound in the first assertion use the first $j$ eigenvectors of the compression as a test subspace for the maximum of the minimum Rayleigh quotient. For the upper bound apply ⟨2⟩2, using positivity of the compression and the fact the displayed upper operator is zero on $1-P$. For the last bound use the complement of $P$ as the test subspace of codimension $p$ and apply ⟨2⟩1.
>
> **⟨2⟩QED.** The compression is the operator in §1. Send $a_0\to\infty$ at fixed $N$, so $b$ is fixed. PR10 T-A gives the assertion about the unit top before the limit, and the limit of tops on the finitely many punctures gives the same assertion after compression.

**⟨1⟩2.** The two thermodynamic densities in the output exist. The compressed density has the stated $C_0/N$ finite-size bound.

> **⟨2⟩1.** For sufficiently large even $l\ge n$ and each $\lambda$,
> $$
>  \left|\frac{\Lambda_{\lambda,l}}l-\frac{\Lambda_{\lambda,n}}n\right|\le C_0/n^2 .
> $$
>
> **Proof.** In PR10 T-B step 4 the weight profile uses $k'=n/2$, has total weight $k'/2$, and the sum of squared differences of its square roots is at most $\pi^2/k'$. The coefficient in PR10 (2) after division by the ring length is $\|A\|/2$. Apply the comparison in that step. The per-site scalar shifting PR10's heat generator to ours cancels from the difference. PR20 (1) keeps $A$ fixed, and the faithfulness requirement in PR10 step 4 uses the same $X$ for every $\lambda$.
>
> **⟨2⟩2.** The same inequality holds for the compressed tops.
>
> **Proof.** Fix $l,n$ in ⟨2⟩1 and pass to the large field limit using ⟨1⟩1 separately at those two lengths.
>
> **⟨2⟩QED.** For each family, the comparison makes the densities Cauchy along the even sizes. Send $l$ to infinity in ⟨2⟩2 to get the claimed error. The compressed local term has $0\le J_\pm\le\delta1$ by §1 step 1, so $f_\pm\in[0,\delta]$.

**⟨1⟩3.** For a line of $l\ge1$ favored blocks the open sum of the $l-1$ compressed bonds has operator norm at most $(l+3)f_\pm$ in $\operatorname{End}(V_\pm^l)$.

> **⟨2⟩1.** Its largest eigenvalue $u_l$ is attained on an isometry $v:x\to V_\pm^l$ for some simple $x$, and this isometry can be closed to a normalized neutral vector on $l+3$ favored blocks.
>
> **Proof.** The sum is positive and the ambient finite algebra is the direct sum of matrix blocks indexed by simple outputs. Choose an eigenvector in a maximizing block and normalize it as an isometry. By §1 step 1, $V_\pm^3$ contains $\bar x$, so tensor $v$ with an isometry from $\bar x$ to $V_\pm^3$ and precompose with a unit vector in $\operatorname{Hom}(1,x\bar x)$.
>
> **⟨2⟩2.** For every sufficiently large even integer $m$, one has $mu_l\le\Lambda_{\pm,m(l+3)}$.
>
> **Proof.** Use the tensor product of $m$ copies of the unit-puncture vector in ⟨2⟩1. Each of the $m$ open words contributes $u_l$. All other bonds, including at the seam, are positive by §1 step 1. This gives the lower Rayleigh bound at ring length $m(l+3)$.
>
> **⟨2⟩QED.** Divide by $m$, use ⟨1⟩2 and send $m$ to infinity. Positivity identifies the norm with $u_l$.

**⟨1⟩4.** For $\Delta\ge28\delta$ the following joint operator bound holds:
$$
 L_{\lambda,N}\le\left(Nf_\pm+C_0/N+40\delta^2N/\Delta\right)1-\frac{\Delta}{4}D_N .              \tag{5}
$$

> **⟨2⟩1.** For each fine cup $U_i$ let $P_i'$ be the product of the favored projections on the one or two blocks it meets, and $Q_i'=1-P_i'$. At every $\xi>0$,
> $$
>  B_N\le S_N+4N\xi 1+5(\delta+\delta^2/\xi)D_N,
>  \qquad S_N=\sum_i P_i' U_i P_i'.
> $$
>
> **Proof.** The diagonal $Q_i'$ compression of $U_i$ is at most $\delta Q_i'$, and its off-diagonal form is bounded by $\xi P_i'+(\delta^2/\xi)Q_i'$ as in ⟨1⟩1 substep 2. There are $4N$ terms. For each term, $Q_i'$ is at most the sum of the bad projections in its block support. Every block is counted three times by its internal cups and twice by its exterior cups. Locality and the seam rotation follow from A1–A2.
>
> **⟨2⟩2.** One has $S_N\le(Nf_\pm+C_0/N)1+2\delta D_N$.
>
> **Proof.** Each term of $S_N$ commutes with every $Q_j$. In the common sector with no bad blocks its top is at most $Nf_\pm+C_0/N$ by ⟨1⟩2. In a sector with $m\ge1$ bad blocks, the good blocks form runs of lengths $l_i$ with $\sum_i l_i=N-m$ and at most $m$ runs. By §1 step 1 all internal cups vanish and only bonds within a good run survive. The bound from ⟨1⟩3 applies to each such word, since the local action of the word algebra is a star representation, with a rotation of the seam if needed. The sum is at most $(N-m+3m)f_\pm\le Nf_\pm+2\delta m$. This also covers zero good blocks, where the sum of runs is empty.
>
> **⟨2⟩QED.** By ⟨1⟩1 substep 1 the field subtracts at least $\Delta D_N$. Use ⟨2⟩1–2 and $\xi=10\delta^2/\Delta$. The remaining penalty is $\Delta-7\delta-5\delta^2/\xi=\Delta/2-7\delta\ge\Delta/4$. The scalar error from the fine cups is $4N\xi=40\delta^2N/\Delta$.

**⟨1⟩QED.** The lower Rayleigh bound $\Lambda_{\lambda,N}\ge\Lambda_{\pm,N}$ comes from the all-favored range in ⟨1⟩1. Combine this with ⟨1⟩2 and (5) for (3), and send $N$ to infinity at fixed $\lambda$ for the density bound. For (4), use $\langle L_{\lambda,N}\rangle\ge\Lambda_{\lambda,N}-w\ge Nf_\pm-C_0/N-w$ in (5) and divide by $\Delta N/4$.

## 3. A pointwise bound on a low-energy band

**Inputs.** Keep §2. For $w\ge0$ let $E$ be the joint spectral projection of $L_{\lambda,N}$ on $[\Lambda_{\lambda,N}-w,\Lambda_{\lambda,N}]$. Take $\Delta>13\delta+w$.

**Output PR25.3.** For every block $j$ and all sufficiently large even $N$,
$$
 \|Q_j E\|\le\frac{\delta}{\Delta-13\delta-w}.                      \tag{6}
$$
For each sign put $\kappa_+=2/3$, $\kappa_-=1/3$, so $\Delta=\kappa_\pm|\lambda|$. At every fixed $\lambda$ with $\Delta>13\delta$,
$$
 0\le\Lambda_{\lambda,N}-\Lambda_{\pm,N}
 \le\frac{\delta^2N}{\kappa_\pm(\Delta-13\delta)},
 \qquad 0\le f_\lambda-f_\pm\le\frac{\delta^2}{\kappa_\pm(\Delta-13\delta)}.        \tag{7}
$$

**⟨1⟩1.** On the range of $Q_j$ one has $Q_j L_{\lambda,N}Q_j\le(\Lambda_{\lambda,N}-\Delta+13\delta)Q_j$.

> **⟨2⟩1.** Remove a window of three consecutive blocks containing $j$ and let $L_{\mathrm{out}}$ be the sum of cups supported entirely outside it and of the shifted field terms on outside blocks. The top $\beta$ of this word operator in $\operatorname{End}(X^{N-3})$ is at most $\Lambda_{\lambda,N}$.
>
> **Proof.** In the finite word algebra choose an isometry from a simple $x$ on which the Rayleigh value is $\beta$. By §1 step 1 there is an isometry from $\bar x$ into $V_\pm^3$. Close the two isometries to a normalized unit-puncture vector as in §2 step 3. The missing field terms have expectation zero since the window is favored. The missing cup terms are positive at the seam and elsewhere by G5 §2, item 3 and A2. The Rayleigh quotient on the full ring is at least $\beta$.
>
> **⟨2⟩QED.** The outside word is bounded above by $\beta$ in every puncture by the local star representation of A2. The omitted cups are the nine internal cups of the three blocks and the four crossing their boundaries, each of norm $\delta$. The fields on the window are nonpositive and include the penalty at $j$, at least $\Delta$ on the range of $Q_j$ by §2 step 1. Add these bounds and apply ⟨2⟩1.

**⟨1⟩2.** $\|Q_j L_{\lambda,N}(1-Q_j)\|\le\delta$.

**Proof.** Disjoint terms and the field commute with $Q_j$. The three internal cups on block $j$ kill the favored part by §1 step 1. Only the two cups on the boundary of $j$ remain. For either such cup $U$, $0\le U\le\delta1$ implies $\|Q_j U(1-Q_j)\|=\|Q_j(U-\tfrac{\delta}{2}1)(1-Q_j)\|\le\delta/2$.

**⟨1⟩3.** Inequality (6) holds on the whole band.

> **⟨2⟩1.** Write $\Lambda=\Lambda_{\lambda,N}$ and let $A'$ be the compression of $L_{\lambda,N}-\Lambda1$ to the range of $Q_j$ and $B'$ its restriction to the range of $E$. The map $T=Q_j|_{\operatorname{Ran}E}$ solves $A'T-TB'=-C$, with $C=Q_j L_{\lambda,N}(1-Q_j)|_{\operatorname{Ran}E}$, and $\|C\|\le\delta$.
>
> **Proof.** Multiply the restriction by $Q_j$, insert $1=Q_j+(1-Q_j)$ before $L_{\lambda,N}$ on the domain side and rearrange. Use ⟨1⟩2.
>
> **⟨2⟩2.** $T=\int_0^\infty e^{tA'} C e^{-tB'}\,dt$.
>
> **Proof.** By ⟨1⟩1, $A'\le-(\Delta-13\delta)1$, while $-B'\le w1$ by the definition of $E$. Hence $e^{tA'}Te^{-tB'}$ tends to zero in norm. Its derivative is $-e^{tA'}Ce^{-tB'}$ by ⟨2⟩1. Integrate and use the limit.
>
> **⟨2⟩QED.** Bound the integrand by $\delta e^{-t(\Delta-13\delta-w)}$ and integrate. The operator norm of $T$ is the norm of $Q_j E$.

**⟨1⟩4.** For two field magnitudes $b>a>13\delta/\kappa_\pm$ of the given sign, write $\Lambda(a),\Lambda(b)$ for their common tops at the same $N$. Then
$$
 0\le\Lambda(a)-\Lambda(b)\le(b-a)N\frac{\delta^2}{(\kappa_\pm a-13\delta)^2}.
$$

**Proof.** For the fixed sign the shifted generator is $B_N-a\sum_j R_j$ with $0\le R_j\le Q_j$ by the three field eigenvalues in §1 step 1. Thus the top is nonincreasing. A maximizing unit vector at $a$ gives $\Lambda(b)\ge\Lambda(a)-(b-a)\sum_j\langle R_j\rangle$ by its Rayleigh quotient at $b$. Use (6) at $a$, with $w=0$, to bound every $\langle R_j\rangle$.

**⟨1⟩QED.** For fixed $N$ sum ⟨1⟩4 over any partition of $[a,b]$ and let the mesh go to zero. The resulting upper bound is the integral of $N\delta^2/(\kappa_\pm t-13\delta)^2$. Take $b\to\infty$ at fixed $N$ using §2 step 1. This gives the first comparison in (7). Divide by $N$ and send $N$ to infinity for the second using §2 step 2.

## Open

The fixed-size spectral limit in §2 and the uniform energy-density estimates address different orders of limits. The energy errors in (3) and (7) are extensive at fixed coupling. Both strict cylinder inequalities and the bounded-scaled-energy spectra at one fixed coupling remain open.

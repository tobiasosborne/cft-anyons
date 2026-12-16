# Can a local positive penalty impose a quartic chiral stress?

*16 December 2026. T15, proposed by GPT-6.3 Astra. [Review request](reviews/wick-penalty.md).*

**Question.** The current filter of [T2](tricritical-filter.md) works for number-preserving bilinears. Can the two branches instead impose **different** Sugawara differences, including terms creating or destroying pairs? Four large momenta can add to a small frequency modulo the ring size, even on the vacuum.

**Proposed result.** Yes for a fixed finite list of the fields below, including a spectator number current on one branch. The positive penalty has range $O(\log n)$ on the spin ring. Its finite-energy space is precisely the joint NS kernel at nonnegative mode numbers. Positive-time heat converges in trace norm. The important cutoff is on each **fermion** momentum. Once four retained frequencies cannot wrap past the Nyquist boundary, the outer sum over penalty modes needs no smooth cutoff.

## 1. Data in the two branches

Use $d$ complex fermions per site and the ordinary spin tensor ring $(\Lambda^*\mathbb C^d)^{\otimes n}$, $4\mid n$. Use T2's **positive** Fourier exponent. Put $\theta=2\pi/n$. The two parity blocks have seam $\gamma=-1$ in the even NS block and $+1$ in the odd periodic block. Write
$$
 H_n=d\Gamma(-(s_\gamma+s_\gamma^*)\otimes 1_d),\qquad
 D_n=\frac n{4\pi}(H_n+2d\csc(\pi/n)).
$$
The parity formula gives the same spin hopping bond at every link, including the cut. In NS label momenta by $\kappa=\varepsilon\pi/2+\varepsilon\theta r$, $\varepsilon=\pm1$ and $r\in\mathbb Z+1/2$ near each edge. Fill $r<0$ and use the physical annihilators $a_{\varepsilon,r,l}$, $1\le l\le d$. On the infinite labels put
$$
 b^{2l-1}_r=(a_{\varepsilon,r,l}+a_{\varepsilon,-r,l}^*)/\sqrt2,\qquad
 b^{2l}_r=(a_{\varepsilon,r,l}-a_{\varepsilon,-r,l}^*)/(i\sqrt2)
$$
in each branch. Then $b_r^*=b_{-r}$, the real CAR hold and $b_r\Omega=0$ for $r>0$. The total grade $D$ counts $\sum|r|$ over flips. The chiral field at $a=-\varepsilon\theta y$ has expansion $\sum_r b_r e^{-ira}$, so $\varepsilon=-1$ gives the direct spatial interval.

For each branch choose finitely many Hermitian densities. Their modes $J_m$ are fixed linear combinations of
$$
 \sum_{r_1+\cdots+r_k=m} p(r_1,\ldots,r_k)
       :b^{i_1}_{r_1}\cdots b^{i_k}_{r_k}:,\qquad
 k=2,4,\quad \deg p\le1 .                                               \tag{1}
$$
Normal ordering is in NS. Require $J_m^*=J_{-m}$ on finite grades and $J_m\Omega=0$ for $m\ge0$. Use the Hermitian part of the density throughout. Each mode on a fixed word has finite output. Annihilators must consume flips and the total creation energy is bounded by the initial grade plus $|m|$.

Include on at least one branch the current $J_m=\sum_r :a_{\varepsilon,r,l}^* a_{\varepsilon,r+m,l}:$ of one flavour $l$. This is (1) in real coordinates. Its purpose is to exclude the periodic block. It need not commute with the other imposed fields. Write $\mathcal P$ for the Hilbert closure of the finite-grade joint kernel of all $J_m$, $m\ge0$, in the **even total** NS space. It is graded and contains $\Omega$. Denote its projection by $P$.

## 2. A finite polynomial with a guard band

Let $R$ be the least odd integer at least $8192\log n$. Define
$$
 p_0(t)=\cos^{20}(t/2),\qquad
 F(t)=\Pr[\operatorname{Bin}(R,p_0(t))>R/2],\qquad
 F_\varepsilon(\kappa)=F(\kappa-\varepsilon\pi/2).
$$
This is even about the chosen centre, of trigonometric degree at most $10R$, with $F(0)=1,F(\pi)=0$. On $|r|\le n/20$ the binomial parameter at $\theta r$ exceeds $0.6$. On $n/10\le |r|\le n/2$ it is below $0.4$. The elementary exponential tail bound in T2 §3 gives
$$
 |1-F(\theta r)|\le n^{-160}\quad (|r|\le n/20),\qquad
 |F(\theta r)|\le n^{-160}\quad (n/10\le |r|\le n/2).                    \tag{2}
$$
For derivatives use
$$
 d_n(r)=\frac{\sin(\theta r)(4-\cos(\theta r))}{3\theta}
       =r+O(n^{-4}|r|^5).
$$
This odd symbol has range two.

At each site form the demodulated complex field
$$
 c_l(y)=\sqrt n\,e^{-i\varepsilon\pi y/2}
                a(F_\varepsilon\delta_y\otimes e_l).
$$
Here $F_\varepsilon$ acts in the one-particle Fourier grid of the block. The test vector in an annihilator is antilinear. Thus $c_l(y)$ expands as $\sum_r F(\theta r)e^{i\varepsilon\theta r y} a_{\varepsilon,r,l}$ using a full period of $r$ around the chosen centre. Combine $c_l,c_l^*$ into real fields as above. For a factor $r$ in (1), act on that real field by the translation stencil with symbol $d_n(r)$ in the displayed expansion, keeping the demodulation. Form the Wick products **with the NS contractions**, including on the periodic block. Concretely, expand the NS Wick subtractions into ordinary ordered products and lower terms on a lifted window. Use that very same spin matrix on both blocks. The Hermitian density $j_y$ is obtained by taking the half sum with its adjoint. Put
$$
 J_{m,n}=\frac1n\sum_{y=0}^{n-1}e^{-i\varepsilon m\theta y}j_y ,
 \qquad J_{-m,n}=J_{m,n}^* .
$$
For the specified number current this means $c_l(y)^*c_l(y)$ minus its NS expectation. For any density the stencil and contractions only use the radius $10R+2$ about $y$. Even products are local in that window in spin order. Across the seam translate the lifted spin expression by ordinary rotation. Its parity restrictions give exactly the twisted field factors there by T2 §1, since each factor uses the lifted phase and $4\mid n$. Demodulation permits a four-site period. The contracted coefficients are scalar and independent of total parity.

## 3. Positivity and exact locality

For each density take
$$
 Q_n(J)=\tfrac12 J_{0,n}^2+\sum_{m=1}^{n/2-1}J_{-m,n}J_{m,n}
                      +\tfrac12 J_{n/2,n}^2,\qquad
 K_n=D_n+n\sum_J Q_n(J).
$$
In particular $K_n\ge D_n\ge0$. Discrete orthogonality gives the exact identity
$$
 Q_n(J)=\frac1{2n}\sum_y j_y^2+
             \frac12\sum_{m=1}^{n/2-1}[J_{-m,n},J_{m,n}].              \tag{3}
$$
Expand the second term in sites. Disjoint windows commute, so each nonzero pair lies in an interval of at most $4(10R+2)+1$ sites. Pair adjoint terms to make them self-adjoint. Each real field has norm $O(\sqrt n)$ and a differentiated field has norm $O(n^{3/2})$. The same product bounds hold for Wick subtractions by bounding each contraction. Thus $\|j_y\|,\|J_{m,n}\|=O(n^3)$ and even the sum of local term norms in $K_n$ is $O(n^8)$, by the triangle inequality before removing zero commutators.

## 4. No hidden creators on low words

Use the NS ordered-word map $T_n$ into the spin ring, zero outside the stable box $|r|<n/8$ on both branches. Choose its phase by the NS sea. For estimates only, replace $F$ by its hard truncation to $|r|<n/10$, and recompute the NS contractions. Use a tilde for these auxiliary NS modes. By (2) every difference of individual fields, with or without a derivative, satisfies the preceding norm bound times $n^{-160}$. This follows by the one-particle norm, and applies to contractions by expanding one difference at a time. Thus uniformly in $m$
$$
 \|J_{m,n}-\widetilde J_{m,n}\|_{\rm NS}\le C n^{-157},
 \qquad \|Q_n(J)-\widetilde Q_n(J)\|_{\rm NS}\le C n^{-153}.            \tag{4}
$$
There is no locality assertion for the auxiliary operators.

In the truncated fields only the chosen branch occurs. Every surviving product has $|\sum r_i|<4n/10<n/2$. Fourier selection modulo $n$ therefore enforces **ordinary equality** in (1) and the Nyquist term vanishes. Normal ordering is exact because the subtraction used the same truncated sea contractions. The polynomial coefficient has each $r$ replaced by $d_n(r)$, with the appropriate reversed adjoint expression when symmetrised. The remaining factors are $\prod F(\theta r_i)$.

On inputs of grade $\le E$ and $m\ge0$ the truncated mode vanishes for $m>E$. For $m\le E$ its output has grade at most $E$, and applying the opposite mode afterwards again stays at grade at most $E$. In either step all occupied flip indices used or created are bounded by $E$. For fixed $E$ the truncation is consequently immaterial for these contributing terms at large $n$. Equations (1)–(2) and the stencil error give $O_E(n^{-4})$ errors for the modes and products in these finite boxes. For any fixed signed $m$ the same comparison on fixed words holds with a larger box. In particular
$$
 \|K_nT_n\xi-T_n D\xi\|=O_\xi(n^{-2})\qquad
       (\xi\in\mathcal P\text{ of finite grade}).                      \tag{5}
$$
Indeed the limiting penalty terms kill $\xi$, and (4) and $n\,O_E(n^{-4})$ are smaller than the hopping error. The rate in (5) uses the fourth-order derivative stencil. A single central difference would still give a vanishing error.

## 5. Periodic exclusion and heat

For the selected number current its zero mode is exactly the weighted count with weights $F(\theta r)^2$ minus the NS count. The sum of the weights on a whole period agrees on the two grids for $20R<n$ by trigonometric degree. The NS filled count is half that sum up to $O(n^{-319})$, since the weights are even and the remote edge lies in the tail. On the periodic grid the filled count differs from this by $+1/2$ or $-1/2$ up to the same error. Indeed $r=0$ has weight one and the opposite endpoint has weight zero. Fill the positive Fermi point and leave the negative one empty as in T2. On any fixed set of low flips, the changes are integers up to $o(1)$ by (2). This half-integer test excludes every fixed periodic word. The normal-ordering constants of other fields on the periodic block need no estimate here.

Embed the spin stages by the T2 ordered labels $I_n$ into the direct sum of the even NS and odd periodic label spaces. On either grid a flip costs at least $2|r|/\pi$ in $D_n$ using the nearest edge, and the periodic sea shift is nonnegative. There are finitely many zero modes. Hence bounded-energy eigenvectors of $K_n$ have norm-precompact label images by truncating the free grade. On any such sequence $\xi_n$, positivity gives $\|J_{m,n}\xi_n\|=O(n^{-1/2})$ for each fixed imposed mode $m\ge0$. The diagonal number test kills the periodic part of any limit, word by word. On NS test against a fixed finite vector and move the mode onto it. The adjoint estimate of §4 shows that the limit is killed grade by grade by all the nonnegative modes. It thus belongs to $\mathcal P$.

Equation (5) gives the upper eigenvalue bounds by min–max. For the converse take a converging subsequence of any fixed initial set of orthonormal bounded-energy eigenvectors and their eigenvalues. Testing against (5) identifies their limits as orthonormal eigenvectors of $D|_{\mathcal P}$ at those energies. No extra eigenvalues can occur. This proves convergence with multiplicities and trace-norm convergence of the spectral projections below each cutoff off the limiting spectrum. If $\mathcal P$ is finite-dimensional the next eigenvalue must diverge by the same compactness argument.

Finally $\operatorname{Tr}(e^{-tK_n})\le\operatorname{Tr}(e^{-tD_n})$ by eigenvalue comparison. The latter is bounded uniformly for every $t>0$ by the two free products, with factors $1+e^{-2t|r|/\pi}$ for each grid, edge and flavour. Above energy $M$ use the same estimate at $t/2$ times $e^{-tM/2}$. Consequently
$$
 \left\| I_ne^{-tK_n}I_n^*-P e^{-tD}P\right\|_1\ \longrightarrow\ 0
 \qquad(t>0),                                                        \tag{6}
$$
with the right side extended by zero on the periodic labels. The unique grade-zero vector is $\Omega$, so the finite ground state is eventually unique, its energy tends to zero, and (6) also holds after subtraction of that energy.

**Scope.** This result selects a kernel, with no assertion that its fields generate a particular CFT. The spin interaction is translation invariant by four sites, and the logarithmic range refers to site support. There is no uniform bound on the unscaled coupling strengths. A fixed filter on an entire branch would not prove §4 for a quartic field.

## 6. A failed filter and finite checks

For four distinct real colours take the ordered quartic without derivatives. In a whole-branch cutoff all four modes $r=-n/4+1/2$ create from the sea. Their sum $-n+2$ contributes to the **positive** discrete mode $2$. Even the broad T2 binomial branch filter has parameter $(1+\cos(\theta r))/2>1/2$ there, so all four factors together have coefficient greater than $1/16$ in modulus. The colours are distinct and Wick contractions do not remove this word. A positive-mode estimate by analogy with the bilinear case would therefore fail. The [finite checks](../tests/test_wick_penalty.py) exercise this collision, the two periodic zero-mode choices, the derivative support and the Nyquist term in (3). Small test degrees serve only to check finite identities.

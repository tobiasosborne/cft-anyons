# Do the charged-window and half-gap proofs establish their stated implications?

Independent cross-model review of PR164 and PR165. The proofs concern arbitrary nontrivial unitary fusion categories. The finite-size and limit arguments establish conditional results about supplied transfers. The hypotheses that would produce a passing local rule from the category remain open.

## Files and hashes

| File under review | SHA-256 |
| --- | --- |
| [Guide](../../../reconstruction/charged-windows/README.md) | `89d1cd40949d403eede0af572bcca31e30333f439e726dc230a5043aef23d247` |
| [PR164](../../../reconstruction/charged-windows/light.md) | `0e103d5ea1a460b3e7e22d441418d58e468025ecf54d831d443d68dcc7880ef7` |
| [PR165](../../../reconstruction/charged-windows/gap.md) | `360096b9662c43409bcafef4b44b5eaf75185706930e9e9ed321f4d4e6ecaf82` |

The initial PR165 hash was `3aa1609b9857f9166ec03960f00be2793fb36d56568e409bcf24c91060a247ae`. I checked the initial copy and compared it with this edition. The entire change is a thin space `\,` in the display for G5.1(b).

| Local input or context read | SHA-256 |
| --- | --- |
| `AGENTS.md` | `1b5fd630adde2c0169d3f32a5930c802e35ebc0392d35b1a42c641481ef4a539` |
| `README.md` | `8225643551e7bd7c306fbe6e0fa99e565d7f300ff29ac0ba5506a4b2f9b90dbe` |
| `notes/overview.md` | `657d753249a040ecdea176bb09eb7eb5ed9e2ee320f2ff9966410641cbdd3361` |
| `notes/formalisation.md` | `4d965dd700b241b0216ac3e10c78d9b559b3a1db83ef72b3478ae52bc7c0cbbe` |
| `PLAN.md` | `6d6ba95222e8d81445831c3d47816f676dc843208bab71570957b46f7db1186b` |
| `research/README.md` | `9fa816496a142594d666fa361531fa6a12386983da24b039864e52a16f09ebe9` |
| `research/reconstruction/README.md` | `4554ce7ba5b55cb0a94c76740e84319d444a465f664faa21679c929cbb7d12a1` |
| `research/annulus-lattice.md` | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| `research/turned-ring.md` | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| `research/present-dimensions.md` | `6c979b0ee5f415874e157dd32305424fb6f16962207bfade9b98df91e74a325b` |
| `research/turned-strip.md` | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| `research/reconstruction/vacuum-return/closed.md` | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` |
| `research/reconstruction/vacuum-return/doubling.md` | `85eb44c481a3b087133e91b4ee5a3ccfb9bdcc7aea6845259bd66a4ba20d103f` |
| `research/reconstruction/vacuum-return/limits.md` | `95b85ee36475db675dd989b71c480b81922c9b7f443e1e61bbeb53506221d6cd` |
| `research/reconstruction/casimir-floor/proof.md` | `839ad80de0713445c2b395222d8d54a163ea91f15e37eac46c3f4c6569405b63` |

## Verdicts

| Output | Verdict | Exact scope |
| --- | --- | --- |
| L0 | Accepted as stated | Cross-orbit convexity, bounds on the finite-horizon subtraction, and the stated heat estimates for all-even turned data. |
| L1 | Accepted as stated | Positive $N$, including repeated nodes and zero padded coefficients. The $28^N$ bound requires $\mu\le4N$. |
| T1 | Accepted as stated | One bad $q$-window forces the linear lower bound at multiples of $q$ through $H/2$, with the displayed constants. |
| L2 | Accepted with a named repair, R1 | Common subsequence, analytic aspect slices and uniqueness at asymptotically equal circumferences. Uniqueness concerns the multiset in each puncture, with ties counted. |
| T1.1 | Accepted as stated, using repaired L2 | For one record with infinite-horizon heat, either light in every sufficiently late $q$-window for every even $q$, or linearly confined at all sufficiently late even sizes. |
| T2 | Accepted as stated | Compact continuous family with one member per witness horizon for all requested charges. Includes the quantitative conclusion when no member qualifies. |
| L3 | Accepted with a named repair, R2 | Exact skew turns of one local checkerboard rule, with a specific marked basis change and a matrix depending only on its residue modulo the order of the twist. |
| T3 | Accepted as stated, using repaired L2 and L3 | A nonconfined nontrivial-twist charge forces the CF3 floor at every even size for a local rule with infinite-horizon heat. Existence of a nontrivial-twist label is categorical. |
| T4 | Accepted as stated | For closed data, confinement of every nontrivial-twist charge gives the claimed turn-invariant limit vectors, vanishing trace-ratio logarithm and failure of the joint test on each doubling orbit. |
| T4.1 | Accepted as stated, using the repairs to its inputs | A uniformly heat-bounded compact family with the stated moving unit-ratio witnesses gives a member with a light nontrivial-twist charge. The floor additionally requires local data. |
| T5 | Accepted as stated, using repaired L2 and L3 | Connected family with common heat and neutral gap. Local constancy on the confined locus and the claimed light-charge implication when two vacuum vectors occur there. The floor additionally requires local data. |
| G1 | Accepted with a named repair, R3 | Exact folded map for the self-turned positive checkerboard, using the stated transfer wherever defined and one common rule for both arcs. |
| G2 | Accepted with a named repair, R3 | Exact two-space bound. The spectral upper bound is accepted for $n,2a,2b\in\mathcal N$, which covers every application. |
| G3 | Accepted with a named repair, R4 | Finite-size estimates (i)–(iii) with the displayed constants, including the balanced cut, and with strictly shorter arcs when $j>0$. |
| G4 | Accepted with a named repair, R5 | On a subsequence under (H1) and (H2), a connected separable $C^*$-Frobenius algebra of ground matrix elements and the two-sided bounded representatives in (3). |
| G5 | Accepted as stated, using repaired G4 | Preservation of vacuum-like vectors, with the commutator and multiplication relation on them and the stated uniformity on bounded right insertions. |
| G5.1 | Accepted as stated | Exact seam identities with the positive braiding in (c), for arbitrary indicated charges and words. |
| G6 | Accepted with a named repair, R6 | (i)–(iii) for $\zeta$. The general-$\eta$ extension as printed is not accepted. The conclusion holds with the extra range hypothesis in R6. The original inputs suffice for its projected form. |
| G7 | Accepted with a named repair, R7 | Commutativity, trivial twist and the necessary local-module condition for accessible charges. The ground algebra is kept fixed when the module is extracted along a further subsequence. |
| G8 | Accepted as stated, using the named repairs to its inputs | Uniform simple joint ground and positive scaled gap under (H1), (H2) and (H3) with the strict margin. Uniform over $u,F$ and local space dimension. |
| G9 | Accepted as stated, using repaired inputs to G8 | One supplied rule passes on every doubling orbit. The compact version takes one $u$, everywhere nonzero continuous transfers and one full-window witness per arbitrarily large horizon from a common $n_0$. |

## Imported inputs checked

| Input | Check at source |
| --- | --- |
| A1 §§1–3, (T), (P), items 1–4 | Bending uses the stated standard cups, is unitary for the categorical trace and composes on words. $U=L_{uu}^{-1}$, $U^n f=f\theta_w$. Covariance includes central morphisms. [A1](../../../annulus-lattice.md#2-results) |
| A2 items 1–3 | Disjoint neutral arc algebras commute, one cell rotation is covariant and its finite Fourier eigenvalues have the stated twist shift. The charged insertion identities needed here require G5.1. [A2](../../../annulus-lattice.md#2-results) |
| A52.1 §1, ⟨1⟩1–4 | Quarter turn for general labelled coupons, cut invariance, the side-return formula with $(e_c^w)^*$, and spanning by the tube traces. [A52.1](../../../turned-ring.md#1-changing-the-direction-of-the-trace) |
| A78.1 §1, ⟨1⟩1–3 | Coordinate unit vectors from tube closures and the rightward-turn matrix from inverse double crossings. The dimension bounds and first row follow. [A78.1](../../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) |
| A24.1 §1, ⟨1⟩1–2 | Bend convention and explicit inverse. Its $R_X$ denotes the cup on $X\bar X$, whereas A1 uses $\bar R_X$ on that word. The two cups agree on the symmetric self-dual strand used at the bond, after identifying $u=\bar u$. [A24.1](../../../turned-strip.md#1-the-cut) |
| VR0 §1, (i)–(iv) | Weighted trace identity, unit spectral top, doubling subadditivity and checkerboard turn for a positive self-turned local rule with nonzero transfers. $Z$ is the ordinary trace on multiplicity spaces. The inner products and block traces in G1–G5 are categorical traces on words. [VR0](../../../reconstruction/vacuum-return/closed.md#1-families-of-transfers) |
| VR3 §1, (i), (2) | $\gamma_s\ge0$, $1+\varepsilon_{2s}=e^{\gamma_s}q_s(2s)$, and $q_s(2s)\ge1$ by VR0(ii). These imply the finite-horizon bound on $\gamma_s$. [VR3](../../../reconstruction/vacuum-return/doubling.md#1-the-inequality) |
| VR5 §2, (a)–(d), with VR4 §1 | One doubling orbit with heat. (d) concerns every member of its spectral limit set and every offset. (c) gives the strict uniform ratio in (b) via the bound on $Q_n(2^jn)-1$. [VR5](../../../reconstruction/vacuum-return/limits.md#2-the-joint-test) |
| CF0(i) §2 and CF3 §5 | For one orbit with all-orbit heat the bulk value is finite and $0\le\kappa_n\le K$. A crossing of the CF3 threshold implies decay along that orbit. The transfer to all even sizes in T3 uses L0. [CF0](../../../reconstruction/casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area) · [CF3](../../../reconstruction/casimir-floor/proof.md#5-cf3-the-floor) |
| CF1 §3 and Lemma R §6 | CF1 requires two dyadic axes, finitely many unit-side exponents on each slice and locally finite joint-side lists with weights from a finite set in $[1,\infty)$. T3 verifies each after separately rescaling the two axes. Lemma R is the dyadic extraction into heat-trace lists and identifies them with VR4 records for one fixed orbit. L2 proves the extra comparison across rounded sizes. [CF1](../../../reconstruction/casimir-floor/proof.md#3-cf1-rigidity-of-two-sided-exponential-sums) · [Lemma R](../../../reconstruction/casimir-floor/proof.md#6-cf4-the-closed-limits-in-the-two-cases) |
| Ng–Schauenburg, arXiv:0806.2493v3 | §1.4 and (5.1) give the linear canonical centre representation with the normalised $S$ and ribbon $T$. Page 24 identifies the Frobenius–Schur exponent with the order of the centre ribbon structure. Theorem 6.7 and its proof, p. 29, give identity action of $\Gamma(N)$. [§1.4](https://arxiv.org/pdf/0806.2493v3#page=8) · [p. 24](https://arxiv.org/pdf/0806.2493v3#page=24) · [p. 29](https://arxiv.org/pdf/0806.2493v3#page=29) |
| Davydov–Müger–Nikshych–Ostrik, arXiv:1009.2117v2 | Def. 2.5 gives bimodule splitting, Def. 3.1 p. 7 gives étale and connected, pp. 9–10 give the fusion category of modules for connected étale $A$ and dominance of $X\otimes A$, Def. 3.12 and (19) p. 11 give the monodromy test for right modules, and Cor. 3.32 p. 15 gives the local module dimension in the nondegenerate case. [Def. 3.1](https://arxiv.org/pdf/1009.2117v2#page=7) · [pp. 9–10](https://arxiv.org/pdf/1009.2117v2#page=10) · [Def. 3.12](https://arxiv.org/pdf/1009.2117v2#page=11) · [Cor. 3.32](https://arxiv.org/pdf/1009.2117v2#page=15) |

## Numbered checks for PR164

| Step | Check |
| --- | --- |
| L0 ⟨1⟩1 | $J(n,k)/\mathcal D=Z_1(k,n)$ is a positive exponential sum in $n$. Convexity of its logarithm and the power inequality survive $k$-th roots as $k$ tends to infinity through even sizes. |
| L0 ⟨1⟩2 | The segment from $m$ to $jm$ gives the bound at every intervening even $n$, regardless of doubling orbit. |
| L0 ⟨1⟩3 | For finite $H$, the last $s=2^in\le H$ has $H<2s\le2H$, and monotonicity below and above $H$ makes the finite telescope an upper bound. Only $\varepsilon_{2s}$ for $s\le H$ enters. For $H=\infty$, the orbit bulk value from CF0 agrees with the full monotone limit. |
| L0 ⟨1⟩4 | Subtracting $fn$ preserves convexity. A positive secant slope would contradict $\chi(H)=0$ with nonnegativity, or the limit zero on the infinite range. |
| L0 ⟨1⟩5 | The exponent is $\kappa_m n/m-\kappa_n m/n$ and $q_m(n)\le q_m(2m)$. The heat index $2m$ is admissible. |
| L0 ⟨1⟩6 | The largest even $m\le t/2$ gives $t/m\le5/2$, with equality at $t=10$. |
| L0 ⟨1⟩7 | The three conclusions have the stated ranges. |
| L1 ⟨1⟩1 | Truncated inverse of $P$ cancels through degree $\mu$, and the binomial sum bounds the coefficient norm. Repeated $z_j$ cause no division by differences. |
| L1 ⟨1⟩2 | Evaluation at $z_j$ gives the estimate. $N!\ge(N/e)^N$ gives $(10e)^N<28^N$. Padding with unit roots and zero coefficients is valid. |
| T1 ⟨1⟩1 | The estimate uses heat and $\kappa_t$ only at the fixed turned scale through L0. The sample values of the area-normalised trace need exact turn but no heat at their circumferences in this step. |
| T1 ⟨1⟩1 / ⟨2⟩1 | The area scalar is symmetric, and the coefficients after factoring out the turned $\kappa_t$ have the A78.1 bounds. |
| T1 ⟨1⟩1 / ⟨2⟩2 | Splitting at $e>X$ leaves the $e^{-e}$ sum bounded by $d_p B_0$, including at $z=1$. |
| T1 ⟨1⟩1 / ⟨2⟩3 | $\sigma/(2M)\le\delta\le\sigma/M$. The first sample is $\le2\sigma$ and the last is $\ge2\sigma-M\delta\ge\sigma$, also for $\mu=0$. Each lies in $q\mathbb Z$. Minimality gives $\mu\le4M$. Roots $e^{\delta e/t}\ge1$ have the correct sign for backward samples. |
| T1 ⟨1⟩1 / ⟨2⟩4 | Reinsert the turned area factor at $s'\le4\sigma$. The tail and the small sum give $4d_* B_0\,28^M e^X$ times $e^{-Xz}$ before this reinsertion. A zero trace is permitted in the logarithmic inequality. |
| T1 ⟨1⟩2 | Positive eigenvalue monomials at fixed circumference square at doubled time. The same $f$ is used, including for finite $H$. |
| T1 ⟨1⟩3 | $bt\ge4$ gives $m\le3bt/2\le t/2$, and $m\ge bt$. The exponent is at most $(3/2+1)\sqrt{K_*X}$. |
| T1 ⟨1⟩4 | $t_0$ is a multiple of four with $t_0/2\ge4$. The initial window lies through $2n\le H$, $2Ks/t_0\le8Kz_*$, and $L_0/(4z_0)$ absorbs $X_0z_0+8Kz_*+K+\log(\mathcal D(1+E))$. |
| T1 ⟨1⟩5 | The schedule identity is $m_jt_j=X_jz_j$. The loss $(4K+\Gamma_j/z_j)/X_j$ multiplies $m_j$ before the time is doubled. |
| T1 ⟨1⟩5 / ⟨2⟩1 | Squaring the rounded time gives the factor at most 4. The exponent in the count grows by $5\sqrt{K_*X_0}\eta i=i/8$, and the ceiling costs at most 2. The bound $1+\eta i\le2^{i/2}$ gives $z_i\ge z_0/2$. |
| T1 ⟨1⟩5 / ⟨2⟩2 | $X_i\ge10^6K_*^3$, $b_it_i\ge t_0/(2\sqrt{X_0})\ge4$, $2^in\ge qN_*e^{i/8}$, and $8\le t_i\le\sigma_i\le H/2$. Later windows sampled in an induction transition are within $H$. |
| T1 ⟨1⟩5 / ⟨2⟩3 | The first series is bounded by $328/\sqrt{2\cdot10^6}<1/4$. The second uses $\Gamma_i/X_i\le C_*e^{i/8}$. The geometric sum and its first moment give a factor below 12. For instance $2^{-1/2}e^{1/8}\le8/(7\sqrt2)<0.81$, and $2/(1-0.81)+(0.81/20)/(1-0.81)^2<12$. The sharper $0.802$ and $11.2$ bounds in the text also hold. $z_*\ge48C_*$ pays the second quarter. |
| T1 ⟨1⟩5 / ⟨2⟩4 | Use only the bounds for $m_i$ through $j$ in the loss estimate. Each loss is nonnegative and their partial sum is $\le1/2$, so the product bound gives positivity and the two-sided induction. $\vartheta$ is nondecreasing. |
| T1 ⟨1⟩6 | A single top charged level lower-bounds its trace since $\kappa_s\ge0$. The result is $X_0z_0^2s/(2n)$, uniform in $p,q,n$ and the data, with $q$ entering the starting size only. |
| L2 ⟨1⟩1 | Rounding into $[bn/2,bn]$ is possible and the real time $m$ needs only monotonicity. |
| L2 ⟨1⟩2 | Uniform finite counts and exponential tails at smaller aspect give diagonal extraction over the countable $\Sigma$ and convergence of area traces. At any fixed pair of scales the bounded area factor preserves the tail estimate. |
| L2 ⟨1⟩3 | Turning puts the varying $\sigma$ into the exponent at fixed $\rho$. Heat at every positive aspect gives locally uniform convergence on the right half-plane. |
| L2 ⟨1⟩4 | Extraction at the new sizes and turning give the same shifted puncture Laplace sums at an unbounded set. The unit lowest exponent fixes the shift. R1 specifies the meaning of equality of labelled levels. |
| L2 ⟨1⟩5 | The conclusions follow with puncturewise ordering in (iii). |
| T1.1 ⟨1⟩1 | Round a hypothetical light even subsequence down to $q\mathbb Z$ with vanishing relative error. R1 transports the lowest level in the same puncture, contradicting T1. |
| T1.1 ⟨1⟩2 | Divergence at all even sizes supplies one bad $q=2$ window and hence eventual linear confinement. The $q=2$ light windows exclude it. |
| T2 ⟨1⟩1 | The real window $n=H/4$ supplies one size per charge with the same member, within the required witness range. |
| T2 ⟨1⟩2 | The witness controls heat through $2H$. $n\le\omega H/h$ and $s_p\ge\omega H$ give $c_1s_p/n\ge c_1h\ge2L$, and $s_p\le H/2$. |
| T2 ⟨1⟩3 | Extended-real continuity at a zero charged norm follows from strictly positive $\lambda_s$. For each real $n$ the minimum is over a nonempty finite fixed set of indices. An arbitrary intersection over real $n$ is closed. |
| T2 ⟨1⟩4 | The same $x_H$ is in $G_r$ for each fixed $r$ once $H$ is sufficiently large, by the simultaneous charge hypothesis. Compactness needs no sequentiality of $\mathcal X$. |
| T2 ⟨1⟩5 | An empty $G_r$ produces one bad charge and one bad window under the witness heat. T1 gives $\ell_p(s)/s\ge c_1/r$ throughout $[r,H/2]\cap q\mathbb Z$. |
| T2 ⟨1⟩6 | Both directions and the quantitative statement hold. Adding closed conditions requires them in (b) as stated below the proof. |
| L3 ⟨1⟩1 | The generators act by the signed turn and full seam winding. The winding must be taken on the marked time cycle. R2 makes that reading explicit. |
| L3 ⟨1⟩2 | Basis changes define an opposite-order action when bases are columns acted on from the right. |
| L3 ⟨1⟩2 / ⟨2⟩1 | The coordinate tube vectors span, so different generator words for the same marked basis give the same matrix. |
| L3 ⟨1⟩2 / ⟨2⟩2 | Normalisation and ribbon sign match the canonical linear representation up to generator inversions. Simultaneous inversion is conjugation by $\operatorname{diag}(1,-1)$. |
| L3 ⟨1⟩2 / ⟨2⟩3 | A single reversed sign reduces to reversing $S$ by simultaneous inversion. Charge conjugation $S^2$ is central of square one, and the relation gives $S^{-2}=1$ in that case. The relation works in opposite order by conjugating the product. |
| L3 ⟨1⟩2 / ⟨2⟩4 | Theorem 6.7 applies to the centre, and the possible changes of action preserve the principal congruence kernel. |
| L3 ⟨1⟩3 | Determinant $ak-bl=1$ and the rightward time turn give the same drift sign convention on each side, hence $-km$. Cell shifts preserve the two layers, and cyclicity removes the two $A^{1/2}$ factors. R2 specifies the matrix direction. |
| T3 ⟨1⟩1 | The two elementary unipotents generate $SL_2(\mathbb Z)$. If the twist were everywhere trivial, $C$ would be identity, contrary to its unit row. |
| T3 ⟨1⟩2 | Apply CF3 on the orbit through the crossing. The decrease of $\chi$ gives $\kappa_s\le2\kappa_{2^in}$ between adjacent orbit sizes. |
| T3 ⟨1⟩3 | The prescribed $q_*$ is even and T1.1 supplies the bounded level on an unbounded sequence of its multiples. |
| T3 ⟨1⟩4 | L2 applies at all positive rational scales, and every limiting $\kappa$ vanishes by the previous step. |
| T3 ⟨1⟩4 / ⟨2⟩1 | For $\rho\le\sigma$ the joint sum at $\rho$ has aspect at least 1, hence is bounded by $\mathcal DB_0$. Sending rational $\rho$ to zero bounds the unit count. |
| T3 ⟨1⟩4 / ⟨2⟩2 | The rescaled $X=\rho_0 e/\sigma'$, $Y=\sigma_0 e/\rho'$ fit CF1 on both dyadic axes. The recovered squared scale and the factors $\sigma_0\rho_0$ are correct. |
| T3 ⟨1⟩4 / ⟨2⟩3 | Either base slice determines the common list after dividing out its squared scale, so varying bases changes nothing. $q_s(2s)\le1+E$ and $\sigma\downarrow0$ bound the common length, hence joint weight and count. |
| T3 ⟨1⟩5 | The lists retain multiplicities. Choose a joint basis in each cluster at each size before varying $a,k$. Representatives are well defined modulo the stated modulus because all relevant circumferences are multiples of it. |
| T3 ⟨1⟩5 / ⟨2⟩1 | $Nk_\iota$ is integral and its residue modulo $N$ is nonzero for the chosen twist. |
| T3 ⟨1⟩5 / ⟨2⟩2 | At turned scale $bc$ the level has factor $(bc)^2$ and the aspect is $1/(b^2c)$. Both rotations have the stated phases, and the heat tail still applies to insertions of a commuting unitary. Finite lists are extracted for finitely many $r$ and countably many $c$, independently of $a,k$. |
| T3 ⟨1⟩5 / ⟨2⟩3 | For each $r$ the list array is constant on one infinite set of $c$, chosen before $a,k$. The same array works for all $a,k$ by comparison of the distinct real exponents. |
| T3 ⟨1⟩6 | A pair of left residues rules out only one of the disjoint intervals $[r,2r+1)$, even for composite $N$. At most $V^2$ pairs can rule out at most $V^2$ choices. |
| T3 ⟨1⟩7 | The residue occurrence follows by comparing characters with the same turned lists for every $a_0$. |
| T3 ⟨1⟩7 / ⟨2⟩1 | $a_0$ is a unit modulo $M^2$ and $ak=a_0k_0(1-M^2t^2)$. The increment of $l$ is divisible by $N$, as are the increments of $a,k$. |
| T3 ⟨1⟩7 / ⟨2⟩2 | The signs of the Fourier characters are both positive in $t'$, since the right side already uses $-k$. |
| T3 ⟨1⟩7 / ⟨2⟩3 | At the good $r$ all terms at the chosen character have the same phase modulo $NM^2$. Multiplicity only increases the magnitude. |
| T3 ⟨1⟩7 / ⟨2⟩4 | A nonzero coefficient forces a $K'$ with $k_0K'=a_0\bar K\bmod M$. Inverting $k_0$ gives the square of $a_0$. |
| T3 ⟨1⟩8 | The $V+1$ residues must collide among at most $V$ slots. Choose $\ell^v\parallel N$ with $\ell^v\nmid\bar K$. The three valuations are at most $v+\log_2V,\log_2(2+2NV),v-1$, whose sum is strictly below $r_0v$. This contradicts collision modulo $N^r$. |
| T4 ⟨1⟩1 | Divergence of the charged bottom excludes finite levels with nontrivial twist, and turn preserves the span of the remaining limit vectors. |
| T4 ⟨1⟩2 | Triviality of the shear on this invariant span implies triviality of the quarter turn by normal generation. The modular relations come from the categorical diagram action and do not require a local rule for these closed traces. |
| T4 ⟨1⟩3 | Successive large-$\rho$ limits lie in the same finite-dimensional span and recover every multiplicity vector. The first row gives its weighted count. |
| T4 ⟨1⟩4 | Unit area traces have nonzero limits, so the ratio tends to one along each extracted subsequence, hence along all even sizes. On any orbit take $\Sigma=2^{\mathbb Z}$. Lemma R identifies the corresponding record in VR4 and its ground weight is $\ge\mathcal D$, violating VR5(d). |
| T4.1 ⟨1⟩1 | Finiteness of labels gives simultaneous divergence on the window if the claim fails. The rational interval suffices for the analytic identity theorem at each fixed $\rho$. The witnesses retain $\lvert\alpha\rvert\ge\alpha_0$ at $n,Kn$, contradicting the symmetric limit. |
| T4.1 ⟨1⟩2 | With $H=2n$, $[\omega H,H/2]=[n/2,n]$. Uniform heat supplies the required horizon and the singleton witness gives a nonconfined charge. |
| T5 ⟨1⟩1 | Strict extended-real inequalities at the finitely many sampled sizes give a single neighbourhood and a uniform linear bound by T1. |
| T5 ⟨1⟩2 | A violating sequence gives an L2 limit with all nontrivial twists absent. Every finite level has a unit constituent by T4. The simple unit bottom and common gap exclude threshold crossings and a change of count under $n\mapsto n+2$, using R1. |
| T5 ⟨1⟩3 | At a fixed sufficiently late $n$, ordered eigenvalues in a puncture give continuous extended levels, and the open interval around the threshold is avoided. |
| T5 ⟨1⟩4 | A locally constant vector on a connected family is constant if the confined locus is the whole family. A point outside that locus has a light nontrivial-twist charge by T1.1. |

## Numbered checks for PR165

| Step | Check |
| --- | --- |
| G1 ⟨1⟩1 | $S(F)=g^*g$ with $g=F^{1/2}$. A24.1's inverse specifies the half coupons and their reflected adjoints as in R3. |
| G1 ⟨1⟩2 | Rotation by $\pi$ is the pivotal transpose with reversed word. It preserves positivity and fixes both $F$ and $F^{1/2}$. Bending reverses the internal half layers, and the palindrome of whole layers gives the same time-reflected word. |
| G1 ⟨1⟩3 | The crossing legs at the two cuts nest in opposite orders after $m$ steps. Only the cut at the puncture crosses the return bundle. Naturality at the cup puts $e^w_{\bar c}$ on the source side with the indicated direction. |
| G2 ⟨1⟩1 | The polar factorisation uses a partial isometry $F(w)V_b\to V_a$. The PSD matrix is $R^*R$ on the direct sum of those two objects. |
| G2 ⟨1⟩2 | The diagonal maps are on $\operatorname{End}(V_a)$ and $\operatorname{End}(F(w)V_b)$. Bending the $\bar w$ input of the second diagonal gives $K_b^{(w)*}$ at its top and $K_b^{(w)}$ at its bottom. R3 gives the cup calculation. |
| G2 ⟨1⟩3 | The categorical trace of a product of positive elements is nonnegative. The diagonal traces have the correct source words. Cyclicity gives the conjugate off-diagonal terms and $\lVert\lvert X\rvert\rVert_2=\lVert X\rVert_2$. VR0(ii) controls the reducible charged diagonal sector on admissible sizes. |
| G3 ⟨1⟩1 | The balanced case gives equality directly. For $j>0$ the secant estimate gives $8K/n^2$, hence $16K\alpha/n$ before taking the half exponent. Both $2a,2b$ are in the L0 horizon. |
| G3 ⟨1⟩2 | The choice of $t$ makes the common prefactor $(\lambda_{2a}\lambda_{2b})^{m/2}/\lambda_n^m$. |
| G3 ⟨1⟩3 | Only the neutral diagonal at $2a=n+2j$ uses the spectral gap. G2 at a balanced cut makes $\lvert h\rvert$ a top vector. Norm one and positivity fix the phase. |
| G3 ⟨1⟩4 | The excitation deficit is bounded by $(2\eta+16K\alpha)/(1-e^{-\Delta/2})$. Passing to squared distance costs at most 2, which gives the advertised $32$. |
| G3 ⟨1⟩5 | $u_\Omega^*v:F(w)V_b\to V_b$ acts on the right. $u_\Omega u_\Omega^*$ supports $\lvert\Omega^*\rvert$, and both comparisons use the same $h_a$. |
| G3 ⟨1⟩6 | The proof needs a nonzero overlap with the ground density for this low excited state. |
| G3 ⟨1⟩6 / ⟨2⟩1 | The derivative of the scalar inequality is $2\varepsilon$ at zero. |
| G3 ⟨1⟩6 / ⟨2⟩2 | Take $n$ large enough for $m=\lfloor\tau n\rfloor\ge1$. Use $m/n\le\tau$, $m/(2a)\ge(\tau-1/n)/(1+2\alpha)$ and $m/n\le1$ in the imbalance factor. The uniform lower bound $\phi/2$ follows. |
| G3 ⟨1⟩6 / ⟨2⟩3 | The same $u_\Omega^*v$ gives the real trace $\operatorname{Tr}\lvert Y^*\rvert\lvert\Omega^*\rvert$. The subtraction $\delta(\alpha,0)$ can be bounded by $c_0$. |
| G3 ⟨1⟩7 | $2b$ needs a spectral norm and the L0 estimate. The neutral gap enters at $2a$, including $n$ for the balanced cut used in the sequence argument. |
| G4 ⟨1⟩1 | G3 gives the polar representatives on the left. $J$ gives bounded right representatives and preserves the ground spaces. The source dual crossing in $J\hat T^n$ is obtained by naturality at $\mathrm{ev}_p$. The support statement uses the actual polar factor. |
| G4 ⟨1⟩2 | Expansion of the weighted defect uses (2) on both source and target. The two $h$'s occur on distinct spaces. The small norm is for the sandwiched defect only. |
| G4 ⟨1⟩3 | The two one-sided approximations give spectral tail estimates for $\log\Delta_h$ in opposite directions and the corner approximation. |
| G4 ⟨1⟩3 / ⟨2⟩1 | From $(1-\mathsf e)K^*hK(1-\mathsf e)=0$ follows $\mathsf eK=\mathsf eK\mathsf e$, with matching amplified projections. Compress the smoothing representatives. |
| G4 ⟨1⟩3 / ⟨2⟩2 | Positive and negative tails come from $wh$ and $hv$, respectively. The trace on $F(W)V$ accounts for $d_W$ in the negative-tail estimate. Spectral projections are contractions, so the fixed-set error is $o(1)$. |
| G4 ⟨1⟩3 / ⟨2⟩3 | On the support, writing $z=t+i/2$ when pulling out $h^{1/2}$ gives $g_\kappa(z-i/2)$. Gaussian damping and the fixed tail bound justify taking $s$ large then $\kappa$ small. The bound on $g$ is independent of $i$. |
| G4 ⟨1⟩4 | A Rayleigh-quotient defect tending to zero suffices by the positive separation of the next cluster. |
| G4 ⟨1⟩4 / ⟨2⟩1 | Both bounded representations of $Y$ are obtained using bounded multipliers before taking any defect. |
| G4 ⟨1⟩4 / ⟨2⟩2 | Insert $e^W_{\bar c}$ on $F(W)\bar c$ for the exact factorisation. The middle squared norm is the neutral trace $\operatorname{Tr}(h\,w_X h w_X^*)$. The last norm is the sandwiched $D$ with a fixed dimension factor. |
| G4 ⟨1⟩4 / ⟨2⟩3 | The transfer identity makes $Z$ bounded in vector norm. Pair with the smoothed vector, take a limsup at fixed tolerance, then send the tolerance to zero. No unweighted defect estimate enters. |
| G4 ⟨1⟩5 | Finite coefficient extraction gives a natural product. Boundedness and the two representations give associativity, independence of representatives and the involution. Use the actual polar factor of the unit $X'$ in (4), even if fixed-basis extensions are used elsewhere. |
| G4 ⟨1⟩6 | The unnormalised standard cup closes $JX\circ Y$ to the given categorical trace. The mixed pairing with $w_X$ gives strict positivity and the dimension-dependent lower bound. |
| G4 ⟨1⟩7 | The right multiplication argument works with adjoints of maps of Hom spaces and their changing source objects. See R5 for the typing. |
| G4 ⟨1⟩7 / ⟨2⟩1 | Associativity and reversal by $J$ give the adjoint with a cup on the final $p\bar p$. The positive comparing endomorphism acts by postcomposition. Polarisation is on the fixed source $W$. |
| G4 ⟨1⟩7 / ⟨2⟩2 | Apply the adjoint to $Y\circ X$. The last closed product is in the one-dimensional neutral ground and its coefficient is $b'(X,X)$. |
| G4 ⟨1⟩7 / ⟨2⟩3 | The bounds for the comparing endomorphism are uniform in $W$. Iterate on $W,Wp,\ldots,Wp^{\otimes k}$ to force $b'(X,X)=1$, using a nonzero initial space such as the unit. |
| G4 ⟨1⟩7 / ⟨2⟩4 | Polarise in each simple multiplicity space, assemble by naturality, then use antiunitarity of $J$ for $b=b'$. |
| G4 ⟨1⟩8 | The multiplication adjoints give the two Frobenius identities. The regular bimodule endomorphism $mm^*$ is determined by its value on the unit, which is scalar by connectedness. The positive scalar rescaling of $m^*$ is a bimodule splitting. |
| G4 ⟨1⟩9 | The commuting representatives come from bounded Gaussian functions of $L$ concentrated at the limiting modular eigenvalue zero in the specified vector. |
| G4 ⟨1⟩9 / ⟨2⟩1 | $J$ exchanges left and right $h$ in the mixed quadratic forms. Truncation puts both first exponential moments under a bound 1 in the limit. The $\sinh^2$ bound and then the large-$s$ tail force mass away from zero to vanish. |
| G4 ⟨1⟩9 / ⟨2⟩2 | Compress $v_X$ for $h^{it}$. Both functions $e^{-\lambda^2/2}$ and $e^{-\lambda^2/2-\lambda}$ are bounded and equal one at zero. Averaging conjugations gives the norm bound. |
| G4 ⟨1⟩9 / ⟨2⟩3 | Extend from the chosen basis and use the bounded representatives in the product. |
| G4 ⟨1⟩10 | The subsequential algebra and two-sided representation follow with the support and typing specified in R5. |
| G5 ⟨1⟩1 | The projection test characterises uniform $L^2$ approximation by bounded right multipliers along the sequence. |
| G5 ⟨1⟩1 / ⟨2⟩1 | The norm bound follows from $PP^*\le R^2$ on $V$. |
| G5 ⟨1⟩1 / ⟨2⟩2 | The positive spectral projection of the difference bounds its $h$-norm by $R^{-1}\|Y\|_2$. Douglas on the complementary compression gives $P$ with the correct source. Its reduced solution can be formed blockwise by the pseudoinverse of $\mathsf p'h$, so is a morphism in $\mathcal C$. |
| G5 ⟨1⟩1 / ⟨2⟩3 | If the limsup remains positive for $R_k\to\infty$, select increasing indices, put the chosen projection at those indices and zero elsewhere. The resulting projections violate the test. |
| G5 ⟨1⟩2 | The positive block bound follows by factoring the off-diagonal corner through a contraction between two square roots and applying Hilbert–Schmidt Cauchy–Schwarz. This transfers the projection test, and $q_Xh\approx hq_X$ controls the other action. |
| G5 ⟨1⟩3 | The expansion of $D'$ uses the charged part of (2) on the first diagonal term and the neutral part on the second. Its cross term uses $\hat T^n(q_Xh)$ with the indicated order of the vector entries. |
| G5 ⟨1⟩4 | The exact commutator has a sandwiched $D'^*$ in its pairing with $hg$. The other factor is uniformly bounded by contractivity on the doubled source charge. By (i) the defect itself is vacuum-like, so pairing against $hg$ suffices to test its norm. |
| G5 ⟨1⟩5 | Multiply $q_Xq_{X'}h\approx q_{X\circ X'}h$ by $P$ and then approximate any vacuum-like vector in norm. |
| G5 ⟨1⟩6 | A failure of uniformity would give one admissible sequence $P_i$ on which the norm proof fails. The argument applies to bounded coefficients in the finite ground spaces by linearity. |
| G5.1 ⟨1⟩1 | Bending the complement after recutting gives the dual word $\bar Z\bar V'$. |
| G5.1 ⟨1⟩1 / ⟨2⟩1 | The $V'$ cap is disjoint from the seam crossing, and the $Z$ cup and the $V'$ cup are nested in the required order. |
| G5.1 ⟨1⟩1 / ⟨2⟩2 | The charge $r$ crosses $\bar Z$ first. Interchange pulls $P$ past the separate crossing of $p$, leaving the same $P^{(s)}$ for any $p$. |
| G5.1 ⟨1⟩1 / ⟨2⟩3 | The other factor is $L_Z\Phi$ bent to the new cut. Tensoring by identity preserves the operator norm and the crossing is unitary. |
| G5.1 ⟨1⟩2 | The displaced left coupon is reached by transporting its incoming charge across $Z$. |
| G5.1 ⟨1⟩2 / ⟨2⟩1 | Naturality at $\mathrm{ev}_Z$ produces the inverse crossing of $\bar Z$. |
| G5.1 ⟨1⟩2 / ⟨2⟩2 | In $L_ZG$ that inverse cancels the $p$ crossing in $e^{p\otimes w}_{\bar Z}$. The $w$ crossing is left in $L_Zf$. |
| G5.1 ⟨1⟩2 / ⟨2⟩3 | $L_Z=U^{-s}$ gives the stated conjugation. |
| G5.1 ⟨1⟩3 | Naturality in the underlying morphism $q'$ gives the factors $q'$, $e^p_{V_I}$ and $e^p_{F(p')}$ in the exact displayed order. This is $c_{p,p'}$ on the source, with positive sign. |
| G5.1 ⟨1⟩4 | All three formulas hold with the same A1 convention. |
| G6 ⟨1⟩1 | Recut first with $\mathbb L$ as second arc. In its bent word the padding is farther from the seam and the added crossing is exactly the one in G5.1(a). This uses the same $P^{(s)}$ on both input charges, so left and right composition give the exact equality. |
| G6 ⟨1⟩2 | Iteration of G5 applies after recutting. Heat gives a finite cluster and adjacent separation at $e^{-e}>0$. A fixed polynomial approximating a continuous cutoff on $[0,1]$ gives both vacuum-likeness and the projected comparison, uniformly by the sequence test. |
| G6 ⟨1⟩3 | The target projection can be removed at $s=0$ for $\zeta$ because of G5. This needs a range condition for a general vector. |
| G6 ⟨1⟩3 / ⟨2⟩1 | The projected input is a quasieigenvector and vacuum-like, so $O_X\zeta$ is a quasieigenvector in the target cluster. The projected replacement in the proof narrows the printed general claim. |
| G6 ⟨1⟩3 / ⟨2⟩2 | The phase is $u''\omega\overline{u_X}\overline{u'}$. The finite ground and bounded level clusters give a uniformly bounded number of terms. For approximate input projection the sum has a uniform $o(1)$ remainder. |
| G6 ⟨1⟩3 / ⟨2⟩3 | The nodes stay in the short interval by $M\delta\le j$, including $\mu=0$. Roots have modulus one and the full L1 constant works with $\mu=O(M/\alpha)$ at fixed positive $\alpha$. The bounded number of output eigenvectors converts scalar to vector uniformity. |
| G6 ⟨1⟩4 | Balancing gives the positive double braiding from the source full turn. It commutes with $\Pi$. The unprojected conclusion holds when $O_X\eta\approx\Pi O_X\eta$. |
| G6 ⟨1⟩5 | (i)–(iii) for $\zeta$ are proved. The wider quantifier requires R6. |
| G7 ⟨1⟩1 | Choose $\alpha>0$ fixed so that the sum of errors on an orthonormal basis has operator norm $<1/2$. Projected insertions span with uniformly bounded inverse. The argument keeps $\alpha$ fixed during continuation. |
| G7 ⟨1⟩2 | Ground product commutativity uses the half turn, separate from the full turn used for module locality. |
| G7 ⟨1⟩2 / ⟨2⟩1 | G5.1(c) gives the exact equality at the half turn with the correct charge order. The $\omega^s U^{-s}$ input selects the shifted coupon. |
| G7 ⟨1⟩2 / ⟨2⟩2 | Each shifted operator creates its specified ground vector from the vacuum up to a uniform error. The other order is already ground up to that error, so the projected continuation identifies the products. |
| G7 ⟨1⟩3 | Frobenius splitting plus commutativity gives étale. The two closed products of $X,JX$ differ by the twist scalar, and both are 1. R7 specifies the cup and sign. |
| G7 ⟨1⟩4 | After fixing $A$ and passing further, the accessible overlap makes $\zeta$ nonzero. Extract coefficients of the finitely many generators of $M_t$. The bounded actions and G5 multiplication give well-defined associativity and unitality. |
| G7 ⟨1⟩5 | Shifted multiplication holds on the vacuum-like $\zeta$. G5(i) gives vacuum-likeness of $O_X\zeta$, and G5(ii) makes its subsequent images stay in the cluster. Thus the strengthened form of G6 applies to every central component. The resulting monodromy condition gives locality for the left action, or for the corresponding right action in DMNO. |
| G7 ⟨1⟩6 | The existence of a local module is necessary for accessibility. Finitely many such extractions can preserve the original $A$. |
| G8 ⟨1⟩1 | Negating a uniform gap supplies $n_i\to\infty$ with a second joint level tending to zero. The neutral gap excludes its being neutral. G3(iii) supplies accessibility of all charges directly from (H3), before applying the algebraic exclusion. |
| G8 ⟨1⟩2 | The normalisation of module dimensions is the categorical dimension divided by that of $A$. |
| G8 ⟨1⟩2 / ⟨2⟩1 | In the unitary category the positive dimension character is Frobenius–Perron, and the centre dimension is $\mathcal D^2$. |
| G8 ⟨1⟩2 / ⟨2⟩2 | $R=(\bigoplus_pp)\otimes A$ contains each simple module by dominance. Rigidity makes the multiplication matrix strictly positive since $M''\otimes_A M'^*$ is nonzero. Both vectors are positive eigenvectors in the same matrix convention. Evaluation at the unit $A$ fixes their ratio. |
| G8 ⟨1⟩2 / ⟨2⟩3 | Local modules form a full fusion subcategory, so its Frobenius–Perron dimensions restrict from the module category. Cor. 3.32 applies after G7. |
| G8 ⟨1⟩3 | Reordering the weighted sum gives $\mathcal D^2/d(A)$ exactly. Coverage of each simple gives per-label lower bound $d_r/d(A)$, hence equality at $r=1$. Free-forgetful adjunction makes only the simple module $A$ contribute there, with weight one. Thus $d(A)=1$ and connectedness gives $A=1$. |
| G8 ⟨1⟩4 | Contradiction for the same subsequential $A$. The finite counts and estimates involve $\mathcal C,E,\Delta,\varepsilon,\alpha_*$, without a bound on local space dimension. |
| G9 ⟨1⟩1 | Infinite-horizon heat and all-late-even bounds give (H1), (H2) and (H3) for fixed $\alpha_*=1/2$ eventually. Restrict to any doubling orbit and use VR5(c) for the strict ratio. |
| G9 ⟨1⟩2 | Fixed $u$ gives fixed finite spaces. Continuous $F_x$ gives continuous $T_n(x)$ including at kernels. Strictly positive $\lambda_n(x)$ gives extended continuous levels. Pad a missing second neutral positive eigenvalue by $+\infty$. All finite-window conditions are closed, and each set is nonempty using one witness at a horizon at least as large. The common $n_0$ is used here. |
| G9 ⟨1⟩3 | The common point satisfies the hypotheses of (i) at all required sizes, sufficient for the joint test. |

## Findings and proposed replacements

### R1. Repair needed. L2(iii) and L2 ⟨1⟩4

The turned traces fix the multiset in each puncture. Global ordering does not specify the eventual label of a particular rank as two distinct labels approach a tie. Replace L2(iii) by “Along the same subsequence, $\kappa_{n_i'}\to\kappa^{(\sigma)}$, and in each puncture the increasingly ordered levels with missing ranks padded by $+\infty$ converge to $D_p^{(\sigma)}$ in that order.” L2(i) can retain its extraction with constant labels at finite ranks.

**Inputs.** L2 ⟨1⟩1–3, VR0(ii), and $n_i'/n_i\to\sigma$ for $\sigma\in\Sigma$. **Output.** The replacement for L2(iii).

**⟨1⟩1.** Every subsequence has a further extraction with shifted puncture Laplace sums equal to those of the original limits at all $\rho\in\Sigma$.

**Proof.** Use the uniform count and tail bounds of L2 ⟨1⟩1–2 at $n_i'$, and turn $(n_i',n_i(\rho))$. The right-hand side has the same limit as with $n_i(\sigma)$, because the aspect tends to $\sigma/\rho$.

**⟨1⟩2.** On this extraction the shifted multisets agree separately for every puncture.

**Proof.** The nonempty lists have a finite lowest exponent and are locally finite with summable heat at every positive aspect. Recover the lowest exponent and its multiplicity by large-$\rho$ asymptotics along the unbounded set $\Sigma$, using the smaller-aspect heat bound on the remaining terms. Subtract the matched contribution and iterate. An empty list, with zero trace, can only match an empty list.

**⟨1⟩3. QED.** The lowest unit exponent is minus the respective $\kappa$ by VR0(ii), so the shifts and the unshifted puncture lists agree. Compactness of each padded rank in $[0,\infty]$ and uniqueness on every further extraction prove convergence on the stated subsequence.

### R2. Repair needed. L3 ⟨1⟩1–3

Specify the marked basis and the direction of the matrix in (3). Replace the unspecified $\gamma$ with “Write $\epsilon=\pm1$ for the fixed convention in which $\operatorname{Tr}T^m U^d$ has time period $(\epsilon d,m)$. For column bases let $B_\epsilon=\left(\begin{smallmatrix}-\epsilon a & l\\ b &-\epsilon k\end{smallmatrix}\right)$, and take $\gamma=B_\epsilon^{-1}$. The matrices $M$ send traces in one basis to those in the basis obtained by its indicated right change.” An equivalent convention can absorb the inverse into $M$.

**Inputs.** A1 §§1–2, A52.1 §1, A78.1 §1, VR0(iv), and Ng–Schauenburg (5.1) and Theorem 6.7. **Output.** L3 with the marked-basis convention above.

**⟨1⟩1.** The shear $t:(e_1,e_2)\mapsto(e_1,e_2+e_1)$ inserts one full turn into the band trace.

**Proof.** Use the same time slice with cut word $X$. The transversals through its repeated copies differ by one traverse of the circumference before the top slice is identified with the bottom slice. Subdivide that traverse at the strands of $X$. Moving the cut past strands uses the $L$-moves of A1, and coupon passages use A52.1 ⟨1⟩1. A1 items 3–4 compose the full traverse to $L_X$ or its inverse, with direction fixed by the shear and value $\Theta^{\pm1}$, independently of the band. The two opposite quarter turns give $C$ and $C^{-1}$ by A52.1.

**⟨1⟩2.** A right basis change defines a unique matrix, which is identity on $\Gamma(N)$.

**Proof.** Two words giving the same marked basis give the same traces by A52.1 cut invariance, and the test vectors span by A78.1 ⟨1⟩1. Thus $M_{BC}=M_C M_B$, or one obtains a representation by composing with inversion. The signed generator matrices are $\mathsf S^{\pm1},\Theta^{\pm1}$. Simultaneous reversal is conjugation by $\operatorname{diag}(1,-1)$ on the group. For only one opposite sign reduce to $\mathsf S^{-1},\Theta$ by that conjugation if needed. Since $D=\mathsf S^2$ is central with $D^2=1$, $(\mathsf S^{-1}\Theta)^3=D^3(\mathsf S\Theta)^3=1$. The group relation gives $\mathsf S^{-2}=1$, so $\mathsf S^{-1}=\mathsf S$. Theorem 6.7 gives the kernel since the changes of convention preserve the principal subgroup.

**⟨1⟩3.** In the new basis the circumference and time are $bm$ and $n/b$, with $U^{-km}$ in the band trace.

**Proof.** For $e_1=(n,0)$ and $e_2=(\epsilon an/b,m)$, multiplication by $B_\epsilon$ gives $(0,bm)$ and $(-n/b,-\epsilon km)$. Its determinant is $ak-bl=1$. In coordinates $(y,-x)$ these become $(bm,0)$ and $(-\epsilon km,n/b)$. This uses the same drift convention on both sides. The shifts are integral cells, so $U$ commutes with $A,B$, and cyclicity gives the trace of the two whole layers. VR0(iv) identifies the rotated checkerboard, including its coupons.

**⟨1⟩4. QED.** Apply $M_{B_\epsilon^{-1}}$ to the traces in the new basis to recover the original traces. By ⟨1⟩2 it depends only on the indicated matrix modulo $N$.

### R3. Repair needed. G1 ⟨1⟩1–3, consequences, and G2 ⟨1⟩2–3

Give the typed half coupons, the seam bend for the second diagonal, and the size range for the spectral bound. For G2 replace the initial quantifier by “Let $a,b\ge1$ with $n=a+b$ and $n,2a,2b\in\mathcal N$.” G1 is the diagram identity on any indicated size at which the two-layer word is defined. The module defines its nonzero local record on $\mathcal N$, and G2 should apply VR0(ii) there.

**Inputs.** A1 §1, A24.1 §1, A52.1 §1 ⟨1⟩2, $u=\bar u$ symmetrically self-dual and $g=F^{1/2}$ with $S(F)=F$. **Output.** The fold and diagonal identifications of G1 and G2.

**⟨1⟩1.** One-bond half maps are
$$
 c_0=uu,\quad H_R=(1_u\otimes g)(R_u\otimes1_u):u\to u c_0,\quad
 H_L=(H_R^*)^\vee:u\to\bar c_0 u .
$$
They satisfy $F=(H_R^*\otimes H_L^*)(1_u\otimes\bar R_{c_0}\otimes1_u)$.

**Proof.** The right leg of the $c_0\bar c_0$ cup enters $H_L^*=H_R^\vee$. Moving $g^\vee$ through that cup by (T) puts $g$ on the $c_0$ leg before $g^*$. The two remaining $u$ bends are the left cap and right cup of $S_u^{-1}$ in A24.1 ⟨1⟩1. On applying $S_u$ those two bends cancel by the conjugate equations and the remaining map is $g^*g$. Thus the displayed product is $S_u^{-1}(g^*g)=F$.

**⟨1⟩2.** In one time step the two cut ends on the target arc give $H_L$ on its first strand and $H_R$ on its last strand. On the source arc they give the same maps after bending.

**Proof.** Let $D_a:V_a\to\bar c_0 V_a c_0$ insert those boundary maps. On the target arc the coefficient acting on $X$ is $A_a^{1/2}D_a^*(1_{\bar c_0}\otimes B_a^{\rm int} A_a^{1/2}\otimes1_{c_0})$. Here $B_a^{\rm int}$ omits both boundary bonds and is disjoint from the boundary strands of that layer. The order follows by expanding the two cross bonds using ⟨1⟩1. On the source arc transposition reverses the order of composition and of the word. It interchanges the half legs by $(H_R^*)^\vee=H_L$ and $(H_L^*)^\vee=H_R$, and fixes the reflected interior coupons by $S^2(F)=F$ and $S^2(F^{1/2})=F^{1/2}$. This yields the adjoint of the displayed coefficient on $b$ cells.

**⟨1⟩3.** Crossing the seam replaces $1_{F(w)}\otimes K_b$ by $K_b^{(w)}$ in G1.

**Proof.** The return leg at the seam in the forward row has the side-return inverse $(e^w_{c_0})^*$ of A52.1. Moving it through the side cup uses
$$
 (e^w_{\bar c_0}\otimes1_{c_0})(1_{F(w)}\otimes R_{c_0})
 =(1_{\bar c_0}\otimes(e^w_{c_0})^*)(R_{c_0}\otimes1_{F(w)}).
$$
This is naturality at $R_{c_0}$ and multiplicativity (A1 §1). There is no cut passage on the other return leg. On composition of time steps the nested side word is $c_0^{\otimes m}$, and multiplicativity gives the single $e^w_{\bar c}$.

**⟨1⟩4.** The charged diagonal is the stated positive map on $\operatorname{End}(F(w)V_b)$.

**Proof.** Apply G1 to $\bar w w$. Moving the first puncture leg from source to target identifies its Hom space with $\operatorname{End}(F(w)V_b)$. The bend inserts $\bar R_{F(w)}$. Naturality there gives
$$
 (1_{F(w)}\otimes e^{\bar w}_{\bar c})(\bar R_{F(w)}\otimes1_{\bar c})
 =((e^w_{\bar c})^*\otimes1_{F(\bar w)})(1_{\bar c}\otimes\bar R_{F(w)}).
$$
Thus the $\bar w$ part of the seam turns into $(e^w_{\bar c})^*$ on the top factor, giving $K_b^{(w)*}$. The $w$ part remains $K_b^{(w)}$ on the bottom. The bend is isometric for the categorical traces by (P).

**⟨1⟩5. QED.** Steps ⟨1⟩2–3 give G1 and the neutral diagonal uses the trivial crossing. Step ⟨1⟩4 gives the other diagonal for G2. On $\mathcal N$, VR0(ii) bounds that diagonal in every simple summand of $\bar w w$.

### R4. Clarity. G3 ⟨1⟩1 and ⟨1⟩6 / ⟨2⟩2

Insert “For $j=0$ the assertion is equality. For $j>0$ use the following secants.” The printed quotient otherwise divides by zero at a cut needed by G4. In ⟨2⟩2 add “Increase $n_1$ so that $\lfloor\tau n\rfloor\ge1$.”

### R5. Repair needed. G4 ⟨1⟩3, ⟨1⟩5, ⟨1⟩7–9

Replace the support sentence with “For smoothing, compress $Y,v,w$ by the matching support projections. Products of compressed representatives stay in the corner, and the transfer preserves the corner.” In (4) use the actual polar factor of the particular unit $X'$. In ⟨1⟩9 use $h^{it}$ on the support and use the compressed $v_X$. Both first moments already contain a factor of $h$ on both sides, so this compression leaves their values unchanged.

For ⟨1⟩7 write the adjoint and the comparisons on $\operatorname{Hom}(W,A)$ with codomain $\operatorname{Hom}(Wp,A)$. The equality $R_X^\dagger y R_X=y$ on Hom spaces would have a different meaning as a categorical identity on $A\otimes p$. The proof uses the former.

**Inputs.** G4 ⟨1⟩1–6, with $\epsilon=h^*:A\to1$, unitary standard duals of A1, and the natural identification of the limiting inner product with the categorical trace inner product on $\operatorname{Hom}(W,A)$. **Output.** Equation (4) for every unit $X'$, equality of forms and the Frobenius splitting.

**⟨1⟩1.** The product is unchanged by replacing $v_{X'}$ with another bounded representative with $hv_{X'}\approx X'$. Equation (4) holds for each unit $X'$.

**Proof.** Since $X\approx w_Xh$, a difference of bounded representatives gives $X(v-\tilde v)\approx w_X(hv-h\tilde v)\approx0$, with identities on the other charges. Use the actual polar factor with support projection $v_{X'}v_{X'}^*$. The loss of squared norm is $\|X(1-v_{X'}v_{X'}^*)\|_2^2$, tending to zero by G4 ⟨1⟩1 and $X\approx w_Xh$.

**⟨1⟩2.** For fixed $X:p\to A$, the adjoint of $R_{X,W}:Y\mapsto Y\circ X$ for $b'$ is
$$
 R_{X,W}^\dagger Z=(Z\circ JX)(1_W\otimes\bar R_p),\qquad R_{X,W}^\dagger R_{X,W}=b'(X,X)\,1_{\operatorname{Hom}(W,A)}.
$$

**Proof.** Use $b'(Y,Z)=\epsilon m(Z\otimes JY)\bar R_W$, and for $Wp$ use $\bar R_{Wp}=(1_W\otimes\bar R_p\otimes1_{\bar W})\bar R_W$. The bent adjoint $J$ reverses the product, and $J(JX)=X$. Substituting these identities into $b'(Z,R_{X,W}Y)$ gives $b'(R_{X,W}^\dagger Z,Y)$. On $Y\circ X$ the adjoint closes the product of $X,JX$. That morphism is $b'(X,X)$ times the unit since $\mathcal G_1=\mathbb Ch$.

**⟨1⟩3.** For a unit $X$, $b'(X,X)=1$, and $b'=b=\langle\,,\rangle$ on all fixed $W$.

**Proof.** The comparing endomorphism $y$ acts by postcomposition on every source $W$. Resolve $W$ into simples by isometries. Both forms are orthogonal sums in this resolution, and the blocks of $y$ are the same as for the finitely many simple sources. The positive smallest and largest eigenvalues $\beta,\beta'$ work for every $W$. Polarising ⟨1⟩1 gives $R_{X,W}^\dagger y R_{X,W}=y$ on $\operatorname{Hom}(W,A)$. Iterate on $W,Wp,\ldots,Wp^{\otimes k}$. By ⟨1⟩2 the bounds are $\beta b'(X,X)^k1\le y\le \beta' b'(X,X)^k1$. Take $W=1$ and let $k$ increase. Polarisation and the same isometric resolutions give equality everywhere. Antiunitarity of $J$ gives equality with $b$.

**⟨1⟩4.** The categorical adjoint $m^*$ obeys both Frobenius identities.

**Proof.** Let $B=\epsilon m$ and let $j:\bar A\to A$ represent $J$ by the pivotal conjugate of the source map followed by $j$. Testing $B$ on $(Y\otimes JX)\bar R_p$ gives $\operatorname{Tr}_p(X^*Y)$ by ⟨1⟩3. These tests span the unit channels of $A\otimes A$ by rigidity, so $B=\bar R_A^*(1_A\otimes j^{-1})$. Antiunitarity makes $j$ unitary, and $J^2=1$ makes $B,B^*$ satisfy both zigzags. For the tensor square use $B_2=B(1_A\otimes B\otimes1_A)$ with dual factors reversed. The product reversal by $J$ gives $B_2(1_{A^{\otimes2}}\otimes m^*)=B(m\otimes1_A)$, by evaluating the trace adjoint of $m$ in these transported cups. The two maps $(1_A\otimes m)(B^*\otimes1_A)$ and $(m\otimes1_A)(1_A\otimes B^*)$ have this same pairing with $B_2$, by the zigzags and $B(1\otimes m)=B(m\otimes1)$ from associativity. Nondegeneracy makes both equal to $m^*$. These formulas make $m^*$ right and left module linear respectively.

**⟨1⟩5. QED.** The bimodule map $mm^*$ sends the unit to $\lambda h$ by connectedness, so $mm^*=\lambda1_A$ by module linearity. The scalar $\lambda>0$ since $m\ne0$. The splitting is $\lambda^{-1}m^*$.

### R6. Substantive. G6 Output, last sentence, and G6 ⟨1⟩3–5

At $s=0$ the general form of (ii) in print already asserts $\Pi O_X\eta\approx O_X\eta$. Membership of $\eta$ in $\Pi$ up to $o(1)$ and small-rotation agreement give an exponential-sum estimate in the target cluster. The proof explicitly projects the right-hand side for general $\eta$ at ⟨1⟩3 ⟨2⟩1. Replace the last sentence by “For a bounded $\eta\in K_{r,n}$ with $\Pi\eta\approx\eta$ and $O_X^s\eta\approx O_X\eta$ uniformly in $0\le s\le j$, the conclusions are $\Pi O_X^s\eta\approx\Pi O_X\eta$ uniformly in $0\le s\le n$, and $(\Pi O_X\eta)c_{r,p}c_{p,r}\approx\Pi O_X\eta$. If also $\Pi O_X\eta\approx O_X\eta$, the conclusions (ii) and (iii) hold for this $\eta$ as printed.” In ⟨1⟩3 ⟨2⟩2 add “up to a uniform $o(1)$ error when $\eta$ is only approximately projected.”

**Inputs.** G6 ⟨1⟩3 ⟨2⟩2–3, G6 ⟨1⟩4's exact full-turn formula and G5(i)–(ii). **Output.** Corrected continuation and its unprojected application to G7.

**⟨1⟩1.** Continuation works for the projected output with the original inputs on $\eta$.

**Proof.** Replace $\eta$ by $\Pi\eta$ in the scalar functions in G6 ⟨1⟩3. Uniform boundedness of $O_X^s$ makes the replacement an $o(1)$ error for every $s$. The sums have the bounded term count and small values for $0\le s\le j$. L1 gives the comparison after projection. Use the exact full turn, and commutation of monodromy with $\Pi$, to get projected invariance.

**⟨1⟩2.** The target range condition holds for the vectors used in G7 locality.

**Proof.** For $\eta=O_X\zeta$, G6(i) puts $\zeta$ in the vacuum-like class and in the cluster. G5(i) makes $\eta$ vacuum-like, and G5(ii) commutes the charge actions with $\hat T^n$ there up to $o(1)$. The cluster eigenvalue is isolated uniformly by the limiting spectrum. Thus $\Pi\eta\approx\eta$ and $\Pi O_{X'}\eta\approx O_{X'}\eta$. These assertions pass to central constituents by naturality in the background puncture.

**⟨1⟩3. QED.** G7 ⟨1⟩5 supplies the small-rotation comparison. By ⟨1⟩1–2 its use of G6 is valid with the added condition.

### R7. Repair needed. G7 ⟨1⟩3–5

In ⟨1⟩3 replace the unspecified twist factor with “Using A1 item 4, $R_p^*c_{p,\bar p}=\theta_p^{-1}\bar R_p^*$, hence $c_{p,\bar p}\bar R_p=\theta_p^{-1}R_p$. Apply commutativity to the two closed products.” In ⟨1⟩4 add “Pass to a further subsequence so that the coordinates of the finitely many generating columns $\Pi(O_{X_a}\zeta)\iota_b$ converge, using ground bases and bases of the central Hom spaces. Also extract the finitely many matrix coefficients of the compressed $O_{X_a}$ on the cluster. Define $M_t$ as the span of the limiting columns.” In ⟨1⟩5 use R6 and write the left-to-right module convention used in DMNO.

**Inputs.** Repaired G4 and G6, G7 ⟨1⟩1–2 and the accessible overlaps, A1 item 4 and DMNO Definition 3.12 and (19). **Output.** G7(i)–(ii) with the cup sign, extraction and module convention specified.

**⟨1⟩1.** The unit cup closures force $\theta_p=1$ for $N_p>0$.

**Proof.** In the centre the cap $R_p^*c_{p,\bar p}$ is a scalar times $\bar R_p^*$ since $p$ is simple. Attach $1_p\otimes R_p$ to identify the scalar as $\theta_p^{-1}$ by A1 item 4 and the zigzag. Unitarity of $c$ and equal norms of the cups give the stated cup equality. By G7 ⟨1⟩2 the product on $X\otimes JX$, closed by $\bar R_p$, is $\theta_p^{-1}$ times the product on $JX\otimes X$ closed by $R_p$. Both coefficients are one by G4 ⟨1⟩7. On any subsequence with a charged level tending to zero, further extraction gives a corresponding ground constituent, so the claimed positive liminf follows for a nontrivial twist.

**⟨1⟩2.** The action on $M$ is defined on a subsequence preserving $A$.

**Proof.** At the limit level of the accessible eigenvectors, all simple-puncture cluster dimensions are uniformly bounded by L0(ii). Take the finite coefficient extraction in R7 after the coefficients of $A$ converge. The overlap makes the limiting $\zeta=O_h\zeta$ nonzero in $M_r$. G5(ii) preserves the cluster and replaces $O_{X'}O_X\zeta$ by $O_{X'\circ X}\zeta$ up to $o(1)$. Naturality and decomposition through central isometries place the results in the spans defining $M_t$. The bounded actions give independence of expressions for a limiting vector in those spans. The same identity proves associativity and $O_h=1$ gives the unit.

**⟨1⟩3.** The module in ⟨1⟩2 is local in the convention of DMNO.

**Proof.** Applying R6 to G7 ⟨1⟩5 gives the left action $\lambda:A\otimes M\to M$ with $\lambda c_{M,A}c_{A,M}=\lambda$. For commutative $A$ the corresponding right action is $\rho=\lambda c_{M,A}$. Its unit follows by naturality and its associativity follows by expanding the braiding over the two $A$'s with the hexagon, then using $m c_{A,A}=m$ and left associativity. Compose the left monodromy identity on the right with $c_{M,A}$ to obtain the right monodromy condition $\rho c_{A,M}c_{M,A}=\rho$ of (19).

**⟨1⟩4. QED.** The same $A$ is commutative and twist-trivial by G7 ⟨1⟩2 and ⟨1⟩1, and the local module contains the original accessible simple $r$ by ⟨1⟩2–3. One may do the finite extractions for all the charges in G8 without changing $A$.

### R8. Clarity. Guide, opening answer, output table and three questions

The guide correctly leaves the PR151 existence target open. Tighten the following statements to match the reviewed scopes.

- Replace the first answer's compactness sentence with “In T2 one member per witness horizon supplies heat through twice that horizon and a late bounded level for each requested charge. Compactness then gives one member with bounded heat and a light size in every required window for each of those charges.”
- In the L0 row replace “at all even sizes” by “for even $n\le H$ in the $\kappa$ bound, and even $m,n$ with $2m\le n\le H$ in the displayed $Q$ bound.” The diagonal bound is L0(iii).
- In the second opening answer add “the unit level $0$ is simple at every size in the window, and the heat bound runs through $8n$”. In the G3 row include $j=0$ as the balanced case.
- Replace the last sentence of “Light or inaccessible?” by “If a separate component contributes an additional neutral ground at the joint top, the simplicity hypothesis in (H2) excludes it.” A component with a higher neutral bottom need not violate (H2).
- In G6 state the target projection for general test vectors as in R6. The half-turn and full-turn uses remain valid for the vectors used by G7. Replace “No rates in L2–T5 and G4–G9” by “The compactness arguments do not give rates of convergence or effective $g,n_*$ in G8.”

## What I did not check

I checked the cited results for the imports listed above, rather than re-refereeing their complete proofs or the claim register outside these modules. I did not read the earlier same-model audit, any other uncommitted proof draft, or the staggered-rule argument. I did not run the test suite or perform numerical searches or category-specific checks. No assertion here supplies heat, a neutral gap and the strict half-gap upper bounds together for any rule at unbounded sizes. PR151's existence target remains open.

**Signed.** GPT-6.2 Sol, xhigh reasoning effort, 23 December 2026. Verdict applies to guide `89d1cd40949d403eede0af572bcca31e30333f439e726dc230a5043aef23d247`, PR164 `0e103d5ea1a460b3e7e22d441418d58e468025ecf54d831d443d68dcc7880ef7` and PR165 `360096b9662c43409bcafef4b44b5eaf75185706930e9e9ed321f4d4e6ecaf82`.

# Review of `research/dimer-net.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee tried to break each step, rederived it, repaired the gaps listed below and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), the [register](../README.md), the [README](../../README.md), [the overview](../../notes/overview.md) in outline, [A1–A2](../annulus-lattice.md) for A2.1, [W23](../fermi-net.md), [W24](../dirac-net.md), [W25](../fermi-limit.md), [W27](../dimer-local.md) with [its review](dimer-local.md) and the opening of [W20](../dimer-bank.md). W31 to W34 did not exist in the repository and were not read. Their content enters only through the hypotheses (T), (G), (Z) and (K) of §2. Nothing in `archive/` was used. Since the referee also wrote the study, W35 stays proposed until a different model has read it.*

## Verdict

| Label | Verdict |
|---|---|
| W35.1 | **Accepted.** Needs convergence at every vector, not only labels, for the product rule. Uniform boundedness supplies it. |
| W35.2 | **Accepted.** Locality from A2.1. Rotation by shifts with $4\mid r$ as in W25 Proposition B, with the exact label action (T3). |
| W35.3 | **Accepted with repairs.** The convergence of sampled fields to the continuum fields is proved here by Poisson summation, separately in NS and R. The transfer of W27 to $\chi^-$ and to integer moding was checked. Arcs through the seam go by rotation. |
| W35.4 | **Accepted.** The commutant argument of the brief is correct as stated. Added the explicit decomposition into diagonal and off-diagonal parts, $\Gamma\notin\mathcal B(I)\cup\mathcal B(I)'$, and independence of the choices. |
| W35.5 | **Accepted with a repair.** The brief's argument, NS fields and local swaps, controls only the diagonal part of the commutant. An off-diagonal commutant element would be an intertwiner between NS and R on all local fields. Lemma S excludes it by a rotation average that sees half-integer against integer moding. |
| W35.6 | **Accepted.** The chain identity is that of W24 item 8. The swap from a short arc is admissible because item 4 allows any off-diagonal unitary of $\mathcal B(I)$. |
| W35.7 | **Accepted, conditional on (K) as formulated.** Lower bound by a weak cluster point that reduces $P$, upper bound by duality. No multiplicativity of the compression is used. |

## What was checked

- *Uniqueness and algebra.* $\lVert T_n\eta\rVert\to\lVert\eta\rVert$ for every $\eta$ follows from (T1) and density. The product rule uses convergence at the vector $B\xi$, which is not a label.
- *Locality.* Disjoint compact sets give disjoint site arcs for large $n$, and A2.1 makes their arc algebras commute, through the seam included.
- *Rotation.* $U^{r}T_n=T_nR_{2\pi r/n}$ gives $U^{-r}T_n=T_nR^*$. The phases converge label by label, so $R_{2\pi r_n/n}\to R_x$ strongly, and supports move by $2\pi r_n/n\to x$. $R_{2\pi}=1$ on both summands, since each label has an even number of flips and the NS phases are $\pm1$ per flip at $x=2\pi$.
- *Sampling.* $\langle u^n_{\varepsilon,j},v_n\rangle=\sum_k\hat f(j+kn)$ by Poisson, with $\pi/2=2\pi L/n$ making the $u^n_{\varepsilon,j}$, $j\in\Lambda_\sigma\cap(-n/2,n/2]$, an orthonormal basis. Stable modes of the two branches never coincide, since that would need $|j-j'|=n/2$. Aliasing is $O(n^{-\infty})$ because $|j+kn|\ge n/2$.
- *Reference occupations.* The NS sea $|k|<\pi/2$ fills $\varepsilon j<0$. The R sea with $j=-L+1,\dots,L$ fills $\varepsilon j<0$ and $(+1,0)$. Multiplication by $e^{i\theta/2}$ shifts $j$ by $\frac12$ and carries the first set onto the second on both branches, which is the content of the remark on (G).
- *W27 for both bands.* The proof of W27 item 3 bounds each branch $b\in\{\eta,\zeta\}$ separately, so the relative sign of $\chi^\pm$ does not enter. The normalisation uses $|s|\le d^{-k}$, the same for $\eta\pm\zeta$. $C(\eta-\zeta)=-(\eta-\zeta)$ places $\chi^-$ in the R block. Item 4 needs only orthonormal plane waves of modulus $n^{-1/2}$, and there are at least $n/8-1$ integer $j$ with $|j|\le n/16$. The local action $Ae_J=\sum_TA_{TS}e_{J\setminus S\cup T}$ does not see the seam twist.
- *Threshold.* W31's $D^\sigma_n$ vanishes below a fixed $p_0$ rather than at $p\le2$. On $P_{\rm good}$ one has $p\ge2k+2$ and $A_n$ preserves the buffer count, so the two agree for large $k$.
- *Graph.* $A\rho^+_I(x)A^*=\rho^-_I(x)$ on $\mathfrak A(I)$ needs only $gh^+=h^-$ for $h$ supported in $\tilde I$. The weak closure of $\{y\oplus y\}$ was computed through its commutant $M_2(\cdot)$. The graph does not depend on $g$.
- *Lift independence.* Another lift multiplies each NS field by $-1$, which even elements absorb. So $\rho_I$ is canonical.
- *Duality.* W24 item 3 sends the time-zero algebra of $I$ to $A(O_I)$, and $O_{I'}=O_I'$ because the chiral arcs are complementary. W24 item 7 then gives $\mathcal A_{NS}(I')'=\mathcal A_{NS}(I)$ on $\mathcal H_+$. The second corner is forced through $Z_{I'}$ together with locality between $D_I(X_{++})$ and $Z_{I'}$. This is the one place where locality of the limit net, rather than of the NS net, is needed.
- *Lemma S.* $\langle e_j,f(\cdot-\pi)\rangle=e^{-i\pi j}\hat f(j)$, the average keeps $j=j'$, and the weight $2\cos(\pi j)|\hat f(j)|^2$ vanishes exactly on half-integers. Nonvanishing in R uses Parseval on $\mathbb Z$ and a zero-weight partner mode on the other branch to keep the flip count even.
- *Compressions.* $XW=WY$ and $X^*W=WY^*$ give $[X,P]=0$. The image of $\mathcal M(I)\cap\{P\}'$ is the reduced algebra on $P\mathcal K$ transported by $W$. In the upper bound $PX'W=X'W$ and $W^*X'P=W^*X'$ were checked.

## Repairs to the brief

1. Global irreducibility needed the inequivalence of NS and R on the glued local algebra. Lemma S supplies it with one explicit rotation average.
2. The brief left the field convergence to "as W23". W23 transports through a bank. Here the labels are lattice plane waves at each size, so a direct Poisson estimate was written.
3. The brief cited W27 item 5, which is stated for W22's antiperiodic convention. The count was redone for integer moding, and the threshold of $D^\sigma_n$ was reconciled with W27's $D$.
4. Independence of $\mathcal B(I)$ from the size sequence holds for subsequences by duality. For two unrelated sequences it would need (Z) along their union. Only the subsequence statement is claimed, and it is what item 7 needs.
5. The brief asked for "$B_0(I)=B_0(I')'$". The study also proves the decomposition $\mathcal B(I)=D\oplus DZ$ for any off-diagonal unitary $Z$, from which the independence of $Z$ and item 6 follow at once.

## Doubts and unchecked points

- (T), (G), (Z) and (K) are the referee's reading of what W31 to W33 provide. They were not checked against those studies, which were in preparation. In particular (Z) asks for an off-diagonal *unitary* that is a strong\* label limit along $\mathcal N$, and (K) asks for commuting lifts from disjoint arcs and for collars that keep supports inside a compact subarc.
- W27 is proposed. Its item 3, read for $\chi^-$, is used beyond its written statement. The referee checked that its proof covers this case, but no second model has.
- The reduced von Neumann algebra and the Shale–Stinespring remark were recalled, not reread. The remark is not used.
- Whether $\mathcal B(I)$ is a factor was not decided. Factoriality of $\mathcal A_{NS}(I)$ was not needed and was not used.

## Diagnostics

None were run. The moding check of Lemma S is a two-line computation and was not tested numerically.

# Independent review of `research/dimer-net.md`

*Fable 5.2, 15 December 2026. A different model from the writer (Opus 5.5) and from the author of the brief (GPT-6.3 Astra). Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, [A2](../annulus-lattice.md) item 1, [W24](../dirac-net.md), [W27](../dimer-local.md), [W31](../dimer-spectrum.md), [W32](../dimer-tower.md), [W33](../dimer-twist.md) and [W34](../dimer-stress.md). W20, W23 and W25 were consulted only through W24 §2, W32 and W33. Nothing in `archive/` was used and nothing was delegated. Other readers are auditing W31 to W34, so this review checks the interface and does not re-prove those studies.*

## Verdict

| Label | Verdict |
|---|---|
| Hypotheses (T), (G), (Z) | **Met** by W31 item 2 with Lemma 3, W33 items 3 and 4, and W33 item 6, as now cited in §2. |
| Hypothesis (K) | **Met** by W32 items 3, 4 and 6 under the central lift, with one addition on the choice of lifts. |
| W35.1 to W35.3 | **Accepted.** |
| W35.4 | **Accepted.** The independence of the size sequence is strengthened to every infinite set of sizes. |
| W35.5 | **Accepted with a corrected statement.** The element $c$ lies in the C\*-algebra generated by the arc algebras, not in the norm closure of their union. |
| W35.6 | **Accepted with a sharpened statement.** The short arcs may be taken with closure inside $I$, which W36 needs. |
| W35.7 | **Accepted.** |

W35 is accepted by a different model. It stays conditional on W31 item 2, W33 and, for item 7, W32. Those are proposed until their own reviews are recorded, so the register entry should say conditional.

## Results of the check

**Hypotheses.**

- *(T).* W31 proves the partial isometry, the stability window and the rotation phases from $C\chi^\pm_p=\pm\chi^\pm_p$ and W11 alone. Neither its kernel input (A) nor its gap input (T) is used. So items 1 to 6 of W35 involve no penalty and no Hamiltonian. The phase $e^{-ijx}$ for a particle and its inverse for a hole is second quantisation of $h\mapsto h(\cdot-x)$ on both $\mathfrak k_\sigma$, and $R_{2\pi}=1$ on $\mathcal H$.
- *Label conventions.* W31, W33, W34 and W35 fix different orders of the modes in a word. The maps $T_n$ agree all the same. Read on Fock space, $T_n$ sends a word on $\Omega_\sigma$ to the same word on $\Omega^\sigma_n$ tensored with $\chi^\sigma$, and a change of order gives the same sign on both sides. The relative phase of the two lattice references matters for off-diagonal limits. W31, W32 and W33 all use $\Omega^-_n=\Gamma(h_n)\Omega^+_n$, and W32 changes $T_n$ only by a common phase.
- *(G).* W33 item 4(b) with $s=1$ is exactly the intertwining needed. The chart fields of W33 and the representation $\rho^\sigma_I$ agree because $e^{-ij\theta}\phi^\sigma(\theta)$ is periodic in both sectors. The first draft described $\Theta_g$ as implementing multiplication by $g$ on all of $\mathfrak k_+$. W33 does not state that, and W35 does not need it. The text now cites the chart statement only.
- *(Z).* W33 item 6 needs the arc $[a,b]$ to avoid the seam. Every arc contains such a subarc. The limit $\Theta$ maps each summand onto the other, so it anticommutes with $\Gamma$. W33 holds along every sequence of sizes $n=4L$.
- *(K).* W32 item 4 gives $W$ and the common phase, item 6 gives the homomorphisms and the collars, and the representation $\pi$ on the Hilbert direct limit follows from $\alpha_n(T)V_n=V_nT$. Summable collars give the compact $C^+$. One point was missing. An operator on $K_{1,n}$ may have several preimages in the algebra of natural families, and the lower bound of item 7 needs lifts of bounded norm. In finite dimension the kernel is a direct summand, so the preimage that vanishes on it has the same norm. §2 now says this. $\mathcal M(I)$ is defined in W35, not in W32.

**Proofs.**

- *Item 1.* Correct. Sums and products stay in $\mathfrak L(C)$ by isotony of the arc algebras, now stated.
- *Item 2.* Correct. $U^{-r}T_n=T_nR^*$, the vectors $R_n^*\xi$ converge, and uniform bounds carry the limit.
- *Lemma F.* Poisson summation was redone. The coefficient of $v_n$ on $u^n_{\varepsilon,j}$ is $\sum_k\hat f(j+kn)$, and the opposite branch sits at $j\mp n/2$ in the same basis, outside the stable window.
- *Lemma D.* The threshold of $D^\sigma_n$ is harmless because $A_n$ commutes with $P_{\rm good}$. W27 item 3 already covers both signs, and the text was shortened accordingly.
- *Item 3.* Two intertwiners $A,A'$ differ by a unitary of $\mathcal A_{NS}(I)'$, so the graph $D_I$ does not depend on $A$. The commutant computation through $M_2$ is correct.
- *Item 4.* Each step was rederived. The diagonal part of the commutant is forced by NS duality and by locality between $D_I(X_{++})$ and $Z_{I'}$. The off-diagonal part reduces to the diagonal one by $Z_I$. The chain of inclusions closes. For the sizes, the algebra along all large $n=4L$ is contained in the algebra along any infinite subset, and both equal the same formula with the same $Z_I$. So $\mathcal B(I)$ does not depend on $\mathcal N$ at all.
- *Lemma S.* $\langle e_j,f_\pi\rangle=e^{-i\pi j}\hat f(j)$, the average keeps $j=j'$ because $j-j'$ is an integer in both sectors, and the weight is $2\cos(\pi j)|\hat f(j)|^2$. It vanishes on half-integers. On integers Parseval gives a nonzero weight, and a zero-weight partner on the other branch keeps the label even. Correct.
- *Item 5.* The Riemann sums of the average are sums of elements of different arc algebras. So $c$ lies in the C\*-algebra they generate. The proof only needs that a common commutant element commutes with $c$, which holds. Statement and proof were reworded. The density claim needed "together span".
- *Item 6.* The chain identity uses $u(g)^2=1$. All arcs of the chain can be taken with closure in $I$, and $\rho_I$ restricts to $\rho_{J_i}$. This is the form N3 of W36.
- *Item 7.* A weak cluster point $X$ of the bounded lifts satisfies $XW=WY$ and $X^*W=WY^*$, hence commutes with $P$. The reduced algebra of $\mathcal M(I)\cap\{P\}'$ on $P\mathcal K$ is a von Neumann algebra because $P$ lies in the commutant of that algebra. The upper bound uses only $[X',P]=0$ for the lift from $I'$, commutation of $\mathcal M(I)$ with $\mathcal M(I')$ and duality. No multiplicativity of the compression on $\mathcal M(I)$ is used or claimed.

## Corrections made to the study

1. Header and §2 now cite the exact items of W31 to W33 and record what each needs.
2. Item 4 claims independence of every infinite set of sizes, with a two-line proof.
3. Item 5 no longer speaks of the norm closure of a union.
4. Item 6 states closures inside $I$.
5. (K) fixes the norm-preserving lift. The opening paragraph no longer says "reduce $W$".
6. §5 gained three scope items, on the absence of a Hamiltonian, on the sense of convergence and on the compression.

## Open hypotheses and limits

- W31 item 2, W33 items 1 to 6 and W32 items 1 to 6 are proposed. W35 inherits whatever their reviews find.
- Item 7 needs the half-braiding with central vacancy. Items 1 to 6 do not.
- Whether $\mathcal B(I)$ is a factor is open. It would follow from factoriality of $\mathcal A_{NS}(I)$ together with the absence of an off-diagonal element of $\mathcal B(I)\cap\mathcal B(I')$. Neither was checked. Standard theorems on Möbius covariant nets may settle it once W36 is accepted. No source was read for this.
- Whether $W$ is onto is open in W32. Item 7 says nothing about $\mathcal M(I)$ away from $P\mathcal K$.
- The net does not see the category beyond $d_B>1$. No sector of the input category is recovered and no identification with a compact boson is made.

## Sources

No external source was opened. Dixmier for the reduced algebra and Shale–Stinespring for §6 remain as recalled by the writer. The reduced algebra statement used is that $\mathcal N_E$ is a von Neumann algebra for a projection $E\in\mathcal N'$, which is standard.

## Diagnostics

None were run. The checks above are by hand.

## Third reading, Sonnet 5.5, of Fable's additions

*15 December 2026. Sonnet 5.5 did not write W35, which is by Opus 5.5 with an independent review by Fable 5.2. This reading covers only the additions made by Fable, listed under "Corrections made to the study", and the points the coordinator named, the norm-preserving lifts and compression in item 7, parity of mixed products and irreducibility. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, [W36](../dimer-conformal.md) §1 and §5, [W34](../dimer-stress.md) item 8, and [W31](../dimer-spectrum.md) §1 and item 2. W32 and W33 were taken as the inputs (K), (G) and (Z) state them and were not re-read. Nothing in `archive/` was used and nothing was delegated. No script was run.*

### Verdict

| Addition | Verdict |
|---|---|
| Item 4, independence of the infinite set of sizes | **Correct** |
| Item 5, the element $c$ lies in the C\*-algebra generated by the $\mathcal B(J)$ | **Correct** |
| Item 5, irreducibility including mixed odd–odd products | **Correct** |
| Item 6, arcs with closure inside $I$ | **Correct** |
| (K), the norm-preserving lift | **Correct** |
| Item 7, compression, lower and upper bound | **Correct** |
| Scope items on Hamiltonian, convergence and compression | **Correct** |

No error was found and the study is unchanged apart from its header.

### What was rederived

- *Sizes.* Let $\mathcal N\subset\mathcal N_0$ be infinite. A label limit along $\mathcal N_0$ is one along $\mathcal N$, so $\mathcal B^{\mathcal N_0}(I)\subset\mathcal B^{\mathcal N}(I)$. The hypotheses (T), (G), (Z) hold along both. The formula of item 4 along $\mathcal N$ holds for any off-diagonal unitary of $\mathcal B^{\mathcal N}(I)$, and $Z_I$ from $\mathcal N_0$ is one. So both algebras equal $D_I(\mathcal A_{NS}(I))\vee\{Z_I\}''$. The graph $D_I$ does not depend on $A$, since two intertwiners differ by a unitary of $\rho^-_I(\mathfrak A(I))'$, which commutes with $AxA^*$ for $x\in\mathcal A_{NS}(I)$.
- *Haag duality chain.* The diagonal part of a commutant element has $X_{--}=z_2X_{++}z_2^*$ from commuting with $Z_{I'}$. Commuting of $D_I(X_{++})$ with $Z_{I'}$, which is item 2, gives the same relation with $AX_{++}A^*$. So $X_{--}=AX_{++}A^*$. The off-diagonal part is $(X_oZ_I^*)Z_I$ with $X_oZ_I^*$ diagonal and commuting with $\mathcal B_0(I')$, because $Z_I\in\mathcal B(I)\subset\mathcal B(I')'$.
- *Parity of mixed products.* The space $\mathfrak k_\sigma$ is $\mathbb C^2$-valued, so $\mathfrak A(I)=\mathrm{CAR}_+(L^2(\tilde I;\mathbb C^2))$ contains $a^*(h\otimes e_+)a(h'\otimes e_-)$. On the lattice such a product is an even operator on the sites, as W27 needs, and Lemma D handles it exactly like a same-branch bilinear. Labels with $N_R,N_L$ both odd lie in $\mathcal H_\sigma$ because only $|S|$ is required even. Lemma E reaches them from $\Omega_\sigma$ by even words, and the mixed products are among those.
- *Irreducibility.* $\mathrm{Ad}\,\Gamma$ preserves each $\mathcal B(J)$, so $X_d$ and $X_o$ of a commutant element also commute with all $\mathcal B(J)$. The corners of $X_d$ commute with $\rho^\pm_J(\mathfrak A(J))$ for all arcs $J$. A union of finitely many compact supports of total length below $\pi$ misses an open arc, so even monomials with short supports lie in some proper arc, and partitions of unity give density in $\pi_\sigma(\mathrm{CAR}_+(\mathfrak k_\sigma))$. Lemma E makes each corner scalar and $Z_J$ equates them. For $X_o$ the corner $c_2$ satisfies $c_2\rho^+_J(y)=\rho^-_J(y)c_2$ and its adjoint relation gives $c_2c_2^*\in\pi_-(\mathrm{CAR}_+)'$, a scalar $\mu$. Lemma S gives $c|_{\mathcal H_+}=0$, since $\cos\pi j=0$ on half-integers, and $c|_{\mathcal H_-}\ne0$ by Parseval on $\mathbb Z$ together with a partner mode of zero weight on the other branch. Commuting of $X_o$ with $c$ gives $c|_{\mathcal H_-}c_2=0$, so $\mu\,c|_{\mathcal H_-}=0$ and $\mu=0$. The Riemann sums of $x\mapsto R_x\rho_J(b)R_x^*$ lie in the C\*-algebra generated by the $\mathcal B(J+x)$, so $c$ lies there, as the repaired statement says.
- *Item 6.* For a unit $g$ the operator $u(g)=a(g)+a^*(g)$ is self-adjoint with $u(g)^2=\|g\|^2=1$. Each factor of the chain is even, and the product telescopes to $a^\#(f)a^\#(h)$ since $u(g_i)^2=1$. All arcs have closure inside $I$, as W36 N3 needs.
- *Norm-preserving lift.* An arc algebra on $m$ sites is $\mathrm{End}(Y^{\otimes m})$, finite dimensional, acting on $K_{1,n}$ by a $*$-homomorphism $\pi_n$. The kernel is a two-sided ideal, hence a direct summand, and $\pi_n$ is isometric on its complement. So each operator $a$ in the image has a unique preimage in the complement and it has norm $\|a\|$. On the image $a\mapsto\iota_sa$ is multiplicative. The lift depends on the chosen arc representation, which is harmless because item 7 uses only $\pi(\iota_sa)J_s=J_sa$, the norm, and the support.
- *Item 7.* The three equalities defining $XW=WY$ use $\|W\xi-J_sT_{n_s}\xi\|\to0$, the intertwining of $J_s$, convergence of $Y_n$ on every vector by item 1 and $\|X_s\|\le M$. A weak cluster point $X$ lies in $\mathcal M(I)$, and $XW=WY$, $X^*W=WY^*$ give $[X,P]=0$ and $W^*XW=Y$. On $\mathcal M(I)\cap\{P\}'$ the map $X\mapsto W^*XW$ is multiplicative since $PX'=X'P$, and its image is the reduced algebra on $P\mathcal K$ carried by $W$. It is a von Neumann algebra because $P$ lies in the commutant, so it contains $\mathcal B(I)$. For the upper bound, $PX'W=X'W$ and $W^*X'=W^*X'P$ give $W^*XW\,Y=Y\,W^*XW$ for all $Y$ in $\mathfrak L(C')$, so $W^*XW\in\mathcal B(I')'=\mathcal B(I)$ by item 4. No multiplicativity on all of $\mathcal M(I)$ is used.

### Limits of this reading

- W31 item 2, W33 and W32 are proposed and were not re-read. The inputs (G), (Z) and (K) are those of the earlier readings.
- The factoriality of $\mathcal B(I)$ stays open, as does surjectivity of $W$.

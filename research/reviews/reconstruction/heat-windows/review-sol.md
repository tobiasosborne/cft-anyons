# Independent review of PR162

*23 December 2026 · gpt-6.2-sol · Submission by Claude Opus 5.6*

I verified the three SHA-256 pins before reading the submission on main at ef53f4f.

| File | Verified SHA-256 |
|---|---|
| [proof.md](../../../reconstruction/heat-windows/proof.md) | `c4cad9819c225458b9a0e354f880bf5505f179ad5b3c7a74895faadd4eb651d3` |
| [local-rules.md](../../../reconstruction/heat-windows/local-rules.md) | `d68ee78431b76fab8411eca6b652d2db184eb54e3b43e882938d2e400ed7ea5b` |
| [README.md](../../../reconstruction/heat-windows/README.md) | `75fef21e5668ab0c149d4b675c7971a3a81c4e64673ee7f65fdf5f6c407cf0ca` |

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| HF0 | Accept | Convexity at triples on the orbit, finite bulk density and the two-norm bounds, for data (F) with no heat assumption. |
| HF1 | Accept | Both rectangular growth bounds, their iterates and the equivalence of the two orbit heat bounds. |
| HF2 | Accept with minor corrections | A uniform finite predecessor window including the tested size and its $M$-th predecessor. The extraction needs the conventions in finding 4. |
| HF3 | Accept | A single test from any $m\in\mathcal N$, including $\nu$, with uniform heat on its descendants and every stated inverse-power rate. |
| HF4 | Accept | All three equivalences, both threshold bounds, uniqueness of the closed orbit limit and (7). The prose surrounding the result needs finding 5. |
| HF5 | Accept | All four parts for a nonempty compact continuous family on one common orbit. The selection yields a non-summable member with the pointwise threshold. |
| HF6 | Accept | The single-size estimates for $0<\delta\le\mathcal D-1$ and the late-orbit consequence under one common $K,\delta$. Qualify the cross-reference as in finding 6. |
| HF7 | Accept with minor corrections | The reflected period-two diagram on the given category with the stated symmetric standard cup, all positive integer periods, and the rank and normalisation of the two-cup rule. See finding 3. |
| HF7.1 | Not accepted | The unrestricted claim that $\mathcal X_u(\eta,R_0)$ satisfies HF5 is false. Compactness, convexity and continuity hold, and HF5 applies conditional on nonemptiness. The contracting perturbation is valid with the orbit fixed before choosing the bounds. See finding 1. |
| HF8 | Not accepted | The symmetric standard cup and the stated algebraic projection calculation check out. The passage from the diagrams to the projection and to the nonvanishing segment uses the tree lemma, whose proof is missing a reduction. The repaired scope is over $\mathcal C\boxtimes\mathcal C^{\rm mp}$ only. See finding 2. |
| HF9 | Accept with minor corrections | All three parts. The floor is at every $m\in\mathcal N$, and the heat bound is at every $m\in2\mathcal N$. The first-passage extraction needs the conventions in finding 4. |
| HF10 | Accept | All three tests for supplied data (F), with the weighted count at the bulk line and the elongated rectangle bound at $K^2l$. |
| HF10.1 | Accept | One compact continuous family and uniform past rectangle and $\kappa$ bounds on the witnesses, with one heat allowance for the resulting floor member. |

## Imported inputs

- VR0(i)–(iii) use positivity, exact turn and nonvanishing at every size. The matrix bounds in PR151 §1 give the unit row and $J\le\mathcal D^2 Z_1$ on the orbit. VR3(i)(2) uses $\varepsilon_n$ only for $n\in2\mathcal N$. The upper bound on $\gamma_n$ uses $\varepsilon_{2n}$, which is defined even for $n=\nu$. VR0(iv) is used for the strictly positive family on even sizes at least four. VR2(ii) supplies both the constant vector from the empty diagram and the projection on the unit summand in that family. [VR0 and VR2](../../../reconstruction/vacuum-return/closed.md) · [VR3 and VR3.1](../../../reconstruction/vacuum-return/doubling.md)
- HF2 and HF9(ii) use CF1 on their extracted lists. Its inputs are a common $\mathcal D>0$, the same finite weight set in $[1,\infty)$, a locally finite nonnegative $Y$ list at each $\rho$, a nonempty finite real $X$ list at each $\sigma$, and equality of their finite transforms at all dyadic $(\sigma,\rho)$. HF4 uses VR4 and CF4(ii) after deriving orbit heat. HF5 uses CF5(iv) after obtaining a common bound for all members and sizes in the all-summable case. HF9(i) applies CF3 with the very $E$ carried by the witnesses, on the full orbit including its first size. [VR4 and VR5](../../../reconstruction/vacuum-return/limits.md) · [CF1, CF3, CF4, and CF5](../../../reconstruction/casimir-floor/proof.md)
- A1 gives the unitary recut, its composition law and the full-turn action on the puncture. A47.1 ⟨1⟩2 ⟨2⟩2 gives the rectangular recut for the two-cup calculation. A52.1 ⟨1⟩1 uses it for arbitrary labels, with adjoints across a fixed cut. A52.1 ⟨1⟩2 ⟨2⟩1 gives the left partial trace with $e_c^*$. These facts cover positive and negative crossings of the seam. [A1](../../../annulus-lattice.md) · [A47.1](../../../torus-words.md#1-cutting-the-torus) · [A52.1](../../../turned-ring.md#1-changing-the-direction-of-the-trace)
- I checked Müger's Definition 2.1, p. 6, and Proposition 4.1, pp. 17–18, in arXiv v1. Equations (2.1)–(2.5) give the two associativities, the (co)unit equations and the Frobenius law. Equations (2.6)–(2.7) and (4.4)–(4.6) give the common scalar $\lambda=\sqrt{\mathcal D}$. In the unitary case the dual bases can be chosen as adjoints of orthogonal isometries, the summand inclusions have adjoint retractions, and the roots are positive. Thus $v'=v^*$ and $w'=w^*$. The rescalings $\eta=\sqrt\lambda\,v$ and $\mu=w^*/\sqrt\lambda$ preserve the unit and Frobenius equations and give $\mu\mu^*=1$, $\eta^*\eta=\lambda^2=\mathcal D$. The arrow-opposite factor with the original tensor order in (4.2)–(4.5) maps by the linear spherical transpose to the tensor-reversed factor. The standard unitary dual functor in A1 preserves dagger under transpose with its unitary tensorators, so the displayed rescaling survives the transport. Müger also states the monoidal equivalence explicitly in Remark 7.12, p. 49. [Definition 2.1](https://arxiv.org/pdf/math/0111205v1#page=6) · [Proposition 4.1](https://arxiv.org/pdf/math/0111205v1#page=17) · [Remark 7.12](https://arxiv.org/pdf/math/0111205v1#page=49)

## Step checks

Nested numbers are local to the indicated parent.

| Output and steps | Check |
|---|---|
| HF0 ⟨1⟩1–3 | Drop the zero eigenvalues for every positive exponent, including real interpolation exponents. The top has positive weight. Taking $N\to\infty$ separately at each of $s,t,r$ preserves the Hölder inequality. The fixed-$s$ slope limit equals the extended-real bulk limit, so its lower bound by a finite slope rules out $f=-\infty$. |
| HF0 ⟨1⟩4, HF1 ⟨1⟩1–3 | The chord at $n,2n$ gives $\kappa_{2n}\le2\gamma_n$. The two exponent changes in (2) use first the spectrum at $m$ and then the one at $n'$. The term $e^{-\kappa_{2n}/2}$ in the identity for $1+\varepsilon_{2n}$ has the stated sign. The reverse uniform heat comparison uses the finite $w_\nu$ separately. |
| HF2 ⟨1⟩1–4 | Failure at $(1/i,i)$ gives positive $\theta_i$ and the complete $0\le a\le i$ heat window. For fixed $u,v$ it suffices to have $i\ge\max(0,-u)$ and $J_i+v\ge0$. For $u>0$, (3) needs only $w_{n_i}$ and $\theta_i$ and bounds $w_m$ eventually. At the distant $t$, $\kappa_t\le\rho/s_i$ yields $Y\ge-\theta_i$. The proof needs no estimate for $w_t$. |
| HF2 ⟨1⟩5–7 | At fixed $\sigma,x$, choose the small dyadic $\rho$ before the eventual-$i$ count bound. Diagonalise first in $\sigma$, then in $\rho$, retaining every fixed pair. The $\rho/2$ and $\sigma/2$ tests control all escaping trace mass. The least $X$ at $\sigma=1$ can limit to $-1/2$, which still violates CF1. |
| HF3 ⟨1⟩1–5 | $b$ has $M+1$ initial entries of value $\eta$ and blocks of $M$ thereafter, so its sum is $(2M+1)\eta\le1/2$. The induction uses only earlier $\kappa$'s to control the heat at the current size. For $j>M$, all $j-a$ with $0\le a\le M$ are covered and $2^{j-M}m$ belongs to the orbit. For $j\ge j_r\ge M'$ each weighted predecessor index is nonnegative, and induction gives the prefix maximum for $u(j)$. The stated $A_r$ covers that prefix as well. |
| HF4 ⟨1⟩1–3 | The finite prefix before $m$ does not affect summability. The nonnegative quantity $w_n+2\sum_{i\ge0}\kappa_{2^in}$ decreases along the orbit by (3), and its tail sum vanishes. This gives (7) with $\ell=\lim w_n$. |
| HF4 ⟨1⟩4–6 | The orbit has (Decay) by CF3. CF4(ii) gives finite positive-coefficient sums in the unit coordinate, so a positive $\varphi_\alpha$ contradicts the constant diagonal unit limit over all $a$. VR0 bounds every integer $v_p$ by $d_p e^\ell$. Disjoint neighbourhoods of the finitely many shift-fixed candidates can be shrunk so their images meet no other neighbourhood. Compactness puts the forward orbit in their union eventually. Continuity and the shift identity then keep it in one. Each other cluster point has its own open neighbourhood, hence is excluded. The sole cluster point gives convergence of every stated trace coordinate. |
| HF5 ⟨1⟩1–2 | The series remainder $4^{-i}\kappa_{2^in}\le2^{-i}\kappa_n$ tends to zero. The terms of the series are uniformly majorised by $2^{-i}\sup_x\gamma_n(x)$ at each fixed $n$. Continuity of $f$ follows from that of $\Lambda_n,\kappa_n$. A strict threshold crossing uses a fixed $\bar w>\sup_n w_n(x)$. The finite subcover gives one tail bound and continuity gives a common bound on the finite prefix, including $w_\nu$. This yields (H3), while (H1) needs only one fixed size and (H2) is a member hypothesis. |
| HF5 ⟨1⟩3–5 | Divergence of the suprema forces infinitely many attained witnesses at least $n^{-1}$. If all members were summable, the bound at exponent $r+1$ would exclude any witnesses at exponent $r$. (A) and (C) give eventually $r=1$ for the supplied points. (B) gives the existential (c) via (a), with no retention of its points or sizes asserted. The selected member has only the HF4 threshold without further heat information. |
| HF6 ⟨1⟩1–3 | The exponent is $-K\kappa_n+\kappa_{Kn}/K$ and $q_{Kn}(n)\ge1$. The square bound can in fact use $(2K-1)\kappa_n$. A late-size joint test yields a heat bound from bounded $\kappa$ starting at the corresponding late $Kn$, with finitely many early values. |
| HF7 ⟨1⟩1–5 | The horizontal reflection reverses time with the same cut. The four parity images use exactly (L1) and the symmetric edge cup. With the cut before slot $0$, the shifted cap pairing is the usual cap tensor after recutting past slot $0$. $L_u^2A=A$ by the rectangular recut with $R:1\to uu$, so either sign of the one-step bend on $A$ is the same. The unit cap norm per pair is $d_u$, so $P^*P$ acts by $d_u^{2n}$ on the range of $B$. For the possible trivial input the unit row of $C$ follows directly from A52.1 with $\mathbf d=(1)$. |
| HF7.1 ⟨1⟩1–2 | $A,B\ge\eta^n1$ gives $T\ge\eta^{2n}1$ and a nonzero unit-puncture space. VR0(iv) covers the specified sizes. For fixed orbit, the continuous perturbation through $F_0$ stays below the VR3 threshold at one eligible size for all small $s$. VR3.1(iii) then gives the same $v^0$ on that connected interval. |
| HF8 ⟨1⟩1, 4–6 | The two bent multiplications follow from Frobenius and the unit laws. The two norms and the faithful trace force the conjugate-equation change of solution to be unitary. With the tree reduction, the disk has $2n+1$ inputs and outputs, and closure is the left partial trace in A52.1. The adjoint of the second bent identity gives the $\mu$ in (L3). In ⟨1⟩5, naturality at $R$ gives the first slide, naturality at $\mu^*$ gives the second, and $\mu R=\eta$ makes the operator the identity on the stated range. Reflection makes the idempotent self-adjoint. |
| HF8 ⟨1⟩7–9 | The norm is $\mathcal D^{2n}$ at $G_0$ and one at $G_1$. The range in the unit puncture is one-dimensional at both ends. The $q\boxtimes1$ used to distinguish them is simple in $Z(\mathcal E)$ since its central endomorphism algebra is that of $q$. Equivariance of a map $\eta f$ at the summands $i\boxtimes\bar i$ makes $f:q\to1$ central, hence zero. At $n=1$ each mixed term in the unit matrix element contracts a single tree and has value $\mathcal D$. For the two pure terms the values are $\mathcal D^2$ and $\mathcal D$, respectively. Given these calculations, VR3.1(iii) uses $\varepsilon_0(\mathcal E)$ and starts at $2\nu$. HF4 then forces any summable selected member to have $v_1\ge2$. |
| HF9 ⟨1⟩1 | The closures of the tails of the witnesses are nonempty closed sets with the finite intersection property. Their intersection consists of the points whose neighbourhoods contain infinitely many witnesses indexed by distinct sizes. Each fixed heat inequality is eventually closed along those tails. A summable cluster point gives a neighbourhood with the single HF3 crossing, whose $r+1$ rate contradicts the moving $n^{-r}$ bound. CF3 then gives the strict floor, including at $\nu$. |
| HF9 ⟨1⟩2–4 | $2^{-i}n_i$ may equal the first size, so there is no heat test there. For each fixed $u<0$, eventually $i>|u|$, placing the size in $2\mathcal N_i$. For $u\ge0$ use the size $n_i/2$ and (3). At fixed $\rho\le\min(\sigma,1/2)$, $Q_t(m)\le Q_t(t/2)$ and the exponential with $\kappa_t$ tends to one before any change in $\rho$. This bounds the eventual count by $k$, including integral $1+E$. CF1 at $(\sigma,\rho)=(1/2,1)$ gives the limit at the exit rectangle, bounded above by $k$. |
| HF9 ⟨1⟩5–6 | Non-integrality is used for $\delta=1+E-k>0$ in (iii), and is unnecessary in (ii). Only finitely many exits lack $M$ predecessors. Unbounded exits give unbounded predecessor sizes because $n'\ge2^{-M}n$. The past condition at $n'=\nu$ is vacuous. The finite-exit argument takes the first violation in $2\mathcal N$, where $\varepsilon$ is defined. |
| HF10 ⟨1⟩1–4, HF10.1 ⟨1⟩1–2 | In (i) the area cancels and (3) makes the terminal $4^{-h}w_{2^hl}$ vanish at fixed $l$. In (ii) the high-level contribution contracts by at least a factor two, so each residue class of indices mod $s$ is controlled by one of the finite initial squares. The converse counts levels at $e\le\kappa_l+\eta$ by their weights. In (iii) the power comparison at $t=Kl$ uses exponent $K^2=m/l$. The bulk term cancels, leaving $K^3\kappa_l-\kappa_m/K$. For HF10.1, $l=K^{-2}m$ is in the tested prefix when $K^2\nu\le m\le n$. The remaining sizes in $2\mathcal N$ are finitely many, so (H1) supplies one common $E$ together with the explicit bound. |

## Findings

1. **Error.** local-rules.md, HF7.1 statement and ⟨1⟩1, and the README HF7.1 row. The statement invokes HF5 for every choice $0<\eta<R_0$. HF5 assumes a nonempty family, and the proof already uses that qualification. The admissible set can be empty, as referee argument A shows for arbitrary nontrivial $\mathcal C$. State compactness and convexity for all bounds and application of HF5 for nonempty sets. In the last clause fix the orbit before choosing small $\eta$ and large $R_0$, since ⟨1⟩2 tests one size of that orbit.

2. **Gap.** local-rules.md, HF8 ⟨1⟩2 and its uses at ⟨1⟩3–4 and ⟨1⟩8 ⟨2⟩2. The proof names an induction without stating the reduction, its treatment of zero-input or zero-output branches, or the boundary bending that returns the formula in the original order. In particular, the row equality and the two mixed terms both depend on this step. Replace the proof by a rooted-tree reduction such as referee argument B. The rest of the endpoint and connected-family argument is valid given that reduction. The final module-category interpretation is outside the proof of (i)–(iii) and can be omitted from the result.

3. **Minor.** local-rules.md, HF7 reflection inputs and ⟨1⟩1–3, ⟨1⟩5. Give the reflection identities and the convention for two edges at a period of length two. Specify the fixed seam and the inverse-quarter-turn case of A52.1 explicitly, so no relation $C^2=1$ on arbitrary vectors is needed. Referee argument C supplies these details. The factor $d_u^{2n}$ is correct for the unnormalised two-cup coupon.

4. **Minor.** proof.md, HF2 ⟨1⟩5 ⟨2⟩3 and ⟨1⟩6, and HF9(ii) ⟨1⟩4 ⟨2⟩1. Ordered lists can have changing length, and the prelimit $Y$'s can be negative. Pad missing ranks with $+\infty$ and a dummy weight, and take limits in the extended interval with a common lower bound. Restrict weights to finite limiting ranks after extraction. Referee argument D spells out the tail and integer-count steps, including the case where $1+E$ is integral.

5. **Wording.** proof.md, HF4 after ⟨1⟩6, and README opening, HF4 row and PR156 comparison. The unbounded-heat line says “and no positive lower bound,” and the opening says the selected member “need not have” a floor. The proofs leave both the existence of unbounded-heat non-summable orbits and the behaviour of their infimum open. Say that the pointwise bound is all that is proved in that case. The one-$E$ past condition is sufficient for the floor conclusion. The guide should state convergence of the normalised traces at fixed dyadic aspects and say that bounded $w$ gives a floor, without claiming it is necessary.

6. **Wording.** proof.md, HF6 statement and consequence. VR5(a) is an asymptotic strict condition. The substitution $\delta=\mathcal D-2+\delta'$ identifies the finite-size inequality when $0<\delta'\le1$. A common late-size slack below $2$ is the setting for comparison with VR5(a) and VR5.1. The proof of HF6 supplies its own heat equivalence under the potentially weaker late-size slack below $\mathcal D$. State that distinction in the cross-reference.

7. **Wording.** README, opening and HF9–HF10 rows. Add the inverse-power lower bound to the moving witnesses in the opening. In the HF9 row quantify past and resulting heat over $2\mathcal N$, and the floor over $\mathcal N$. These ranges are already correct in the hypotheses paragraph. Specify the uniformly bounded weighted count at one fixed $\eta>0$ in HF10(ii), and add an HF10.1 row with the uniform past rectangle and $\kappa$ bounds and the moving lower bound at the witness size.

8. **Wording.** README, provenance and constants, and proof.md, inputs table. The second module's hash and the cited origins of HF7.1, HF9, HF10, HF10.1 and the sharpened witness tests check out. Its overlapping arguments assume finite $f$ and concern the two-norm control, heat propagation, the return estimate, the summability dichotomy and family selection. The module does not prove convexity or the unique limit vector in HF4(iii). List the overlap explicitly. In the inputs table state that CF0 and CF2 are not invoked as theorems, since §4 explicitly follows CF2's argument. In the guide list the dependence of $A_r$ on $r$, as in HF3.

## Referee additions for author check

### A. HF7.1 nonemptiness obstruction and scope

**Inputs.** HF7.1, and the quarter-turn identity $S(1)=RR^*$ from VR0(iv) ⟨1⟩4. Use the operator norm on $\operatorname{End}(uu)$ and its induced norm on the real-linear map $S$.

**Output.** For every eligible $u$ and $\eta>0$, there is an interval of $R_0>\eta$ for which the admissible set is empty. The proof's HF5 application is valid for nonempty sets.

**⟨1⟩1.** $b:=\|1-RR^*\|>0$.

**Proof.** The generation hypothesis and nontriviality give $u=1\oplus w$ with $w\ne0$, so $d_u>1$. The operator $RR^*$ acts on the nonzero range of $R$ by $d_u$.

**⟨1⟩2.** Every admissible $F$ satisfies $\eta b\le(1+\|S\|)(R_0-\eta)$.

**Proof.** The order bounds give $\|F-\eta1\|\le R_0-\eta$. As $S(F)=F$, the difference $(F-\eta1)-S(F-\eta1)$ equals $\eta(RR^*-1)$. Apply the triangle inequality.

**⟨1⟩3. QED.** For $0<R_0-\eta<\eta b/(1+\|S\|)$, ⟨1⟩2 is impossible. When the set is nonempty HF7.1 ⟨1⟩1 verifies HF5. On each fixed orbit its contracting member exists for the bounds in ⟨1⟩2 of the submission.

### B. Replacement for HF8 ⟨1⟩2

**Inputs.** The special dagger Frobenius algebra (L2), the symmetric cup from HF8 ⟨1⟩1, and the standard planar duality convention (T) in A1 §1 and the rectangular recut in A47.1 ⟨1⟩2 ⟨2⟩2. Write $A=\mathcal A$, so the tensor powers below are powers of the strand. Use the same $\Delta_j$ as in HF8.

**Output.** A connected planar tree with $a$ inputs and $b$ outputs evaluates to $\Delta_b\Delta_a^*$, with value $\mathcal D$ in the closed case.

**⟨1⟩1.** For all integers $r,s\ge0$, $(\Delta_r\otimes\Delta_s)\mu^*=\Delta_{r+s}$.

**Proof.** For $r,s\ge1$, coassociativity identifies every ordered binary iteration of $\mu^*$ with the defining left-associated one. This follows by successively moving each right-hand split to the left by $(1\otimes\mu^*)\mu^*=(\mu^*\otimes1)\mu^*$. For one index zero the corresponding counit law deletes its branch. When both indices are zero, $(\eta^*\otimes\eta^*)\mu^*=\eta^*=\Delta_0$ by the counit law followed by $\eta^*$.

**⟨1⟩2.** An internal trivalent vertex read with any incident leg as input has value $\mu^*$ in the outgoing cyclic order. An internal univalent vertex read with an incoming leg is $\eta^*$.

**Proof.** The two other single-input readings of $\mu$ are $(\mu\otimes1)(1\otimes R)$ and $(1\otimes\mu)(R\otimes1)$, both $\mu^*$ by HF8 ⟨1⟩1. Reading $\mu^*$ with its input bent out gives $\beta=(1\otimes\mu^*)R=(\mu^*\otimes1)R$ by coassociativity. At the unit puncture $L_A R=R$ by the zigzags. The rectangular recut at $\mu^*:A\to A^2$ now gives $L_A^2\beta=(1\otimes\mu^*)L_A R=\beta$. As $L_A^3=1$ on $\operatorname{Hom}(1,A^3)$ by A1 items 3–4, $L_A\beta=\beta$. Hence unbending any one of the three legs gives the same single-input reading $\mu^*$. For a leaf the identity $R^*(\eta\otimes1)=R^*(1\otimes\eta)=\eta^*$ follows from $R^*=\eta^*\mu$ and the unit laws.

**⟨1⟩3.** A tree read from one incoming boundary leg toward $j$ outgoing boundary legs evaluates to $\Delta_j$.

**Proof.** Expand cups and caps by $R=\mu^*\eta$ and its adjoint. This replaces each by a local tree with the same boundary. Orient the internal edges away from the single incoming leg and read each vertex as in ⟨1⟩2. For a bare outgoing edge the value is $\Delta_1=1$. A terminal counit gives $\Delta_0$. At a branch with $r,s$ outgoing boundary legs in its two ordered subtrees, the induction values compose to $(\Delta_r\otimes\Delta_s)\mu^*$, which is $\Delta_{r+s}$ by ⟨1⟩1. These are all vertex types in the rooted tree.

**⟨1⟩4.** A tree with $j\ge1$ boundary legs, all read as outgoing, evaluates to $\Delta_j\eta$. A closed tree evaluates to $\mathcal D$.

**Proof.** For $j\ge1$, bend the first boundary leg to be incoming and use ⟨1⟩3 with $j-1$ outgoing legs. Undoing the bend gives $(1\otimes\Delta_{j-1})R=\Delta_j\eta$ by ⟨1⟩1. A closed finite tree after cup expansion has a univalent vertex, which can serve as root. Read its edge outward from that vertex, so it supplies $\eta$, and apply ⟨1⟩3 to the remainder with $j=0$. The scalar is $\eta^*\eta=\mathcal D$.

**⟨1⟩5.** Bending all $a$ inputs of $\Delta_b\Delta_a^*$ to the output side gives $\Delta_{a+b}\eta$ in the same cyclic order.

**Proof.** For the transpose of $\mu$, the nested cup gives $(1_{A^2}\otimes\mu)R_{A^2}=(1_A\otimes\mu^*)R=(\mu^*\otimes1_A)R$, using HF8 ⟨1⟩1 and coassociativity. By (T) this says $\mu^\vee=\mu^*$. The leaf identity in ⟨1⟩2 and the zigzags give $(\eta^*)^\vee=\eta$. Transpose reverses composition and tensor order, so $(\Delta_a^*)^\vee=\Delta_a$ by coassociativity, including $a=0,1$. Therefore the all-outward bend of $\Delta_b\Delta_a^*$ is $(\Delta_a\otimes\Delta_b)R=\Delta_{a+b}\eta$ by ⟨1⟩1.

**⟨1⟩6. QED.** For $a+b>0$, ⟨1⟩4 and ⟨1⟩5 agree in the all-outgoing order, and the bends are invertible. For $a=b=0$ the scalar in ⟨1⟩4 equals $\Delta_0\Delta_0^*$.

### C. Additions to HF7 reflection and cut conventions

**Inputs.** HF7 geometry, A1 §1 and items 1, 3 and 4, and A52.1 ⟨1⟩1. Let $U=u^{\otimes4}$ with its nested standard cup.

**Output.** The reflection relations and turn identity, including period two in either direction.

**⟨1⟩1.** The order reversal $JG=(1_U\otimes G^*)R_U$ is antiunitary and $J^2=1$.

**Proof.** The nested cups are symmetric in the conjugate-equation sense since both cups for $u$ are $R$. A1 §1 (P) gives $(JG)^*JH=\operatorname{Tr}_U(GH^*)=H^*G$ by cyclicity. Applying the formula twice gives $(1_U\otimes R_U^*)(R_U\otimes G)=G$ by the zigzag.

**⟨1⟩2.** $J\mathsf rJ=\mathsf r^{-1}$, and products $J\mathsf r^j$ realise the four leg reflections with relations (L1).

**Proof.** In A1's first-to-last bend at the unit puncture, reflection reverses the order of the four slots and interchanges the cap that removes the first leg and the cup that reinserts it at the last. The reflected bend removes the last leg and reinserts it at the first. Its composite with the original bend is the identity by the two zigzags. A1 item 4 gives $\mathsf r^4=1$ at the unit puncture. Thus rotation and order reversal compose by the dihedral relations, and the indicated permutations give (L1).

**⟨1⟩3.** The periodic diagram gives $Z(m,n)=CZ(n,m)$ and the reversed relation for all $n,m\ge1$.

**Proof.** Define the grid as the quotient of the square grid in the plane, retaining both edges between two vertices if a period is two. A cut between columns misses the vertices, and horizontal reflection between the two rows keeps this cut. A52.1 ⟨1⟩1 then gives the adjoint, using the inverse seam passage for the reflected band. The two-row trace is the torus evaluation. The parity calculation in HF7 ⟨1⟩2 establishes the quarter-turn identity on that quotient. If the convention for $C$ uses the inverse quarter turn, its diagram identity also follows from invariance under the forward turn applied to the swapped periods. In either convention A52.1 gives $Z(m,n)=CZ(n,m)$, and applying it with $n,m$ interchanged gives the other identity.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3 justify the reflections and seam conventions used by HF7. In particular at period two, the two edges between the vertices retain the interior contraction and the seam contraction separately.

### D. Extraction details for HF2 ⟨1⟩5–6 and HF9(ii) ⟨1⟩4 ⟨2⟩1

**Inputs.** The two representations in (5) or (9), the lower bounds on the prelimit levels, the eventual bounds on the transforms at all fixed pairs and the unit bottom rank from the respective preceding steps.

**Output.** One subsequence giving all the listed limit sums, with the respective finite unit rank bounds.

**⟨1⟩1.** The unit count below any fixed $x$ is eventually at most $k=\lfloor1+E\rfloor$ in HF9(ii) and at most $k=\lfloor e^{\bar w+1}\rfloor$ in HF2.

**Proof.** At fixed $\sigma,x$, in HF9(ii) the count is at most $e^{\rho x}W(m,t)$. Choose a positive dyadic $\rho\le\min(\sigma,1/2)$ so $e^{\rho x}(1+E)<k+1$. HF9 ⟨1⟩3 gives the strict eventual bound by $k+1$, so integrality gives $k$. For HF2 choose fixed dyadic $\rho>0$ with $e^{\rho(x+\bar K(\sigma))+\bar w+1}<k+1$ and use HF2 ⟨1⟩5 ⟨2⟩1.

**⟨1⟩2.** After one diagonal extraction, all ordered ranks and weights have limits and the finite joint lists are locally finite at each $\rho$.

**Proof.** Pad missing ranks at $+\infty$, with weight $1=d_1$ on the joint side. At each fixed $\sigma,\rho$, eventual lower bounds give compact extended intervals for the entries, and joint weights lie in a fixed finite set. Extract first for unit ranks over all $\sigma$, then for joint ranks and weights over all $\rho$. By ⟨1⟩1 the unit ranks above $k$ tend to infinity. The least unit rank has a finite limit by the bound on $\kappa_m/\sigma$ in HF9 or $K_i(\sigma)$ in HF2. On the joint side the count below any fixed $y$ is bounded by $e^y$ times the transform at $(1,\rho)$. Applying that count at $y+1$ also bounds the number of ranks with limit at most $y$. Each finite joint limiting rank is nonnegative by the vanishing lower bound on the negative part.

**⟨1⟩3. QED.** At fixed $\sigma,\rho$, take a positive cutoff missing the finite limiting levels. The finitely many entries below it converge by ⟨1⟩2 and the local count bounds. Above the cutoff $x$, the trace mass is bounded by $e^{-\rho x/2}$ times the unit transform at $\rho/2$, and on the joint side by $e^{-\sigma x/2}$ times the joint transform at $\sigma/2$. The bounds are eventual at each fixed pair. Sending the cutoff to infinity after taking the finite-rank limits gives equality of the finite transforms at every dyadic pair on the same extracted subsequence, as required by CF1.

## Scope and limits

I checked the pinned statements and their use of the listed imports. I checked the second module's hash and overlap with the submission for attribution, without refereeing the module itself. Its additional claims and interpretations are outside this verdict. I did not re-referee the full imported papers or studies, perform numerical tests, or check any theorem on marked operations or continuum limits. The numbered proofs have traceable scopes and QED steps. Findings 2–4 identify where an argument or convention needs to be written out. The referee arguments above are additions for author cross-review.

The analytic bounds treat supplied exactly turned closed spectra for an arbitrary nontrivial unitary fusion category. The local-rule checks give closed transfer identities with the stated cup input. HF8's two-end argument concerns only the enveloping category and leaves summability undecided for the selected member. These constructions establish no family with the moving lower bounds that drive selection in HF5, HF9 or HF10.1. Uniform joint-vacuum slack, the spatial marks and their products, a local readout and a conformal fixed point remain open here.

The guide’s open questions have the right scope. The existence of moving witnesses on the given category, the possibility of unbounded heat in a non-summable orbit and the nature of the member selected by the two-end argument remain undecided.

*Signed 23 December 2026 · gpt-6.2-sol · SHA-256 proof.md c4cad9819c225458b9a0e354f880bf5505f179ad5b3c7a74895faadd4eb651d3 · local-rules.md d68ee78431b76fab8411eca6b652d2db184eb54e3b43e882938d2e400ed7ea5b · README.md 75fef21e5668ab0c149d4b675c7971a3a81c4e64673ee7f65fdf5f6c407cf0ca*

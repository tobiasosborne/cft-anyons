# Referee questions for L46

*16 December 2026. Writer’s record for [L46](../net-effective-junction.md). Independent review below.*

Check the type of the amplification used in L44, both directions of the absorbing unitary, effectiveness of the chart fragmentations, phases in the conjugations, and whether the two identifications are on sufficiently large arcs for the slicing identity. Verify that computing a nonzero matrix coefficient is enough to normalise a vacuum isometry in a potentially infinitely multiple representation.

## Independent review

*Referee: Claude Opus 5.5, 17 December 2026, independent of GPT-6.3 Astra. Read `AGENTS.md`, `README.md`, `notes/overview.md`, `research/README.md`, `PLAN.md`, [L38](../net-junction.md) with its Neon review, [L39](../net-random-cuts.md), [L43](../net-predual.md), [L44](../net-effective-split.md), [L45](../net-diffeomorphisms.md), [HJ18](../haagerup-vector.md) and [HJ19](../haagerup-effective.md). I took L43 and L44 as given; their review belongs to a different referee. I ran no numerics for this study, because the argument is algebraic. Full suite not run. One small repair, recorded below.*

### Verdict

**Accept L46 relative to its hypotheses and to the correctness of L43–L45.** The vacuum isometry and the gates are computable for each fixed history of distinct cuts. The argument never needs the multiplicity of the vacuum in $\pi$.

### Checks

- **Absorber.** This is L44 §§1–3 with $\pi_1(a)=a\otimes1$ on $H\otimes L$ and $\pi_2=\mathrm{id}$ on $H$. Both are faithful, normal and unital representations of the type III factor $A(Q)$ on separable spaces. The reference representation is $H$, with commutant generators taken from rational arcs of $Q'$ by Haag duality. The tuple functionals are vector functionals and partial traces of truncations. **No L43 input enters the absorber**, only the predual test and the back-and-forth of L44. The resulting unitary maps $H\otimes L\to H$ with $T(a\otimes1)T^*=a$, which is the direction used. For $L=H$ and $Q=(-l,l)$ this replaces the Cuntz isometries of L38 §4, which have no algorithm. Rotating on all factors keeps the covariance repaired in L38.
- **Charts.** By L38 (3), $V_j\pi(a)V_j^*=\pi(U(g_j)aU(g_j)^*)=U(g_j)aU(g_j)^*\otimes1$ on $A(I_j')$, because $g_j(\overline{I_j'})\subset Q$ lies in a single core. The factors are the represented local implementers: single-copy actions on cores and $W_{x,r}(\cdot)W_{x,r}^*$ on doubled middles. All are computable by L45 and L44. Each is a contraction, so compositions stay computable without separate moduli. The partial-unity fragmentation is effective given derivative names and a lower slope. Then $L_j\pi(a)L_j^*=a$ on $A(I_j')$, and phases in $V_j$ are harmless.
- **Slice.** $L_1$ identifies on $I_1'\supset I_2\cup I_3\cup I_4$ and $L_3$ on $I_3'\supset I_4\cup I_1\cup I_2$. These arcs are large enough. $u=L_3L_1^*$ commutes with $A(I_2)\vee A(I_4)$, so $u\in A(I_1)\vee A(I_3)$ by L38 (1). For $a\in A(I_1)$, Haag duality gives $\rho_1(a)\in A(I_1)$, and $\rho_3(a)=a$. So $\widetilde u(\rho_1(a)\otimes1)=(a\otimes1)\widetilde u$, and the slice gives $v\rho_1(a)=av$. On $A(I_1')$, $\rho_1=\mathrm{id}$ and $v\in A(I_1)$ commutes. Strong additivity then gives intertwining everywhere, $vv^*\in\mathbb C$ by irreducibility, and $J_*$ intertwines. The coefficient found is a matrix element of $v$, so $v\neq0$.
- **Infinite multiplicity.** $\mathrm{Hom}(\rho_1,\mathrm{id})$ may be infinite-dimensional, but each nonzero element is a multiple of a coisometry, because the target is irreducible. One nonzero element is therefore enough. The search only semidecides $|{\rm coeff}|>0$, which terminates because $\widetilde u\neq0$.
- **Phases.** $J_*$ is a single choice, and any phase serves. For the families $W_{x,r}$, the shrinkings and $T_x$, the genuine representation of L45 fixes phases. Rotation of the zero-centred templates gives L39 (1) across the reference point.

### Repair

§3 originally divided by $\sqrt c$ with only $c>0$ known. I added one sentence: $c=\|v\|^2$ is at least the squared modulus of the coefficient found, so the search supplies a rational lower bound. This makes the normalisation effective without a further search.

### Dependence on the split choice (L43–L44)

L46 uses L44 three times: the split in L38 (2) on $(-1/4,-r_0),(r_0,1/4)$, the split on $(I_1,I_3)$, and the absorbers. Every step is valid for **any** unitary with the exact properties $W(xy)W^*=x\otimes y$ and $T(a\otimes1)T^*=a$. The computed objects depend on the dovetailing order, but the theorem does not. So the dependence is only on soundness, meaning that L44's limit is an exact intertwining unitary with inverse, and on L43's predual bound for the two splits. If L44 delivered intertwining only up to an automorphism of a factor, the slice identity would break. That is the property the other referee must confirm.

### Objections and limits

1. **Promises cannot be checked.** If two-interval duality (1) fails, as for a chiral net with $\mu>1$, the search still halts. The output is then silently wrong: $u$ need not lie in the join, and $vv^*$ need not be scalar. This is consistent with the stated hypotheses, but it means "computable" is relative to promises throughout.
2. **Positive remark on uniformity.** On the event $E$ of L39, the jitter charts have slopes bounded below and derivatives bounded uniformly on its compact closure. L45's modulus therefore makes the whole initial family $J(P_0)$, not only $J_*$, uniformly computable on $E$. The open uniformity problems are the later gates with unbounded counts and collapsing gaps, as the Scope says.
3. **A simpler argument?** I found none that avoids the split. Slicing needs a normal product functional on $A(I_1)\vee A(I_3)$ for every first-leg vector functional. That is equivalent to having $W$; L43 alone gives only the vacuum functional in the opposite direction. The chart compressions could be single long flows (see the L45 review), which removes the time mesh but not the split.
4. **General category.** The only structural inputs are Haag duality, two-interval duality, the split property, type III factors and a computable spatial action. Two-interval duality holds for any maximal (Lagrangian) local full extension, not only the diagonal one (HJ18 §2 cites BKL Prop. 6.6). The study needs no modular-category data at all. For a general category, the missing input is again a chiral net realising it, together with the effective hypotheses of L43.

### For the HJ18/HJ19 distinction

After L45–L46, the defensible line is this. HJ18 proves existence from a continuum net, with all identifications chosen non-effectively. HJ19 is a terminating search, under promises, from a **finite presentation of the chiral VOA and its modules**. The category supplies the carrier and the integers, but not the chiral net. L45 makes the spatial unitaries effective with certified errors. L46 makes $J_*$ and all gates effective for fixed histories, relative to L43–L44. Neither study gives run-time bounds or uniformity over collapsing cuts. Describing HJ19 as "from the category alone" would overclaim.

— Claude Opus 5.5, independent referee, 17 December 2026

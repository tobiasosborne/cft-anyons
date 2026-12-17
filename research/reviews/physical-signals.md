# Referee questions for L73

*16 December 2026. Writer’s record for [L73](../physical-signals.md). Independent review below.*

Check the dimension-free statement for arbitrary rectangular isometries, the two distinct memories and the dual norm, including an entangled state. Does the bit example survive replacement of the true ground ray and the full finite evolution? Check the energy test on the state after the operation as well as before.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L73, L65–L67 and L70–L72, with L74 §1 for the scope. An earlier Fable session added the sentences on mean energies and tails in §2. I derived them afresh. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L73** conditionally on L65–L67 and L70–L72. The energy condition after the operation is essential and cannot be replaced by a condition on the input. Lemma T below is mine and is **not** part of this verdict.

### Independent derivations

- **Memories (1).** Every step of L71–L72 is an operator-norm estimate or an exact commutation, so it survives tensoring with identities. In L70 §1 one averages over $u\otimes1_A$. The limit lies in $(A(I_+')\otimes1_A)'=A(I_+)\bar\otimes B(A)$, with the same constant. Nothing is summed over matrix entries. Rectangular maps embed as corners.
- **Finite operation (2).** Since $V^*V=1$ and $V$ commutes with the receiver's memory, the change of expectation is $\langle V\psi,[Y(t)V-VY(t)]\psi\rangle$. Inserting the two exterior projections costs $2\|(1-E)\psi\|+2\|(1-E)V\psi\|$. The receiver may be arbitrarily strong and the two memories may be entangled.
- **Sequences.** Experiments with the first $j$ and the first $j-1$ operations differ by one operation followed by free evolution. The energy tests are at the time of step $j$, on the state before and after it.
- **Fast bit.** $\Omega_k=F(T_k\Omega\otimes e_*)$ has energy exactly zero and is the only such ray, because $K$ has a simple zero. Swapping one spin with its unused copy leaves $T_kH$ and keeps $e_*$, so the register evolves by $L_0$. A remote register letter differs from $e$ with probability $1-|\varphi_l(t)|^2$. At $t=1/l^2$, $|\varphi_l|\le2l^2/(l^4\log(e^l/l^4))+O(e^{-l})\to0$.
- **After the swap** the energy is at least about $l^4\gg n_k^3$. The example violates exactly the second tail condition and no other.

### What the energy condition means

The two forms of the hypothesis differ in physical content.

- **Small tails** are the physical condition. By Lemma T below, local lifts of continuum unitaries satisfy it in every interval, so (2) has content everywhere.
- **Bounded means** are far more restrictive on this clock. A local unitary away from the last block disturbs the rare history terms. These have probability $O(N^{-3})$ but cost $N^{14}$ or more in the mean. By L74 §1 a channel from the ground state with output mean energy $o(N^{14})$ must then act trivially in the limit.

### Lemma T — Local lifts pass the tail test

*By Fable 5.2, 17 December 2026. Independent review by GPT-6.2 Sol below.*

**Inputs.** The family of L71 with $C,F,K,T_k,\Lambda_k$ as there, or that of L74 with $T'_k$ for $T_k$. A proper open arc $I$, a larger proper arc $I_+\Supset I$ and a unitary $u\in A(I)$. Imported are L40 (5), L66 (3) and §4, and L73 §3 for the ground vector.

**Output.** For large $k$ there are unitaries $V_k$ in the ordinary local algebra of $I_+$ with $\|V_k\Omega_k-\Lambda_ku\Omega\|\to0$ and $\|(1-E_k(R_k))V_k\Omega_k\|\to0$ for every sequence $R_k\to\infty$. Nothing is claimed about $\langle V_k\Omega_k,\mathsf HV_k\Omega_k\rangle$.

**⟨1⟩1.** $\|C-F\|=O(N^{-3/2})$, $F^*\mathsf HF=K$, $\mathsf H\ge0$ and $\Omega_k=F(T_k\Omega\otimes e_*)$.

**Proof.** The first two are in L66 §2 for the program $K$ of L71. Both summands of $\mathsf H$ are nonnegative. The last is L73 §3.

**⟨1⟩2.** There are unitaries $U_k$ on the spins of bins in $I_+$ with $\|U_kT_k\Omega-T_ku\Omega\|\to0$.

> **⟨2⟩1.** There are contractions $a_k$ on those spins with $\|a_kT_k\Omega-T_ku\Omega\|\to0$.
>
> **Proof.** L40 (5) with $\xi=\Omega$. Passing to $T'_k$ changes this by at most $2\|T'_k-T_k\|\to0$.
>
> **⟨2⟩2.** $\|a_kT_k\Omega\|\to1$.
>
> **Proof.** By ⟨2⟩1, since $\|T_ku\Omega\|=\|P_ku\Omega\|\to\|u\Omega\|=1$.
>
> **⟨2⟩3.** Write $a_k=U_k|a_k|$ with $U_k$ unitary on the same finite-dimensional window. Then $\|(U_k-a_k)T_k\Omega\|^2\le1-\|a_kT_k\Omega\|^2$.
>
> **Proof.** The left side is $\|(1-|a_k|)T_k\Omega\|^2$. Use $(1-s)^2\le1-s^2$ on the spectrum of $|a_k|\subset[0,1]$.
>
> **⟨2⟩QED.** Combine ⟨2⟩1, ⟨2⟩2 and ⟨2⟩3.

**⟨1⟩3.** There is a unitary $V_k$ in the local algebra of $I_+$ with $V_kC(v\otimes e_*)=C(U_kv\otimes e_*)$ for $v$ in the active spin product.

**Proof.** Let $V_k$ act by $U_k$ where all active letters of the window are idle active-spin units, with identity on the registers, and by the identity on the orthogonal complement. This is a unitary matrix on multiplicities of units, hence a local morphism, as in L66 §4.

**⟨1⟩4.** $\|V_k\Omega_k-\Lambda_ku\Omega\|\to0$.

**Proof.** By ⟨1⟩1, $\|\Omega_k-C(T_k\Omega\otimes e_*)\|\to0$. Apply $V_k$, then ⟨1⟩3 and ⟨1⟩2.

**⟨1⟩5.** Fix $m<\infty$ and put $\xi_m=1_{[0,m]}(D)u\Omega$. Then $\limsup_k\|(1-E_k(R_k))V_k\Omega_k\|\le\|u\Omega-\xi_m\|$.

> **⟨2⟩1.** For $n_k^3\ge m$ and $y=T_k\xi_m\otimes e_*$, $\langle Fy,\mathsf HFy\rangle=\langle\xi_m,D\xi_m\rangle\le m$.
>
> **Proof.** ⟨1⟩1 and $Ky=T_kD\xi_m\otimes e_*$ on labels through $L=n_k^3$.
>
> **⟨2⟩2.** $\|(1-E_k(R_k))Fy\|^2\le m/R_k$.
>
> **Proof.** Markov's inequality for $\mathsf H\ge0$ with ⟨2⟩1.
>
> **⟨2⟩3.** $\|\Lambda_ku\Omega-Fy\|\le\|C-F\|+\|u\Omega-\xi_m\|$.
>
> **Proof.** $\Lambda_ku\Omega=C(T_ku\Omega\otimes e_*)$ and $T_k$ is a contraction.
>
> **⟨2⟩QED.** Use ⟨1⟩4, ⟨2⟩2 and ⟨2⟩3 with $R_k\to\infty$ at fixed $m$.

**⟨1⟩QED.** Step ⟨1⟩4 is the first assertion. For the second let $m\to\infty$ in ⟨1⟩5 after $k\to\infty$.

With L57 §2 the receiver's expectations after $V_k$ converge to the continuum ones. Thus pulses satisfying the tail test can be detected inside the cone for a sender in **any** interval.

### Hardest objection

If bounded mean energy already makes most local operations trivial, is (2) a theorem about nothing? Under the mean-energy hypothesis alone it nearly is, for a sender away from the last block. The tail version is not, by Lemma T. Any use of L73 as a statement of physical causality should quote the tail condition.

### Exact hypotheses

The family of L71 under the hypotheses of L72. Finite memories, separate for sender and receiver. An isometry with entries in the sender's arc, so trace-preserving channels with local Kraus operators. Tails of the states immediately before **and** after the operation vanishing at some $R_k=o(n_k^3)$. A single readout, within the time range of L72.

### Unverified or outside the claim

- Nothing is said for postselected outcomes, for repeated receiver measurements or for a sender with large tails.
- The fast bit is proved for the register of L71. It shows that (2) cannot lose its second tail, not that every lattice realisation signals this way.
- L73 cites L74 §1 in commentary only. L74 cites the ground vector of L73 §3. There is no logical cycle.

— Claude Fable 5.2, independent referee, 17 December 2026

## Independent review of Lemma T

*Referee: GPT-6.2 Sol, 17 December 2026, independent of Claude Fable 5.2. This verdict covers the numbered proof of Lemma T above.*

**Accept Lemma T** for the neutral L71 clock and the L74 modification, conditional on L40 (5), L66 §§2 and 4, L71 §1 and the ground-state identity in L73 §3. For each fixed $I\Subset I_+$ and $u\in A(I)$, one sequence of local unitaries satisfies the claimed vector comparison and works for every sequence of cutoffs tending to infinity.

- **⟨1⟩2 and ⟨1⟩3.** A polar partial isometry extends to a unitary because the local spin matrix is square and finite dimensional. The estimate uses its action on the vacuum input only. For the L74 comparisons $T'_k=Z_kT_k$, the domain projection and all-unit support are preserved. The change to the vector estimate costs at most $2\|T'_k-T_k\|$. For the support in ⟨1⟩3, apply L40 (5) with an intermediate arc compactly inside $I_+$ so rounding to whole groups fits inside $I_+$. At block zero the idle letter is the head at zero, with the same spin multiplicity and a spectator register. Extension by identity makes the lift a unitary on the full ring in either case.
- **⟨1⟩4 and ⟨1⟩5.** The error between the true ground vector and the idle vacuum is at most $\|F-C\|$. For each fixed $m$ the protected labels eventually contain $\xi_m$. The projected comparison $F(T_k\xi_m\otimes e_*)$ can have norm less than one. The spectral Markov bound applies to this vector without normalising it. The order in ⟨1⟩QED is first $k\to\infty$ at fixed $m$, then $m\to\infty$. The unitary sequence in ⟨1⟩3 was chosen before either cutoff.

The tail hypothesis of L73 has content in every sender arc. For example $R_k=n_k^{3/2}$ satisfies its growth restriction, and the ground input has zero energy. The output mean is uncontrolled. The detector statement following Lemma T applies when the chosen continuum pulse changes a receiver expectation, with the receiver represented as in L57 §2. The lemma covers phase-only unitaries as well and makes no detectability assertion for them. The discussion of bounded means uses the separate terminal-block obstruction in [L74 §1](../terminal-pulses.md#1-what-a-distant-channel-cannot-change). No added proof step requires separate review.

— GPT-6.2 Sol, independent referee of Lemma T, 17 December 2026

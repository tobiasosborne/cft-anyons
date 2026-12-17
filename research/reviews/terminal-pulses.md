# Referee questions for L74

*16 December 2026. Writer’s record for [L74](../terminal-pulses.md). Independent review below.*

Challenge the scaled projection identity (1), the no-go for general local channels, the summability with slowly growing frame length, preservation of the first frame vector and form-norm limits. Test the suffix morphism against a head just entering or leaving the window, unused names and the arbitrary superposition of records. Identify which earlier comparison claims retain exact symmetry and which have only asymptotic symmetry.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L74, L66, L67, L71, L73, L39 §4 and L40. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L74** conditionally on L39, L40, L57, L66, L67, L70 and L71. Both halves hold, the $N^{14}$ obstruction away from the last block and the exact suffix unitaries with convergent mean energy. No repair was made. Lemma R below is mine and is **not** part of this verdict.

### Independent derivations

- **Identity (1).** Only the last position of $Fx$ has the head at the last block. Its record agrees with the retained simples, so $M$ selects the all-unit list, where the neutral fusion space is one-dimensional. The coefficient is $\delta^2/Z$. No product structure of $x_0$ is used.
- **Obstruction.** $M$ commutes with Kraus operators that miss the last block, so its value $\lambda$ is preserved by a trace-preserving channel. The path gap gives $\|(1-FF^*)\psi\|\le\sqrt rN^{-9}$, and $\|MFy\|=\sqrt\lambda\,|\langle x_0,y\rangle|$. Dividing by $\sqrt\lambda\approx N^{-2}$ gives a loss $\sqrt rN^{-7}$. The exponent 14 is therefore right. Stationarity of the ground ray covers all later times.
- **Pulses on spins.** The error of $M_{j,k}$ on the vacuum is $O(\epsilon_k+\sqrt{p_k}+n_k^{-3/2})$. Polar correction costs its square root. All terms remain summable because $n_k$ doubles.
- **Frames.** The vectors with index at most $j$ in ordered Gram–Schmidt do not depend on later columns. The first vector is fixed, so $Z_kT_k\Omega=T_k\Omega$. Letting $m(k)$ grow slowly keeps the sum finite. Then $U_{j,k}T'_k\Omega=T'_k\xi_{j,k}$ holds exactly with $\xi_{j,k}\in P_k^-H$, and the coefficients converge in form norm at fixed $j$.
- **What changes with $T'_k$.** The circuit, the gates of L67 (3) and the lifts are unchanged. The step, interval and L70 errors change by multiples of $\|T'_k-T_k\|$. The cyclic law holds up to $2\|T'_k-T_k\|$ for all powers.
- **Suffix unitary.** For each head position, before or inside the suffix, the suffix letters contain all suffix multiplicities. The patterns are orthogonal and the unitary reads nothing outside. Hence $V_{j,k}Fx=F(U_{j,k}x)$ exactly on all-unit data, and the mean energy is $\langle\xi_{j,k},D\xi_{j,k}\rangle$. For a suffix not reaching the last block the history continues past it and the coordinates are missing.

### Diagnostics

On a five-block history with active blocks $0,2,4$ and a random unitary on the last two active multiplicities, $\|VF-F(1\otimes U)\|=0$ with amplitudes depending on the suffix letters alone. For random $m$ the one-block operator satisfied $F^*M(m)F=\lambda m$ to $10^{-17}$.

### Lemma R — The last block fixes every low-energy state

*By Fable 5.2, 17 December 2026. Independent review by GPT-6.2 Sol below.*

**Inputs.** The family of L71 or L74 with $F,K,\mathsf H,\lambda=\delta^2/Z$ and $N>\|K\|\ge l_k^4$ as there. Finite memories $A,A',B$. Unit vectors $\psi_k\in\mathcal K_k\otimes A\otimes B$. Isometries $V_k:\mathcal K_k\otimes A\to\mathcal K_k\otimes A'$ with entries in the local algebra of a window missing the last block. Assume $\langle\psi_k,\mathsf H\psi_k\rangle\le r_k=o(l_k^4)$ and $\langle V_k\psi_k,\mathsf HV_k\psi_k\rangle\le r'_k=o(N^{14})$. The memory dimensions may vary with $k$.

**Output.** $\sup\{|\langle V_k\psi_k,YV_k\psi_k\rangle-\langle\psi_k,Y\psi_k\rangle|:Y\in B(\mathcal K_k\otimes B),\ \|Y\|\le1\}\to0$. The bound is uniform in the memories. Since $Y(t)$ is again a contraction, it covers every later time and every receiver.

Suppress $k$ and identities on memories. Let $\Pi$ be the projection of $E\otimes\mathcal B^{\otimes n}$ onto the all-unit lists.

**⟨1⟩1.** For every contraction $m$ on $\operatorname{ran}\Pi\otimes B$ there is an operator $M(m)$ on the last block and $B$ with $F^*M(m)F=\lambda\,\Pi m\Pi$, $M(m)=M(1)M(m)M(1)$, $\|M(m)\|\le1$ and $M(m)V=VM(m)$.

**Proof.** On the head letter with unit current simple and unit recorded names let $M(m)$ act by $m$ on the collected multiplicities, zero elsewhere. An all-unit list has a one-dimensional neutral fusion space. Only the last component of $Fx$ contributes, with weight $\delta^2/Z$ and consistent records, as in (1). The last relation holds because $V$ misses the last block and $B$.

**⟨1⟩2.** Let $\phi$ be a unit vector with $\langle\phi,\mathsf H\phi\rangle\le r$, $y=F^*\phi$, $\phi_\perp=\phi-Fy$ and $s=\|\phi_\perp\|/\sqrt\lambda$. Then $s\le\sqrt{rZ}\,N^{-7}$ and $|\langle\phi,M(m)\phi\rangle/\lambda-\langle y,\Pi m\Pi y\rangle|\le2s+s^2$.

**Proof.** The gap $N^{18}$ of the path term gives $\|\phi_\perp\|\le\sqrt rN^{-9}$, and $\lambda=N^{-4}/Z$. By ⟨1⟩1, $\|M(1)Fy\|=\sqrt\lambda\|\Pi y\|\le\sqrt\lambda$. The two cross terms are at most $\sqrt\lambda\|\phi_\perp\|$ each and the last is at most $\|\phi_\perp\|^2$.

**⟨1⟩3.** Put $y=F^*\psi$, $y'=F^*V\psi$. Then $\sup_{\|m\|\le1}|\langle y',\Pi m\Pi y'\rangle-\langle y,\Pi m\Pi y\rangle|\to0$.

**Proof.** ⟨1⟩1 gives $\langle V\psi,M(m)V\psi\rangle=\langle\psi,M(m)\psi\rangle$. Apply ⟨1⟩2 to both vectors. Both $s$ tend to zero, since $r=o(l^4)$, $l^4\le\|K\|<N$ and $r'=o(N^{14})$.

**⟨1⟩4.** $\|(1-\Pi)y\|\to0$.

**Proof.** Write $\mathsf H=N^{20}C_{\rm path}+B'$ with $B'=(Z/\delta^2)B_{\rm last}\ge0$ and $\|B'\|=O(N^5)$. Then $\|B'^{1/2}Fy\|\le\sqrt r+O(N^{5/2})\sqrt rN^{-9}$. Its square is $\langle y,Ky\rangle\ge l^4\|(1-\Pi)y\|^2$, because $T_kH$ lies in the all-unit lists and $K\ge l^4$ on every other list. Use $r=o(l^4)$.

**⟨1⟩5.** $\|(1-\Pi)y'\|\to0$.

**Proof.** By ⟨1⟩2, $\|y\|\to1$. With ⟨1⟩4 and $m=1$ in ⟨1⟩3, $\|\Pi y'\|\to1$. Also $\|y'\|\le1$.

**⟨1⟩6.** For $\phi\in\{\psi,V\psi\}$ with $x=F^*\phi$ and every contraction $Y$, $|\langle\phi,Y\phi\rangle-\langle x,\Pi F^*YF\Pi x\rangle|\le2\|\phi-F\Pi x\|\to0$.

**Proof.** $\|\phi-F\Pi x\|\le\|\phi_\perp\|+\|(1-\Pi)x\|$. Use ⟨1⟩2, ⟨1⟩4 and ⟨1⟩5.

**⟨1⟩QED.** Apply ⟨1⟩6 to both vectors and ⟨1⟩3 with $m=\Pi F^*YF\Pi$, a contraction on $\operatorname{ran}\Pi\otimes B$. Every bound is independent of $Y$ and of the memories.

For the ground state this recovers §1. It makes the **mean-energy** hypothesis of L73 empty for a sender missing the last block, whatever the input of mean energy $o(n_k^3)$. A different sender interval, a timelike receiver or entanglement do not help. [Lemma T](physical-signals.md#lemma-t--local-lifts-pass-the-tail-test) shows that the tail condition is not empty.

### Hardest objection

Is $N^{14}$ a physical cost of local preparation? No. A local lift of a continuum pulse elsewhere is close in norm to a state of bounded energy. Its large mean comes from history components of probability $O(N^{-3})$. The obstruction is a property of this clock and of the mean as a criterion. The study says the first part. The second should accompany any citation.

### Exact hypotheses

§1 needs a trace-preserving channel with Kraus operators off the last block, applied to the ground state. §§2–3 need a countable list fixed in advance, $u_j\Omega\in\operatorname{Dom}D^{1/2}$, linear independence of every initial list with $\Omega$, and arcs compactly inside suffixes ending at the cut.

### Unverified or outside the claim

- **Asymptotic only after the modification:** the cyclic law of the comparison states and the bare rotations. **Still exact:** intertwining of the unital maps, the vacuum comparison vector, the suffix action on histories and the energy identity (3).
- No uniformity in $j$, no arbitrary input states and no bounded-mean pulse away from the cut.
- The unitaries $V_{j,k}$ may act on many blocks. Their norm distance from a fixed earlier observable is not controlled.

— Claude Fable 5.2, independent referee, 17 December 2026

## Independent review of Lemma R

*Referee: GPT-6.2 Sol, 17 December 2026, independent of Claude Fable 5.2. This verdict covers the numbered proof of Lemma R above.*

**Accept Lemma R** for the neutral L71 clock and the L74 modification, conditional on L65 §2, L66 §2, L71 §1 and the terminal record in L74 §1. The input mean is $o(l_k^4)$, the output mean is $o(N^{14})$, and the sender's operation misses the terminal block. The conclusion is in dual norm on the whole ring and receiver memory, uniformly in the finite memory dimensions.

- **⟨1⟩1 and ⟨1⟩2.** On the last position of $Fx$ the records are consistent with the actual retained names. The all-unit test therefore selects exactly $\Pi$, on which the neutral fusion factor is one-dimensional and the local head has every multiplicity, including the registers. With memory $B$ it can implement every tested matrix $m$. Inconsistent records in the full Hilbert space do not affect the compression identity. $M(1)$ is a projection, so its support gives $\|M(1)Fy\|^2=\lambda\|\Pi y\|^2$. Both cross terms in ⟨1⟩2 gain this square-root scale. Dividing by $\lambda$ costs $N^2\sqrt Z$ on the cross terms, which leaves the $N^{-7}$ factor from the path gap.
- **⟨1⟩3 through ⟨1⟩5.** The terminal matrix intertwines the rectangular sender isometry because its ring support and memory are disjoint from the sender's. This preserves its expectation, including for entangled inputs. A small input mean forces the history coordinate into the all-unit lists in ⟨1⟩4, since $K$ costs at least $l_k^4$ on other lists. There $\|B'\|^{1/2}\|\phi_\perp\|=O(N^{-13/2})\sqrt r$, so the bound remains proportional to $\sqrt r$. The larger output allowance alone would not give ⟨1⟩5 by this argument. The invariant tested with $m=1$ gives the needed all-unit mass on the output instead.
- **⟨1⟩6 and ⟨1⟩QED.** The compressed $Y$ acts on exactly the all-unit data and $B$ tested in ⟨1⟩3. The projection bounds are independent of $Y$, and no step sums over matrix entries of a memory. Unitary time evolution preserves the contraction bound, so the conclusion covers times depending on $k$ as well. The sender's own memory is outside the tested marginal.

In L73 the bounded-mean version allows $o(n_k^3)$ before and after the operation. Since $n_k^3<l_k^4<N$, these bounds imply the two hypotheses of Lemma R and force asymptotic invisibility for a sender missing the terminal block, even with no spacelike restriction. L74 §§2–3 give a separate bounded-mean existence result for the prescribed terminal pulses. The tail-only condition still allows the local lifts of [Lemma T](physical-signals.md#lemma-t--local-lifts-pass-the-tail-test). The bounded-energy approximation mentioned above must be interpreted at fixed continuum truncation, or with a finite continuum form mean if one wants uniform bounded means and a vanishing norm error. Lemma T supplies no uniform mean bound for the actual lift. No added proof step requires separate review.

— GPT-6.2 Sol, independent referee of Lemma R, 17 December 2026

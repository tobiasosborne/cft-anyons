# What does the wavelet measure across scales?

*15 December 2026. W49. Proposed by GPT-6.3 Astra, written by Sol and checked at integration by GPT-6.3 Astra. See the [proof check](reviews/ascending.md).*

**Question.** Can the rate of inserting pairs in a wavelet be tuned so that its scale factors select a conformal theory?

**Answer in brief.** In the paired ring, the independent pair rotations can match the new vacuum's mean particle count while losing almost all vacuum overlap. The controlled wavelet of W48 carries the low-energy states. With that identification, the two-site probe has scale factor $b^{-1/4}$ for a size ratio $b$, and each chirality has weight $1/8$. The dimension comes from the field matrix elements and the stress tensor of the paired Hamiltonian.

## 1. Matching the count

Take the neutral paired vacua $\Omega_N,\Omega_M$ of [W31](dimer-spectrum.md#2-results) at sufficiently large multiples of four with $M=N+4D$. Their particle counts are exactly $N/2$ and $M/2$. Apply the ansatz of [W16 item 4](pair-wavelet.md#2-result) with one common angle $\theta$ on all $2D$ disjoint empty detail pairs before a count-preserving unitary. Let $V_\theta$ be the resulting isometry and $p=\sin^2\theta$. The new count on $V_\theta\Omega_N$ is $N/2+2S$, with $S\sim\mathrm{Bin}(2D,p)$. For $D\ge1$ the mean agrees with $M/2$ exactly at $p=1/2$.

Let $P$ project onto count $M/2$. Because $P\Omega_M=\Omega_M$,
$$
|\langle\Omega_M,V_\theta\Omega_N\rangle|^2
\le\|PV_\theta\Omega_N\|^2
=\binom{2D}{D}[p(1-p)]^D
\le\frac{\binom{2D}{D}}{4^D}.
$$
The upper bound is asymptotic to $(\pi D)^{-1/2}$. Thus at any fixed limiting ratio $b>1$ the squared overlap tends to zero, even at the best angle. The obstruction uses the common probability and independent trials on empty details. For instance, deterministically filling $D$ specified pairs and leaving $D$ vacant already passes this count test. It takes further control of positions and fusion states to transport either band. The controlled insertion of [W48 §2](every-site-bank.md#2-one-new-site) uses fixed filling at the inserted pairs on its reference states, with a block gate for the placement in the ordered fusion word.

## 2. Comparing fields on common states

Let $\alpha_{M,N}\colon\mathfrak A_N\to\mathfrak A_M$ be W48's unital observable embedding when the central lift is available, and let $\pi_n$ denote the neutral component. The embedding is isometric since it is an injective $*$-homomorphism. The neutral state isometry $V=V_{M,N}$ defines a unital completely positive map $C_{N,M}(X)=V^*XV$ on $B(K_{1,M})$. The intertwining in [W48 item 1](every-site-bank.md#3-coherence-support-and-the-limit) gives
$$C_{N,M}\big(\pi_M(\alpha_{M,N}(A))\big)=\pi_N(A).$$
This is the left-inverse identity in the neutral representation, with $\alpha_{M,N}$ acting on natural families as in [W18 item 2](periodic-bank.md#2-results).

To discuss a local field, choose observables at corresponding angular supports. The site pair $(0,1)$ at each size, for example, shrinks to the same point. Use the same common-energy labels for the states on which the observables are measured. Let $T_n$ be the W48 label map and $O_n$ be uniformly bounded on the neutral rings. Suppose for some real $\Delta$ that
$$n^\Delta\langle T_n\xi,O_nT_n\eta\rangle\ \longrightarrow\ F(\xi,\eta)$$
for every pair of finite linear combinations of labels. If $N\to\infty$ and $M/N\to b\in(1,\infty)$, then
$$
N^\Delta\big\langle T_N\xi,
\big(C_{N,M}(O_M)-b^{-\Delta}O_N\big)T_N\eta\big\rangle
\longrightarrow 0. \tag{1}
$$
Indeed all fixed labels eventually belong to the reference window in [W48 item 2](every-site-bank.md#3-coherence-support-and-the-limit). There $VT_N$ differs from $\omega_{M,N}T_M$ by $O_a(N^{-a})$ in operator norm for any $a>0$, with the same phase $\omega_{M,N}$ on both bands. Inserting this estimate on each side of $O_M$ cancels the phase and costs $O_a(N^{\Delta-a})$ in the rescaled matrix element. The two remaining terms tend to $(\lim(N/M)^\Delta)F$ and $b^{-\Delta}F$.

For the [W38](dimer-probe.md#2-results) probe $Z_n$ on $(0,1)$, take $O_n=(-1)^{n/4}Z_n$ along $4\mid n$. The W48 labels agree with [W40](dimer-matrix.md#2-results) on the narrower window used by W48. W40 items 4 and 5 give the form $F$ at $\Delta=1/4$. The matrix element from the vacuum to either of the lowest periodic labels has limiting modulus $\sqrt{C_0}/4>0$ by W38 items 5 to 7, so the exponent is forced if the normalisation is to give a finite nonzero form. The primary Ward identity of [W41 item 3](dimer-ward.md#2-results) gives $h=\bar h=1/8$ for this form, in agreement with $h+\bar h=1/4$. At doubling, (1) gives $2^{-1/4}$ for the signed probe. The probes have the same nonzero norm at both sizes. One can realise a local eigenvector in a simple charge block in the neutral ring by placing its dual charge on two other sites and pairing them to the unit. Since the inclusion preserves this norm on natural families, the reverse triangle inequality rules out a full-norm dilation relation there with a factor of modulus smaller than one.

## 3. Two positive heat times

For the two penalty lists of [W37](dimer-character.md#2-results), write $K_n\ge0$ for the rescaled paired Hamiltonian. For $4\mid N,M$, $M/N\to b\in(1,\infty)$, and each $s,t>0$, the same signed probe satisfies
$$
\left\| e^{-sK_N}N^{1/4}\big(C_{N,M}(O_M)-b^{-1/4}O_N\big)e^{-tK_N}\right\|_1
\longrightarrow 0. \tag{2}
$$

**Proof.** Write $X_n=n^{1/4}O_n$, $q=(N/M)^{1/4}$ and $R=qC_{N,M}(X_M)-b^{-1/4}X_N$. Then $\|R\|=O(N^{1/4})$. Choose $A>1/(2\min(s,t))$ and let $P_N=1_{[0,A\log N]}(K_N)$. Cutting off both sides of $R$ costs $o(1)$ in (2). For the left tail,
$$
\|e^{-sK_N}(1-P_N)R e^{-tK_N}\|_1
\le N^{-sA/2}\,\mathrm{Tr}\,e^{-sK_N/2}\,\|R\|,
$$
and for the right tail use $t$ in place of $s$. Both heat traces are uniformly bounded by W37 item 3.

The stable-label complement for the narrower window of [W47](every-site-spectrum.md#2-spectrum-and-heat) costs at least a constant times $N$ in rescaled energy. Off the dimer bands this uses the uniform unscaled gap, and in the bands it follows from the cost of a flip outside the window. Also $E_N(\lambda)\ge c(E(\lambda)-1/4)$ for some fixed $c>0$ on stable labels by the sine bound in [W31 item 2](dimer-spectrum.md#2-results). Thus $P_N=T_N\Pi_NT_N^*$ for the projection $\Pi_N$ onto the stable labels with $E_N(\lambda)\le A\log N$. Their continuum energies and hence every flipped mode index in absolute value are $O(\log N)$. The W48 reference size is comparable to $N$, so $\Pi_N\le P^{\rm ref}_{k(N)}$ for large $N$. This also ensures stability at both endpoints. W48 item 2 then replaces $VT_N$ by $\omega_{M,N}T_M$ on $\Pi_N$ in the first term of $P_NRP_N$, at cost $O_a(N^{1/4-a})$ in operator norm. After the two heat factors this error still tends to zero in trace norm, using $\mathrm{Tr}\,e^{-sK_N}=O(1)$ and the contractivity of $e^{-tK_N}$.

Let $x_n(\lambda,\mu)=\langle T_ne_\lambda,X_nT_ne_\mu\rangle$. In the $T_N$ label basis the resulting matrix has entries on $\Pi_N$ given by
$$
e^{-sE_N(\lambda)-tE_N(\mu)}
\big(qx_M(\lambda,\mu)-b^{-1/4}x_N(\lambda,\mu)\big),
$$
and zero elsewhere. Each entry tends to zero by W40 and $q\to b^{-1/4}$. Set $E=E(\lambda)+E(\mu)$. On this cutoff $E=O(\log N)\le\min(N,M)/8$ eventually, so [W40 item 6](dimer-matrix.md#2-results) bounds the modulus by $C e^{-c\min(s,t)E}B(E)$, where $\log B(E)=o(E)$. This is summable over label pairs since $\sum_\lambda e^{-uE(\lambda)}<\infty$ for every $u>0$ by W37. Each matrix unit has trace norm one. The sum of the absolute entries tends to zero by dominated convergence and bounds the trace norm, proving (2). $\square$

## 4. What would an ascending eigenvalue mean?

In the scale-invariant MERA of [Pfeifer, Evenbly and Vidal, equation (5)](https://arxiv.org/pdf/0810.0580#page=1), a repeated local operator space and a fixed scaling map allow an eigenvalue test. In the convention of a positive eigenvalue and a length change by $b$ the factor is $b^{-\Delta}$. Here the window and the circuit change with size. Equation (1) tests this factor on specified physical states and (2) tests it between heat factors. At a single-site increment the ratio tends to one, so the limiting factor alone carries no information about $\Delta$.

For a simple check of the converse, put $V_\theta\xi=\cos\theta\,\xi\otimes|0\rangle+\sin\theta\,\sigma_z\xi\otimes|1\rangle$ on a qubit with one detail. It is an isometry and $V_\theta^*(\sigma_x\otimes1)V_\theta=\cos(2\theta)\sigma_x$. Every real coefficient in $[-1,1]$ is possible before specifying any Hamiltonian or correlation function. The anticommutation of the two Pauli matrices is all that is needed.

## 5. Scope and open questions

Equation (1) compares a sequence of compressions between different rings. Equation (2) needs both strictly positive heat times and the spectral and field bounds just used. The result gives no eigenoperator for a fixed finite channel or uncollared operator-norm estimate for the compression. The field comparison applies to any refinement with the stated transport estimate on the same labels. For half-$E_8$ the site is $1\oplus x$, with the central lift supplying the crossings, and the Hamiltonian is the paired one. [W48](every-site-bank.md#3-coherence-support-and-the-limit) already identifies its physical net with [W36](dimer-conformal.md). Matching a desired number in a different compression would require independent checks of its vacuum, energy, locality and Ward identities to identify a CFT. Finding a lattice dynamics with the input category as its continuum sectors remains open.

## 6. Checks and references

The proof uses the fixed-count ground state of W31 item 3, the binomial law of W16 item 4, the state and observable maps of W48 items 1 and 2, the trace estimates of W37 item 3, the nonzero W38 overlap, and W40 items 4 to 6 and W41 item 3. The [proof check](reviews/ascending.md) records the limits of the count and heat arguments. No numerical estimate enters the proof.

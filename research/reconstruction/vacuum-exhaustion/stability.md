# Can a perturbation of order one over the ring detect hidden states?

*22 December 2026. PR145.1, by Claude Opus 5.6. **Proposed, not reviewed.** [Guide and handoff](README.md)*

**Auxiliary only.** Everything here is conditional on a supplied interaction that satisfies (H) and (G). It constructs no interaction and no transfer fixed point.

[PR137.7–8](../charged-recovery/component.md#8-the-reachable-space-does-not-depend-on-the-arc) show that preparation (I) fails exactly when some extraction has $Q\ne1$. Here $Q$ is the projection onto the states that local operations reach from the vacuum. This part restates the failure for the finite ring, without reflection and for every unitary fusion category.

**Result.** Add to the scaled energy a bounded average $s\,\bar k_n$ of words on $o(n)$ cells. As a change of the density this has size $s/n^2$. If (I) holds, no such term changes the gap in the limit. If (I) fails, one such term closes it.

**Mechanism.** On reachable states every word on a vanishing arc is a number. So the average can only shift the energy there. The projection $1-Q$ lies in every arc, so it is itself such an average. Rewarding it by the right constant brings the lowest hidden state down to the vacuum.

## 1. Setting

Use [PR1 §1](../principle.md#1-the-underlying-data) and the hypotheses, extractions (E1)–(E3) and chart convention of [PR137 §1](../charged-recovery/survival.md#1-setting). The category $\mathcal C$ is any unitary fusion category, $Y\ni1$ generates it, the interaction is fixed, Hermitian, translation-invariant and of finite range, and $D_n=n(S_n-e_n1)$ has one common subtraction. The hypotheses are

- **(H)** $D_n\ge0$ on the joint space $K_n$ and $\log\operatorname{Tr}_{K_n}e^{-sD_n}\le Cs^{-p_0}$ for $0<s\le1$,
- **(G)** $D_n\ge g(1-|\Omega_n\rangle\langle\Omega_n|)$ on $K_n$, and **(G$_1$)** the same on the unit copy only.

They are imposed on an unbounded schedule. Write $\tau_j$ for translation by $j$ cells of joint words, including the seam bends. On an extraction, $\mathcal A(I)$, $\mathcal G(I)=\mathcal A(I')'$, $Q$, $D$, $\Omega$ are those of PR137 §8 and $P=1-Q$.

An **admissible family** is a sequence of Hermitian words $k_n$, $\|k_n\|\le1$, on $l_n$ consecutive cells with $l_n/n\to0$, together with weights $w_{n,j}\ge0$, $\sum_{j=0}^{n-1}w_{n,j}=1$. Its average is $\bar k_n=\sum_jw_{n,j}\tau_j(k_n)$ on $K_n$. For the uniform weights $1/n$, the operator $D_n+s\bar k_n$ is, up to a number, the scaled energy of the density $h+(s/n^2)k_n$. The **gap** of a Hermitian matrix is the difference of its two lowest eigenvalues counted with multiplicity.

## 2. Two lemmas

**Inputs of Lemma E.** An extraction with (E1). Self-adjoint $X_n$ on $K_n$ with $\sup\|X_n\|<\infty$ whose compressions to the ordered comparison converge weakly to $X$ on $H$.

**Output Lemma E.** For each $i\le\dim H$ the $i$th eigenvalue of $D_n+X_n$ converges to the $i$th eigenvalue of $D+X$. For $i>\dim H$ it tends to infinity. For every $t>0$, $e^{-t(D_n+X_n)}\to e^{-t(D+X)}$ in trace norm.

**⟨1⟩1.** Let $\psi_n$ be unit eigenvectors of $D_n+X_n$ with eigenvalues $\mu_n\to\mu$. A subsequence converges in norm to a unit vector $\psi$ with $(D+X)\psi=\mu\psi$. Orthonormal families of such vectors have orthonormal limits.

**Proof.** With $c=\sup\|X_n\|$, $\langle\psi_n,D_n\psi_n\rangle\le\mu_n+c$. So the weight of $\psi_n$ above energy $K$ is at most $(\mu_n+c)/K$. By (E1) only finitely many ordered coordinates lie below $K$ at late sizes, with convergent energies. This gives norm convergence. Then $X_n\psi_n\to X\psi$ weakly. In an ordered coordinate $f$ of energy $E_f$ the eigenvalue equation becomes $E_f\langle f,\psi\rangle+\langle f,X\psi\rangle=\mu\langle f,\psi\rangle$. Hence $\psi$ is in the domain of $D$ and satisfies the equation.

**⟨1⟩2.** The upper limit of the $i$th eigenvalue of $D_n+X_n$ is at most the $i$th eigenvalue of $D+X$.

**Proof.** Finite combinations of ordered eigenvectors are a form core for $D+X$. On a fixed finite-dimensional space of them the forms of $D_n+X_n$ converge. Use the min-max principle.

**⟨1⟩3.** The first two assertions hold.

**Proof.** By ⟨1⟩2 the first $i\le\dim H$ eigenvalues are bounded above, and they are at least $-c$. Take orthonormal eigenvectors. By ⟨1⟩1 every subsequential limit gives $i$ orthonormal eigenvectors of $D+X$ with the limiting eigenvalues, so the lower limit of the $i$th is at least the $i$th eigenvalue of $D+X$. If $i>\dim H$ and the $i$th eigenvalue stayed bounded on a subsequence, ⟨1⟩1 would give $i$ orthonormal vectors in $H$.

**⟨1⟩QED.** The heat statement follows.

**Proof.** Steps ⟨1⟩1 and ⟨1⟩3 give strong convergence of the heats on the comparison. The $i$th eigenvalue of $e^{-t(D_n+X_n)}$ is at most $e^{tc}$ times that of $e^{-tD_n}$, and these sums converge uniformly by (H). So the traces converge. Strong convergence of positive operators with convergence of traces gives trace-norm convergence.

**Inputs of Lemma M.** (H), (G$_1$) and an extraction. Words $F_n\in\mathcal A_n(J)$ with $0\le F_n\le1$ on a proper arc $J$ that converge strongly to $P$ on physical inputs.

**Output Lemma M.** For every fixed physical input $\xi$, with ordered representatives $\xi_n$, $\sup_j\|(\tau_jF_n-P)\xi_n\|\to0$.

**⟨1⟩1.** **Suppose** the assertion fails. After selection there are $j_n$ with $j_n/n\to x$ and $\|(\tau_{j_n}F_n-P)\xi_n\|\ge c>0$, and the normalised shifts by $j_n$ cells converge strongly with adjoints to a unitary $V'$ that fixes $\Omega$ and commutes with $D$ and all $e_p$.

**Proof.** The shift commutes with $D_n$ and preserves the ground line. On each complete finite limiting energy block it is eventually a finite unitary matrix. Select convergent blocks by a diagonal argument, as in [B2 ⟨1⟩2 / ⟨2⟩1](../antipode.md). Identification of $V'$ with $V(x)$ is not claimed.

**⟨1⟩2.** $V'$ commutes with $Q$.

**Proof.** Let $I\Subset I_0$ with $I+x\Subset I_1$ proper. The shift takes words in $I$ to words in $I_1$ at late sizes, so $V'\mathcal A(I)V'^*\subset\mathcal A(I_1)$, and the same holds for $V'^*$ with $-x$. Take commutants for complementary arcs to get $V'\mathcal G(I)V'^*\subset\mathcal G(I_1)$ and the same for $V'^*$. Since $V'\Omega=\Omega$, (7) of PR137.7 gives $V'QH\subset QH$ and $V'^*QH\subset QH$.

**⟨1⟩QED.** The assumption is contradicted.

**Proof.** $\tau_{j_n}F_n$ is the conjugate of $F_n$ by the normalised shift. By ⟨1⟩1–2 it converges strongly to $V'PV'^*=P$.

## 3. Preparation is stability of the gap at order one over the ring

**Inputs.** (H) and (G) on an unbounded schedule. $\mathcal C$ may have trivial centre.

**Output PR145.1.** (a) On every extraction, for every admissible family, all ordered vectors $\xi\in H$ and $\eta\in QH$ of finite energy satisfy
$$
 \sup_j\big|\langle\xi_n,\tau_j(k_n)\eta_n\rangle-\langle\Omega_n,k_n\Omega_n\rangle\langle\xi_n,\eta_n\rangle\big|\longrightarrow0 .  \tag{1}
$$
This uses (G$_1$) only.

(b) The following are equivalent.

1. Condition (I) of [PR1](../principle.md#2-a-criterion-for-any-unitary-input), on one arc at one temperature or on all.
2. For one $b>0$, or for every $b>0$, and every admissible family, $\operatorname{Tr}(e^{-bD_n}k_n)/\operatorname{Tr}e^{-bD_n}-\langle\Omega_n,k_n\Omega_n\rangle\to0$, with traces over the joint space.
3. For every admissible family with uniform weights and every real $s$, $\liminf_n\operatorname{gap}(D_n+s\bar k_n)>0$.

If they hold, the lower limit in 3 is at least $g$ for all weights. If they fail, there are projections $k_n$ and a number $\kappa\ge g$ with $\operatorname{gap}(D_n-\kappa\bar k_n)\to0$ along a subsequence.

(c) Suppose that there are $\varrho,g'>0$ and $n_1$ such that for every Hermitian word $k$ with $\|k\|\le\varrho$ the joint energy $n S_n(h+k)$ has gap at least $g'$ at every scheduled $n\ge n_1$ on which $k$ fits. Then (I) holds for $h$.

**⟨1⟩1.** Assertion (a) holds.

> **⟨2⟩1.** **Suppose** it fails for some $\xi,\eta$. After selection there are $j_n$ for which the difference in (1) has modulus at least $c>0$, the supports of $\tau_{j_n}(k_n)$ shrink to a point $o$, $\langle\Omega_n,k_n\Omega_n\rangle\to\lambda$, and $\tau_{j_n}(k_n)\to B$ weakly.
>
> **Proof.** Compactness of the circle and of bounded sets of operators in the weak topology. The bound on $l_n/n$ makes the supports shrink.
>
> **⟨2⟩2.** $B\Omega=\lambda\Omega$.
>
> **Proof.** A word is a coupon of charge $1$ whose conjugate is its adjoint. Apply [PR137.1](../charged-recovery/survival.md#2-what-a-charge-concentrated-at-a-point-does-to-the-vacuum) at $o$ with the constant sequence $B_k=B$. For each $k$ the words lie in the arc of radius $1/k$ about $o$ at late sizes. It gives $B\Omega\in\mathbb C\Omega$. The coefficient is the limit of $\langle\Omega_n,\tau_{j_n}(k_n)\Omega_n\rangle=\langle\Omega_n,k_n\Omega_n\rangle$, since the shift preserves the ground line.
>
> **⟨2⟩3.** $B\eta=\lambda\eta$ for $\eta\in QH$.
>
> **Proof.** Let $O$ be a proper arc with $o\notin\overline O$. At late sizes the words lie inside $O'$, so $B\in\mathcal A(O')$ by [L83.3 (5)](../../local-time-limit.md), and $B$ commutes with $\mathcal G(O)=\mathcal A(O')'$. By ⟨2⟩2, $Bx\Omega=xB\Omega=\lambda x\Omega$ for $x\in\mathcal G(O)$. These vectors are dense in $QH$ by PR137.7 (7).
>
> **⟨2⟩QED.** ⟨2⟩3 contradicts ⟨2⟩1.

**⟨1⟩2.** If $Q\ne1$ on an extraction, there are projections $k_n$ on $o(n)$ cells such that, along a subsequence, $\sup_j\|(\tau_jk_n-P)\xi_n\|\to0$ for every ordered vector $\xi$.

> **⟨2⟩1.** For every proper arc $J$ there are projections $F_n\in\mathcal A_n(J)$ converging strongly to $P$.
>
> **Proof.** $P\in\mathcal A(J_0)$ for $J_0\Subset J$ by PR137.7. Implementing contractions $a_n$ in $J$ give $G_n=a_n^*a_n\to P$ strongly with $0\le G_n\le1$, as in PR137.8 ⟨1⟩1 ⟨2⟩QED. Put $F_n=1_{[1/2,1]}(G_n)$. For $0\le x\le1$ one has $(1_{[1/2,1]}(x)-x)^2\le x(1-x)$, so $\|(F_n-G_n)\xi_n\|^2\le\langle\xi_n,G_n(1-G_n)\xi_n\rangle\to0$. Projections lift to the word algebra by zero on unrepresented blocks.
>
> **⟨2⟩QED.** Apply Lemma M for arcs of length $1/m$ and choose $m=m(n)\to\infty$ slowly enough for the countably many ordered vectors.

**⟨1⟩3.** 1 implies 2 for every $b$, and 3 with lower limit at least $g$ for all weights.

**Proof.** By PR137.8(a), $Q=1$ on every extraction. It suffices to prove both limits on an extraction of any given subsequence with $\langle\Omega_n,k_n\Omega_n\rangle\to\lambda$. By (a) the compressions of $k_n$ and of $\bar k_n$ converge weakly to $\lambda$. The heats converge in trace norm by (E1), so the thermal expectation of $k_n$ tends to $\lambda$. By Lemma E the eigenvalues of $D_n+s\bar k_n$ tend to those of $D+s\lambda$. The two lowest limits differ by at least $g$ by (G), or the second eigenvalue tends to infinity.

**⟨1⟩4.** If 1 fails then 2 fails for every $b>0$, and 3 fails as stated.

**Proof.** By PR137.8(a) some extraction has $Q\ne1$. Take $k_n$ from ⟨1⟩2 with uniform weights, so $\bar k_n\to P$ strongly. The vacuum expectation of $k_n$ tends to $\langle\Omega,P\Omega\rangle=0$ and the thermal one to $\operatorname{Tr}(e^{-bD}P)/\operatorname{Tr}e^{-bD}>0$. This refutes 2. Let $\kappa$ be the lowest eigenvalue of $D$ on $PH\ne0$. It exists because energies have finite multiplicity and tend to infinity, and $P$ commutes with $D$. By (G) and $\Omega\in QH$, $\kappa\ge g$. By Lemma E the eigenvalues of $D_n-\kappa\bar k_n$ tend to those of $D-\kappa P$. This operator is nonnegative and has a zero vector in $QH$ and one in $PH$. So the two lowest eigenvalues tend to zero.

**⟨1⟩5.** Assertion (c) holds.

**Proof.** If (I) failed, ⟨1⟩4 would give $\operatorname{gap}(D_n-\kappa\bar k_n)\to0$ along a subsequence with uniform weights. This is the gap of $nS_n(h-(\kappa/n^2)k_n)$. At late sizes $\kappa/n^2\le\varrho$, a contradiction.

**⟨1⟩QED.** Steps 1–5 give (a), (b) and (c).

**Reading.** Part (b)2 is the test (S) of [PR11](../windows.md#3-the-vanishing-window-test) on the joint space. W3 there uses reflection and both cylinder ratios. Here neither is used. Part (b)3 says that a failure of (I) is a tuned coincidence between two vacua in the bulk. It is visible at a strength of order $n^{-2}$ per cell and disappears under a small multiple of that strength. A relevant perturbation of a conformal theory has no effect at that strength, so (b)3 does not ask for a stable phase. Part (c) asks for much more than (b)3 and is a crude sufficient condition.

**Scope.** Part (c) keeps (H) and (G) for $h$ as inputs. For the perturbed densities it assumes only the gap, not (H). No interaction is shown to satisfy any of the conditions. The words $k_n$ depend on the size, with no bound on their complexity. Positivity of the turned interaction is not used and plays no part.

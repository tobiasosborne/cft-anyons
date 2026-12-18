# Can we test the entire stress construction at the first harmonic?

*18 December 2026. R49, by GPT-6.3 Astra. [Review record](reviews/first-harmonic.md).*

**Question.** Below loop value two, can the local energy have a null first vacuum mode while the second mode propagates at more than one speed?

**Idea.** [R48](transfer-angles.md) identifies the current at zero momentum on a path of heights. Only its action on the energy applied to the ground is needed. This takes place on the common disk of [A80](common-disk.md). At total index two the affine bracket then has two known values if the first mode kills the ground. Its third value reads off squared energy.

## 1. The zero current on a vacuum excitation

**Inputs.** Take [R42 §§1–2](current-bracket.md) on the neutral vacuum component $G_1$, with the joint extraction there, [A48 §§2–3](charged-heat.md) including the buffered crossing hypothesis, $\mathcal D>1$ and $1<d<2$. Take [A80.1](common-disk.md) and [R45](path-transfer.md) through R48 for the diagram input at this $d$. Its graph is a path by [A84.2 step 1](height-vacuum.md), so $d=2\cos\gamma$ with $\gamma=\pi/(h+1)$ for $h\ge3$. Use [R33 §1](cup-wave.md) at
$$
                     \lambda_0=\frac{\gamma}{\pi^2\sin\gamma}.
$$
Write $\Omega_N,\Omega$ for the unit grounds and $V_N$ for the ordered comparisons. Use $P_0$ for the compressed conserved current of R42.1, interpreted on the finite energy span $\mathcal V$ first.

**Output R49.1.** For every integer $m$ and $\xi\in\mathcal V$,
$$
          \langle P_0\xi,E_m\Omega\rangle
                     =m\langle \xi,E_m\Omega\rangle .                   \tag{1}
$$
In addition $P_0\Omega=0$. No wave test is required.

**⟨1⟩1.** In the unit puncture of the ambient chain, with $\Pi_K$ the spectral projection for $D_N\le K$,
$$
      \|\Pi_K(P_{0,N}-m) E_{m,N}\Omega_N\|\longrightarrow0,\qquad
                   \|P_{0,N}\Omega_N\|\longrightarrow0                 \tag{2}
$$
for fixed $K,m$.

> **⟨2⟩1.** Both norms are the corresponding closed path norms with ground in the base parity of the diagram input.
>
> **Proof.** By A80.1 the disk span is reducing for every individual bond including its translates and contains the ground. On that span the actions are exactly those of the diagram unit puncture. By [G5 steps 5–7](alternating.md) and [A45.2 step 1](path-heat.md) this in turn embeds in the indicated closed paths with the same ground and bond actions. These identifications apply to the commutator current of R45 §1 and to the spectral projection in (2) by finite functional calculus.
>
> **⟨2⟩2.** On paths, $K_N$ of R48.2 has value $-m$ on $E_{m,N}\Omega_N$ for sufficiently large $N$ and value zero on $\Omega_N$.
>
> **Proof.** The two-step shift $S^2$ preserves the positive simple ground in this parity by G5 and A45.2. It sends $h_j$ to $h_{j+1}$ in the notation of [R32 §1](cup-mode-bound.md), giving the character $e^{-2\pi i m/N}$. The momentum lies in the principal range when $N>2|m|$.
>
> **⟨2⟩QED.** The projection commutes with the current and shift by R45.1. Apply R48.2 (3) and ⟨2⟩2 using the bounded output norms of R32.2 on the ground, then return by ⟨2⟩1.

**⟨1⟩2.** On the ordered comparison of each fixed finite input, the zero current converges in norm before compression to $G_1$.

**Proof.** It commutes with $D_N$ and has bounded norm on each fixed band by R32.2. Choose $K$ larger than all the limiting unscaled input energies. For large sizes the compared inputs and the outputs lie in this band, inside a fixed finite ordered corner by A48.2. Use the entry convergence of R32.2 there.

**⟨1⟩QED.** Pair (2) against $V_N\xi$ with the cutoff of step 2 and move the current to that input. Use step 2 and the full energy output convergence of R32.2. The limiting energy output lies in $G_1$ by R33.1 step 2, so only the compression of the limiting current contributes. The second assertion follows from (2) and step 2.

## 2. A single curvature test

**Inputs.** Keep §1. Use [R41 §2](one-wave.md) for the unscaled static data $K_{m,N},K_m,a,V$ in the unit puncture. In particular $K_{1,N}$ is the negative second derivative at zero of the lowest eigenvalue of $D_N+r(F_{1,N}+F_{-1,N})/2$ with $F_{m,N}=E_{m,N}/\lambda_0$. Use [R43.2](scalar-cubic.md) and [R44.1](two-harmonics.md).

**Output R49.2.** On the chosen extraction the two tests R33 (1) and (3) hold for some $\lambda>0$ if and only if
$$
                               K_1=0 .                                \tag{3}
$$
In that case the time unit is uniquely $\lambda_0$, the two central charges coincide and
$$
           K_2=-3a\lambda_0^2,\qquad
                    c=-12\lambda_0^3a=2\lambda_0^2 V>0 .              \tag{4}
$$
The conclusions of [R34](cup-conformal.md) apply on the vacuum component. If $K_{1,N}\to0$ along all sizes then the two tests at $\lambda_0$ hold along all sizes.

**⟨1⟩1.** Assume (3). For each $s=\pm1$ one has $E_s\Omega=P_s\Omega=0$.

**Proof.** By R41.2 step 2 and its proof, positivity and the gap give the first equality at units one and hence also at $\lambda_0$. Use R42.1 (2) in energy entries for the second equality. Finite test vectors determine the negative half-scale output.

**⟨1⟩2.** In matrix entries against finite energy test vectors,
$$
        b_{2s}(0)\Omega=2s E_{2s}\Omega,\qquad
        b_{2s}(s)\Omega=0,\qquad
        b_{2s}(2s)\Omega=-2s E_{2s}\Omega .
$$

**Proof.** For the bracket $[P_0,E_{2s}]$ use §1. For $[P_s,E_s]$ use step 1 in the two pairings of R42.2 (3). Use affinity at nonzero total index from R43.2 to extrapolate one more step.

**⟨1⟩3.** $H E_{2s}\Omega=2 E_{2s}\Omega$, including membership in the domain of $H$.

**Proof.** On an eigenvector $\xi\in\mathcal V$ at energy $e$ the last bracket in step 2 is $[P_{2s},H]$, hence gives
$$
       -e\langle\xi,P_{2s}\Omega\rangle
         =-\frac{e^2}{2s}\langle\xi,E_{2s}\Omega\rangle
         =-2s\langle\xi,E_{2s}\Omega\rangle
$$
by R42.1 (2), $H\Omega=0$ and step 2. Positivity and the complete energy basis leave only $e=2$. This argument takes no product of unbounded operators on the unknown output.

**⟨1⟩4.** Both tests and (4) follow on this extraction. Conversely any time unit passing both tests gives (3) and equals $\lambda_0$.

**Proof.** Apply R44.1 to steps 1 and 3. R41.2 gives necessity of (3), uniqueness of the time unit once the tests pass, and the constants in (4). Apply R34 with the resulting tests.

**⟨1⟩QED.** If the full sequence satisfies the hypothesis, every subsequence has a further joint extraction as in §1 by A48.3, [L83.3](local-time-limit.md) and R32.2. Step 4 gives vanishing of the test errors there at the same fixed $\lambda_0$. A subsequence with a fixed positive error in any one test is impossible.

**Scope.** The asserted equivalence concerns the sufficient lattice tests for the stress construction. This argument leaves (3) open. Only the finite graph statement of A84 is needed for the reduction. Identifying the vacuum component with the whole heat space is a separate question.

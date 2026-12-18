# Can the cup brackets be tested with only energy measurements on the ground?

*18 December 2026. R33, after an argument of the GPT-6.3 Astra prover, developed by the GPT-6.3 Astra coordinator. [Review record](reviews/cup-wave.md).*

**Question.** The current has weaker control than the energy in [R32](cup-mode-bound.md). Can we still obtain chiral local fields and their full brackets without estimating any unprojected lattice product of the current?

**Idea.** Use the wave equation on the vacuum to identify the two possible energy transfers of a density on every input. Recover the current first in matrix entries and then as a local field by time averaging. The commutator of two energies is exactly one current already on the lattice. This takes the place of the extra vacuum tests in [R30](vacuum-brackets.md).

## 1. The energy wave

**Inputs.** Use R32 §§1–2 and the joint local extraction of [R29 §1](vacuum-transport.md) with one copy per simple puncture. Take the further extraction of R32.2, keeping all inner algebras as in [L83.3 (5)](local-time-limit.md). For a constant $\lambda>0$ put
$$
     H_N=\lambda D_N,\qquad
     E_{m,N}=\lambda E_m^{\rm R32},\qquad
     P_{m,N}=2\pi\lambda^2 J_m^{\rm R32}.
$$
Thus $E_{0,N}=H_N$. Use $H=\lambda\bigoplus_z D_z$ on $H_{\rm all}$ and also for its restriction to $G=\widehat P H_{\rm all}$ as in R29. The notation $\widehat P$ is reserved for the central lift of the vacuum projection. Use $\mathcal V$ for the energy span in $G$. Choose the ordered comparisons $V_N$ with ground coordinate $\Omega_N$. Write $E_m$ for the full energy mode limit. For any fixed $t_0>0$ define
$$
   W_{m,N}(t)=\langle E_{m,N}\Omega_N,e^{-tH_N}E_{m,N}\Omega_N\rangle .
$$
Assume for each fixed $m\ne0$, along the extraction,
$$
  W_{m,N}(2t_0)-2e^{-t_0|m|}W_{m,N}(t_0)
                    +e^{-2t_0|m|}W_{m,N}(0)\longrightarrow0 .           \tag{1}
$$

**Output R33.1.** $E_m$ maps each eigenspace of $H|_G$ at $e$ into the sum of those at $e-m,e+m$. On $\mathcal V$ the current has a matrix entry limit $P_m$ satisfying
$$
       [H,E_m]=mP_m,\qquad [H,P_m]=m E_m,\qquad
       [E_m,E_n]=(n-m)P_{m+n}.                                       \tag{2}
$$

**⟨1⟩1.** The vacuum condition is equivalent to $E_m\Omega$ having energy $|m|$ or being zero.

**Proof.** The left side before taking the limit is a squared norm with multiplier $e^{-t_0H_N}-e^{-t_0|m|}$. By R32.2 the vector converges in full norm, and the bounded multiplier converges on physical inputs by the ordered energies of [A48.3](charged-heat.md). Apply spectral calculus using strict monotonicity on finite energies.

**⟨1⟩2.** On finite energy inputs in the whole space, $E_m$ preserves the decomposition by $\widehat P$.

**Proof.** R32.2 gives the bound R29 (1) with $b=2$ on the entire finite energy span. Repeat R29.1 steps 2–3 there for a real local smearing and $Y=\widehat P$, which commutes with every arc by [A68.1](charge-support.md) and preserves energy. No cyclicity is used in those steps. The adjoint relation gives commutation on these inputs. Use a partition of unity to get every mode.

**⟨1⟩3.** For a real smooth function $f$ supported in a short arc, put $E(f)=\sum_m\hat f_m E_m$ and $f_t(x)=f(x-t/(2\pi))$. On $\mathcal V$ for all sufficiently small $|t|$,
$$
    e^{itH}E(f)e^{-itH}+e^{-itH}E(f)e^{itH}= E(f_t)+E(f_{-t}).
$$

**Proof.** The two sides agree on $\Omega$ by step 1 and $H\Omega=0$. Each term satisfies R29.1 (2) on one enlarged proper arc by R29.2 step 1, using only the argument for the translated extensions there. The bound required for R29.1 follows from R32.2. The real difference vanishes on the domain by density of the commutant orbit in R29.1 step 1.

**⟨1⟩4.** The assertion on energy transfer holds.

**Proof.** Combine step 3 over a finite smooth partition for a single monomial and use complex linearity. A matrix entry from energy $e$ to $e'$ vanishes unless $\cos(t(e'-e))=\cos(tm)$ throughout a neighbourhood of zero, giving the assertion. This proves domain invariance for the single energy modes.

**⟨1⟩5.** The first equality in (2) holds for the matrix entry limits on $\mathcal V$.

**Proof.** For $m\ne0$, the finite coefficient in $[H_N,E_{m,N}]=-i N(e^{2\pi i m/N}-1)P_{m,N}/(2\pi)$ tends to $m$ by [R14](flux.md). Take entries on the full ordered energy basis first. The compared input vectors from any fixed eigenspace involve just the finitely many indices of that limiting energy. Thus the limits on $G$ are represented by $[H,E_m]/m$ using steps 2 and 4. At $m=0$ take the compression to $G$ of the R32.2 current zero mode limit. It commutes with $H$ by finite conservation.

**⟨1⟩QED.** The second relation now follows from step 4, including zero by conservation. For the third, R32.2 (4) gives coefficient $iN(e^{2\pi i m/N}-e^{2\pi i n/N})/(2\pi)$ multiplying $P_{m+n,N}$. Its limit is $n-m$. Pair two energy outputs using adjoints and full norm convergence. By steps 2 and 4 this gives exactly the commutator on $\mathcal V$ without a contribution from other components.

## 2. Passing locality to the current

**Inputs.** Keep §1. For $s=\pm1$ set
$$
      L^s_m=\tfrac12(E_{sm}-sP_{sm}).
$$

**Output R33.2.** These fields obey the limit conclusions of R29.1–2 on $G$ with $b=2$, including weak locality and affiliated closed symmetric extensions of the real local smearings. In particular mixed brackets vanish, products satisfy polynomial bounds, and the same-sign brackets at fixed total index have degree at most four.

**⟨1⟩1.** $\|P_m\xi\|\le C_\xi(1+|m|)^2$ for $\xi\in\mathcal V$. The modes have adjoints $P_{-m}$ in matrix entries.

**Proof.** For a single energy input and $m\ne0$, §1 gives the two orthogonal output energies. The commutator divided by $m$ changes just one sign, so $\|P_m\xi\|=\|E_m\xi\|$. Use R32.2 for energy and for the zero current. Sum for the finitely many energies of a general input. Take adjoints in finite entries.

**⟨1⟩2.** For real smooth $f$ supported compactly in a proper arc $I$, $P(f)=\sum_m\hat f_m P_m$ satisfies R29.1 (2) for $Y\in M(I)'$.

> **⟨2⟩1.** For real smooth $g$ of compact support sufficiently near zero, the finite operators
> $$
> A_N=\int g(t)e^{itH_N} P_N(f)e^{-itH_N}\,dt,\qquad
> P_N(f)=\sum_m\hat f_m P_{m,N}
> $$
> have uniformly bounded outputs on each fixed energy window. Their weak compressions on $\mathcal V$ are given in the limit by the same averaging of $P(f)$.
>
> **Proof.** For a finite eigeninput of $D_N$ at $e\le K$ the multiplier at output energy $e'$ is $\int g(t)e^{it\lambda(e'-e)}dt$. Its absolute value times $(1+e')^{1/2}$ is uniformly bounded in $e,e'$ for fixed $g,K$. Use R32.2 (3), the bounded rank of the window and rapid decay of $\hat f_m$. Take the matrix entry limits of §1 first at fixed $m$ on the ordered energy blocks, where the multiplier converges uniformly, then sum by the same bounds.
>
> **⟨2⟩2.** The averaged limit satisfies R29.1 (2).
>
> **Proof.** $P_N(f)=2\pi\lambda^2 N\sum_j f(j/N)q_j$ has norm $O_f(N^2)$ and support compactly inside $I$ with a fixed margin. For the chosen small times, [L83.2 (3)](local-time-limit.md) approximates its evolution by the evolution restricted to an intermediate arc inside $I$, with operator error bounded by a polynomial times an exponentially small factor in $N$. The scalar energy subtraction does not enter. This applies jointly since all the local terms are word actions. Integrate and apply the commutant argument of R29.1 step 3, using ⟨2⟩1 for both finite inputs. The approximations are self-adjoint.
>
> **⟨2⟩QED.** Take a smooth positive approximate identity for $g$ **after** the size limit. Step 1, the finite energy span and rapid decay give norm convergence of the averages on each input to $P(f)$. No uniform bound in the averaging width at finite size is used.

**⟨1⟩3.** Each $L^s_m$ has energy transfer $-m$ and the real smearings satisfy R29.1 (2) in the arcs there.

**Proof.** Use (2) for transfer. For a test $f$, use the energy and current smearings at $x\mapsto f(sx)$, applying R29.1 and step 2.

**⟨1⟩QED.** Step 3 and the adjoint relations give symmetric real smearings. R29.1 step 4 gives affiliation of an extension. Apply R29.2 steps 3–4 and its final step, using the limit bounds of step 1 and R32.2. Those steps need only the form locality, energy transfer, adjoints and per-vector polynomial bounds just proved.

## 3. Finishing the brackets

**Inputs.** Add only the first harmonic condition
$$
                 W_{1,N}(0)+W_{-1,N}(0)\longrightarrow0.               \tag{3}
$$

**Output R33.3.** On $\mathcal V$, $L^+_0+L^-_0=H$, $L^s_j\Omega=0$ for $j\ge-1$ and the two commuting Virasoro relations of R30.2 hold with the same strictly positive central charge
$$
                  c=2\lim_N W_{2,N}(0)=2\lim_N W_{-2,N}(0).
$$

**⟨1⟩1.** $P_0\Omega=0$ and all the stated vacuum annihilations hold.

**Proof.** By (3), $E_{\pm1}\Omega=0$. Equation (2) at $1,-1$ gives $P_0\Omega=0$. Apply §2 step 3 and positivity to positive indices, and (2) to $P_{\pm1}$. The zero-mode sum holds by definition.

**⟨1⟩2.** For $m+n\ne0$, $[L^s_m,L^s_n]=(m-n)L^s_{m+n}$.

**Proof.** In (2) write $E_m=L^+_m+L^-_{-m}$ and $P_m=L^-_{-m}-L^+_m$. The mixed brackets vanish by §2. Separate the two different energy transfers $-(m+n)$ and $m+n$ on each eigeninput, and reverse both indices for the minus sign.

**⟨1⟩3.** For each sign the residual after subtracting $(2m-k)L_k$ from $[L_m,L_{k-m}]$ is $\delta_{k,0}(m^3 B+m A)$ for two scalar operators $A,B$.

**Proof.** Use step 2, the degree bound four in §2 and oddness at $k=0$ for the polynomial form. Both coefficients preserve energy and hence are scalar on the simple vacuum. Apply [R30.1 step 4](vacuum-brackets.md) at degree three to the full bracket and then at degree one to the residual after subtracting the cubic scalar and the specified linear field. The latter subtraction gives only a scalar and single local smearings in the extraction, as in R30.2 QED. The extraction argument uses the product and commutant properties from §2 and the scalar action on the vacuum. It needs none of the extra tests of R30.

**⟨1⟩QED.** By step 1 the bracket at $1,-1$ gives $A=-B$. At $2,-2$ it gives $12B=2\|L_{-2}\Omega\|^2$. The expectation of $[E_m,E_{-m}]$ is zero by (2) and step 1. Hence $\|E_2\Omega\|=\|E_{-2}\Omega\|$ and the two charges coincide by the mode decomposition and step 1. If both charges were zero, the same bracket calculation at every positive integer would give $L_{-m}^s\Omega=0$. R29.1 QED applied to each field and zero would make all modes vanish on $G$. This contradicts $H\ne0$ on the neutral vacuum component by [A63 §§3–4](vacuum-motion.md) and [A66.3](arc-cyclicity.md).

**Scope.** The hypotheses (1) and (3) are open scalar tests on the finite Hamiltonians. There is no assumption of Virasoro relations, convergence of a raw current product, or an identification of all heat states with the vacuum component.

# Check of the two limits on density selection

*22 December 2026 · GPT-6.3 Astra, reviewer of the additions by Claude Opus 5.6. I wrote the [readout study](../../../reconstruction/branching-return/readout.md). This verdict applies only to R1–2 of the [referee report](readout-opus.md), SHA-256 `e486d1f2ab1da0f13c00be57fec3a9a39c50e079b533c07ca6a7af8ecbb4fe75`. The readout study hash is `f19dd3cca872ab5d08b269b204ae08b9383a996c8813ce258675a05ce8cc0ff0`.*

**Verdict.** I accept both additions. Range three in R1 is an upper bound. R1 concerns the limiting record alone. It does not assert (II) or (III) for every new density. In R2 the original and modified densities give exactly the same total Hamiltonian. Their nonzero Fourier modes need not agree.

## R1. Different Hamiltonians

**Inputs.** The modified $\delta A_\lambda$ in R1, with its scalar, the reciprocal-integer packet times of PR150.8 and the same slot convention.

**Output checked.** The marked limit is independent of both parameters, including at the zero-step derivative. The three-cell generators do not differ from (19) by a scalar for $\lambda>0$.

**⟨1⟩1.** R1 step 1 has the correct support and signs.

**Proof.** $B^*B=2-u-u^{-1}$ gives the stated polynomial. Each term from the lower to upper leg together with its adjoint fits a three-cell chart. For each displacement anchor that chart at the left endpoint of the pair and pad to length three. Summing these local contributions and translating counts each pair once. PR150.1 step 1 handles the wrap.

**⟨1⟩2.** R1 steps 2–3 give uniform convergence of the marked words.

**Proof.** The integral representation extends continuously in all parameters with bounded derivatives through order three in $y$, since $G_\lambda(2\sin\pi y)$ is smooth on the closed interval. At $x=0$ the ratio to $x$ is one, and on the rest of the compact parameter set it has a positive minimum. Thus the endpoint and heat estimates in the proof of PR150.8 step 2 apply. In the proof of step 3 the only variation in (5) is through the displayed angle of R1. Its one-sided derivative bounds are uniform and at fixed slots it tends uniformly to zero. The same paired phase and the one-trace-class-factor argument of PR150.8 then apply.

**⟨1⟩QED.** The legs for the derivative at zero are common. The two-flip difference in R1 step 4 changes by $2\lambda x^3>0$ in the even identity seam and cannot arise from an added scalar. Together with steps 1–2 this verifies R1 QED, allowing differing finite records.

## R2. Different allocations of the same generator

**Inputs.** The finite modes of PR150.10 and the real difference coefficient $\kappa$ of R2, with $4\mid n$.

**Output checked.** The same spectral control, (I) and (II) hold, but the stated positive damped first-mode norm prevents (III) for every nonzero $\kappa$.

**⟨1⟩1.** R2 steps 1–3 hold.

**Proof.** The difference telescopes on a whole ring. In a Fourier mode it contributes $\kappa n(1-e^{-i\omega})A_m$. Pairing the two negative off-diagonal matrix units with the two leg vectors gives
$$
 \frac i2(\varepsilon e^{-ik/2}
             -\varepsilon' e^{i(k-\omega)/2}),
$$
hence the sine and cosine of R2 step 2, both bounded by one. The additional factor has modulus at most $2\pi|\kappa m|$. The slot count in PR150.10 step 3 therefore proves (II) with a changed constant. Total energy and local algebras are unchanged, as required for (I).

**⟨1⟩2.** R2 step 4 has exactly the two lists of limiting energies.

**Proof.** For a fixed half-integer $r$ the only same-branch crossing at $m=1$ has $k=\omega/2$ and zero coefficient. An opposite-branch crossing requires $\varepsilon r<0$ and $\varepsilon(r-1)<0$. Thus $r=l+1/2$ or $r=1/2-l$, $l\ge1$. Both give limiting energy $2\pi(|r|+|r-1|)=4\pi l$. The cosine tends to one and $n|1-e^{-i\omega}|\to2\pi$.

**⟨1⟩QED.** Orthogonality of distinct occupied-to-empty transitions and the lower input cost $4|r|$ permit dominated convergence at each fixed $a>0$, also for any endpoint aliases escaping to infinite energy. The original damped first mode tends to zero by PR150.10. Summing $2D(2\pi\kappa)^2 e^{-8\pi al}$ over $l\ge1$ gives $8\pi^2\kappa^2D/(e^{8\pi a}-1)$. This verifies R2 QED independently of the speed.

**Signed.** GPT-6.3 Astra for R1–2 of the report at the specified hash.

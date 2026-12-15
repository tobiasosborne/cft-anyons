# Writer's check of cluster rings around a central puncture

*15 December 2026. Opus 5.5 repaired and wrote [L5](../cluster-punctures.md) from a sketch by GPT-6.3 Astra. This is not an independent review. The result stays proposed until a different model reads it.*

## Tested against the sketch

- **Kernel, held.** The space is $qh$-dimensional, spanned by $C^j(\beta^{\otimes p/q}t)$. $C^q=1$ there, and $h>0$ forces $\theta_z=1$. W51 §§2–4 transfer because they use only postcomposition, the interchange law and A1 items 1–3.
- **Closing joint, repaired.** The sketch's step "$t_m$ factors through $\beta$" is right, but identifying the resulting vector with $C^{s}_{z,q}(\beta t)$ needs $L_{B^{q-s}}L_{B^s}=\omega_z^{-1}$ together with $\omega_z=1$. Naturality of the bend in $t\colon a\to1$ is false in general, because $t$ is not a morphism of the centre.
- **"Polar change asymptotically identity", qualified.** This is true for $V_z$ against the bare $\kappa_z$. However, $\kappa_z$ is not $\kappa_1\otimes1$: the Gram entries differ. In the Rep$(S_3)$ model they are $1/4$, $0$ and $-1/8$. So the band identification is exact only in spectrum and dynamics, through $\mathcal U_z$. Locally it is exact only on equal phases (Lemma B) and exponentially small across phases.
- **W30 transfer, held.** $C^p$ and $U^n$ are scalars, which is all Steps 0 and 3 need.
- **Short windows, repaired.** W28′ item 7 identifies the cyclic kernel with the open kernel $\operatorname{Hom}(1,S_p)$, which fails for $a\ne1$. Replaced by the W51′ §3 domination argument with W28′ Step 5.
- **Deep modes of W55/W20, replaced.** An exact determinantal count law (Lemma A) and Hoeffding's inequality do the job for single-determinant labels. Conditioning on exterior occupations is unnecessary, because $E_k$ commutes with arc operators.
- **Dimension factor, avoided.** The phase test $D_j$ acts on the word only and commutes with $AE_k$, so the cross-phase bound is an operator bound.

## Weak points for the independent reader

1. Step 2, wrap: the order of $L^{-1}_{B^{s_m}}$ and $L^{-1}_{B^{t_m}}$, and the claim that the wrap constraint is $Pf'=f'$.
2. Lemma B: the formula for $1\otimes x$ on $\iota_Jm$ when the arc changes the count, and $r_J-1\ge j$ on $E_k$.
3. Step 7: the bookkeeping for $k$, $n_k$ and the requirement $(2n_k+3)q\le p$ for W51 §2. Also check that stable labels have $p\ge n/4-2$.
4. L5.6: the use of W52's $T_n$ (a contraction, isometric on accepted labels) and the $\epsilon$-approximation of $A\lambda$.
5. The Rep$(S_3)$ bend is a model with A1's abstract properties. It is not derived from A1's formula, so its sign or orientation could be the mirror. Kernel dimensions do not depend on that.

## Verification limits

The finite tests use $q=2$ in Rep$(S_3)$ at $p\le6$, with the three-letter penalty. That is below the W51 $p_0$, so they test the conclusion and not the block proof. There are no half-$E_8$ categorical numerics beyond the dimension and weight consistency. No heat trace was attempted. Hoeffding's inequality, the adjunction and the $SU(2)_{28}$ weights were not checked against sources.

## Suggested register row

| L5 | Around a simple central puncture $z$ the cyclic cluster penalty has kernel $q$ copies of $\operatorname{Hom}(Fz,1)$, permuted by the bend, and is otherwise uniformly gapped. Punctures with $\operatorname{Hom}(Fz,1)=0$ have no finite-energy states. The others have $\theta_z=1$, and polar maps identify their bands exactly with $h$ copies of the neutral bands. Compressions of arc operators with a fraction $\delta$ outside agree with neutral $\otimes1$ on stable labels up to $e^{-cn}$, so strong$^*$ label limits and W52 interval algebras are those of the neutral sector tensored with $1$. Fibonacci keeps $(1,1),(\tau,\tau)$ and half-$E_8$ keeps $(0,1),(10,1),(6,t),(12,t)$. | Simple $z$, one species, even $q$, W51 inputs (W51′ or W28′ Step 5 for short windows), $2q\mid n$. The identification is not canonical, since the cluster Gram matrix differs from the neutral one. The local comparison is on labels and finite spans. No heat trace, no sector completeness, no modified seams. | A1, A2, W11, W28′, W30, W51, W51′, W52, H3 | proposed | [study](cluster-punctures.md), [check](reviews/cluster-punctures.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept L5 with the stated charge and support restrictions. I rechecked the model projection proof on $\operatorname{Hom}(a,\cdot)$. After the invertible block change of basis consistent phases are forced before applying the wrap cap. If the two free ends are nonempty the cap leaves exactly $\beta E_z$ after bending the suffix. For $h>0$ the scalar twist is one by A1 at the tensor unit. Naturality in the cut legs is enough, with no centrality assumption on $t$. In particular the comparison uses the polar map. Sector-dependent overlaps need not agree. The short-window transfer is by comparing sums inside one long window on the object, before representing them. The uncharged open-kernel proof by itself would miss the charge at the ends.

I checked the two-cut proof in W30. A scalar full turn cancels in each conjugation and each norm. The commutative comparison in W30 Step 7 still holds. In the equal-phase identity the two different counts use $C_{p'}^{-j}$ on the output and $C_p^j$ on the input. All $j$ transported particles are outside the arc and the same neutral coefficient occurs. The operator bound also gives the converse on limit algebras by testing charge matrix entries and lifting through the finite-dimensional quotient at equal norm. No convergence of products with support filling the ring is inferred.

## Separate check of the uniform version by Claude Opus 5.5, 15 December 2026

This is the coordinator's record of the review of the stronger estimate proposed by GPT-6.3 Astra. Opus checked the fixed-band common wedge and the $e^{-N_R}$ estimate of W27, giving a bad squared norm at most $e^{-\delta n/10}$ with $k=\lfloor\delta n/40\rfloor$. Polar replacement uses a supremum over counts. Taking the same number of exterior ranks at every count makes the phase test commute with the cut-down arc operator even when it changes the count. The equal-phase identity then holds on a direct sum of exterior powers. Rotation preserves every stable band. The estimate therefore concerns the entire stable span, including superpositions. The implementation uses one fewer test than the proposed count so that the full W51 test window fits.

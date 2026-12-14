# Every missing direction fluctuates in the disk vacuum

*14 December 2026. [Independent review](reviews/construction.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5.*

**Question.** On an alternating ring in $u$ and $\bar u$, take the first even arc where the categorical algebra exceeds the internal caps. Does the ground state of the negative cup Hamiltonian register every self-adjoint missing direction, with a lower bound that depends on nothing but $\delta$ and $r$?

**Answer in brief.** Yes, given a disk realisation (G8). The missing directions vanish between link vectors, so they have zero mean. Their second moment projects to a cap element that dominates the common-kernel projection $f_r$ of [G1](first-excess.md), and the rainbow argument of [G2](rainbow.md) bounds the weight of $f_r$ below. The trace of $f_r$ cancels. Both steps rest on one annihilation, and no Jones–Wenzl recursion is needed.

## 1. Setting

As in [G1](first-excess.md), but $u$ need not be simple. So $\mathcal C$ is a unitary rigid C$^*$ tensor category, or two shadings of a 2-category, with simple units, standard spherical solutions $R,\bar R$ and $\delta=d_u\ge1$. Put $Y=u\bar u$. Let $r=2k$ be the least even length with $A_r\ne T_r$, assuming it exists. By [G7](fork.md) this is the first whole cell covering the first forward choice. Then $A_{r-2}=T_{r-2}$. The arcs considered here start at a cell boundary and consist of $k$ whole cells. Use the conjugate input separately to treat the reversed shading. Let $E$ be the $\mathrm{Tr}$-orthogonal projection onto $T_r$, $f_r$ the projection onto the common kernel of the caps, $p=1-f_r$ and $D=\mathrm{Tr}f_r$.

The ring has $2N$ letters. For a noncrossing perfect matching $P$ of them and an arc $I$, the closed diagram $\langle P|\,x_I\,|Q\rangle$ is formed on the sphere. Away from $x$ it consists of $\ell$ loops and a noncrossing matching $\Delta$ of the $2r$ ends of the box. Write $\tau_\Delta(x)$ for the spherical evaluation of $x$ closed by $\Delta$.

**Hypothesis (R).** There is a Hilbert space $\mathcal K$ with

1. a unital $*$-homomorphism $x\mapsto x_I$ of $A_r$ for each arc $I$ of $r$ letters, and ring caps $U_i$ that are the images of the two-letter cap,
2. vectors $v_P$ with $U_iv_P=v_{U_iP}$, the move being $\delta P$ or a reconnection, and $\langle v_P,x_Iv_Q\rangle=c\,\delta^{\ell}\tau_\Delta(x)$ for a constant $c>0$,
3. a unit ground vector $\Omega_N$ of $-\sum_{i\in\mathbb Z/2N}U_i$ in $V=\mathrm{span}\{v_P\}$.

Let $\Pi$ be the projection onto $V$. Two verified realisations supply (R).

- In [the total-unit circle](vacuum-circle.md), G3 gives the ground vector and the spherical evaluation of item 2 with $c=1$.
- In [the periodic path construction](alternating.md), G5 Steps 5–7 give that evaluation with $c=\sum_b d_b^2$ over even cut charges. Indeed the matrix element is this constant times $\iota_P^*(x\otimes1)\iota_Q$ with the complementary strands closed. The backtrack rule is precisely the one in [G4](graph-circle.md), which gives the ground vector. This includes graphs with cycles and multiple edges.

In each case $V$ is the orbit span of the ground vector under all bonds. The product of alternate caps sends its positive matching sum to a nonzero multiple of the reference matching. The reconnections of [H19](field.md) Step 3 recover every matching from that one.

## 2. Result

**G8.** Assume (R), $N\ge r+1$ and an arc $I$ of $r$ letters.

1. $\Pi Z_I\Pi=0$ for every $Z\perp T_r$, and $\Pi x_I\Pi=\Pi E(x)_I\Pi$ for every $x\in A_r$.
2. For every self-adjoint $Z\perp T_r$,
$$\|Z_I\Omega_N\|^2\ \ge\ C(\delta,r)\,\mathrm{Tr}(Z^2),\qquad C(\delta,r)=\tfrac12\sup_{s>0}\Big(\frac{s^{r^2}}{(r^2)!}\Big)^2\delta^{-r^2}e^{-2s(2r+1)\delta}.$$

The bound is uniform in $N$ and in $Z$ and uses the unnormalised trace.

## 3. Proof

**Step 1 (annihilation).** Let $y\in A_r$. Suppose $\Delta$ is not the identity. Each side of the box has $r$ ends, and through strands use one end on each side. So both sides carry the same number of same-side chords, and both carry at least one. Of the chords on the top a shortest one joins neighbours $a,a+1$, since the ends between must pair among themselves. Its cap closes against $U_a$, so $\tau_\Delta(U_ay)=\delta\tau_\Delta(y)$. As $U_af_r=0$,
$$\tau_\Delta(f_ry)=\delta^{-1}\tau_\Delta(U_af_ry)=0 ,$$
and in the same way $\tau_\Delta(yf_r)=0$ from the bottom. Hence $\tau_\Delta(y)=\tau_\Delta(pyp)$. If $\Delta$ is the identity then $\tau_\Delta=\mathrm{Tr}$ by sphericality.

**Step 2 (compression).** Let $Z\perp T_r$. By G1 item 4 $pZp=0$, so Step 1 gives $\tau_\Delta(Z)=0$ unless $\Delta$ is the identity, where $\tau_\Delta(Z)=\mathrm{Tr}(Z\cdot1)=0$. By item 2 of (R) every $\langle v_P,Z_Iv_Q\rangle$ vanishes. Applying this to $x-E(x)$ gives item 1.

**Step 3 (second moment).** $\Omega_N\in V$, so item 1 gives $\|Z_I\Omega_N\|^2=\langle\Omega_N,E(Z^2)_I\Omega_N\rangle$. By G1 item 4 $E(Z^2)-c(Z)f_r$ is positive in $T_r$, with $c(Z)\ge\mathrm{Tr}(Z^2)/(2D)$. The arc map is positive, so
$$\|Z_I\Omega_N\|^2\ \ge\ \frac{\mathrm{Tr}(Z^2)}{2D}\,\langle\Omega_N,(f_r)_I\Omega_N\rangle .$$

**Step 4 (rainbow).** Run [G2](rainbow.md) with the categorical $f_r$ in place of the Jones–Wenzl element. By item 2 of (R) with $x=1$ the Gram matrix of the $v_P$ is $c\,\delta^{\ell}$. It is positive semidefinite because $\mathcal K$ is a Hilbert space, so G2's positivity assumption holds and $V$ is a copy of G2's quotient. By item 3 of (R) and G2 Step 1, $\Omega_N$ is the image of the Perron vector. G2 Step 2 is Step 1 here, and every entry $\langle v_P,(f_r)_Iv_Q\rangle$ is $0$ or $c\,\delta^\ell D$. The rainbow word of G2 Step 3 is a diagram identity, so it holds in $\mathcal C$ as $w=\rho\rho^*$ for the nested cups $\rho$. Then $\rho^*(f_r\otimes1)\rho$ is the identity closure, and $wf_rw=Dw$. G2 Steps 4 to 6 use only the reconnection rule and the Gram matrix. They give
$$\langle\Omega_N,(f_r)_I\Omega_N\rangle\ \ge\ 2C(\delta,r)\,D .$$
With Step 3 the trace $D$ cancels. $\square$

## Examples

- **Half-$E_8$, $k=3$.** Here $u=\bar u$, $r=6$ and $A_6\ominus T_6$ has eleven real self-adjoint directions ([G1](first-excess.md) §4). H16 and H19 Step 4, with the cut at the left end of the arc, supply (R) for arcs that begin at a cell boundary. So for $N\ge7$ every self-adjoint $Z\perp T_6$ obeys $\|Z_q\Omega_N\|^2\ge C\,\mathrm{Tr}(Z^2)$ with $C\approx7.7\times10^{-116}$ at $s=36/(13\delta)$.
- **$D_4$ with even part $\mathrm{Vec}_{\mathbb Z_3}$, $k=1$.** Take $u$ the simple object of the rank-one module category, so $\delta=\sqrt3$ and $u\bar u=1\oplus g\oplus g^2$. Then $T_2=\mathrm{span}\{1,p_1\}$ and $f_2=p_g+p_{g^2}$, so there is one direction $Z=p_g-p_{g^2}$ with $\mathrm{Tr}(Z^2)=2$. It is odd under charge conjugation. For the [star module](scope.md) with its periodic path representation, $\|Z_I\Omega_N\|^2\ge2C(\sqrt3,2)\approx1.3\times10^{-10}$ for $N\ge3$.

## Limits and open

- For other representations (R) must be checked, including the spherical pairing with the inserted observable. The spectrum of the Hamiltonian alone does not give it.
- The bound is real-linear, for each self-adjoint $Z$. For general $Z$ G1 bounds only $\|Z_I\Omega\|^2+\|Z^*_I\Omega\|^2$. Nothing is said about complex rank, energies, gaps or a scaling limit.
- Only the first even excess is covered. Beyond it the shorter algebra can already be larger and G1 no longer applies.
- Nothing uses $\delta\le2$. The [spin and Potts comparisons](scope.md) explain why criticality requires separate input.
- $C$ decays like $e^{-O(r^2\log r)}$ and is far from sharp.

## Diagnostics

The reported constants evaluate the displayed formula at its maximum $s=r^2/((2r+1)\delta)$. They are lower bounds only.

## References

- [G1](first-excess.md) items 1, 2 and 4, [G2](rainbow.md) Steps 1 to 6, [H16](disk.md) Steps 3 and 4, [H19](field.md) Step 4.
- [Penneys, §4](https://arxiv.org/pdf/1808.00323#page=23) for the spherical planar calculus with the two shadings.

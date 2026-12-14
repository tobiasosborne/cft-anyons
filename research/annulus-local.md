# Charge weights on fusion trees and on local bonds

*Research note, 14 December 2026. Argument by GPT-6.3 Astra, refereed and written up by Opus 5.5 ([review](reviews/annulus-local.md)). Sonnet 5.5 independently reviewed A9 and A10, so both are reviewed results ([second review](reviews/annulus-cocycle.md)).*

**Question.** Before committing to annulus tests ([annulus-test.md](annulus-test.md)), can lifted exponents $\Delta_c$ attached to fusion channels define a local lattice prescription directly, by attenuating channels with $e^{-t\Delta_c}$?

**Answer in brief.** Not naively. Attenuating one internal edge is inconsistent across a rebracketing, with an exact defect (A9). Endpoint weights telescope, which suffices for consistency. The converse holds for pointed categories, and in general only under exact positivity and naturality ([A13](annulus-cocycle.md)). On alternating fine bonds with two channels the exponents reduce to a negative Temperley–Lieb chain and survive only as a velocity, or as a dimerisation if the two orientations differ. A positive penalty on the total charge of two coarse cells has an empty zero-energy vector and falls under [R6′](vacuum-bond.md). Fine-bond penalties are frustrated and escape that mechanism (A10). Multi-channel bonds remain open.

## 1. Setting

$\mathcal C$ is a finite unitary fusion category with its standard spherical structure and dimensions $d_c$, as in (D) of [alternating.md](alternating.md). For simple $a,b$ let $P^{ab}_c\in\mathrm{End}(ab)$ be the isotypic projection onto the channel $c$, of trace $N_{ab}^cd_c$. A lift is a function $\Delta\ge0$ on simples with $\Delta_1=0$. It is extra data. No channel label is identified with a primary field and no CFT is assumed. Put
$$K_{ab}(t)=\sum_ce^{-t\Delta_c}P^{ab}_c,\qquad p_c=\frac{N_{ab}^cd_c}{d_ad_b},\qquad \sum_cp_c=1.$$
Work in a strict model, so the associator $F$ is implicit.

## 2. Results and proofs

**A9.** Let $t>0$.

1. On $ab\bar b$, with $\delta=\big(\sum_cp_c(1-e^{-t\Delta_c})^2\big)^{1/2}$,
$$\big\|K_{ab}(t)\otimes1_{\bar b}-1_a\otimes L\big\|\ge\delta$$
for every $L\in\mathrm{End}(b\bar b)$ fixing the unit channel, in particular $L=K_{b\bar b}(t')$ for any $t'$. So the two attenuations agree only if $\Delta$ vanishes on every channel of $ab$. For generators, $\|B_{ab}\otimes1-1\otimes B'\|\ge(\sum_cp_c\Delta_c^2)^{1/2}$ whenever $B'$ kills the unit channel.
2. Vertex weights $\omega(a,b;c)=g(c)/(g(a)g(b))$ with $g>0$ multiply along any fusion tree to $g(\mathrm{root})/\prod g(\mathrm{leaves})$. This is independent of bracketing and of internal labels.
3. If $\mathcal C$ is pointed, every positive vertex weighting whose tree products are independent of bracketing is of the form in item 2.

*Proof.* Let $v=1_a\otimes\mathrm{coev}_b/\sqrt{d_b}\colon a\to ab\bar b$, an isometry by the standard normalisation. The cup lies in the unit channel of $b\bar b$, so $(1_a\otimes L)v=v$. Since the $P^{ab}_c$ are orthogonal and sum to one,
$$\|(K_{ab}\otimes1)v-v\|^2=\sum_c(1-e^{-t\Delta_c})^2\,v^*(P^{ab}_c\otimes1)v.$$
Here $v^*(X\otimes1)v=d_b^{-1}\mathrm{ptr}_b(X)$ is a scalar on the simple $a$, fixed by $\mathrm{Tr}_a\mathrm{ptr}_b=\mathrm{Tr}_{ab}$. So $v^*(P_c\otimes1)v=N_{ab}^cd_c/(d_ad_b)=p_c$, multiplicities included. Every $p_c>0$ for $c\subset ab$, which gives item 1. The generator bound is the same computation.

Item 2 telescopes, since each internal edge appears once as an output and once as an input. For item 3, Hom spaces are one-dimensional and $F$-moves are phases, so bracket independence on three leaves reads $\omega(a,b)\omega(ab,c)=\omega(b,c)\omega(a,bc)$. Thus $\varphi=\log\omega$ is a real 2-cocycle on the finite group of simples. Averaging the identity over $c$ with $\psi(x)=|G|^{-1}\sum_c\varphi(x,c)$ gives $\varphi(a,b)=\psi(a)+\psi(b)-\psi(ab)$, which is item 2 with $g=e^{-\psi}$. $\square$

*Reading.* One attenuated internal edge cannot be imposed equally on both sides of a crossing move. Consistent positive natural weights see only endpoints ([A13](annulus-cocycle.md)). Conformal sewing is not excluded. There a crossing move changes the pants decomposition and its sewing parameters, and relates the two channel sums by a non-diagonal identity. A nontrivial channel weight must be paid for by geometry.

**A10.** Let $u\colon A\to B$ be a simple 1-morphism with $d=d_u>1$ as in [G5](alternating.md), and give the channels of $u\bar u$ and $\bar uu$ lifts with $\Delta_1=0$. On fine bond $k$ put $B_k=\sum_c\Delta_cP_c$, local gates $e^{-\tau B_k}$, the Trotter product of even and odd layers, and $H=\sum_kB_k$. The angular seam is the cyclic rotation of the periodic path space. No local twist is identified with a geometric translation.

1. *Frustration.* No nonzero vector lies in the unit channel of two adjacent fine bonds. So $\min H>0$ when all nonunit $\Delta_c>0$.
2. *Two channels.* If $u\bar u=1\oplus x$ then $\bar uu=1\oplus x'$ with $x'$ simple, and
$$H=\mathrm{const}-\frac1d\Big(\Delta_x\sum_{k\ \rm odd}U_k+\Delta_{x'}\sum_{k\ \rm even}U_k\Big).$$
With $\Delta_x=\Delta_{x'}$ this is the uniform negative cup chain of G5, and the exponent is a velocity after vacuum subtraction. Otherwise only the ratio survives, as a dimerisation.
3. *Coarse penalty.* For the half-$E_8$ site $Y=1\oplus x$ and $B=\Delta_xP_x+\Delta_yP_y$ on the two-cell charge, the all-empty vectors have zero energy. Every ground vector is killed by every term, and R6′(b) applies.

*Proof.* The unit channel of $u\bar u$ is $P_1=U/d$, by $R^*R=d$ and $\dim\mathrm{Hom}(1,u\bar u)=1$, and likewise for $\bar uu$. If $U_k\psi=U_{k+1}\psi=d\psi$, then $U_kU_{k+1}U_k\psi=d^3\psi$ and $U_k\psi=d\psi$, so $(d^2-1)\psi=0$. Positivity and finite dimension give item 1. For item 2, $\dim\mathrm{End}(\bar uu)=\dim\mathrm{Hom}(u,u\bar uu)=\dim\mathrm{End}(u\bar u)=2$ by Frobenius reciprocity, and $1$ occurs once, so $x'$ is simple. Then $B_k=\Delta_x(1-U_k/d)$ on cells and $\Delta_{x'}(1-U_k/d)$ on boundaries. For item 3 the $P_c$ are central in $\mathrm{End}(Y^{\otimes2})$ and vanish on the unit block, which contains the empty pair. This is the hypothesis of R6′(b). $\square$

*Half-$E_8$.* Take $u$ the odd generator of $E_8$ and $A=B$. Then $u\bar u=\bar uu=1\oplus x$. A lift by labels forces $\Delta_x=\Delta_{x'}$, and A10.2 returns the Hamiltonian $S$ of [H12](two-edges.md) for every $\Delta_x>0$. The assigned exponent is invisible.

*The distinction.* The fine unit channel is a single cup, and adjacent cups do not commute. The coarse unit block of $Y\otimes Y$ contains the product of two cell vacancies, and every two-cell window holds it at once. A penalty on coarse total charge is frustration-free with a product zero vector. A penalty on fine channels is frustrated. Both use the same vacancy, since the cell vacancy is the cup $R/\sqrt d$.

## 3. Open claims

- *Multi-channel escape.* If $u\bar u$ has $r+1\ge3$ channels, $B_k$ leaves the cup algebra and carries $r-1$ independent ratios. These are only candidates, since no proof shows that they change the Hamiltonian modulo constants, divergences and velocity. By A10.1 such a chain is frustrated. Whether any choice is critical, or reflects the lift in its scaling, is open. These terms lie outside the compression of G5 item 5, as in [G8](construction.md).
- *Geometry.* The two-channel gate is $e^{-\tau B}=e^{-\tau\Delta}\big(1+wU\big)$ with $w=(e^{\tau\Delta}-1)/d$. For $d=2\cos\gamma<2$, $w=\sin s/\sin(\gamma-s)$ fixes $s\in(0,\gamma)$, so the gate is proportional to the Temperley–Lieb face weight $\sin(\gamma-s)+\sin s\,U$ at spectral parameter $s$. Then $\tau\Delta$ would set an anisotropy angle rather than a charge weight. That the uniform Trotter product is the corresponding integrable transfer matrix is not checked here.

## 4. Diagnostics

The identity $\|(1-U_1/d)v\|^2=1-d^{-2}=p_x$ was checked by hand for $a=b=u$ in the Temperley–Lieb case. The Yang–Baxter identity for $\sin(\gamma-s)+\sin s\,U$ was checked numerically in the $E_8$ path representation on four steps, with $\gamma=\pi/30$. Neither tests a lattice limit.

## 5. References

- [G5](alternating.md) items 3 and 4 for the cups and the boundary projection. [R6′](vacuum-bond.md) §4 for the zero vectors. [H12](two-edges.md) for $S$.
- The face weight $\sin(\gamma-s)+\sin s\,U$ is standard for Temperley–Lieb models. No page is cited and it was only checked numerically here.

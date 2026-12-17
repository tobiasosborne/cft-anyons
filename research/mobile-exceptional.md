# A homogeneous annular chain for the half-$E_8$ double

*16 December 2026. L11, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/mobile-exceptional.md).*

**Question.** Can a single cyclic sum on powers of $Y=1\oplus x$ give all eighteen heat supports with the correct energies and spins through **bare block rotations**, with no fixed defect?

**Result under the inputs below.** Use the [L10](mobile-selector.md) mobile mark, the half-$E_8$ spin programs of [L9 §1](annular-exceptional.md) and a local change of spin basis. The [A2](annulus-lattice.md) interaction below is homogeneous at a fixed blocking scale, has radius $O(\log n)$, and is the same at every puncture. Energies relative to the common vacuum, positive-time heat and spatial rotations converge with the T19 sector labels. The local observable quotient on the joint supports is a separate question.

## 1. Removing the four-cell period

Use $4\mid n$ spin cells numbered from zero. Let $S$ denote the right **spin** shift. On a spin cell put $g=\exp(i\pi N/2)$ for total local occupation $N$. Put $G=\bigotimes_y g$ and $V_n=\bigotimes_y g^y$. Then
$$
 V_n S V_n^*=GS.
$$
This follows site by site with $g^n=1$. Every spin program $K_{q,n}$ in L9 commutes with $GS$. To check the only delicate term take the demodulated complex field of [T15 §2](wick-penalty.md) in a local ordered window. Shifting that expression to the next window contributes $e^{i\varepsilon\pi/2}$ relative to the new demodulated annihilator, and $G$ contributes $e^{-i\pi/2}$. The resulting sign is $+1$ on the $+$ branch and $-1$ on the $-$ branch, also for the adjoint. Translation stencils preserve it. Each density contains an even number of fields of one branch. NS contractions are invariant under the combined translation and phase since the free sea is an eigenvector of both. Equivalently evaluate them before moving the window, on the lifted NS grid. The same relation for the **even local spin matrices** continues over the cut by the translated-window prescription of T15. No identity for a single periodic Jordan–Wigner fermion under ordinary spin shift is needed. The mode squares, zero-mode targets and hopping are invariant.

Consequently $K'_{q,n}=V_n^*K_{q,n}V_n$ is invariant under $S$. Use translates of one term for it. Explicitly group the local terms by anchors within their support windows, translate each group back to site zero, add and divide by $n$. Summing translates of the result gives the average of all translates of $K'_{q,n}$, hence exactly $K'_{q,n}$. Radius and the $O(n^8)$ upper bound on the sum of local norms are preserved. The spin change of basis is undone on comparison vectors by using $V_n^*$ before embedding.

## 2. One cyclic sum

Use the outgoing label convention of L9, now on $n$ equal blocks:
$$
 K_{X,n}=\operatorname{Hom}_{\mathcal C}
          (F(X^\vee),(Y^{\otimes m})^{\otimes n}).
$$
Take the block large enough to hold all letters with their $2^{21}$ spin copies. The mark may occupy **any** of them. Use the tensor-power central lift of [H10](generator.md) with the all-vacancy word as the empty spin on $R$. For each simple candidate $q$ take the T22 targets for $q^\vee$, including the two fixed-point choices. Use the program $K'_{q,n}$ of §1, and set
$$
 t_q=q_{e,c}-q_s,\qquad p_q=\exp(-2\pi i t_q/n).
$$
The $q$ on the left denotes a central label. On the right $q_s=s(14-s)/30$ and $q_{e,c}=e/10+c/2$ are the discarded energies with $c\equiv s+e\pmod2$. By [T24 §4](exceptional-transport.md) and L9 §4, $e^{2\pi i t_q}=\theta_q$. In particular the full-turn condition in L10 is automatic. This choice fixes the otherwise free integer lift of the momentum.

Use (4) of L10 with $p=8$, so the selector and motion scales are $n^{78}$ and $n^{32}$. This is an $n$-dependent sum of translates of a single self-adjoint block interaction. Scalars are included in that sum. The range is $O(\log n)$ blocks, hence also $O(\log n)$ original slots because $m$ is fixed. The same interaction and the same translation rule serve every puncture. We specify it in scaled energy units. For A2 with velocity $v$ multiply by $2\pi v/n$ before its common vacuum subtraction.

## 3. Refining a coherent marker

At each size use [W18](periodic-bank.md) with the same four retained blocks in each group of eight as in [T16 §2](wick-tower.md). Prepare and refine the spin copies by the T16 vector step $A_n$ conjugated to $V_{2n}^* A_n V_n$. The on-site rotations may be made before and after the other gates, undoing the coarse change on retained sites. This spin circuit leaves all letters unchanged. Prepare the required spin pairs on fresh vacant letters. Apply all gates on the local code with identity off code.

One extra layer on the disjoint groups of eight refines the marker. In a group with one idle $B_q^0$ and all other letters $R$, the eight positions are eight orthogonal copies of $Fq$. For $j=4h+r$, $0\le r<4$, send the retained position $8h+r$ to
$$
 \frac{p_{q,2n}^{2j}}{p_{q,n}^{j}}\,
       \frac{|2j,q\rangle+p_{q,2n}|2j+1,q\rangle}{\sqrt2}.
 \tag{1}
$$
This notation describes a matrix on copies, tensored with $1_{Fq}$ and the spin identity. The four outputs are orthonormal. Complete to a unitary, act separately on each $q$ and by the identity on all other letter words. In the main convention the prefactor is one. All groups avoid the cut. Insertion of $R$ vacancies leaves the old marker unchanged by central vacancy. Thus (1) takes exactly the L10 idle wave $d_n$ to $d_{2n}$, simultaneously for every candidate. W18 gives intertwining of the corresponding operator step on all punctures. The bounded extra layer preserves the summable angular collars.

More generally for $h\in L^2([0,1])$ use the marker coefficients
$$
 d_n(h)=\sum_j p_{q,n}^j \sqrt n\int_{j/n}^{(j+1)/n}h(u)\,du\ |j,q\rangle .
$$
For step functions constant on a stage grid these vectors refine exactly from that stage. For general $h$ their norm is bounded by $\|h\|_2$ and tends to it by density. The spin comparison of T16 therefore gives, for simple $X$ and $q=X^\vee$, an isometry
$$
 W_X:L^2([0,1])\otimes\mathcal H_{\rm NS,even}\longrightarrow\mathcal H_X
$$
into the corresponding doubled Hilbert limit. Explicitly with $J_{X,n}$ the stage embedding and $T_n,\lambda_n$ the T16 ordered-word maps and phases,
$$
 J_{X,n}\big(d_n(h)\otimes V_n^*\lambda_n T_n\xi\big)
       \longrightarrow W_X(h\otimes\xi).
 \tag{2}
$$
First take grid step functions and fixed NS words. From some stage on the marker is carried exactly, so the summable vector errors are just the spin errors. Extend by the norm bounds and polarisation. Surjectivity onto the full tower is neither needed nor asserted.

## 4. Heat and spacetime translations

Put $W_X^0\xi=W_X(1\otimes\xi)$ and let $P_X$ denote the T22 support in even NS labels. By the uniform comparison of L10 §3, T15 with the shifted tests of T22 and (2),
$$
 J_{X,n}e^{-t\mathsf K_n}J_{X,n}^*
 \longrightarrow W_X^0 P_X e^{-t(L^-+L^+)}P_X(W_X^0)^*
 \quad\text{in trace norm}\qquad(t>0).                               \tag{3}
$$
As in T16, pass through a fixed finite grade window using (2) and then remove that window by the spin heat tail. This is the entire annular heat. No multiplicity from the circulating mark remains. The common finite vacuum minimum tends to zero and the vacuum ground line converges. Subtraction of that one minimum in every sector has no effect on (3). The real-time actions converge strongly on the supports by T16 §3.

For $4\mid l$ the rotation $U^l$ of the actual blocks acts on the idle image by (5) of L10. Conjugating the spin shift by $V_n$ contributes $G^l=1$. As $2\pi l/n\to x$ the result on the support tends strongly to
$$
 e^{ixt_q}e^{ix(D^--D^+)}=e^{ix(L^--L^+)}.
$$
Here $D^\mp$ are the free grades and $L^\mp$ the two retained Sugawara energies. This is precisely where the displacement of the one-mark momentum replaces the scalar correction in T24. The exact full turn at every size is $\theta_{X^\vee}=\theta_X$. These statements extend to general $X$ and arrows by the central multiplicity resolution of L9 §4.

**Optional all-shifts convention.** Start with $8\mid n$ and replace $p_{q,n}$ by $(-1)^s p_{q,n}$ throughout (1) and the motion term. The $n$th power and the compressed gap in L10 are unchanged. The NS sea has $21n/2$ particles so its $G$ phase is one. On an individual particle flip $GS$ contributes the carrier $i e^{-i\varepsilon\pi/2}$ and on a hole its inverse, in addition to the grade phase. The accumulated extra sign on $P_X$ is $(-1)^s$ by T22. Thus the extra marker sign cancels it for **every** $l$, with the same fixed-word argument. The factor in (1) now keeps track of the alternating carrier. This variant needs no change of the chiral theory.

**Scope.** This is an engineered homogeneous model on blocks of a fixed, possibly large number of $Y$ slots. The finite crossing data and the assigned affine actions enter the prescription. A homogeneous sum at the original single-slot scale, a fixed coupling theorem and recovery of the original nearest-neighbour spectrum are open.

## 5. Diagnostics

The [finite checks](../tests/test_mobile_selector.py) diagonalise the hard-core position adjacency through nine sites and compare its lowest energy to L10 (2). For all eighteen candidate phases they form the wrapped hop as the translate of the first bond, test the coherent momentum, and verify (1) on an arbitrary step envelope. Small wrapped endpoint examples test the cut phase and the norm lost on compression in [L13](mobile-endpoints.md). These calculations on the position space do not test the full scaling limit.

See [L12](mobile-observables.md) for the joint physical observable algebra and the failure of the vacuum-only test. [L13](mobile-endpoints.md) treats the actual annular endpoints and their products.

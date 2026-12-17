# Can one moving mark control dynamics inside each puncture multiplicity?

*16 December 2026. L35, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/mobile-return.md).*

**Question.** Can a single cyclic sum implement a table of noncommuting matrices on $V_z=\operatorname{Hom}(Fz,b)$ and physical spins, without a trial label on any idle letter? Even the hopping must work with a common coefficient at punctures with different full turns.

**Result under the inputs below.** Yes, under the size and locality assumptions below. The same coherent idle comparison works for **every** table, including terms mixing the copies of one puncture. A positive local term when the particle comes back compensates the twist-dependent energy of the mark. The full turn itself remains visible.

## 1. Data and statement

Take $n\ge4$ identical blocks. Fix the data of [L34](annular-return.md), an object $b$, and a finite-dimensional spin $S$ per block. All letters below must embed orthogonally into a fixed block, with the same choice at each position. The sufficient condition of [L7 §2](annular-selector.md) is a generating site with vacancy and unbounded unit multiplicity in its powers. Write $U$ for the bare right rotation of blocks and $S_n$ for ordinary right shift of the spins. For each nonzero $V_z$ give a self-adjoint spin density $h_{z,n}$ also acting on $V_z$, supported on spin sites within $r_n=o(n)$ of zero, with
$$
 K_{z,n}=\sum_{j=0}^{n-1}h_{z,n}^{(j)},\qquad
 h_{z,n}^{(j)}=(1\otimes S_n^j)h_{z,n}(1\otimes S_n^{-j}),
 \qquad n\max_z\|h_{z,n}\|=O(n^p),\quad p\ge1 .
$$
Assume a common lower bound and uniformly bounded heat traces at each $t>0$. These are matrices on $V_z\otimes S^{\otimes n}$. The density may be signed. In particular a matrix on $V_z$ alone divided by $n$ may be added.

Choose one real $\gamma$ avoiding the finitely many points for which $-e^{2\pi i\gamma}$ is a twist. For every $z$ let $e^{2\pi i t_z}=\theta_z$ with $|t_z-\gamma|<1/2$. We construct an interaction of range $O(1+r_n)$ blocks and polynomial strength, evaluated by [A1–A2](annulus-lattice.md) on any simple puncture, with
$$
 \|e^{-t\mathsf H_{z,n}}-D_{z,n}e^{-tK_{z,n}}D_{z,n}^*\|_1\longrightarrow0,
 \qquad U D_{z,n}= e^{2\pi i t_z/n} D_{z,n}(1\otimes S_n).              \tag{1}
$$
The idle isometries $D_{z,n}$ depend on the kinematics and $\gamma$ alone. The real-time actions agree up to $o(1)$ in operator norm on their images for bounded times. A zero $V_z$ gives vanishing heat trace. The denominator of the twist enters no block-size restriction.

## 2. A path with a free return end

Take $c=\bigoplus_s s$ as in L34. On every block take marked letters $B=b,A=b\bar c$ and ordinary letters $R=1,L=1,H=c$, each with the same spin copies. Count both marked letters in $M$. Use the [L7](annular-selector.md) penalties with just one path, deleting the last letter $B^1$ and the final square. Explicitly allow only
$$
             RR,\ LL,\ LH,\ HR,\ BR,\ AL,\ AH,\ RB,\ RA,\ HA .
$$
Penalise every other pair and unused summand by one. Use the transition squares of L7 for $BR\to AH$ by $\delta$ times (1) of L34, and for $HR\to LH$ by the identity of $c$. Here $\delta=n^{-2}$. These rules act trivially on spins. Write $C$ for the positive sum. In the one-mark sector the legal words starting at the mark are exactly
$$
                  BR^{n-1},\qquad A L^{y-1}H R^{n-1-y},\quad 1\le y<n.
$$
Both directions of each move preserve legality when applicable, so the illegal subspace has cost at least one. With $i$ the isometry of emission, the legal cost at each fixed position is
$$
          \|u_1-\delta i f\|^2+\sum_{y=1}^{n-2}\|u_{y+1}-u_y\|^2 .
$$
The kernel consists of the graph of $f\mapsto(\delta i f,\ldots,\delta i f)$, with squared norm factor $Z=1+(n-1)\delta^2$. Comparing to this graph at the same $f$ gives squared distance at most $n^2$ times the cost by telescoping. This includes $V_z=0$. We will only need a gap of order $n^{-6}$.

Choose phase and coordinates at position $j$ by the idle letter with arrow $f$ in the reference cut after suppressing units, spins always in fixed physical order. Write $\eta_j$ for this normalised graph isometry and $d_j$ for its idle replacement with coefficient one. Right rotation moves the mark one step, with wrap $\theta_z$ by A1, and shifts the spins. The idle projection determines the whole kernel vector. In particular
$$
                 D_{z,n}=n^{-1/2}\sum_{j=0}^{n-1}e^{-2\pi i t_z j/n}d_j
$$
has (1)'s rotation. Replacing $d_j$ by $\eta_j$ changes this isometry by $O(\sqrt n\,\delta)$.

**Return terms.** Write $X_j(M)$ for L34 (5) at $H A$ in positions $j-1,j$, zero on other letters. It acts on the spin indices of a specified local window if present, with identity on their letter objects and zero on unused summands in that window. On the full one-mark kernel its compression is zero off position $j$ and equals $\delta^2 M_z/Z$ there. Indeed only the last configuration has $H A$. At $j=0$, L34 (2) uses the right bend $U$ on the returning head. The A2 translate anchored at $n-1$ instead reads in the cut given by $U^{-(n-1)}=\theta_z^{-1}U$. That scalar cancels between the bra and ket. At other positions use the translates, with each spin index referred back to its physical position. The idle rotation acts on $V_z$ by a scalar, so there is no change of multiplicity coordinates.

## 3. One common hopping coefficient

Let $D_j^{\rm hop}$ move $BR$ to $RB$ by the identity on $b$ leaving spins fixed, zero elsewhere. Set
$$
 \begin{split}
     p_*&=e^{-2\pi i\gamma/n},\qquad
     b_z=2-\frac2Z\cos(2\pi(t_z-\gamma)/n),\qquad b_*=\max_z b_z,\\
     G&=2M-\sum_j(p_*D_j^{\rm hop}+\bar p_*D_j^{{\rm hop}*})
       -\frac{\pi^2}{n^2}(M-1)-b_*1
       +\frac Z{\delta^2}\sum_j X_j\big(((b_*-b_z)1_{V_z})_z\big).
 \end{split}                                                          \tag{2}
$$
The last term is positive on the **whole** microscopic space. The maxima can include empty $V_z$. We have
$$
         n^2 b_*\longrightarrow 4\pi^2\max_z(t_z-\gamma)^2<\pi^2 .
$$
The restriction of $G$ to $M\ne1$ is bounded below by $c_0/n^2$ for all large sizes, with $c_0>0$. To see this drop the return term. For zero marks the answer is $\pi^2/n^2-b_*$. For $k\ge2$ marks apply the hard-core bound of [L10 §2](mobile-selector.md), using only that each hop between two given configurations is a contraction. For $k=2$ the first two terms of (2) give at least $4-4\cos(\pi/n)$, asymptotic to $2\pi^2/n^2$. For $k\ge3$ they give at least $4k(k^2-1)/(3n^2)$. The inequality $4k(k^2-1)/3>k\pi^2$ holds uniformly with a positive margin from $k=3$ onwards. Subtracting the chemical and scalar terms proves the bound.

On the one-mark kernel of $C$, only the idle entries hop. As in L10 the compression of the hop is $T/Z$ with $T$ the forward position shift wrapped by $\theta_z$, times the spin and multiplicity identity. Thus compressed $G$ is
$$
                         2-Z^{-1}(p_*T+\bar p_*T^*)-b_z1.
$$
Its lowest position wave has the coefficients of $D_{z,n}$ and energy zero. The next energy is at least $c_1/n^2$ uniformly, since the finite set of $|t_z-\gamma|$ is strictly below $1/2$ and the two closest cosines differ to second order by a strictly positive constant. Without the return term a single subtraction would in general give different lowest energies for the punctures.

## 4. Local sum and estimates

For a common support window enlarge by the two return letters. Use
$$
   B_n=\frac{nZ}{\delta^2}\sum_j X_j\big((h_{z,n}^{(j)})_z\big),\qquad
   \mathsf H_n=n^{4p+62}C+n^{2p+20}G+B_n .                            \tag{3}
$$
The compression of $B_n$ to the lowest position wave of §3 in the clock kernel is exactly $K_{z,n}$. For each term the return probability is $\delta^2/(nZ)$. This uses the **same** multiplicity coordinate $f$ at all positions. There is no commutativity assumption on its matrices. Equation (3) is a sum of translates of one morphism after distributing the scalar.

We have $\|B_n\|=O(n^{p+5})$ and $\|G\|=O(n^3)$ since $b_*=O(n^{-2})$. Every term preserves $M$. On $M\ne1$ the energy is bounded below by a positive constant times $n^{2p+18}$. On $M=1$ the first gap is at least of order $n^{4p+56}$ and the perturbation norm is $O(n^{2p+23})$. The polar estimate of [L8 §2](annular-programs.md) gives effective error $O(n^{-10})$ on the kernel of $C$. Its next unperturbed gap from $G$ is at least of order $n^{2p+18}$ and the perturbation has norm $O(n^{p+5})$, giving effective error $O(n^{-8})$. These estimates include the isometries approaching the two inclusions in norm. If $V_z=0$ the first kernel is empty and the first gap estimate suffices on $M=1$.

All discarded energies diverge at least as a positive constant times $n^{2p+18}$ in an at-most-exponential space. The surviving effective operator differs in norm from $K_{z,n}$ by $o(1)$. Split the heat Duhamel integral at $t/2$ as in L8, using the given trace bounds and eigenvalue monotonicity under a scalar error. Replacing the composed low isometry by $D_{z,n}$ then proves (1). The unitary Duhamel estimate gives the asserted real-time comparison.

**Scope.** The norm of the term acting on the rare return grows with size. Neither the full dynamics nor the accessible multiplicity matrices have been derived uniquely from the bare letters. A uniformly bounded local operation on the idle states has no automatic access to the matrix (5) of L34. The [finite checks](../tests/test_mobile_return.py) test the two- and many-mark bounds, the free path, and the wrapped phase correction.

# Can the mark move, with a unique coherent ground state?

*16 December 2026. L10, by GPT-6.3 Astra, checked by Muse Wonder Full. [Independent review](reviews/mobile-selector.md).*

**Question.** The mark in [L7](annular-selector.md) breaks translation symmetry. Can a cyclic sum of the same local terms choose exactly one mark, move it coherently and retain the correct full turn at every puncture?

**Result.** Yes. Give idle marks a hopping phase fixed by their own candidate labels. A small chemical potential selects one mark. Hard-core exclusion beats this gain from the second mark onwards, regardless of the fusion channels. The low space contains one momentum of one mark, with the lift of the momentum chosen in advance up to the full-turn constraint. The construction applies to the whole finite list of local spin models in [L8](annular-programs.md) when they are translation invariant.

## 1. Cyclic letters

Use $n\ge4$ identical blocks. Each contains the direct sum of **all** the letters of L7, both marked and ordinary, with the same spin space on every letter, including the marked ones. Pad with unused summands to a power of $Y$ as before. Use the same embedding on each block. Let $M$ count marked letters $B_q^0,A_q,B_q^1$.

Use the L7 ordinary-pair rules, marked-to-ordinary and ordinary-to-marked boundary rules and all its transition squares at every translate. Forbid adjacent marks. Include the unused summand penalties and put $\delta=n^{-2}$. Denote this positive operator by $C_n$. The number of marks and the locations of unused summands are preserved. In particular with one mark its position is fixed by $C_n$. In the sector with that mark at site $j$, the L7 comparison applies by [A1](annulus-lattice.md) rotation, with $n-1$ ordinary sites and
$$
 Z=1+n\delta^2 .
$$
For simple puncture $z$, with $a=Fz$, the kernel in the one-mark sector consists of $n$ orthonormal clock states $\eta_j$ tensored with **all** spins. Only the letters for $q=z$ occur apart from the shared $R$. The gap there is at least $c n^{-6}$. The state $\eta_j$ has idle component $|j,z\rangle/\sqrt Z$. Here $|j,z\rangle$ is the letter $B_z^0$ at $j$, all other letters $R$, with vector $1_a/\sqrt{d_z}$ after suppressing units in a fixed cut. Number sites from $0$ to $n-1$ in rightward order with cut just before $0$. Choose phases by this idle component.

Let $T$ on position labels be the forward shift with wrap coefficient $\theta_z$. This is precisely the action of right rotation on the $\eta_j$ with spins suppressed. Indeed the idle word rotates with coefficient one until the marked block crosses the cut. Naturality moves all the unit inclusions through the bend, so the remaining coefficient is the full turn by A1. The idle component fixes the phase of each one-dimensional clock kernel. Rotation of spin copies is the ordinary cyclic shift $S$.

## 2. Selecting one mark

Fix real $t_q$ for each candidate with $e^{2\pi i t_q}=\theta_q$ and set $p_q=e^{-2\pi i t_q/n}$. At every ordered pair $j,j+1$ take the morphism $D_{q,j}$ moving $B_q^0 R$ to $R B_q^0$ by the identity of $Fq$, zero on other letters. **Leave the spin copies at their original sites.** At the seam use the usual A1 translate. Put
$$
 G_n=2M-\sum_{q,j}(p_q D_{q,j}+\overline{p_q}D_{q,j}^*)
            -n^{-2}(M-1).
 \tag{1}
$$
This has norm $O(n)$ and preserves $M$. The scalar is distributed over the sites. On the zero-mark block $G_n=n^{-2}$.

For $M=k\ge1$ decompose a vector by its set of $k$ marked positions and let $v_A$ be the norm of the component for a configuration $A$. For each move to an adjacent empty position the sum over $q$ is a contraction between the two spaces. The initial letter sectors and the final ones are pairwise orthogonal, also at the seam by unitary conjugation. Thus the quadratic form before the chemical term is at least that of $2k$ minus the ordinary nearest-neighbour hard-core adjacency on the nonnegative vector $(v_A)$. This comparison does not assume any scalar holonomy on the multi-mark blocks.

Map a position set in increasing order to the corresponding wedge of site vectors. Hard-core adjacency becomes the exterior **generator** of the one-body adjacency with wrap sign $(-1)^{k-1}$. On going through the cut a moved vector passes the other $k-1$ vectors, cancelling that sign. Thus the minimum of the comparison is
$$
 \sum_{r=-(k-1)/2}^{(k-1)/2} (2-2\cos(2\pi r/n))
 \ \ge\ \frac{16}{n^2}\sum_r r^2
 = \frac{4k(k^2-1)}{3n^2}.
 \tag{2}
$$
The sum advances in steps of one. These are the $k$ allowed frequencies of smallest absolute value, including the full-band case $k=n$. Use $\sin(\pi x)\ge2x$ for $0\le x\le1/2$. Consequently $G_n\ge0$ everywhere, and $G_n\ge n^{-2}$ outside $M=1$.

On the one-mark kernel of $C_n$ the compression of (1) is
$$
 2- Z^{-1}(p_z T+\bar p_z T^*)
$$
tensored with the spin identity. Indeed only the idle components can hop. On them the move through the cut is exactly the wrapped idle shift of §1, since the incoming neighbour is a copy of the unit. This can also be seen by expressing the wrapped pair in the cut just before site $n-1$, moving the mark there and undoing the cut change. Its cyclic product is the right full turn. Since $(p_z T)^n=1$, the lowest eigenvalue $b_n=2(1-Z^{-1})=O(n^{-3})$ is common to all punctures. Its gap in the compressed clock is at least $16/(Zn^2)$. The normalised lowest state and its idle replacement are
$$
 \eta=\frac1{\sqrt n}\sum_{j=0}^{n-1}p_z^j\eta_j,\qquad
 d=\frac1{\sqrt n}\sum_{j=0}^{n-1}p_z^j|j,z\rangle .                 \tag{3}
$$
They differ in norm by $O(n^{-3/2})$. Both rotate by $p_z^{-1}$.

## 3. Common cyclic interaction

Let $K_{q,n}=\sum_y k_{q,y,n}$ be the L8 programs with total local norm $O(n^p)$, $p\ge1$, now with $k_{q,y,n}$ translates of one term. Use head projections $E_{q,y}$ as there. Take
$$
 \begin{split}
 B_n &=\frac{n Z}{(n-1)\delta^2}\sum_{q,y} E_{q,y}\widehat k_{q,y,n},\\
 \mathsf K_n &= n^{4p+46}C_n + n^{2p+16}(G_n-b_n 1)+B_n .
 \end{split}                                                           \tag{4}
$$
All summands have the same translates for all punctures. Combining the finitely many types at a common anchor makes (4) a single cyclic sum. It commutes with the bare block rotation. The range is $O(1+r_n)$ and $\|B_n\|=O(n^{p+4})$. On (3) the probability of a head at $y$ with label $z$ is $(n-1)\delta^2/(nZ)$ since all positions of the mark except $y$ contribute. Distinct mark positions have orthogonal letters. Hence the compression of $B_n$ to $\eta$ tensored with spins is precisely $K_{z,n}$.

We claim (4) has the heat and time comparison of L8 (4) with $D_{z,n}:v\mapsto d\otimes v$. Here are the two gaps needed for a dimension-independent proof.

1. Outside $M=1$ the lower bound is $n^{2p+16}(n^{-2}-b_n)-\|B_n\|$ by (2). It grows at least as a positive constant times $n^{2p+14}$. Inside $M=1$ the first summand has gap $\Gamma\ge c n^{4p+40}$ above the $n$ position spaces and the sum of the other terms has norm $\beta=O(n^{2p+17})$. L8 §2 identifies the lowest band with the position spaces by an isometry differing from their inclusion by $O(\beta/\Gamma)$, with an effective operator differing from the compression by $O(\beta^2/\Gamma)=O(n^{-6})$. The rest has energies at least $\Gamma-\beta$.
2. On those position spaces the compressed second summand after subtraction is positive with kernel (3) times all spins and gap at least $16 n^{2p+14}/Z$. The remaining norm is $O(n^{p+4})$, including the preceding error. Apply the same estimate again. The resulting effective operator is within $O(n^{-6})$ of $K_{z,n}$, and the composed isometry differs from $D_{z,n}$ by $o(1)$ in operator norm. All omitted energies are at least a constant times $n^{2p+14}$ for large $n$.

The trace and time estimates in L8 §2 now prove the claim. In particular the full sector heat converges in trace norm to the embedded program heat in the sense of L8 (4). Bare spatial shifts satisfy the **exact** idle identity
$$
 U^l D_{z,n}=e^{2\pi i t_z l/n} D_{z,n} S^l .                         \tag{5}
$$
There is no fixed defect site or angle counterterm applied after selecting the sector. The choice of the integer lift of $t_q$ is data in the microscopic hopping. Its fractional part is constrained by the input crossing.

**Scope.** The mark survives as a delocalised degree of freedom in the Hilbert tower. A measurement on a proper arc can test whether it is present there and read its letter. This has to be addressed when passing to physical observables. The strong couplings and the auxiliary clock are part of this existence construction.

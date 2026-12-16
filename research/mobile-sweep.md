# Can one localise an arbitrary finite spin Hamiltonian?

*16 December 2026. L14, proposed by GPT-6.3 Astra. [Review request](reviews/mobile-sweep.md).*

**Question.** Suppose a continuum truncation gives good finite observables but only a global spin energy matrix. Can the resulting model have an actual local Hamiltonian on a homogeneous fusion ring?

**Proposed result.** Yes if the block size is allowed to grow. Use one more path out of the idle clock of [L10](mobile-selector.md). A head collects the spin copies in cyclic order, so the complete energy matrix can act at the last head position. A large penalty ensures that the low eigenvectors approach the original spin vectors with a single coherent mark. The head at its largest carries the full spin Hilbert dimension. This gives existence with a large local cost, without an efficiency bound.

## 1. Data

Use the [L7](annular-selector.md) finite categorical data with a generating $Y$ containing a vacancy and admitting arbitrarily many unit copies in powers. For each $n\ge4$ let $V_n$ be a spin space of dimension $d_n\ge1$. For each simple central candidate $q$ give any self-adjoint matrix $K_{q,n}$ on $V_n^{\otimes n}$ commuting with ordinary cyclic right shift $S$. Assume a common lower bound and uniformly bounded heat traces at each $t>0$. Choose $p_{q,n}=e^{-2\pi i t_q/n}$ with $e^{2\pi i t_q}=\theta_q$ as in L10. The local rule will depend on the entire list, without taking the actual puncture as a parameter.

## 2. A second path

Use the identical clock letters at all sites of L10, including their spin copies, and $\delta=n^{-2}$. Add one marked letter $P_q=Fq$ without spin, and the following unmarked ones for each $q$:
$$
 D_{q,i}=1\quad(1\le i\le n-2),\qquad
 G_{q,i}=V_n^{\otimes(i+1)}\otimes 1\quad(1\le i\le n-1).
$$
A Hilbert space multiplying an object denotes copies. New and old letters are orthogonal. With exactly one mark, the additional legal words starting there are
$$
 P_q D_{q,1}\cdots D_{q,k-1}G_{q,k} R^{n-1-k},
             \qquad 1\le k\le n-1 .                                 \tag{1}
$$
In this formula $R$ includes its ordinary one-spin factor.

Here are precise local rules. Keep the L10 allowed pairs. Add $P_qD_{q,1},P_qG_{q,1}$, the successive pairs $D_{q,i}D_{q,i+1}$ and $D_{q,i}G_{q,i+1}$ when defined, $G_{q,i}R$ for $i<n-1$, and $R P_q,G_{q,n-1}P_q$. No other pairs are added. Read cyclically from the single mark. The successive subscripts force (1) until the head appears, and thereafter only $R$ can follow on the ordinary part. No old marked letter can start such a path. Apply unit violation penalties and unused-summand costs as before.

Add the local difference squares of [L7 §2](annular-selector.md) for the transitions
$$
 B_q^0 R\longrightarrow P_q G_{q,1},\qquad
 G_{q,i}R\longrightarrow D_{q,i}G_{q,i+1}.
$$
The first has coefficient $\delta$, the others one. Each identification preserves the marked object and just groups consecutive spin indices, starting with the spin at the marked site. These are unitary identifications before the scalar weights. They and their reverses preserve the legal words when acting in the one-mark sector. Across the cut use the [A1](annulus-lattice.md) translates. Equivalently rotate to put the mark first. Each full word (1) then carries all $n$ spins in the stated order, with the same $\operatorname{Hom}(Fz,Fq)$ as the idle endpoint for an actual simple puncture $z$. In this chart none of the new transitions crosses the cut.

Let $C$ denote the full selector. On the one-mark space its kernel at each position is the L10 kernel with the $n-1$ new entries (1) appended, each with amplitude $\delta$ times the idle vector in these coordinates. Indeed the new squares just prescribe consecutive copies along a path with one fixed end. This leaves $q=z$ only and replaces the normalisation by
$$
 Z=1+(2n-1)\delta^2 .
$$
The one-mark gap is still at least $c n^{-6}$. In the L7 §3 estimate write $f'$ for the corrected idle vector. The difference of each new entry from $\delta f'$ is at most $\sqrt n\sqrt{\mathcal E}+\delta\|f-f'\|$ by telescoping the new squares. The endpoint estimate there gives $\delta\|f-f'\|\le C_0\sqrt n\sqrt{\mathcal E}$. Thus the added squared error is $O(n^2\mathcal E)$, within the previous bound. This holds for arbitrary superpositions of the spin indices by tensoring the finite singular value comparison with their identity.

## 3. Energy and size

Let $G$ be (1) of L10 with all the new $P_q$ counted as marks. It hops **only** $B_q^0$ through $R$ and leaves the spin indices in place. The comparison (2) of L10 applies unchanged, since the total off-diagonal map for any one move is still a contraction. In the compressed one-mark kernel its hopping matrix again has coefficient $p_{z,n}/Z$ in the forward direction with twist $\theta_z$ at the cut. For this claim use the isometric identification by the idle entry with spin indices in the **fixed physical order**. Moving just the idle mark leaves this order unchanged. The other components are orthogonal to the moving letters. Right rotation, in contrast, moves all the spins and the mark, so (5) of L10 is unchanged.

At every site put the on-site matrix $K_{q,n}$ in letter $G_{q,n-1}$, zero on all other letters, and sum over sites and $q$ with prefactor $Z/\delta^2$. Call this $B$. Each one-mark ground word has exactly one final entry with probability $\delta^2/Z$. On that entry the cyclic order starts at the mark and the energy is $K_{z,n}$ by translation invariance. Consequently the compression of $B$ is exactly $1_{\rm position}\otimes K_{z,n}$ throughout the one-mark kernel. The scalar cut phases cancel in this computation.

Embed the full finite list of letters in $Y^{\otimes m_n}$. For a fixed category one can use
$$
 m_n=O(n\log(2d_n)).
$$
Indeed use finitely many slots containing all simples and tensor with $O(\log(2n d_n^n))$ blocks each containing two unit copies. Taking extra copies permits the prescribed all-vacancy word. Let $D_n$ bound the full dimension in any simple puncture, for instance $\max_z d_z\,d_Y^{n m_n}$. Take
$$
 b=2(1-Z^{-1}),\qquad s_n=n+\log(2+D_n)+\max_q\|K_{q,n}\|,\qquad
 \mathsf K_n=s_n^{54} C+s_n^{20}(G-b1)+B .                            \tag{2}
$$
These are identical translates of a nearest-neighbour term on blocks, of range at most $2m_n$ among $n m_n$ original slots. The fraction of the circumference goes to zero.

Here $\|B\|=O(s_n^6)$ and $\|G\|=O(n)$. On mark counts other than one the gap above zero after all terms is at least a constant times $s_n^{18}$ for large $n$, as in L10 §3. With one mark the first gap is at least a constant times $s_n^{48}$ and the perturbation has norm $O(s_n^{21})$. The polar estimate in [L8 §2](annular-programs.md) gives effective error $O(s_n^{-6})$. The next gap is at least a constant times $s_n^{18}$ and the remaining perturbation has norm $O(s_n^6)$, again giving $O(s_n^{-6})$ error. The omitted heat trace is bounded by $D_n e^{-c t s_n^{18}}$, which vanishes even with growing letters. The low isometry differs by $o(1)$ in norm from $D_{z,n}$ tensoring the spins with the coherent idle mark of L10 (3). Therefore
$$
 \|e^{-t\mathsf K_n}|_{K_z}-D_{z,n}e^{-tK_{z,n}}D_{z,n}^*\|_1\to0,
 \qquad U^lD_{z,n}=e^{2\pi i t_z l/n}D_{z,n}S^l .                        \tag{3}
$$
The same comparison holds for real time on the idle image in operator norm locally uniformly in time, by the argument of L8 §2.

**Scope.** This is a geometric locality statement. The angular range is $O(1/n)$ and the term count per block can be combined into one. There is no bound independent of $n$ on the number of slots in a block or on the interaction strengths. Even a global matrix with no useful structure can be built into one letter. A scaling application therefore also needs a proof of which interval algebras survive, independent of merely reproducing the spectrum.

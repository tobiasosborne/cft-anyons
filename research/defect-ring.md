# Can the defect sit at the same seam on every ring?

*16 December 2026. L53, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/defect-ring.md).*

**Question.** In [L52](defect-matrices.md) the label at the first cell is an abstract matrix index. Can it be the actual charge in the hole of the ring, without selecting a Hamiltonian by hand for each hole?

**Result under the inputs below.** Under the hypotheses below, one nearest-neighbour interaction on growing blocks plus a single pinning term gives all the sector heats. The observable embeddings are local unital injections. They keep each central source in the retained word on the comparison space. The [L24](net-carriers.md) construction changes here, since the details need only central units. The physical observable net away from the seam is the common represented net of L52. At the vacuum it extends over the entire circle.

## 1. One position and one active pattern

Use the notation of L52, indexing the representations by the actual simple sources $z\in Z(\mathcal C)$, with $0$ the unit. Give a site $Y=FD$ with central vacancy, containing all ordinary simples in some power and with at least two copies of the central unit in a power of $D$. [L48](universal-site.md) supplies one. Use the actual spaces
$$
     \mathcal K_{z,k}=\operatorname{Hom}(Fz,Y^{\otimes m_N N})
$$
with the trace inner product of [A1](annulus-lattice.md). The outgoing convention assigns $z^\vee$. The seam precedes block zero.

Write $W=W_k$, $n=n_k$. Enlarge the common ancillary space of L52 by one orthogonal vector $\perp$, calling the enlarged space $U$. A spin is $V=W\otimes U$. In label $z$ remove the label coordinate of the L52 isometry, put its common ancilla at site zero and $\perp$ on all remaining sites. Denote this partial isometry by $T_z$, and use
$$
 K_z=T_z D_z P_{z,k} T_z^*+c_k(1-T_z T_z^*),\qquad
 c_k=(2+n\dim V+\max_z\lceil\|D_z P_{z,k}\|\rceil)^2.
$$
The complement contributes at most $(\dim V)^n e^{-tc_k}\to0$. Choose $N=nR\ge\max(2n,(\dim V)^n)$ strictly greater than all the norms $\|K_z\|$ and tending to infinity. Use the prefix spaces and flags of active positions in [L15 §§1–2](sparse-sweep.md), but select just the offset with active spins at $0,R,\ldots,(n-1)R$. With its insertion $E_0$ and the sparse space $\mathcal D$ of L15, take
$$
                K_z'=E_0 K_z E_0^*+N(1_{\mathcal D}-E_0E_0^*).
$$
The extra trace is at most $N^2e^{-tN}$. There is no cyclicity hypothesis on $K_z$.

Take the first selector and second collecting path of [L14](mobile-sweep.md) with L15's restricted prefixes, $\delta=N^{-2}$ and $Z=1+(2N-1)\delta^2$. Keep all central trials $q$, with a generating probe as in [L7](annular-selector.md). Let $C$ be the sum of the selector squares, including all violation penalties. Denote by $M_j$ the projector onto **all** marked letters at block $j$, including $P_q$ of L14. Set
$$
   C_\bullet=C+1-M_0+\sum_{j=1}^{N-1}M_j.
$$
The mark positions are conserved by $C$. Only the collector state changes at its anchor, and the hopping term of L10 is absent. Thus every position pattern except the prescribed one costs at least one, including no marks. At the prescribed position the kernel consists exactly of the histories with $q=z$ and arbitrary data in $\mathcal D$, with gap at least $cN^{-6}$ by L15 §2. Their idle label is $1_{Fz}/\sqrt{d_z}$, $d_z=\dim Fz$. Only the amplitude of the idle entry has to be replaced, from $1/\sqrt Z$ to one, when discarding the other entries with a total comparison error $O(N^{-3/2})$.

At each block on the final collecting letter $G_{q,N-1}$ insert the matrix $K_q'$ with prefactor $Z/\delta^2$, zero elsewhere. Call the sum $B_N$. The collecting transitions at the selected mark follow blocks $0,1,\ldots,N-1$ in the reference cut. The selector still uses the first path's across-cut cup comparison from L7. Use
$$
                  \mathsf H_N=N^{20} C_\bullet+B_N .                   \tag{1}
$$
This is the same rule in every puncture. The sole exceptional term is $-2N^{20} M_0$ relative to a uniform mark cost and a constant. The kernel compression of $B_N$ is exactly $K_z'$ because the final entry occurs at block $N-1$ with probability $\delta^2/Z$ and reads from block zero. All operators have range at most two blocks and $m_N=O(\log N)$ by the counting in L15.

Here $\|B_N\|=O(N^6)$, and the scaled gap is at least $cN^{14}$. The polar comparison of [L8 §2](annular-programs.md) gives operator error $O(N^{-2})$ on the low band. The omitted heat trace is bounded by $\exp(O(N\log N)-c' tN^{14})$ and the retained one is bounded by the program traces, up to a factor tending to one. Hence, if $\Lambda_{z,k}$ places $T_z$ in the idle anchored word via $E_0$,
$$
  \|e^{-t\mathsf H_N}|_{\mathcal K_{z,k}}
          -\Lambda_{z,k}e^{-tD_z}\Lambda_{z,k}^*\|_1\longrightarrow0
                      \qquad(t>0).                                    \tag{2}
$$
Real times agree on the label images locally uniformly in time by the same comparison. A simple isolated vacuum at zero gives convergence of its actual ground rays. No identification of bare translations with continuum spatial rotations is made.

## 2. Keeping the charge in the old word

There are $n$ groups of $R$ blocks, each group containing $L=m_N R$ sites. Let $\lambda_z:(W\otimes U)\otimes Fz\to Y^L$ include the first group with mark $B_z^0$ at zero, and let $\lambda:(W\otimes U)\otimes1\to Y^L$ include an ordinary group. In both, only the first register is active. The marked copies for distinct $z$ are orthogonal even for isomorphic $Fz$. Use $\sigma_z,\sigma$ for the restrictions to the ancillary value $\perp$. Write $S_z$ for the isometry of $W^{\otimes n}$ into the ring obtained by putting $\sigma_z$ first and $\sigma$ elsewhere, with input $1_{Fz}/\sqrt{d_z}$. Set
$$
                         \Xi_z(a)=S_z^* a_z S_z.
$$
For the next level choose the multiple $N'$ sufficiently large that $s=2L'-L>0$ and there is a central unit-copy inclusion
$$
       i:J\otimes U'\otimes U'\otimes\mathbf1\longrightarrow D^{\otimes s}.
$$
Here $J$ is the multiplicity space of L52 (4). The dimensions on the left are fixed before increasing $R'$ and central unit copies grow exponentially. Use the **same** inclusion for every label. Retain the first $L$ sites of each child pair. The pair unitary on the first pair sends each $\lambda'_z\otimes\lambda'$ to
$$
              (\sigma_z\otimes Fi)(Q_z\otimes1)
$$
in retained-then-detail order, reordering ordinary vector-space copies. This is a joint isometry since different marked labels are orthogonal on both sides. On the other pairs use $\lambda'\otimes\lambda'$ and $\sigma$ with the corresponding unmarked $Q$. Extend by unitaries between complements of identical simple multiplicities. Denote the product by $Z_k$.

As in L24 set $\alpha_k(a)=Z_k^*\iota_k(a)Z_k$ for the unital [W18](periodic-bank.md) inclusion on this retained word. Proper group windows map inside their child windows. On the new $\lambda$ words with source $z$ the compression is exactly
$$
                    \beta_{k,z}(\Xi_z(a))\otimes1_{U'^{\otimes 2n}},      \tag{3}
$$
where $\beta_{k,z}$ is the diagonal label block of L52. Indeed on these words every detail is a central unit arrow. Gathering moves it past retained factors as the unit. For an orthonormal list of such detail arrows $i_j:\mathbf1\to E$, the bend gives orthogonal central isometries $j_z^j=1_z\otimes(\bar R_E^*(i_j\otimes1))^*$ into $z\bar E$. Thus the gathered and bent vectors are $gF(j_z^j)^*$ with $g$ in the range of $S_z$. Naturality of $a$ under those central arrows gives (3), including for global families. A coarse projection onto simple source $w$ restricts on these words to $\delta_{wz}$, even when $Fw\cong Fz$. If the range of $S_z$ reduces $a_z$, the new comparison word space reduces $\alpha_k(a)_z$. In particular $\Xi_z'\alpha_k=\beta_{k,z}\Xi_z$.

## 3. Physical algebras

Form the unital limit and use $\Psi_z=\Phi_z\Xi_z$ with $\Phi_z$ the restriction of the L52 matrix representation to its diagonal corner. Equations (3) and L52 (6) give the convergence of compressed embedded families in [L25 (1)](net-gns.md), including adjoints. Matrices on $W$ away from the seam have common representatives acting on the active registers and as identity on ancillas. At the first cell use separate matrices on the orthogonal trial letters, extended by zero off the indicated local words. Such representatives reduce the old $\sigma$-spaces, and (3) carries them to the new words without leakage. They give the two multiplicative equalities in L25 §2. Irreducibility of the net on the line suffices for cyclicity there. The GNS comparison proof of L25 §§2–4 now applies using (2). The GNS spaces are infinite even if extra directions are needed, since the nontrivial interval factors act on the physical part. For arbitrary finite-dimensional comparison complements one can also reserve unused ancillary choices at a single cell, as in L25 §2.

For a local morphism in a compact bulk window the compression to $S_z$ contracts its input and output against the same ordinary unit-copy group inclusions on that window. The marked group is outside it, so its normalised identity contributes a factor one. The resulting single window matrix is independent of $z$, and the joint compression is exactly the common $\pi(B(I))$, with reducing representatives. In a prefix $[0,a)$ use group windows starting at the seam and ending strictly before $a$. The same contraction now uses $\sigma_z$ in the marked group and yields a labelled diagonal window matrix. Equation (3) and L52 give the upper inclusion in $\bigoplus_z e_z\mathcal E(a)e_z$. The reducing representatives of all such matrices and L52 §2 give equality after weak closure.

For an arc through zero work in the vacuum sector. In the $S_0$ word every group, including the marked one, is a copy of the unit. Recut by whole groups at an endpoint of the window. A1 applied to the group inclusions gives the cyclic permutation of the multiplicity indices with coefficient one. Compression of the local morphism is therefore a matrix supported on that cyclic window, whose vacuum cell factors lie in the same arc. This gives the upper inclusion there. For the lower inclusion, the compact subarcs on either side exhaust the two components of the arc with zero removed. Apply inner continuity and strong additivity at zero. Thus the vacuum net on the **whole** circle is $B$.

**Scope.** These are compressed inductive-limit assertions. The pin and the ancillary coordinate can be detected by individual microscopic probes. The old heat as an embedded observable vanishes on the physical space in the limit, because its compression to $S_z$ tends to zero by (2) and the unused $\perp$ at the marked site. A labelled diagonal operation at the seam does not yet change the topological source.

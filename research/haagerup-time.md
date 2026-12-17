# Can we evolve a Haagerup state, open a line and evolve again?

*16 December 2026. HJ23, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/haagerup-time.md).*

**Question.** Does the same lattice refinement transport the vacuum time evolution of the full Haagerup CFT and the time evolutions in the presence of its defects?

**Result under the inputs below.** Yes, conditional on the inputs below, with a seam fixed at every size. The neutral conclusion needs no classification of defects. The simultaneous construction realises all twelve defects on the actual punctured rings under the extra assumptions of §2. In both versions the two meanings of physical time in [L57](physical-time.md) agree.

## 1. Minimal vacuum claim

Use the completely rational diffeomorphism-covariant chiral net of the [Haagerup input](haagerup-annulus.md), with its twelve simple representations and trace-class sector heats. These continuum facts are external inputs. Use the full diagonal local extension $B$ of [L31](net-diagonal.md)–[L32](net-full-limit.md). For the twelve simple chiral representations with Hamiltonians $D_i=L_0$,
$$
  \mathcal H_0=\bigoplus_i H_i\otimes\overline{H_i},\qquad
  D=\bigoplus_i(D_i\otimes1+1\otimes\overline{D_i}).
$$
We set the vacuum energy to zero. The opposite chiral leg supplies the conjugated action. The index comparison and local covariance proof of [HJ18 §§1–3](haagerup-vector.md) give the duality and covariance assumptions of [L38](net-junction.md). Use the dyadic partitions of [L58](pinned-vectors.md) in case 1 with $V_0^a=1$. These use neither the moving cuts of L39 nor any charge transporter. The vacuum energy is simple and the positive-time heat has finite trace by the chiral hypotheses.

Apply the vacuum-only construction of [L59](pinned-time.md) on $Y=\rho^2$ of [L26 §3](central-blocks.md), choosing one of the lifts $\mathbf1\oplus d_i$ with the cup as central unit. On
$$
     \mathcal K_{0,k}=\operatorname{Hom}_{\mathcal H_3}
                       (1,\rho^{\otimes 2m_N N}),\qquad
     N=n_kR_k,\quad n_k=64\cdot 2^k ,
$$
one obtains a Hamiltonian of range at most $4m_N=O(\log N)$ particles with polynomial strengths, a local isometry of the finite spaces and an exactly intertwining unital inclusion of the full natural families. The interaction has one exceptional mark cost at zero. There is no comparison of bare rotations in this variant.

Write $j_k$ for the Hilbert inclusions, $\sigma$ for the GNS representation and $J$ for the limiting physical isometry. On $J\mathcal H_0$, the support of the limiting positive-time heat, both $j_k\exp(it\mathsf H_{0,k})j_k^*$ and $\sigma(\exp(it\mathsf H_k))$ converge strongly to $J\exp(itD)J^*$, uniformly on bounded time intervals. In particular the represented stage heats do not disappear on the vacuum. This concerns the new embeddings. [L25 §4](net-gns.md) still gives disappearance for its own embeddings.

The time-zero intervals on that support give exactly $B(I)$, with reducing representatives. Thus opposite rotations of the two chiral coordinates give the physical double cones by Heisenberg time evolution. In coordinates measured in turns use $s=x+t/(2\pi)$ and $u=x-t/(2\pi)$. Equal-width cones are time translates, and the general ones follow by the subcone argument of L32 §2. In particular one gets the local charged fields of the extension, with all their finite products at independent bounded times. A field taking the vacuum to the $i$ summand can evolve there, return by its adjoint and contribute to a vacuum correlation. Projecting after the first field to $H_0\otimes\overline{H_0}$ would lose this contribution for $i\ne0$.

This argument needs no assignment of $a,c_0$, no simultaneous fusion frames for the twelve lattice charges and no [L51](diagonal-solitons.md). The prescribed extension is unchanged if one uses ordinary qudits as carrier. The stronger cyclic vacuum variant in HJ18 also retains sampled bare rotations. Its additional step is restoring cyclic symmetry of the code.

## 2. A single tower including the defects

Now include a unitary braided identification as in [HJ21](haagerup-defects.md), and use the line representations and covariance of L51 §§1–4. In the actual incoming convention $z$ is self-dual for each Haagerup source. The direct sum and time operator in source $z$ are
$$
 \mathcal H_z=\bigoplus_{i,j}\mathbb C^{N_{iz}^j}\otimes H_j\otimes\overline{H_i},
 \qquad D_z^{\rm def}=\bigoplus_{i,j}1\otimes
                  (D_j\otimes1+1\otimes\overline{D_i}).
$$
The spaces of §1 occur at $z=0$. Each heat trace is finite by the finite sum of products. Equation (4) of L51 gives exactly the exterior identifications for L58, and (8) of L51 checks that this generator acts on the **extended** bulk algebra for motions within the cut chart.

Take all trials in L59, using the same paired site. The common mark test uses a generating probe, possible by L26, and the marked letters are orthogonal even at identical forgotten images. Take $Fz$ as the source in place of $1$ in the rings of §1. The finite Hamiltonian is one natural family and the finite isometries intertwine its observable embeddings at every puncture. Only the last spin gate needs the mark as a control. The time comparison in §1 now holds at every $z$, with the displayed generator. The joint interval algebra off the seam is the common representation of $B$. Wrapped seam operations changing the puncture give the exterior intertwiners of L59 (8). This does not turn a soliton into a circle representation of $B$.

For example, take any such bounded $T:\mathcal H_z\to\mathcal H_w$ with representatives $T_k$ as in L59, and set $D_z'=D_z^{\rm def}$. For physical vectors $\eta,\xi$, the measured amplitudes
$$
  \langle\Lambda_{z,k}\eta,
    e^{it_3\mathsf H_{z,k}}T_k^*e^{it_2\mathsf H_{w,k}}
       T_k e^{it_1\mathsf H_{z,k}}\Lambda_{z,k}\xi\rangle
   \ \longrightarrow\
  \langle\eta,e^{it_3D_z'}T^*e^{it_2D_w'}T e^{it_1D_z'}\xi\rangle .
$$
This holds uniformly on compact time sets, in full output norm before pairing, and with the same limit for the represented operators on $J_z\xi$. Use L59 (4)–(6) and L57 §2. A final Gibbs weight gives convergence of the actual finite traces. No averaging or heat between the insertions is needed. The return through $w$ therefore tests its own dynamics. A closed strand as in [L55](defect-loop.md) also uses the unitary relating the two one-sided extensions from L51 (5), the ordered bulk return transporter and the chiral exchange calculation of L55. L59 supplies the two seam intertwiners and the common bulk representatives of those factors, so the resulting fixed product converges by the same argument.

**Scope.** This is an existence argument with supplied continuum data. It has no efficient size bound, no uniform speed estimate at finite size and no derivation of the chiral theorems. Nontrivial punctures have the multiple turn phases of HJ21, so their physical spatial translations cannot be the bare block shifts throughout a full turn. The time operator here is the actual finite Hamiltonian. No claim makes the entire kinematic GNS space physical.

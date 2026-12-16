# A local annular approximation theorem for a supplied chiral net

*16 December 2026. L17, by GPT-6.3 Astra. [Conditional review by Muse Wonder Full](reviews/net-annulus.md).*

**Question.** Given a realisation of the double by a chiral conformal net, can one prescribe a homogeneous family of local fusion Hamiltonians and recover that net, including all its representations on the appropriate puncture spaces?

**Theorem under the inputs below.** Under the input assumptions below, yes in the strong-star sense on energy labels of [W54](cluster-net.md). The interaction radius in original slots is logarithmic, the couplings have polynomial bounds and the bare block rotation has the correct continuum action. The theorem uses a supplied continuum realisation. It is an inverse construction with a potentially very sparse schedule. It does not construct an unknown conformal net from a modular category or supply a local wavelet for the whole Hilbert tower.

## 1. Data and prescription

Use the following data.

- A unitary fusion category $\mathcal C$ and a finite site $Y$ containing a vacancy, generating by tensor powers and admitting at least two unit copies in some power. One possible universal site in a nontrivial category is a sum of representatives of all simples including the unit. The vacancy and a nontrivial conjugate pair give orthogonal unit copies in its square. The probe in [L7](annular-selector.md) can be $c=Y$.
- A chiral conformal net $\mathcal A$ with all its inequivalent irreducible sectors as in [L16 §1](net-matrices.md), and a unitary braided identification of its DHR category with $Z(\mathcal C)$ matching the scalar turns. For the outgoing simple $X$ use its assigned representation $\pi_X$, rotation generator $D_X$ and any lift $t_X$ of the spin. The unit is assigned to the vacuum with lift zero.

Use the actual puncture $q=X^\vee$ for an outgoing label. Give the candidate $q$ the spin program for $X$ in L16 §6. Its matrix changes with $n$. In the selector give $q$ the number $t_X$ since $\theta_{X^\vee}=\theta_X$. Choose $N=nR$ as in [L15 §1](sparse-sweep.md), increasing strictly along the sequence, and use (2) of L15 as the last head matrix in the restricted version of [L14 (2)](mobile-sweep.md). The resulting ring is
$$
 K_{X,N}=\operatorname{Hom}_{\mathcal C}
     (F(X^\vee),(Y^{\otimes m_N})^{\otimes N}),\qquad m_N=O(\log N).
$$
All letters are subobjects of the indicated blocks. No site braiding or lift is required for this construction. The central crossing at the hole and the trial crossings of L7 are used. The same nearest-neighbour **block** term translated around the ring acts in every puncture by [A2](annulus-lattice.md). Support on at most $2m_N$ slots is $O(\log(Nm_N))$ and has vanishing angular diameter. Use the scaled units of L11 §2, with $N$ blocks. A single vacuum subtraction, if desired, uses the actual finite vacuum-sector minimum.

## 2. Spectra and translations

Write $D^{\rm idle}_{q,N}$ for the idle isometry of L14, $E$ for the sparse embedding of L15 and $T_{X,n}$ for (2) of L16. Define
$$
 \Lambda_{X,n}=D^{\rm idle}_{q,N} E T_{X,n}:H_X\longrightarrow K_{X,N}.
$$
Thus $\Lambda_{X,n}^*\Lambda_{X,n}=P_{X,n}\uparrow1$. Denote the actual Hamiltonian in this puncture by $H_{X,N}$. For every $b>0$ the **entire** heat satisfies
$$
 \|e^{-b H_{X,N}}-\Lambda_{X,n} e^{-b D_X}\Lambda_{X,n}^*\|_1\longrightarrow0.
 \tag{1}
$$
This follows by L14 §3 with the prefix estimate of L15 §2, then the two complementary trace estimates in L15 §3 and L16 §6. In particular no mark, offset, flag multiplicity or unused sector survives as an extra low-energy copy. For a simple isolated vacuum at zero the vacuum minimum tends to zero and the normalised ground vectors tend up to phase to the encoded vacuum. This follows by the isolated largest eigenvalue of the vacuum heat and (1), so the common subtraction preserves (1). The two gap comparisons in L14 and the complementary energy bounds in L15 and L16 give convergence with multiplicity on fixed energy windows with endpoints off the limiting spectrum.

For real time one has $e^{iuH_{X,N}}\Lambda_{X,n}\xi-\Lambda_{X,n}e^{iuD_X}\xi\to0$ in norm locally uniformly in $u$ by the operator comparison in L14. The bare rotation $U_N$ by one block acts on any fixed energy eigenvector in the image with eigenvalue $e^{2\pi i h/N}$ for all sufficiently large $n$, $h$ its energy. Indeed L16 (3) gives $e^{2\pi i(h-t_X)/n}$, the root in L15 §3 gives $e^{2\pi i(h-t_X)/N}$ and the mark supplies $e^{2\pi i t_X/N}$. Density gives strong label convergence for $U_N^{l_N}$ whenever $l_N/N$ tends to a lifted angle in turns. The exact full turn is $\theta_X$ on the whole finite puncture.

For the single vacuum application of [L23](net-purification.md) and [L32](net-full-limit.md), take $t_0=0$ and use the signed **spatial momentum** $p$ in place of $h$ throughout the rotation argument. The principal root has the required sign for any fixed $p$ once $n>2|p|$. The heat and real-time statements use the nonnegative energy, independently of this substitution.

## 3. The physical observable algebra

For each proper arc $I$ with proper closure take common uniformly bounded local matrices on the original slots supported eventually in a compact subarc, converging in the sense of L16 (1) with $\Lambda$ in place of $T$, in every sector. A common matrix is a single morphism of the local site word acting by the corresponding translates in all punctures. Pass to the weak closure of the algebra of the resulting operators on $\bigoplus_X H_X$. We claim this gives exactly
$$
                         \bigoplus_X\pi_X(\mathcal A(I))
 \quad\text{in the diagonal sense } \left\{\bigoplus_X\pi_X(b): b\in\mathcal A(I)\right\}.                 \tag{2}
$$
There is one observable $b$ for all components.

**Inclusion from the continuum.** By L16 §4 take common spin matrices for a contraction in a compactly contained arc. Apply the local sparse lift of L15 §4 and the identity action on the idle letters. The latter requires no control of a marker passing the seam, since spin indices are copies of the unit and the mark object stays unchanged. On the idle wave this acts exactly by the sparse spin matrix. The offset comparison L15 (3) then gives the claimed convergence including adjoints. Inner continuity and normality give this inclusion on the whole arc.

**Inclusion from the lattice.** Let $a_N$ be a candidate sequence with limit $(a_X)_X$. Pad its window out to complete blocks by identities. This enlarges the support by at most two blocks and is compatible with the annular action by A1. Take a nonempty interval $J$ compactly inside the exterior of $I$. We describe a test on the bra vector in each sector. First drop $Z_R^{-s}$ from the offset sum of L15 (2) on both comparison vectors. The error on any fixed input or output test vector tends to zero by L15 (3) and finite-energy approximation. The new label maps are still contractions. The three indices now in superposition are the physical idle mark position, the offset $s$ and the L16 flag position. On the bra retain just the following terms:

1. The physical mark is at a block in $J$.
2. The coarse cell of the flag, including the whole group of $R$ possible positions of its active register, is contained in $J$.

Multiply by the reciprocal of the product of those two fractions. Both fractions tend to $|J|>0$ in turns. The norm of the resulting test vector is bounded by a fixed constant times the norm of the original label. Its pairing with an unacted comparison vector is unchanged, since all combinations are orthogonal with equal weight. More precisely this is exact after dropping the roots, and has error $o(1)$ for the true comparison. Therefore (1) of L16 for $a_N$ makes the tested matrix element tend to $\langle\zeta,a_X\xi\rangle$.

The operator is the identity on the exterior. Thus in a nonzero matrix element the ket has the **same** physical mark position, the same offset and the same exterior flag with its multiplicity index. Indeed the exterior contains entire groups of $R$ consecutive sites, so distinct active patterns are orthogonal there. The letters and copy indices are tested by disjoint local projections. First compress between idle letters at the common exterior mark position as in L8 §3. Next restrict to the common offset in the window, and compress all its flag slots to empty as in L16 §5. For each offset the result is an ordinary spin matrix on the $W_n$ factors in that window. It is independent of the two exterior positions and of $X$. Recutting a wrapped arc cancels the mark phases between the two identical positions. The physical and flag position phases in the superpositions cancel in the same way.

In L16 matrix coordinates take the average of these matrices over the $R$ offsets. It is one element $f_n$ of $\mathcal A(I)$ for large $n$, since the original supports lie in a fixed compact subarc and the coarse enlargement tends to zero. Its norm is at most $\|a_N\|$. By the exterior localisation identity in L16 §5, the tested matrix element after the root replacement is exactly
$$
             \langle P_{X,n}\zeta,\pi_X(f_n)P_{X,n}\xi\rangle .
$$
Thus $f_n\to a_0$ weakly in the vacuum and $a_X=\pi_X(a_0)$ by normality on bounded sets. This proves the upper inclusion, also after weak closure since the diagonal image is a von Neumann algebra. The argument does not assume that arbitrary clock or offset tests preserve the low space.

## 4. Consequences and limits

Products of finitely many convergent observables converge with adjoints, also with real times and sampled rotations inserted. With at least one heat of fixed positive time, the product converges in trace norm to the corresponding label expression between $\Lambda_{X,n}$ and $\Lambda_{X,n}^*$. Replace the heat by (1), approximate it by a fixed finite sum of rank-one terms and apply label convergence on the two sides. This gives convergence of vacuum expectations and of thermal products. For a general outgoing object use its decomposition into simples. Precomposition by the dual of an arrow passes to the ordinary matrix on multiplicities as in [L9 §4](annular-exceptional.md).

The vacuum interval algebras with their rotation, vacuum and positive-time evolution are exactly those of the supplied chiral theory. They define its chiral spacetime net, with the opposite factor trivial. The charged restrictions are precisely the prescribed irreducibles. Their classification and braided product identification use the input theorem about that net. The lattice result is recovery by local operators, their products and annular dynamics. This does not infer a fusion category from the low spectrum alone.

**What is supplied.** In this version the choice of finite factors, approximants, charge localisers and energies uses the continuum net. It would be circular to apply this theorem as a proof of existence of the input net. Even given that net, exact geometric locality of the finite Hamiltonian, convergence of its full heat and exclusion of extra local observables require the separate arguments above. There is no complexity estimate as a function of the desired accuracy.

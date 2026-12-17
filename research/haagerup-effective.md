# Can we specify both the interaction and the vector maps from finite data?

*16 December 2026. HJ19, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/haagerup-effective.md).*

**Question.** The stronger lattice limit of [HJ18](haagerup-vector.md) uses choices in infinite factors. Does the finite input of the diagonal construction suffice to calculate an entire sequence of those lattices, with actual isometries of the state spaces?

**Result under the inputs below.** Subject to the continuum hypotheses in [HJ4 §1](haagerup-annulus.md), [HJ7 §1](haagerup-names.md) and the studies cited below, it does. On request for an index $k$, a terminating algorithm specifies a neutral pure Haagerup ring, local interaction and the next vector and observable maps by finite algebraic data. One can give the same algorithm an ordinary qubit carrier. The CFT recovered is the full diagonal vacuum theory. Its local algebras include the bounded charged fields, including products with no heat inserted between them. The proof gives no useful size estimate in $k$.

## 1. Input and local information

Take a finite algebraic unitary presentation of $\mathcal H_3$ including the unit, simple bases, dualities and associators. On the chiral side supply the finite algebraic embedding and real form of HJ4, and $\dim A(S)=36625$. Use also the strong generation through weight three and $\dim S_3=956$ of HJ4 to find the graded generating list. Assume the cited results identifying the chiral net and **all** its irreducibles, their fusion rules and the conformal inclusion in $V_{E_6\oplus A_2}$. These are promises on the input. Their computer-assisted parts are separate from this construction.

Use [L20](net-algebraic.md), [L19](net-resolvents.md) and HJ4 to compute the graded bases, modes and local contractions. By HJ7 §§1–2 and [L28](net-localisers.md)–[L29](net-fusion-computation.md) first find the localiser for the summand $b$ of the ambient vacuum, then split $b^2$ into all twelve simples and compute the other fusion frames. As in [HJ8](haagerup-diagonal.md) either order of the two ambiguous names gives exactly the same required integers. The names are not needed to pair a module with its conjugate. [L31](net-diagonal.md) then gives the full local lists with adjoints on
$$
           \mathcal H=\bigoplus_i H_i\otimes\overline{H_i},\qquad
           H=\bigoplus_i (D_i+\overline{D_i}),\qquad
           P=\bigoplus_i (D_i-\overline{D_i}).
$$
Here $D_i$ is the chiral conformal energy, and tensor identities are suppressed. In these coordinates the algebra of the two chiral observables preserves each summand. It would be insufficient to use only that list in the next step.

## 2. Two quantitative inputs for the split

Let $g$ be the size of the positive-weight strong generating list in L20, including any extra generators used there, and $d_i$ the dimension of top $i$. For a chiral grade $q$ above this top the dimension is bounded by $d_i$ times the number of $g$-coloured partitions of $q$. Indeed sort the negative modes of generator words into a fixed total order, after sorting by sign. Every inversion can be swapped with a commutator of strictly lower total generator weight by L20 (1). Normal products give finite sums on the homogeneous suffix, and derivative modes reduce to generator modes with scalar coefficients. Induct first on weight, then on inversions. Positive modes on the right annihilate the top and the zero modes there give vectors in the same top. Thus ordered negative strings span, with one colour per generator and part size equal to the grade increase of each mode.

Consequently, using nonnegative lowest weights and $\sum_i d_i^2=36625$,
$$
 \log\operatorname{Tr}e^{-yH}
   \le \log 36625+2g\sum_{j\ge1}\frac{1}{j(e^{yj}-1)}
   \le \log 36625+\frac{g\pi^2}{3y}\qquad(y>0).
$$
This gives the effective growth bound of [L43](net-predual.md) with $p=1$. Cutoffs $H\le k$ and momenta in them are computable by the grade construction. No positivity of $P$ is required.

For two closed separated subarcs at angular distance $\delta>0$ in turns, take rational $0<r<\min(1/2,\delta)$. Real time $t$ translates their two light-ray coordinates by $t/(2\pi)$ in the same light-ray direction, hence by opposite displacements in the spatial coordinates of L31. For $|t|<2r$ the translated double cone of one and the unshifted one of the other stay spacelike separated, using lifts with the original cyclic order. Locality of the **extension** therefore gives the commutation interval in L43. This uses the positive time evolution of the supplied theory, independently of any lattice limit.

## 3. From gates to a ring

1. HJ18 gives the one- and two-interval dualities and spatial covariance. [L45](net-diffeomorphisms.md) computes the genuine spatial action and its inverse from the graded chiral input. The phases cancel within each pair. The two quantitative inputs of §2 and the local lists let [L44](net-effective-split.md) and [L46](net-effective-junction.md) compute the split, transition gates and one initial vacuum isometry. The choices in these searches can be fixed by a deterministic dovetailing order.
2. Apply [L47](net-effective-bins.md) with $P_k=1_{[0,k]}(H)$ to obtain algebraic spin matrices $K_k$, label maps $T_k$ and local circuits $L_k$. In particular no random samples enter the Hamiltonian. For any computable local contraction with computable adjoint, L47 §4 also computes representatives with shrinking collars, by using e.g. a margin $1/\sqrt{n_k}$ with rational rounding upwards. The same strong limits hold since the errors there are independent of this margin once it exceeds $20/n_k$.
3. For the pure carrier take $Y=\rho^2$ with the tensor-unit summand as vacancy. [L26 §3](central-blocks.md) gives a central lift with central vacancy. For an effective choice solve the finite equations for a unitary half-braiding on $Y$ fixing this inclusion. In simple bases use unknown unitary matrices for $Y\otimes s\to s\otimes Y$ on each simple $s$, impose the unit equation and equate the crossings past $s\otimes t$ obtained by the two successive crossings and by resolving $s\otimes t$ into simples on each basis inclusion. These suffice by semisimplicity, naturality and the hexagon. The equations for the specified unit summand are linear. Existence over the complex numbers with conjugation gives a real algebraic solution in real and imaginary parts by real closed field transfer. Enumerating algebraic matrices with exact tests also suffices. This argument needs no published gauge for the centre and no full-support condition on the lift. The qubit choice is $Y=1^{\oplus 2}$.
4. Choose $N=n_k R$ and $m_N$ by the explicit inequalities of [L41](net-vector-lattice.md), retaining earlier choices. The word multiplicities are computable by the fusion matrix. The strict comparison $N>\|K_k\|$ is algebraic. The local word tables, unit-copy bases, mark gates and isometric completions on the finite multiplicity spaces all use algebraic operations, with orthogonal complements obtained by finite Gram–Schmidt. On the pure chain the space is
$$
                 \operatorname{Hom}(1,\rho^{\otimes 2m_N N}) .
$$
The interaction spans at most $4m_N=O(\log N)$ original slots, with period $2m_N R$. The relative period tends to zero as $1/n_k$. The step on state vectors spreads an interval by an angle summable over the steps.

For explicit matrices of the full natural-family inclusions in [W18](periodic-bank.md), also compute representatives of the simple punctures. Enumerate twelve-tuples of underlying direct sums and algebraic unitary half-braidings by the equations in step 3. Require each central endomorphism space to have dimension one and the central Hom spaces between distinct entries to be zero. These are exact rank tests on the linear equations of intertwining the simple crossings. A tuple exists over the algebraic numbers by real closed field transfer applied to the equations and rank conditions on the underlying direct sums of a complete complex list. The centre has twelve simples by the stated inputs, so the accepted tuple is complete. Resolve each effective puncture $z\otimes\bar E$ of W18 into these simples with the same linear equations, followed by Gram–Schmidt in the central Hom spaces. W18 then yields algebraic matrices on every component. This enumeration needs no matching with the chiral list. On qubits the only central simple is the unit.

By [L42](net-vector-limit.md) and HJ18 the resulting limit has the indicated heat and interval algebras on the physical support. As the observation size grows, the represented stage heats converge strongly to the same operator as the measured heats placed by the isometries. The measured heats converge in trace norm. The whole GNS Hilbert space can still be larger.

**Scope.** The input chooses the chiral theory and the carrier. The pure chain imposes genuine recoupling and crossing constraints on the finite maps. The construction assigns no spectra to the eleven other punctures. Its claim of effectivity means a finite algorithm with termination under promises. No full-size matrix has been constructed by running this search.

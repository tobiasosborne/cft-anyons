# Can two local Hamiltonians agree in the diagonal vacuum and disagree at a puncture?

*16 December 2026. HJ16, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/haagerup-return.md).*

**Question.** How much does even the entire neutral operator-algebraic limit say about the response to an annular source? Keep the same pure Haagerup particles, the same finite spaces, the same embedding of every observable, the same continuum input and the same neutral vacuum limit. Can a choice of one local term change a punctured heat character?

**Result conditional on the inputs below.** Yes. Two copies of the diagonal limit at the source $c_0$ can either remain at the same energy or split by an arbitrary prescribed $\Delta>0$. The limiting ground energy is unchanged. For example, with $Z(t)$ the diagonal vacuum partition function of [HJ8](haagerup-diagonal.md), the limiting traces are
$$
 \begin{array}{c|ccc}
       &0&b_{\rm H}&c_0\\ \hline
   \text{equal energies} & Z(t)&Z(t)&2Z(t)\\
   \text{split energies} & Z(t)&Z(t)&(1+e^{-t\Delta})Z(t).
 \end{array}                                                           \tag{1}
$$
All nine other punctures have vanishing heat trace in these examples. Even normalised thermal correlations of bounded local operators at strictly separated Euclidean times agree in all three surviving punctures, in the sense of §3. They cannot see the change in (1). The extra factors are multiplicities of the diagonal vacuum in the common local action on the annular comparison spaces. The nontrivial chiral representations of [HJ6](haagerup-tower.md) use a different construction.

## 1. Input and two choices

Use $\mathcal C=\mathcal H_3$, the fixed block $Y=\rho^2\simeq F(1\oplus d_i)$ of [L26 §3](central-blocks.md), and the chiral input, diagonal net and purification programs of HJ8. Denote the latter spin matrices by $K_n$, the diagonal Hilbert space by $\mathcal H$ and its Hamiltonian by $H$. Assume the general approximation inputs of HJ8. We change the implementation of the spin programs on the pure ring.

Take mark object $1$ in [L36](sparse-return.md), so $V_z=\operatorname{Hom}(Fz,1)$. For clarity $b_{\rm H}$ denotes the Haagerup central simple of dimension $1+3d_\rho$. Use the restriction for $\mathcal H_3$ of [HJ10 §3](haagerup-overlap.md), equivalently unit induction $0+b_{\rm H}+2c_0$ in [Arhancet II, Proposition 3.6, pp. 17–18](https://arxiv.org/pdf/2611.03560v2#page=17). This is an assertion about the forgetful functor. It uses no identification of the two chiral tops. Thus exactly the three spaces in (1) are nonzero, of dimensions $1,1,2$ respectively. Their twists are one. Choose a generic $|\gamma|<1/2$ in L35 so all three lifts are zero.

In the first table use $K_{z,n}=1_{V_z}\otimes K_n$. In the second use
$$
        K_{z,n}=M_z\otimes 1+1_{V_z}\otimes K_n,\qquad
        M_0=M_{b_{\rm H}}=0,\qquad M_{c_0}=\Delta|v\rangle\langle v|       \tag{2}
$$
for any fixed unit vector $v$ of $V_{c_0}$. These commute with the spin shift and have the same uniform lower and heat bounds up to the factor two in the trace. Use a single size schedule for the two tables, allowing for $\Delta$. Both give the spaces
$$
              K_{z,N}=\operatorname{Hom}(Fz,\rho^{\otimes 2m_N N}) .
$$
Only the return energy at the last two letters of the sweep changes. The extra matrix in (2) is tensored with the identity on $\operatorname{ran}E$ and extended by zero on $\mathcal D\ominus\operatorname{ran}E$. Apply the **single** local rule of [L34 (5)](annular-return.md) to that table, translated and scaled as in L36. No source-specific subtraction is made. The period is $2m_N$ original particles, range at most $4m_N=O(\log N)$ and strength polynomial. The large coefficient compensates the small probability of the return. There is no assertion of a small perturbation in microscopic norm.

## 2. What is held fixed in the vacuum

Write $F_{z,N}$ for (1) of L36. The idle configurations, including the offset phases and mark positions, are common to the tables. In particular with $\mathsf H^{(i)}_{0,N}$ their actual neutral Hamiltonians,
$$
            \|e^{-t\mathsf H^{(1)}_{0,N}}-e^{-t\mathsf H^{(2)}_{0,N}}\|_1
                 \longrightarrow0,\qquad t>0.                         \tag{3}
$$
Both operators approach $F_{0,N}e^{-tK_n}F_{0,N}^*$. Their ground projections agree up to $o(1)$ in norm by the isolated simple vacuum of HJ8 and its finite heat comparison. Thus the ground states agree asymptotically on arbitrary uniformly bounded neutral observables, even ones varying with size. Identical normalised correlations also follow for arbitrary bounded neutral insertions separated by positive heat times.

Here is why the **same** maps on the full observable algebras and the same physical interval algebras work. In [L24 §1](net-carriers.md) keep only the trivial mark, using $B$ of L36 for a marked idle spin and $R_0$ for an unmarked one. All these letters are unit copies. All alternatives in (1) of L24, including empty flags, are available by the definition of the idle letter subobjects. These inclusions are independent of (2). In the neutral space all idle comparison vectors belong to (2) of L24 because every arrow between units there is central. The unused letter space only enters the arbitrary unitary extension in L24 §2. Choose the same extension in both models. This fixes the unital maps $\alpha_k$ on all natural families, including across the seam. The idle action of a cell matrix is exactly that of [L23 §3](net-purification.md). In the exterior mark test the mark is still uniform, it has a single common idle letter, and an exterior stretch of one whole group still separates different offsets. Consequently the inclusions and comparisons of [L32 §2](net-full-limit.md) carry over with L36 (1) as the finite heat estimate. The state and physical-support argument of [L25](net-gns.md) now uses the same $\Xi_k$, $\Phi_k$ and vacuum in the two cases. Both have the HJ8 diagonal net and its local transitions. The actual Hamiltonians at the observation size give the same physical time under the L25 comparisons.

## 3. A signal in the partition function which drops out of local measurements

For each of the three sources $z$, (1) of L36 gives the microscopic heat, to $o(1)$ in trace norm, as
$$
       F_{z,N}(e^{-tM_z}\otimes e^{-tK_n})F_{z,N}^*                      \tag{4}
$$
with $M=0$ in the first case. Taking traces proves (1). The lower eigenvalue comparison of L36 gives the same limiting lowest energy in both tables. For any common local morphism $A_N$ on a proper window, L36 §3 gives exactly
$$
                  F_{z,N}^* A_{z,N} F_{z,N}=1_{V_z}\otimes a_N
$$
with $a_N$ independent of $z$ and of the choice of Hamiltonian. This holds even when the window contains the seam or the mark. It uses that every idle letter is a unit copy. There is no assertion that this compression is multiplicative.

Fix $r\ge1$, $t_j>0$, $t=\sum_jt_j$, and any uniformly bounded sequences of such operators $A_{j,N}$. The windows may be different and the sequence need have no limit. Uniform heat bounds and a telescoping trace estimate allow replacement of every heat by (4) at total error $o(1)$. The cyclic trace then gives
$$
 \frac{\operatorname{Tr}\prod_{j=1}^r
                 (e^{-t_j\mathsf H_{z,N}} A_{j,z,N})}
      {\operatorname{Tr} e^{-t\mathsf H_{z,N}}}
  = \frac{\operatorname{Tr}\prod_{j=1}^r(e^{-t_j K_n}a_{j,N})}
           {\operatorname{Tr}e^{-tK_n}}+o(1).                           \tag{5}
$$
The positive factor $\operatorname{Tr}e^{-tM_z}$ cancels, and the denominator stays bounded below. Thus the differences between the indicated normalised measurements vanish even if their common comparison sequence does not converge. At coincident times one may first combine operators whose **product** lies in a single proper window. General global operations on a punctured ring need not have this feature. For example a return density scaled by the Hamiltonian prefactor is outside the uniform bound. The [finite checks](../tests/test_haagerup_return.py) test the multiplicity cancellation, a global resolving operator and sparse rotation.

**Interpretation.** The category fixes the available multiplicity spaces for this choice of mark. The local energy can act on them through an actual winding. Even after fixing the full neutral continuum theory, the categorical kinematics and all the normalised tests (5) leave a choice of annular energies. This is compatible with seeking a uniform prescription for one such model. No uniqueness or impossibility of a prescription follows.

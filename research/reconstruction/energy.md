# Can a vacuum wave law replace exact conservation of the lattice current?

*18 December 2026. PR18 (E-A to E-C), by GPT-6.3 Astra. [Review](../reviews/reconstruction/energy-review.md) · [Proof guide](README.md).*

The current can be defined at the limit from energy commutators. At frequency zero its conservation follows by comparing two different pairs of frequencies. There is no lattice current estimate in the hypotheses. There is a significant regularity requirement on the energy density itself.

## 1. Energy data and their transport

**Inputs.** Take [V3–V5](vacuum.md) with $H_1$ of dimension greater than one. In this note write $H$ for the physical energy on the full joint Hilbert space, and $\mathcal V$ for its algebraic finite-energy span. Write $\mathcal A(I)$ for the joint neutral word net. Fix one common word density $h_j$ per bond acting on cells $j,j+1$, uniformly bounded and self-adjoint. In particular disjoint bonds commute. A fixed finite range can be grouped into cells large enough to have this property on lengths divisible by the block size. The energies below are the actual Hamiltonians of V3, for some $\lambda>0$ with one scalar $\Lambda_N$ independent of charge.
$$
 z_m=e^{2\pi i m/N},\qquad
 E_{m,N}=\lambda N\left(\sum_{j=0}^{N-1}z_m^j h_j
                           -\delta_{m,0}\Lambda_N1\right),\qquad
 H_N=E_{0,N}.
$$
Use $P_N(R)=1_{[0,R]}(H_N)$. Assume that for some $b<\infty$ and all fixed $R<\infty$ there are bounds
$$
 \|E_{m,N}P_N(R)\|\le C_R(1+|m|)^b
 \quad\text{for all integers }m\text{ and all sufficiently large }N.       \tag{B}
$$
In addition require **either** the output-tail estimate for each fixed $R,m$,
$$
 \lim_{L\to\infty}\limsup_N\|(1-P_N(L))E_{m,N}P_N(R)\|=0 ,              \tag{T}
$$
**or** the following growth version of (B), uniform also in the energy of the input, with a single eventual size threshold for every $R$,
$$
 \|E_{m,N}P_N(R)\|\le C(1+|m|)^b \exp(C(1+R)^\alpha),\qquad 0<\alpha<1. \tag{G}
$$
For example, (G) follows if $\operatorname{Tr}(e^{-s H_N}E_{m,N}^*E_{m,N})\le (1+|m|)^{2b}\exp(C s^{-p})$ for $0<s\le1$ and $p>0$. Indeed on the band the squared norm is at most this trace times $e^{sR}$. Use $s=(1+R)^{-1/(p+1)}$.

Use the following vacuum tests for one fixed $t_0>0$ on the same sequence, with the time unit already included in $\lambda$,
$$
 \|(e^{-t_0H_N}-e^{-t_0|m|})E_{m,N}\Omega_N\|\longrightarrow0
             \quad(m\ne0\text{ fixed}),\qquad
 \|E_{1,N}\Omega_N\|+\|E_{-1,N}\Omega_N\|\longrightarrow0 .             \tag{W}
$$
These are the two tests in [R33 §§1, 3](../cup-wave.md). Absolute heat times are in radians here, and space in turns.

**Output E-A.** After a further common selection, $E_{m,N}$ converge in full output norm on the comparisons of each vector of $\mathcal V$ to $E_m:\mathcal V\to\mathcal V$. These maps have adjoint partners $E_{-m}$. On an input at energy $e$ the outputs have energies in $\{e-m,e+m\}$. The real local smearings $E(f)=\sum_m\hat f_m E_m$ satisfy
$$
     \langle E(f)\eta,Y\xi\rangle=\langle\eta,Y E(f)\xi\rangle
       \quad(\eta,\xi\in\mathcal V,\ Y\in\mathcal A(I)')              \tag{5}
$$
when $f$ is real smooth of compact support in $I$. Throughout, inner products are linear in the second vector.

**⟨1⟩1.** There is a common weak mode limit, and the outputs on $\Omega_N$ converge in full norm.

**Proof.** Extract the matrix entries on the countable ordered energy basis by (B). This gives bounded outputs for each fixed input in the limit. The high-energy tail of $E_{m,N}\Omega_N$ tends to zero for fixed $m\ne0$ above any fixed $L>|m|$, by (W) and strict monotonicity of the multiplier. The ordered coordinates below $L$ lie in a bounded-rank space by V2. Any missing coordinate has energy diverging to infinity. Thus the convergence on the vacuum is in norm, with limiting energy $|m|$ when the vector is nonzero. Mode zero is immediate. Absolute Fourier summation by (B) gives this norm convergence also for $E_N(f)\Omega_N$ with smooth $f$, and gives weak convergence on the other fixed inputs.

**⟨1⟩2.** All fixed inputs have full output convergence under either choice of regularity hypothesis.

> **⟨2⟩1.** Under (T) this follows by cutting the output at successively larger regular energies.
>
> **Proof.** Each cutoff off the limiting spectrum selects eventually constant finite sets of ordered coordinates. Use step 1 on those entries and (T) on the complement.
>
> **⟨2⟩2.** Under (G), for each finite energy $e$ and each time radius $r>0$ there is an integrable $g$ supported on $[-r,r]$ for which $F(x)=\int g(t)e^{itx}\,dt$ satisfies $F(e)=1$ and $|F(x)|\le C_g e^{-c_g |x|^\nu}$ with $\alpha<\nu<1$.
>
> **Proof.** Take the distribution of a sum of independent uniform variables on $[-a_j,a_j]$ with $a_j=c j^{-1/\nu}$ and $\sum a_j<r$. The sum converges absolutely and the first convolution gives a density. Its transform is the product of $\operatorname{sinc}(a_jx)$. For $j\le(c|x|/2)^\nu$ each factor has modulus at most $1/2$. Multiply the density by $e^{-ite}$ to move the value one to $e$ and adjust the constants.
>
> **⟨2⟩3.** For smooth $f$ supported in an inner arc and $g$ as in ⟨2⟩2, the operators $E_N(f)F(H_N)$ are bounded uniformly in $N$.
>
> **Proof.** On successive unit energy bands use (G), sum the mode weights using rapid decay of $\hat f_m$, and sum over the bands. The factor $\exp(-c_g k^\nu)$ dominates $\exp(C(2+k)^\alpha)$.
>
> **⟨2⟩4.** For any $Y\in\mathcal A(I)'$ with $\operatorname{supp} f\Subset I$, choose bounded representatives $Y_N$ commuting with a slightly smaller inner arc still enclosing the support. For sufficiently small fixed $r$ the vectors
> $$
>                   E_N(f) F(H_N)Y_N\Omega_N
> $$
> converge in full output norm to physical vectors.
>
> **Proof.** Such representatives exist by [L78.3 (4)](../local-reconstruction.md) and [L83.3 (5)](../local-time-limit.md). For $|t|\le r$ the commutator of $Y_N$ with $\tau_{-t}(E_N(f))$ is $o(1)$ in norm by the exponential estimate in L83.2 step 2 and its QED. Indeed $E_N(f)$ has an $O_f(N^2)$ local part inside the support collar and a commuting scalar. Hence the displayed vector equals
> $$
>         \int g(t)\,\tau_t(Y_N)E_N(f)\Omega_N\,dt+o(1) .
> $$
> Step 1 and the physical time comparison of [L60 §2](../thermal-probes.md) give the conclusion. The support and $g$ are fixed before choosing $Y$.
>
> **⟨2⟩5.** The conclusion of ⟨2⟩4 holds with $F(H_N)Y_N\Omega_N$ replaced by a compared eigenvector $\xi_N$ of limiting energy $e$.
>
> **Proof.** On that vector, $F(H_N)\xi_N-\xi_N$ tends to zero inside a fixed band by continuity, so applying $E_N(f)$ costs $o(1)$ by (B). The upper limit of the norm difference from ⟨2⟩4 is at most the uniform constant of ⟨2⟩3 times $\|\xi-Y\Omega\|$. By V4 step 2 the vacuum is separating for $\mathcal A(I)$, so $\mathcal A(I)'\Omega$ is dense. Approximate to arbitrary accuracy, taking the large-size limit for each fixed $Y$. The comparison vectors are then Cauchy with limit in the closed physical space.
>
> **⟨2⟩QED.** For (G) partition a Fourier monomial into smooth functions supported in proper arcs. Apply ⟨2⟩5 to each, then use linearity on the energy span. For (T) use ⟨2⟩1.

**⟨1⟩3.** Adjointness and (5) hold, and a real local smearing has a closed symmetric extension affiliated with $\mathcal A(I)$.

**Proof.** Pass adjoints on energy entries. Use the representatives from step 2, substep 4, for $Y$ and its adjoint, and commute through the finite smearing before passing to the limit. For affiliation prescribe $Y\xi\mapsto Y E(f)\xi$ on the span of such vectors. Pairings by (5) with $Y_1^*Y_2$ make this prescription symmetric and well-defined. Its closure is invariant under every commutant unitary and its inverse, as in [R29.1 steps 3–4](../vacuum-transport.md).

**⟨1⟩4.** For real smooth $f$ of small support set $f_t(x)=f(x-t/(2\pi))$. For small enough $|t|$ on $\mathcal V$,
$$
 \tau_t(E(f))+\tau_{-t}(E(f))=E(f_t)+E(f_{-t}).
$$

**Proof.** On the vacuum the identity follows from step 1. The translated extensions of step 3 are affiliated with one enlarged proper arc by L83.3 (6), and time preserves $\mathcal V$. Each term satisfies (5) there. Pair the difference with $Y\Omega$ in (5) and use density as in step 2. This is the uniqueness argument of R29.1 QED.

**⟨1⟩QED.** Partition each Fourier monomial and use step 4 on the finitely many parts for a common open time interval. An entry from energy $e$ to $e'$ requires $\cos(t(e'-e))=\cos(tm)$ there, hence $e'-e=\pm m$. This proves invariance of the finite-energy span. Steps 1–3 give the other assertions.

## 2. Conservation after taking the limit

**Inputs.** Use E-A. All brackets in this section are on $\mathcal V$. Define
$$
 P_k=[H,E_k]/k\quad (k\ne0),\qquad P_0=-\tfrac12[E_1,E_{-1}],
 \qquad L^s_m=\tfrac12(E_{sm}-sP_{sm}),\qquad s=\pm1 .
$$

**Output E-B.** The current obeys $[H,P_k]=k E_k$ for every $k$, including zero. The two sets of $L$ commute with one another. Each has energy transfer $-m$ and
$$
 [L_m,L_n]=(m-n)L_{m+n}
       +\delta_{m+n,0}\left((m^3-m)B+mR\right)                       \tag{6}
$$
for operators $B,R$ on $\mathcal V$ preserving each energy. These operators may depend on the sign at this stage. In particular every bracket along fixed total index is polynomial of degree at most three.

**⟨1⟩1.** For all integers $m,n$,
$$
                     [E_m,E_n]=(n-m)P_{m+n}.                          \tag{7}
$$

**Proof.** The two adjacent positions give exactly
$$
 [E_{m,N},E_{n,N}]=(\lambda N)^2(z_n-z_m)
                   \sum_j z_{m+n}^j[h_j,h_{j+1}].
$$
For $k=m+n\ne0$ take the ratio of the scalar coefficient to the one at $(0,k)$. It tends to $(n-m)/k$. For $k=0$ take the ratio to the coefficient at $(1,-1)$. It tends to $m$. Both denominators are nonzero eventually. The comparison is an equality after multiplying by this scalar ratio, so needs no division by an operator. Bracket matrix entries converge to the limiting brackets by pairing two full outputs of E-A. Equality on the energy span follows by density.

**⟨1⟩2.** $P_0$ preserves every energy and $[H,P_k]=kE_k$ for all $k$.

**Proof.** On an eigeninput of energy $e$, $[E_m,E_{-m}]$ can reach only $e,e\pm2m$. By (7), $P_0$ is both $-[E_1,E_{-1}]/2$ and $-[E_2,E_{-2}]/4$. The two lists have only $e$ in common. For $k\ne0$ use the two possible energy transfers of E-A twice in the definition of $P_k$.

**⟨1⟩3.** Each $L_m^s$ has energy transfer $-m$, adjoint partner $L_{-m}^s$, and $L_0^++L_0^-=H$. For nonzero $m,n$ with $m+n\ne0$, its bracket is $(m-n)L_{m+n}^s$. All mixed brackets of nonzero modes vanish.

> **⟨2⟩1.** The transfer, adjoint, zero sum and same-sign assertions hold.
>
> **Proof.** Apply step 2 and the definitions, noting $P_k^*\supset P_{-k}$ on $\mathcal V$. Write $E_m=L^+_m+L^-_{-m}$. For $m,n$ nonzero with $m+n\ne0$, the transfers $\pm(m+n)$ are different from one another and from $\pm(m-n)$. Compare the two same-sign transfers separately in (7). For the minus family reverse both indices.
>
> **⟨2⟩2.** $[L^+_m,L^-_{-n}]=0$ for nonzero $m\ne n$.
>
> **Proof.** Its transfer $n-m$ differs from $m-n$ and from both same-sign transfers. When $m+n=0$ the right side of (7) has transfer zero by step 2. In all cases comparison on an eigeninput gives the assertion.
>
> **⟨2⟩QED.** For $m=n\ne0$ write $L^+_m=[L^+_i,L^+_j]/(i-j)$ with $i+j=m$ and distinct nonzero $i,j$ different from $m$. Apply Jacobi and ⟨2⟩2.

**⟨1⟩4.** For either family put $S_k=[L_k,L_{-k}]$ with $k\ne0$. Then $[S_k,L_n]=-2kn L_n$ for $n\ne0$. The brackets with both zero modes have the required form.

**Proof.** For $n\ne0,\pm k$ use step 3 and Jacobi. The coefficient is $(-k-n)(2k-n)-(k-n)(-2k-n)=-2kn$. For $n=\pm k$, express $L_n$ as in step 3 QED with $i,j$ avoiding $0,\pm k$ and apply the derivation rule. By (7) and step 3, $S_k^+-S_k^-=-2kP_0$. Thus $[P_0,L_n^\pm]=\pm n L_n^\pm$. Combine with $[H,L_n^\pm]=-nL_n^\pm$ and the formulas for the two zero modes. They commute with each other by step 2.

**⟨1⟩5.** For each family and all nonzero integers $k$,
$$
                  S_k=kS_1+(k^3-k)(S_2-2S_1)/6 .
$$

**Proof.** Apply Jacobi to $1,k,-k-1$ with $k\ge2$ in step 3. It gives $(2k+1)S_1-(k+2)S_k+(k-1)S_{k+1}=0$. Both $k$ and $k^3-k$ solve this recurrence by substitution. The initial values at $1,2$ give the formula and antisymmetry gives negative $k$.

**⟨1⟩QED.** Use $B=(S_2-2S_1)/6$ and $R=S_1-2L_0$ in (6). These preserve energy by steps 2–3. Steps 3–5 give all brackets and step 2 gives the conservation law.

## 3. The current is a local field

**Inputs.** Use E-A and E-B. For smooth functions on the spatial circle in turns, write $E(f)=\sum_m\hat f_m E_m$, $P(f)=\sum_m\hat f_m P_m$. Use the algebraic product bounds of [R25 §§1–3](../local-mode-bounds.md), the integration theorem [R11 I1–I3](../integration.md) and its inputs as in [R34.1](../cup-conformal.md).

**Output E-C.** $R=0$ in both families and $B=c\,1/12$ for a common $c>0$ with
$$
 c=2\lim_N\|E_{2,N}\Omega_N\|^2
  =2\lim_N\|E_{-2,N}\Omega_N\|^2
$$
on the selected extraction. The local stress actions required in C3 exist on the full joint physical space. Their time is the original rescaled energy. This is a sufficient criterion. It makes no claim that a general density has regular unfiltered modes.

**⟨1⟩1.** On each fixed vector of $\mathcal V$, every product of a fixed number of $L$ modes has a joint polynomial norm bound in the mode indices. The same holds for $E,P$.

**Proof.** For either family (6) gives formal locality of order four by fourth differences. The mixed brackets vanish. The hypotheses of R25 are precisely this finite-difference locality, adjoint partners and eventual annihilation for sufficiently large positive mode indices, the last by E-B and positive energy. Apply R25 item 5 and its two-family version in §4. Use $E_m=L_m^++L^-_{-m}$, $P_m=L^-_{-m}-L^+_m$.

**⟨1⟩2.** For smooth $u,v$,
$$
             2\pi i [E(u),E(v)]=P(uv'-u'v) .                          \tag{8}
$$
Both products on the left have well-defined output vectors on $\mathcal V$. They satisfy the weak commutant identity with the reversed product as the adjoint partner whenever the supports lie compactly in a common arc.

> **⟨2⟩1.** The vector identity holds.
>
> **Proof.** The double sums converge absolutely on each finite-energy vector by step 1. The factor $2\pi i(n-m)$ from (7) is the derivative coefficient on the right. Truncating the inner factor gives vectors converging in the graph of the closure of the outer smearing for real functions, by these same estimates. Use complex linearity.
>
> **⟨2⟩QED.** For real smearings and $Y\in\mathcal A(I)'$, first apply (5) with finite Fourier truncations of $E(v)\xi$ as right inputs, and then with finite truncations of $E(u)\eta$ as left inputs. The graph convergence in ⟨2⟩1 gives
> $$
>       \langle\eta,Y E(u)E(v)\xi\rangle
>       =\langle E(u)\eta,Y E(v)\xi\rangle
>       =\langle E(v)E(u)\eta,Y\xi\rangle .
> $$
> This is the crossing calculation of [R24 §3 step 7](../weak-locality.md) on any energy input. Extend by linearity and conjugation.

**⟨1⟩3.** For any real smooth $f$ supported compactly in a proper arc, $P(f)$ satisfies (5) there. The chiral smearings have the corresponding property on the two signed arcs.

**Proof.** Choose a real cutoff $u$ supported compactly inside the lifted arc and equal to one near $\operatorname{supp}f$. Put $v(x)=u(x)\int_{x_0}^x f(y)\,dy$ with $x_0$ at the left endpoint. Extend by zero off the arc. Then $uv'-u'v=u^2f=f$. Apply step 2. The signed chiral combinations use $x\mapsto f(sx)$ by definition.

**⟨1⟩4.** For each sign $B,R$ in (6) are scalars.

> **⟨2⟩1.** Fix a short arc in the corresponding ray. The residual after subtracting the $(m-n)L_{m+n}$ term in a bracket of two smearings in that arc satisfies the weak commutant identity with its adjoint partner.
>
> **Proof.** Repeat step 2 QED using steps 1 and 3. The single subtracted term is a multiple of the smearing by $u'v-uv'$, supported in the same arc.
>
> **⟨2⟩2.** Two such residuals span $B$ and $R$ in the sense that both operators are linear combinations of them.
>
> **Proof.** Use a nonzero real bump $u$ and $v=u'$. Up to the common factor $-2\pi i$, the coefficients of $B,R$ are $\sum_m(m^4-m^2)|\hat u_m|^2$ and $\sum_m m^2|\hat u_m|^2$. The second is positive. By Parseval the ratio plus one equals $\|u''\|_2^2/(4\pi^2\|u'\|_2^2)$. Rescale the bump twice inside the arc. The two ratios differ by the inverse square scaling of that last quotient.
>
> **⟨2⟩QED.** Both self-adjoint-in-entries operators preserve the simple vacuum line by E-B. Subtract their respective vacuum scalars. The residuals applied to $\Omega$ vanish. The identity of ⟨2⟩1 and density of $\mathcal A(I)'\Omega$ force their actions on $\mathcal V$ to vanish, as in E-A step 4. Use ⟨2⟩2.

**⟨1⟩5.** The scalars and the chiral energies have the stated normalisations.

**Proof.** By (W), $E_{\pm1}\Omega=0$. E-B gives $P_{\pm1}\Omega=P_0\Omega=0$, so $L^s_j\Omega=0$ for $j\ge-1$. The brackets at $(1,-1)$ give $R=0$, and those at $(2,-2)$ give $6B=\|L^s_{-2}\Omega\|^2$. Equation (7) at $(2,-2)$ gives equality of the two chiral norms by $P_0\Omega=0$. The vacuum limits of E-A identify them with the indicated norms of the energy outputs. If the common value were zero, (6) on $\Omega$ would kill all negative modes there. Step 3 and density would then kill all the modes on $\mathcal V$ by a partition of unity. This contradicts nontriviality of $H$ and its simple ground.

**⟨1⟩6.** The two positive-energy actions integrate, and the local implementers belong to the joint word algebras.

**Proof.** Use the band arguments of [R34.1 steps 1–3](../cup-conformal.md) and [R10 B2–B4](../chiral-energy.md). Their inputs here are the exact brackets on the invariant energy span, finite multiplicities, adjoint partners, $L_0^++L_0^-=H$ and positivity. Each bounded energy band is finite-dimensional, so the band induction and norm recursion apply before a graph bound on the smooth domain is known. The resulting linear energy bounds extend the modes by spectral truncation to the smooth domain of $H$ and make the finite energy span a core for real smearings as in R34.1. Step 3 gives affiliated symmetric extensions by the graph argument of E-A step 3. Essential self-adjointness identifies these with the closures. Apply R11 I1–I3 and the vacuum phase convention of R34.1 QED. All modes preserve each simple summand by construction.

**⟨1⟩QED.** Steps 4–6 give the claims. They use no exact microscopic current conservation, no equality of stress and microscopic rotations, and no arithmetic restriction on $c$. The raw energy hypothesis (B) with (T) or (G) remains substantive. A strong failure of this test could concern the chosen density even when the Hamiltonian has a good limit.

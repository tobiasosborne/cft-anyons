# Can positive-time data alone certify a local stress tensor?

*18 December 2026. PR4 (Q1–Q4), by GPT-6.3 Astra. [Review](../reviews/reconstruction/wave-review.md) · [Proof guide](README.md).*

This alternative to [the full-output argument](energy.md) drops the lattice current entirely. It only uses energy modes between bounded-energy states. Their unfiltered vacuum vectors may diverge. The extra argument is to show that a potentially operator-valued leading coefficient is positive locally, yet would have negative two-point correlations at short nonzero separations if it created any excitation.

## 1. Tests on the finite matrices

**Inputs.** Use the hypotheses and joint ordered comparison of [V4–V5](vacuum.md) on any common extraction. Write $H_N\ge0$ for the physical energy, $H$ its limit on the joint space, $\Omega_N,\Omega$ the corresponding ground vectors and $\mathcal V$ the algebraic span of the energy eigenvectors of $H$. Assume the zero energy is simple on the **whole joint sum**, the unit space has a nonzero excitation, the spectrum is discrete with finite multiplicities, and $\Omega$ separates every joint neutral arc algebra $\mathcal A(I)$. These properties follow from V4–V5 with the nontriviality hypotheses of [D1](inclusion.md). In this first section only those properties, the ordered comparison, the inner-net conclusion of [L83.3 (5)–(6)](../local-time-limit.md), and the fixed-range propagation bound of V3 are used. Inner products are linear in the second argument.

Take a self-adjoint common local word density $h_{j,N}$ supported within a fixed number of cells of $j$, with norms uniformly bounded. Assume
$$
 E_{m,N}=\lambda N\left(\sum_{j=0}^{N-1}e^{2\pi imj/N} h_{j,N}
                               -\delta_{m,0}\Lambda_N 1\right),\qquad
 E_{0,N}=H_N,\qquad P_N(K)=1_{[0,K]}(H_N).                            \tag{1}
$$
Here $\lambda>0$ is fixed, the scalar subtraction is common to all sectors and space is in turns. Use the actual time in units making the desired wave frequency $|m|$. No smallness of a commutator is assumed. The two analytic conditions are as follows.

- For $K\ge1$ and every integer $m$, uniformly in both and in $N$,
$$
        \|P_N(K) E_{m,N} P_N(K)\|\ \le C(1+K+|m|)^2.                 \tag{Q}
$$
- For one fixed pair $a,t>0$ and each fixed nonzero integer $m$,
$$
 \|(e^{-tH_N}-e^{-t|m|})e^{-aH_N}E_{m,N}\Omega_N\|\longrightarrow0,
 \qquad
 \|e^{-aH_N}E_{\pm1,N}\Omega_N\|\longrightarrow0 .                   \tag{W+}
$$
The second condition uses both signs. The first is a combination of ground two-point measurements at strictly positive heat times $2a,2a+t,2a+2t$.

**Output Q1.** There is a common further extraction with matrix-entry limits $E_m$ on $\mathcal V$, with $E_0=H$ and adjoint partners $E_{-m}$. These operators have only energy transfers $\pm m$. For smooth functions on the spatial circle put $E(f)=\sum_m\widehat f_m E_m$ with $e_m(x)=e^{2\pi imx}$. For $\operatorname{supp}f\Subset I$, $Y\in\mathcal A(I)'$ and $\xi,\eta\in\mathcal V$,
$$
             \langle E(\bar f)\eta,Y\xi\rangle
                      =\langle \eta,Y E(f)\xi\rangle .                \tag{2}
$$

**⟨1⟩1.** The entries have a common further limit. The vacuum columns at finite energies vanish away from energy $|m|$, and at $\pm1$ vanish everywhere.

**Proof.** Each entry is eventually in a fixed bounded band on both sides, so (Q) gives diagonal extraction on the countable modes and ordered coordinates. Pass adjoints. At each finite output energy $e$ the first multiplier in (W+) has value $(e^{-te}-e^{-t|m|})e^{-ae}$, zero only at $e=|m|$. The second multiplier is always strictly positive at a finite energy. Test the two norm limits against the ordered unit vectors. Mode zero is the Hamiltonian.

**⟨1⟩2.** Smoothing in a short real-time interval gives full-output limits on $\mathcal V$, with (2) in any arc containing the propagation collar.

> **⟨2⟩1.** Let $g$ be smooth and supported in $(-r,r)$, and define $E_{g,N}(f)=\int g(s)\tau_s^N(E_N(f))\,ds$. For fixed $f,g$ these operators and their adjoints on each fixed ordered finite-energy input converge in the full output norm. Write the limits $E_g(f)$ and $E_{\bar g}(\bar f)$.
>
> **Proof.** For a single input eigenvector of energy $e_N\le K$ and output in $[j,j+1)$ the matrix is multiplied there by $\int g(s)e^{is(H_N-e_N)}ds$. The norm of the restricted multiplier decays faster than any power of $j$ uniformly for $e_N\le K$. Before smoothing, (Q) bounds the output norm on this band by $C(2+K+j+|m|)^2$ for a single mode. Sum first with the rapidly decreasing weights of $f$, then sum the band estimates with the multiplier. This gives a uniform tail tending to zero. On each fixed finite set of retained coordinates use step 1. The ranks below a fixed regular cutoff eventually stabilise by the ordered comparison. Take complex conjugates of the tests for the adjoint.
>
> **⟨2⟩2.** The limits satisfy (2) with the smoothed operators on the two sides.
>
> **Proof.** Apart from a scalar the finite smearing lies in an arbitrarily small enlargement of the support for sufficiently large $N$ and has norm $O_f(N^2)$. The exponential estimate of L83.2 step 2 and its QED replaces its evolution for $|s|\le r$ by restricted evolution in an inner arc of $I$, if $r$ is strictly within the clearance divided by the speed bound. The polynomial norm cost times the exponential error tends to zero. Use bounded representatives of $Y$ in the commutant of that inner arc from [L78.3 (4)](../local-reconstruction.md) and L83.3 (5). Commute before passing to the limit in both pairings. Their two energy outputs converge by ⟨2⟩1.
>
> **⟨2⟩QED.** For real $f,g$, (2) supplies a closed symmetric extension affiliated with $\mathcal A(I)$ by [R29.1 step 4](../vacuum-transport.md). The extension first acts by $Y\xi\mapsto Y E_g(f)\xi$ on the linear span of such vectors. Symmetry makes it well-defined and its closed graph is invariant under commutant unitaries. This also applies to any real symmetric field satisfying (2) later in the proof.

**⟨1⟩3.** For sufficiently small $r$ and sufficiently small $|u|$, on $\mathcal V$,
$$
        \tau_u(E_g(f))+\tau_{-u}(E_g(f))=E_g(f_u)+E_g(f_{-u}),
              \qquad f_u(x)=f(x-u/(2\pi)),
                                                                    \tag{3}
$$
when $f$ is supported in a short arc.

**Proof.** For real $f,g$ all four operators obey (2) on one enlarged proper arc by step 2 and L83.3 (6), since time preserves the energy span. Their difference in (3) kills the vacuum by step 1 and the Fourier formula. For a real symmetric field obeying (2), killing $\Omega$ implies vanishing on $\mathcal V$ by taking $\xi=\Omega$ and using density of $\mathcal A(I)'\Omega$ from separation. Apply this to the difference, then use complex linearity.

**⟨1⟩4.** For all $m$, the limiting entries vanish unless the energy difference is $m$ or $-m$.

**Proof.** Use a fixed finite partition of the Fourier monomial into smooth functions of short support in step 3. For any one tested entry choose a real nonnegative $g$ of integral one supported sufficiently close to zero that its transform is nonzero at the energy difference. The entry then requires $\cos((e'-e)u)=\cos(mu)$ for $u$ in an open interval about zero. This proves the claim. The limit therefore maps the energy span to itself.

**⟨1⟩QED.** On inputs through energy $K$ the limiting $E_m$ has norm at most $C'(2+K+|m|)^2$ by step 4, using (Q) at $K+|m|+1$ on finite coordinate lists. Fourier sums converge in norm there. In step 2 now shrink the support of a real nonnegative probability kernel $g$ to zero **after** the size limit. Each mode on a fixed eigenvector has at most two transfer values and the multipliers are bounded by one, so dominated convergence proves (2). This uses no convergence of unfiltered finite-lattice products.

## 2. A possible extra coefficient

**Inputs.** Use Q1. For a sign $\sigma=\pm1$ write $E_m^\sigma=E_{\sigma m}$. For $m\ne0$ take $A_m^\sigma$ to be the component of $E_m^\sigma$ of transfer $-m$, that is, the part carrying energy $e$ to $e-m$. Temporarily put $A_0^\sigma=0$. Define
$$
             D_m^\sigma=m A_m^\sigma
                  =\tfrac12\big(m E_m^\sigma-[H,E_m^\sigma]\big).
$$
A smearing on this ray with test $f$ is located in $\sigma\operatorname{supp}f$. Use the letter $D_m^\sigma$ for a derivative field, distinct from a Hamiltonian. For $m\ne0$,
$E_m=A_m^++A_{-m}^-$. For one sign suppress $\sigma$ on $A,D$.

**Output Q2.** The nonzero modes of the two chiralities commute across signs. For nonzero $m,n$ and $k=m+n\ne0$,
$$
 [A_m,A_n]=(m-n)A_k+m(m-k)(m-k/2)\, C_k .
                                                                    \tag{4}
$$
For $m\ne0$,
$$
            [A_m,A_{-m}]=m R+m^3 C_0                                 \tag{5}
$$
for operators on $\mathcal V$. The adjoint partners $C_l,C_{-l}$ transfer energy by $-l,+l$. The fields $C$ satisfy the weak identity (2) on their signed arcs.

**⟨1⟩1.** $iD$ for real tests is symmetric and satisfies (2) in the signed arc. Any finite product of the $E^\sigma$ and $D^\sigma$ modes has a joint polynomial norm bound on each finite-energy input.

**Proof.** The identity defining $D$ gives a spatial derivative times a constant and a time derivative times a constant. For the latter differentiate the translates of (2) on an enlarged arc as in Q1 step 3, at zero on fixed inputs. This is legitimate because $E^\sigma(f)$ on each such input belongs to every energy graph domain by the Q1 bound, fixed transfers and rapid Fourier decay. Adjointness gives $(D_m)^*|_{\mathcal V}=-D_{-m}$. For a product of length $s$ all intermediate energies are at most the initial bound plus the sum of absolute mode indices. Apply the last estimate of Q1 successively, including the factor $|m|$ in a derivative.

**⟨1⟩2.** Separated smearings of these fields commute as forms on $\mathcal V$. Products with all supports inside one proper arc obey the weak commutant rule with reversed adjoint order.

> **⟨2⟩1.** For two real symmetric smearings $X,Z$ in separated arcs, $\langle X\eta,Z\xi\rangle=\langle Z\eta,X\xi\rangle$.
>
> **Proof.** For the affiliated extension $T$ of $X$ in Q1 step 2 use $T(1+T^*T/b)^{-1}$ and its adjoint, converging on $\mathcal V$ to $X$ by spectral calculus and symmetry. These bounded approximants belong to the first arc and commute with the second. Use (2) for $Z$ as in R29.2 step 3.
>
> **⟨2⟩QED.** For products in one arc commute through $Y$ one factor at a time in (2), using finite Fourier truncations of the vectors resulting from the other factors. The sums converge also after applying any of the remaining factors by the polynomial estimates in step 1. This is the graph argument of [R24 §3 step 7](../weak-locality.md). Linear combinations and successive applications give the corresponding claims for complex smearings and the skew fields.

**⟨1⟩3.** For fixed total spatial index the bracket entries are polynomials in the first index. For $[D_m^\sigma,E_{k-m}^\sigma]$ their degrees are at most five.

**Proof.** On each fixed pair of finite-energy inputs the polynomial bounds define a distribution in two circle variables. By step 2 it vanishes on rectangles away from the spatial diagonal. Products of tests suffice there by Fourier expansion with local cutoffs. With fixed total spatial index, the resulting distribution of the difference variable is supported at zero. Its coefficients are polynomial by the finite-jet argument of [R39.1 QED](../three-harmonics.md), which uses only distributional support and polynomial growth. The growth estimate from pairing derivative and energy outputs is of order $3+2=5$ along the diagonal. For opposite signs use the reflected spatial argument on one leg. Polynomial interpolation gives operator identities on the invariant span.

**⟨1⟩4.** All nonzero mixed brackets vanish. For $k$ fixed the polynomial $b_k(m)=[D_m^\sigma,E_{k-m}^\sigma]$ equals $m F_k(m)$ with $F_k$ of degree at most three.

**Proof.** On the mixed spatial diagonal $m-n=k$, the bracket of $D_m^+$ and $D_n^-$ has time transfer $-m-n$. A fixed energy entry can be nonzero at most once as $m$ varies, hence the polynomial is zero. Divide by $mn$ for nonzero modes. Now $b_k(0)=0$. The quotient by $m$ has degree at most four and equals $[A_m,A_{k-m}]$ for all $m\ne0,k$. It is odd under $m\mapsto k-m$ on this infinite set, hence identically odd about $k/2$ and has degree at most three.

**⟨1⟩5.** Equations (4) and (5) hold with $C_k=[m^3]F_k(m)$. The modes $C_k$ have the stated transfers and adjoints.

**Proof.** At $k\ne0$ the value $F_k(k)=[A_k,H]=k A_k$ fixes the linear part with the cubic coefficient and oddness about $k/2$. For $k=0$ use ordinary oddness. The transfer follows by interpolation away from $m=0,k$, where both $A$ factors have definite energy transfers. Take adjoints using $F_k(m)^*=F_{-k}(m-k)$ in entries at such integer indices and compare leading coefficients.

**⟨1⟩QED.** With $g$ in a short ray interval and $\chi$ compactly supported there and equal to one near $\operatorname{supp}g$,
$$
 4!\, C(g)=\sum_{j=0}^4(-1)^{4-j}\binom4j
          [D^\sigma(\chi e_j),E^\sigma(g e_{-j})] .                    \tag{6}
$$
Indeed at the two Fourier indices $u,v$ before modulation this is the fourth difference of $b_{u+v}(u+j)$, with coefficient $4! C_{u+v}$. The convolution gives $\chi g=g$. Absolute convergence follows from step 1, which also gives polynomial bounds on $C_k$ by finite interpolation. Apply step 2 with all smearings in that arc and use the adjoints of step 5. This proves the weak identity including for finite sums of such tests.

## 3. Positivity forces the leading coefficient to be scalar

**Inputs.** Work with one sign in Q2. Use the independent self-adjointness criterion [E1 §3 step 6](../energy.md) for a symmetric operator on smooth vectors of $P=1+H$ which maps into $\operatorname{Dom}P$ and is bounded relative to $P$ together with its first commutator with $P$.

**Output Q3.** For a nonnegative scalar $\gamma_\sigma$,
$$
                     C_l=\gamma_\sigma\delta_{l0}1 .
$$

**⟨1⟩1.** The coefficients are positive in the following sense. For any finitely supported list $\xi_i\in\mathcal V$,
$$
                    \sum_{i,j}\langle\xi_i,C_{i-j}\xi_j\rangle\ge0.    \tag{7}
$$

**Proof.** For large positive $n$ expand $n^{-3}\|\sum_i A_{-n-i}\xi_i\|^2$. The annihilating modes $A_{n+i}$ kill every $\xi_j$ by positivity and transfer. Thus each term is computed by $n^{-3}F_{i-j}(n+i)$ in Q2. Take $n\to\infty$ in the finite sum, as in [R30.1 step 2](../vacuum-brackets.md).

**⟨1⟩2.** $C_0$ is positive on $\mathcal V$ and, with $\Pi_K=1_{[0,K]}(H)$, $\|C_0\Pi_K\|\le C'(1+K)$.

**Proof.** Use (7) for positivity. Choose $n=\lfloor K\rfloor+1$ and put $S_j=[A_j,A_{-j}]$. Formula (5) gives $6n^3 C_0=S_{2n}-2S_n$. On this band $S_j=A_jA_{-j}$ for $j=n,2n$. Each product has norm at most a constant times $(1+K+2n)^4$ by Q1 and the energy transfers, using orthogonality of distinct incoming energies for the single-transfer components. Divide by $6n^3$.

**⟨1⟩3.** Each $C_l$ satisfies
$$
 \|C_l\xi_e\|^2\le C''(1+e)(1+e+|l|)\|\xi_e\|^2                       \tag{8}
$$
for an input at energy $e$. For real $f$, $C(f)$ is essentially self-adjoint on $\mathcal V$ and its closure is affiliated with the indicated arc algebra. For $f\ge0$ that closure is positive.

> **⟨2⟩1.** Equation (8) holds and the operator norms relative to $P$ of $C_l$ and $[P,C_l]$ grow at most polynomially.
>
> **Proof.** Use a two-entry instance of (7) and the Cauchy–Schwarz inequality for that positive form to bound $|\langle\eta,C_l\xi_e\rangle|^2$ by $\langle\eta,C_0\eta\rangle\langle\xi_e,C_0\xi_e\rangle$ for $l\ne0$. Take the supremum over unit $\eta$ at energy $e-l$, or zero if the eigenspace is absent. Apply step 2, which also treats $l=0$. Sum by orthogonality over incoming energies for fixed $l$ and use $[P,C_l]=-l C_l$.
>
> **⟨2⟩2.** The closure is self-adjoint and locally affiliated.
>
> **Proof.** By (8) and the definite transfer, smooth Fourier sums extend to the smooth domain of $P$ and map it into itself by summing in each graph norm, as in [R10 B4](../chiral-energy.md). Apply the stated E1 criterion by ⟨2⟩1. Finite spectral truncations converge in the first graph norm and therefore in the graph of $C(f)$. Hence $\mathcal V$ is a core. The symmetric affiliated extension from Q2 QED and Q1 step 2 agrees with this self-adjoint closure by maximality.
>
> **⟨2⟩QED.** For a trigonometric polynomial $u$, apply (7) to $\xi_i=\overline{\hat u_i}\xi$ to obtain $\langle\xi,C(|u|^2)\xi\rangle\ge0$. Approximate $\sqrt{f+\epsilon}$ by such polynomials in the smooth topology, then decrease $\epsilon$ to zero. Use (8) and the core assertion.

**⟨1⟩4.** For some $b\ge0$,
$$
                  \|C_{-n}\Omega\|^2=b n\qquad (n=1,2,\ldots).        \tag{9}
$$

**Proof.** The vacuum bracket coefficients $\langle\Omega,[C_n,C_{-n}]\Omega\rangle$ are polynomial in $n$ by the diagonal-support argument of Q2 step 3. Here separated real smearings commute by step 3 and locality, and (8) gives growth at most linear on the vacuum. Products on the finite span and their smooth expansions are defined by the transfer and (8). This polynomial is odd. On positive integers it is the squared norm in (9) by $C_n\Omega=0$. Its slope is nonnegative.

**⟨1⟩5.** The slope $b$ is zero.

> **⟨2⟩1.** For nonnegative smooth $f,g$ on disjoint closed supports,
> $$
>       \langle C(f)\Omega,C(g)\Omega\rangle\ge0 .
> $$
>
> **Proof.** For supports inside separated arcs use spectral truncations of the two strongly commuting positive operators in step 3. Their bounded products are positive. Take the vector limits on $\Omega$. This suffices for disjoint small bumps, and nonnegative partitions of unity give the general assertion.
>
> **⟨2⟩2.** The same pairing for such bumps equals
> $$
> \int_0^1\!\!\int_0^1 f(x)g(y)
>      \left(\gamma_\sigma^2-\frac{b}{4\sin^2(\pi(x-y))}\right)dx\,dy ,
>       \qquad C_0\Omega=\gamma_\sigma\Omega .
> $$
>
> **Proof.** The scalar action at zero follows by simplicity of the ground, its reality and sign by step 2. Distinct transfers on the vacuum are orthogonal. By (9), after Abel regularisation with $0<r<1$, the nonconstant kernel is $b\sum_{n\ge1} n r^n e^{2\pi i n(y-x)}=b z/(1-z)^2$ with $z=r e^{2\pi i(y-x)}$. The Fourier series of the pairing converges absolutely for smooth tests. On disjoint closed supports the kernel tends uniformly to the displayed expression as $r\uparrow1$.
>
> **⟨2⟩QED.** A positive $b$ makes the kernel strictly negative at sufficiently small nonzero distances. Choose disjoint nonzero nonnegative smooth bumps with all mutual distances in that range. The two substeps contradict one another.

**⟨1⟩QED.** By steps 4–5 all nonzero modes of $C$ kill $\Omega$. Subtract the scalar zero mode in the field. Its real local smearings obey the weak commutant identity of Q2 and kill the vacuum. The uniqueness argument of Q1 step 3 forces them to vanish. Partition the circle to obtain the asserted mode identities.

## 4. Recovering the stress fields

**Inputs.** Use Q1–Q3 on both signs. For nonzero $m$ put $L_m^\sigma=A_m^\sigma$ and define
$$
                 L_0^\sigma=\tfrac12[A_1^\sigma,A_{-1}^\sigma] .
$$
Use the integration inputs of [R10 B2–B4](../chiral-energy.md) and [R11 I1–I3](../integration.md) as in R34.1.

**Output Q4.** The two chiral actions satisfy on $\mathcal V$
$$
 [L_m^\sigma,L_n^\sigma]=(m-n)L_{m+n}^\sigma+
        \frac{c_\sigma}{12}(m^3-m)\delta_{m+n,0}1,\qquad
 [L_m^+,L_n^-]=0,\qquad L_0^++L_0^-=H,
 \qquad c_\sigma=12\gamma_\sigma\ge0 .
$$
Real local stress flows belong to the joint word algebras and give the stress inputs to D1. At least one charge is positive. Equality of the two follows if the two signs of the second harmonic have the same limiting vacuum weight, for example by reflection. No equality is assumed without that condition.

**⟨1⟩1.** All brackets in the output hold.

**Proof.** Equations (4) and (5) with Q3 give every bracket of nonzero modes, since $R=2L_0^\sigma-\gamma_\sigma 1$. For $n\ne0,\pm1$ Jacobi gives $[[A_1,A_{-1}],A_n]=-2nA_n$. For $n=\pm1$ express $A_n=[A_i,A_j]/(i-j)$ with $i,j$ distinct, nonzero, different from $\pm1$ and summing to $n$. Apply the derivation rule. The mixed zero-mode brackets vanish by the definition and Q2.

**⟨1⟩2.** The full $L^\sigma$ field, including its constant mode, satisfies the weak local identity (2) with the signed support.

**Proof.** At every integer $m,k$ we now have
$$
 [D_m^\sigma,E^\sigma_{k-m}]
      =m(2m-k)L_k^\sigma+\gamma_\sigma(m^4-m^2)\delta_{k,0}1 .
$$
At $m=0$ both sides vanish, and $m=k\ne0$ uses $E_0=H$ and transfer. The other cases are step 1. Subtract the scalar term and take the second forward difference as in Q2 (6), replacing order four by order two. This yields $4L^\sigma(g)$ from local products and a scalar. The product crossing of Q2 step 2 thus gives (2). The scalar sums converge by smoothness.

**⟨1⟩3.** The actual time is $L_0^++L_0^-$, and the vacuum is annihilated by both families at indices $m\ge-1$.

**Proof.** Positive modes annihilate by the energy shifts. The $-1$ modes kill the vacuum by (W+) and Q1. Their brackets with the $1$ modes give the assertion at zero. The difference $E(f)-L^+(f)-L^-(f(-\,\cdot\,))$ is $\hat f_0(H-L_0^+-L_0^-)$ since all nonzero modes cancel. For a real smooth function of integral one in a short arc this difference obeys (2) there and kills the vacuum. Use Q1 step 3.

**⟨1⟩4.** The local stress actions integrate on the entire joint space.

**Proof.** The two algebraic families have adjoint partners, preserve the energy span, have the specified brackets with scalar centres, and sum at zero to the positive physical Hamiltonian with finite-dimensional energy bands. Apply the argument in [E-C step 6](energy.md), which uses exactly these conditions and weak local commutation. Explicitly apply R10 B2–B3 first on finite bands to obtain positivity of the two zero modes and linear graph bounds for the modes. Extend to the common smooth space by energy truncation, then use R10 B4 and R11 I1–I3. The finite energy span is a core for the real smearings and the symmetric affiliated extensions from Q1 step 2 and step 2 here therefore agree with their closures. All mode entries act within each puncture, and the compactly supported ray flows lie in the indicated joint algebras.

**⟨1⟩QED.** The bracket at $2,-2$ gives $c_\sigma=2\|L^\sigma_{-2}\Omega\|^2$. On the ground this mode is $E_{-2\sigma}$ by energy transfer. If both charges were zero all modes would kill the ground by their brackets. The uniqueness argument for weakly local smearings would force $H=0$, a contradiction. Steps 1–4 give the other conclusions.

## Checks and boundaries of the argument

- In the uniform cup class [R38.2 (2)](../cup-energy-inequality.md) is stronger than (Q) for nonalias harmonics. At a nonzero alias the scalar difference is $O(N^2)$ and $|m|\ge N$. [R63.1](../uniform-conformal.md) is stronger than (W+). The route here does not use a polynomial character formula or a strict inequality $c<1$.
- To check (Q) it is sufficient to bound the ground energies of $H_N\pm r\,\operatorname{Re}(i^j E_{m,N})$ from below by $-C(1+m^2)$ for $j=0,1$ and one fixed $r>0$. Compression bounds the two self-adjoint parts by $r^{-1}(K+C(1+m^2))$. This sufficient test is sensitive to lattice gradients. It does not assert an unfiltered product limit.
- The calculation concerns the limit on each common extraction and bounded local representatives. It leaves comparison of different extractions and explicit ultraviolet representatives of individual unbounded fields separate. Equating the two central charges requires the extra parity comparison stated above.

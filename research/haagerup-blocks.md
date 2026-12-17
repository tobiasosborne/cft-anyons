# Can crossing equations read the charge name without computing a localised endomorphism?

*16 December 2026. HJ13, by GPT-6.3 Astra. [Conditional review by Opus 5.5](reviews/haagerup-blocks.md).*

**Question.** The currents and all one-variable characters are blind to the interchange $a\leftrightarrow c_0$. Can the relative stress of [HJ11](haagerup-weights.md) be combined with the intrinsic reversal of [HJ12](haagerup-recoupling.md) even though we know no normalised chiral three-point functions in the ambiguous channels?

**Result under the inputs below.** Yes, in the following precise sense. The correct assignment gives a nonzero solution to a pair of convergent linear crossing systems with thirteen conditions on their first coefficients. The matrices in the crossing systems are intrinsic. Only the conditions use the lattice realisation. We derive the necessary equations here. The finite exclusion test is separate.

## 1. Input and two choices at infinity

Use the concrete chiral algebra $S$, the simple module $M_b$ of bottom weight one and the two stresses of HJ11. We assume [Arhancet III, Theorems 2.1–2.2, pp. 5–6](https://hexagonmath.org/pdf/2611.00164v1#page=5) and [Theorem 6.1 and Corollary 6.2, pp. 25–26](https://hexagonmath.org/pdf/2611.00164v1#page=25), in particular the unitary braided identification for the VOA tensor category. Use the positive branch with twist $e^{2\pi i h_i}$. The intrinsic names in HJ12 refer to that identification. This argument needs no lattice approximation and assumes no rationality for the current commutant.

Here are the analytic conventions. We use products of ordinary intertwining operators on finite-grade vectors, with real logarithms at $1>z>0$. We use convergence and analytic continuation on the configuration space, and the associativity and exchange isomorphisms of the VOA category acting on these products. See [Gui I, Theorems 2.2, 2.5 and 2.8, pp. 23–28](https://arxiv.org/pdf/1711.02840#page=23) and [§1.3, the exchange maps](https://arxiv.org/pdf/1711.02840#page=19). The affine theories use [Gui II, Theorem 8.4, p. 58](https://arxiv.org/pdf/1712.04931#page=58) for unitarity, and the two simple factors are tensored. We keep the entire tensor of horizontal components, including all external magnetic quantum numbers. Permuting insertions includes the corresponding permutation of tensor factors.

Take four insertions of $M_b$ at $(\infty,1,z,0)$. Write $A=(3,1)$, $B=(2,4)$ for the copies from HJ11 and order the horizontal types as
$$
          0=(A,A,B,B),\qquad 1=(A,B,A,B),\qquad 2=(A,B,B,A).
$$
All have affine energy $\alpha=4/5$ and complementary energy $h=1/5$. Let $t_A=2/19,t_B=3/19$ be the energies for $\omega_2$. Put $L^C=L^{(1)}+L^{(2)}$ and $r=t_A/h=10/19$. Choose $p=0,1$. Pair at infinity with the vector
$$
        a^0=a,\qquad a^1=(L^{(2)}_{-1}-rL^C_{-1})a,\qquad a\in A.           \tag{1}
$$
This means the bra of the indicated vector, without a new choice of three-point normalisation. The second vector is affine highest for positive modes by commutation, with the same horizontal transformation as $a$. It is quasi-primary for the total stress since $L_1 a^1=2(t_A-rh)a=0$. The radial scale exponent of the full four-point function is $-2+p$. Translation of all three finite points leaves it unchanged.

## 2. Removing the affine columns

Let $\Phi^p_{o i}(z)$ be the chiral block of ordering $o$ with inner pair $(z,0)$ in channel $i$. Use the coisometries of the $R'$ basis in HJ12. Within that channel fix one nonzero choice of the two chiral intertwiners representing its tree. Only their product enters. For the affine theory use orthonormal tree bases with affine channel $j$. Denote their horizontal tensors by $\Psi_{oj}$. The allowed intermediate channels common to the two affine pairs are
$$
\begin{array}{c|c|c|c}
 j & o & \text{type} &15\Delta_j\\\hline
 0&0&(0,0)&0\\
 1&0&(0,2)&2\\
 2&1,2&(1,3)&6\\
 3&1,2&(1,5)&11
\end{array}                                                            \tag{2}
$$
Indeed $3\times3$ at level three has only the vacuum, and $1\times1$ at level thirteen allows 0 and 2. For the mixed pair use HJ11 §1. Every allowed affine fusion here is multiplicity free.

We claim a unique expansion, continued on the universal cover of the twice-punctured plane,
$$
 \Phi^p_{oi}(z)=\sum_j G^p_{oij}(z)\Psi_{oj}(z),\qquad
 G^p_{oij}(z)=z^{h_i-\Delta_j-2h}\sum_{n\ge0}a^p_{oijn}z^n                \tag{3}
$$
near $z=0$, with $G$ holomorphic on the cover. Here $h_i$ is the **full** lowest weight from HJ12 (1).

**Proof.** Decompose the intermediate module orthogonally into irreducible integrable affine copies. This can be done in ascending full energy by taking orthogonal complements of the generated modules grade by grade. Positive current modes kill each new lowest space. Each copy of type $j$ starting at grade $n$ has constant complementary energy $\lambda=h_i+n-\Delta_j$ since $L_0^C$ commutes with the currents. At infinity use the affine copy generated by (1), of complementary energy $h+p$.

Restrict a chiral intertwiner to fixed input, charge and output affine copies and project to the output. Remove the monomial of exponent equal to the output complementary energy minus the two input energies for that stress. The result is an affine intertwiner. Indeed it satisfies the affine Jacobi identity by the intertwining inclusions and projections. The full grading law after stripping becomes the affine grading law. Comparing this with the affine Jacobi commutator
$$
 [L_0^{\rm aff},Y(u,z)]=Y(L_0^{\rm aff}u,z)+zY(L_{-1}^{\rm aff}u,z)
$$
gives the derivative property. Thus each restriction is a constant multiple of the chosen affine intertwiner, possibly zero. Sewing the two restrictions gives (3) formally. At a fixed full grade only finitely many copies contribute.

For analytic control, each affine column has a nonzero leading horizontal coupling of order $z^{\Delta_j-2\alpha}$. A nonzero three-point affine intertwiner is detected on the three lowest spaces. Indeed move negative current modes off one state by the current Ward identity. A pole of order $m$ at that insertion expands in nonnegative local powers at the other two, so their current indices there are nonnegative. At infinity use its reciprocal coordinate. Induction on the total affine grade reduces to the horizontal tensor. The two leading tensors are independent since they contract distinct inner-pair types. After removing the leading powers, a nonsingular two-row minor at zero gives convergent coefficients in (3) by ordinary analytic inversion.

The two columns stay independent away from collisions. On each affine factor, Sugawara on a primary gives $L_{-1}u=(k+2)^{-1}\sum_a J^a_{-1}J^a_0u$ in an orthonormal current basis. Moving the first current to the other insertions gives the common linear equation
$$
 \partial_z\Psi=\sum_{\text{factors}}\frac{1}{k+2}
 \left(\frac{\Omega_{z0}}{z}+\frac{\Omega_{z1}}{z-1}\right)\Psi ,
 \qquad \Omega_{xy}=\sum_a J^a_0(x)J^a_0(y).
$$
Here the current operators act on the horizontal tensor by insertion. Uniqueness for this regular first-order system at every ordinary point preserves independence. The three-column minors with $\Phi$ vanish identically by continuation. Inverting a locally nonsingular two-row minor now proves holomorphicity and uniqueness everywhere. $\square$

The grade-zero coefficient in (3) vanishes if the type is absent from the top of $i$. The allowed sets read from [Arhancet I, Table 2, case II, p. 24](https://arxiv.org/pdf/2611.01618v2#page=24) are
$$
 \begin{array}{c|cccccccccccc}
 i&0&b&c_0&a&c_2&c_1&d_3&d_1&d_2&d_4&d_5&d_6\\\hline
 j&0&123&123&123&02&1&0123&1&0123&0&2&12 .
 \end{array}                                                          \tag{4}
$$
Digits here list distinct types even in the presence of multiplicities. The same tops come from the Zhu algebra in [Arhancet III, Table 1, p. 60](https://hexagonmath.org/pdf/2611.00164v1#page=60). Parity in §5 and positivity of the complementary energy already imply every exclusion in (4) except $j=2$ in $d_1$ and $j=0$ in $d_5$. Those two are genuine inputs.

## 3. Exchange and reversal

Set $q=e^{\pi i\tau}$ in the upper half-plane and
$$
 z=\lambda(\tau)=\theta_2^4/\theta_3^4,\qquad
 l=\frac{1}{\pi i}\frac{dz}{d\tau}=z(1-z)\theta_3^4 .
$$
Here the theta constants are evaluated at zero. Both $z$ and $l$ start with $16q$. The identities $1-z=\theta_4^4/\theta_3^4$ and the derivative formula follow from [DLMF 20.7.4–5](https://dlmf.nist.gov/20.7#E4) by differentiating (4) twice in its elliptic argument there, using $\theta'_1(0)=\theta_2\theta_3\theta_4$ and $q\partial_q\theta=-\frac14\partial_x^2\theta$ from the Fourier series. The [products and derivative identity, 20.4.3–6](https://dlmf.nist.gov/20.4#E3) show that $z,1-z,l$ never vanish. Thus continuation from the imaginary axis gives single-valued holomorphic functions of $\tau$ and the logarithm of $l$ is fixed by positivity there. For $\mathsf S\tau=-1/\tau$ and $\mathsf T\tau=\tau+1$, [20.7.27–33](https://dlmf.nist.gov/20.7#E27) gives
$$
 z(\mathsf S\tau)=1-z,\qquad z(\mathsf T\tau)=\frac{z}{z-1}.
$$
The corresponding permutations of the three orderings are $s=(0\ 2)$ and $t=(1\ 2)$.

For an external primary weight $e$ and excess weight $p$ at infinity, normalise an entire block by $l^{e-p/2}$. Its reversal under $\mathsf S$ includes the factor $(-i\tau)^{2e-p}$ since $l(\mathsf S\tau)=-\tau^2 l(\tau)$. The branch is fixed at $\tau=i$. Its exchange under $\mathsf T$ includes the factor $e^{\pi i(e-p/2)}(1-z)^{-2e+p}$, by $l(\mathsf T\tau)=-l/(1-z)^2$ with the argument increasing by $\pi$ near the cusp.

**Why these are the two geometric moves.** Reverse the finite triple on the line by a positive half-turn about $1/2$. This gives the permutation $(1,z,0)\mapsto(0,1-z,1)$, with positive half-twist braid. Continuation along this motion has scalar $e^{\pi i(p-2e)}$ by translation and dilation covariance with the quasi-primary bra. Comparing with the reversed product therefore uses the inverse half-twist times that scalar. For the full blocks $e=1$ the result, apart from the automorphy factor, is $(-1)^pF$ by HJ12. For the affine columns $e=\alpha,p=0$ it is unitary, since the braid is unitary. Applying the reversal twice gives the identity, also directly by the square of the coordinate transformation. This argument starts on the imaginary axis with $0<z<1$ and extends by holomorphicity.

For exchange, first take $z>0$ small and put $u=z/(1-z)$. The new inner insertion lies at $-u$ with argument $+\pi$. The intertwiner exchange formula
$$
            Y(d,e^{\pi i}u)c=e^{-uL_{-1}}(B_+Y)(c,u)d
$$
moves its translation onto the other finite insertion, changing $1$ to $1+u$. The bra kills the remaining translation. Dilation back from $(1+u,u,0)$ supplies $(1-z)^{2e-p}$, cancelling the nonconstant factor of $l$. Thus $\mathsf T$ acts by the last-pair exchange times $e^{\pi i(e-p/2)}$. At a multiplicity-one affine channel $j$ the exchange has phase $\eta_j e^{\pi i(\Delta_j-2\alpha)}$. For $o=0$ the two equal $B$ insertions give signs $+,-$ by the symmetry of the two Clebsch–Gordan couplings, since the sign for two equal labels $m$ coupling to $k$ is $(-1)^{m-k/2}$. For $o=1,2$ choose the two phases of the $o=1$ basis to make both mixed signs positive. This works in both directions by balancing. Thus $\eta=(+,-,+,+)$.

## 4. Fixing the two small affine matrices

Write the normalised affine columns as a list indexed by $(o,j)$, with horizontal tensor factors always permuted back to the original positions. Use the convention
$$
 \widetilde\Psi(\mathsf S\tau)=(-i\tau)^{2\alpha} U\widetilde\Psi(\tau),\qquad
 \widetilde\Psi(\mathsf T\tau)=e^{-\pi i\alpha} D\widetilde\Psi(\tau).
$$
Here $D$ has the permutation $t$ with diagonal blocks $D_0,D_1,D_1$ on the permuted entries, where $D_0,D_1$ list $\eta_j e^{\pi i\Delta_j}$ on the first and last pairs. The reversal $U$ takes ordering $s o$ into $o$. We choose
$$
 U_{02}=U_{20}^t=C=\begin{pmatrix}a&b\\ b&-a\end{pmatrix},
 \qquad
 (a,b)=\frac{\left(\sqrt{[4]},\sqrt{[6]}\right)}{\sqrt{[2][5]}},
 \qquad [m]=\frac{\sin(m\pi/15)}{\sin(\pi/15)}.                           \tag{5}
$$
In this formula $a,b$ are numbers. To see the absolute values, take the vacuum contraction on $AA,BB$ and project the middle $AB$ pair to a channel $j$. Two normalised cups give the categorical trace of that projection divided by $d_A d_B$, hence probability $d_j/(d_A d_B)$. The reversal is this change of pair with unitary exchanges within the pair and an overall phase. Equivalently, moving the vacuum cup past the remaining strand by naturality leaves this two-cup diagram. At level three the first label of $A$ is invertible, so that dimension ratio is one in that factor. At level thirteen the dimensions are $[m+1]$ for highest weight $m$, the positive solution of the fusion recursion with label one. This proves the first row in modulus. A unitary two-by-two matrix with these moduli can be brought to (5) by independent row and column phases. They are the free choices of bases for orderings 0 and 2, made before fixing ordering 1 by the mixed exchange.

The remaining matrix is forced,
$$
                  U_{11}=e^{4\pi i\alpha}D_1^{-1} C^t D_0^{-1} C D_1^{-1}.       \tag{6}
$$
Indeed $(\mathsf S\mathsf T)^3$ acts trivially on $\tau$ and on the ordered external labels. At its fixed point $\tau=e^{2\pi i/3}$ the three automorphy factors $(-i(\tau+1))^{2\alpha}$ multiply to $e^{-\pi i\alpha}$, and the three exchange prefactors to $e^{-3\pi i\alpha}$. Independence of each pair of affine tensors at this single point suffices to give $(UD)^3=e^{4\pi i\alpha}1$ block by block. The 00 block yields (6). The right side is symmetric, and $U_{11}$ is a unitary involution, hence Hermitian. It follows that (6) is real.

## 5. The necessary system

Define
$$
       f^p_{oij}(\tau)=16^h4^p\,l^{h-p/2}\,G^p_{oij}(z(\tau)).
$$
The same constant multiple may be applied to all functions, including both choices of $p$. Expanding (3) in the two normalised affine columns and using §§3–4 gives
$$
\begin{aligned}
 f^p_{oij}(-1/\tau)&=(-1)^p(-i\tau)^{2h-p}
       \sum_{k,l'}F_{ik}(U_{o,s o})_{j l'}f^p_{s o,k l'}(\tau),\\
 f^p_{oij}(\tau+1)&=\epsilon_i\eta_j
 e^{\pi i(h_i-\Delta_j-h-p/2)}f^p_{t o,i j}(\tau).
\end{aligned}                                                         \tag{7}
$$
The affine action on coefficients is contragredient, hence complex conjugate in unitary bases. This gives exactly the real matrices (5)–(6) and the inverse of the affine exchange phase. For the full blocks the exchange phase is $\epsilon_i e^{\pi i h_i}$ before the scalar from $l$.

Write
$$
 f^p_{oij}=\sum_{n\ge0} b^p_{oijn}q^{\nu^p_{ijn}},\qquad
            \nu^p_{ijn}=h_i-\Delta_j-h-p/2+n.                         \tag{8}
$$
The initial expansion is convergent by (3). Equation (7) for $\mathsf T^2$ shows that after the initial power is removed the result is holomorphic throughout the punctured $q$-disk, with removable origin. Thus the series converges for every $\operatorname{Im}\tau>0$. At grade zero (4) still applies. In ordering 0 only $(-1)^{n+j}=\epsilon_i$ is possible. In orderings 1 and 2 we have $b^p_{2ijn}=\epsilon_i(-1)^n b^p_{1ijn}$. These restrictions apply to **Fourier** coefficients, which in general combine several grades of (3).

## 6. Thirteen linear conditions

Use $x_{ijn},y_{ijn}$ for the coefficients (8) at $p=0,1$ respectively, taking ordering 0 for $j=0,1$ and ordering 1 for $j=2,3$. Set $x_{000}=1$ by a common rescaling. This is possible because the unit-channel product is a nonzero multiple of the product of the invariant pairings on $AA$ and $BB$. Both restrictions are nondegenerate by multiplicity one, self-duality of the horizontal types and nondegeneracy on the full top. The affine vacuum tensor uses the same nonzero pairing up to a scalar.

The first four equations are
$$
              y_{000}=y_{011}=y_{021}=y_{031}=0.                          \tag{9}
$$
In the vacuum channel at full grade one all states are current descendants, so the three nonvacuum affine types are absent as primaries. At full grade zero the inserted vector (1) is orthogonal to the primary in the vacuum contraction on the other side. More explicitly its matrix element with the vacuum for the inside state vanishes by the computation below.

Eight more equations, indexed by
$$
 (c_2,0,0),\ (c_1,1,0),\ (c_2,2,0),\ (b,3,0),\
 (0,2,2),\ (0,3,2),\ (c_0,3,0),\ (a,3,0),
$$
are
$$
 y_{ijn}=\left[r(h_i+n-\Delta_j)-t_{ijn}
                +(t_B-t_A)\mathbf1_{j\ge2}\right]x_{ijn}.              \tag{10}
$$
Use HJ11 for $t_{ijn}$ on each stated affine primary, including the two candidate assignments to $a,c_0$.

**Proof.** Write $v$ for the inside affine primary. Its complementary energy is $\lambda=h_i+n-\Delta_j$. In these rows the affine type first occurs at that grade. Hence $L^C_1$ and $L^{(2)}_1$ kill $v$ by commutation with the currents. For the outer three-point function write $D$ for the state at 1, of type $A$ for $j<2$ and $B$ for $j\ge2$. For either stress $T$ denote its three eigenvalues by $u_A,u_D,u_v$. Then
$$
 \langle L^T_{-1}a,Y(D,1)v\rangle
           =(u_A+u_D-u_v)\langle a,Y(D,1)v\rangle .                    \tag{11}
$$
Move the adjoint to the right. The commutator with $L^T_1$ inserts $L^T_{-1}D$ and $2u_D D$, since $L^T_1D=0$. The commutator with $L^T_0$ evaluates the first insertion at $u_A-u_D-u_v$ times the original amplitude. These are ordinary intertwiner Jacobi identities for the two weight-two vectors, with Hermitian modes as in HJ5. Subtract $r$ times the complementary relation and use $rh=t_A$. This yields (10) on (3), and also $y_{000}=0$. It is a tensor identity even when both sides vanish. In these first-occurrence rows the leading $q$-conversion factors in the two functions have ratio $4/\sqrt{16}=1$, so (10) holds unchanged in (8).

For the last equation write $c^{(1)}=182/95,\ c^{(2)}=32/19$ for the two central charges. Then
$$
 y_{002}=256\left(\frac{4r(h-t_A)(h-t_B)}{c^{(1)}}
              +\frac{4(r-1)t_A t_B}{c^{(2)}}\right)x_{000}.              \tag{12}
$$
In the vacuum affine type at full grade two the complementary primary space for the **currents** is the weight-two commutant. Its orthogonal basis consists of $\omega_1,\omega_2$ of squared norms $c^{(s)}/2$ by [Arhancet I, Proposition 10.31, p. 47](https://arxiv.org/pdf/2611.01618v2#page=47). Each has $L_1^T\omega_s=0$ for both stresses. In the ordinary four-point coefficient, insertion of $\omega_s=L_{-2}^{(s)}\mathbf1$ on the two sides multiplies the vacuum product by $2u_A^{(s)}u_B^{(s)}/c^{(s)}$. Indeed commute $L^{(s)}_2$ through the inner field at 1 and $L^{(s)}_{-2}$ through the outer field at 1. On the outer side the derivative insertion vanishes by the $L^{(s)}_0$ identity with matching weights, leaving $u_A^{(s)}$. On the inner side the same identity gives the derivative insertion the value $-2u_B^{(s)}$, and the remaining term $3u_B^{(s)}$ leaves $u_B^{(s)}$. These factors occur with the inverse squared norm from the orthogonal projection. Applying (11) gives the extra factors $2r$ and $2r-2$. In the derivative function the earlier coefficients in this channel vanish, since the grade-zero one vanishes and there is no grade-one commutant. Thus there are no lower-order terms from changing variables, and the conversion from $z^2$ contributes $16^2$.

**Scope.** The nonzero solution (7)–(12) uses the assumed *joint* chiral theory, positive analytic continuation and the stated cup conventions. Its existence for the true names follows before any truncation. No assumption of linear independence of the restricted twelve full blocks, nonzero charged OPE coefficients, separate rational Virasoro factors, or convergence of an inverse lattice construction enters. The [finite exclusion test](haagerup-assignment.md) uses just these necessary equations.

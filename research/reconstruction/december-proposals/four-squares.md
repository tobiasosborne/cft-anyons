# Is the four-square ratio of a strict self-turned face bounded?

*PR182, T0–T4 · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md). **Proposed and unreviewed.** The question is [PR162 HF10(i)](../heat-windows/README.md).*

**Status in one paragraph.** The target, `sup_l Z_1(l,l)^4/Z_1(2l,2l) < infinity` uniformly on a compact set of strict faces, is **neither proved nor refuted**. What I have is a proposed bound that is sublinear in the exponent, for every unitary fusion category and every strict face with `S(F)=F`. Its constant depends on `d_u` only, and not on ellipticity, the category or `D`. In particular the residual excess `lim(Lambda_n - fn)` vanishes. This is no heat bound: the bound on `w_n` still grows almost linearly.

**Key insight.** With the literal turn the *same* tile `M >= chi chi^*` serves in both channels. This bounds the scaled excess `kappa_n` by the Renyi-2 entanglement of a half ring. Inserting a thin strip bounds that entanglement by the excess at a smaller size, in the lattice frame turned by 45 degrees. Going round both frames gains a factor 1/2.

## 0. Labels

| Item | State |
|---|---|
| T0, identity for the ratio | Proof below, short algebra |
| T1, `kappa_n <= S_2` | Proof below. Unreviewed |
| T2, strip inequality (I) | Proof below. Unreviewed |
| T3, strip inequality (II), other frame | Proof below, compressed. **Least checked part**: tile with halved gates on its sides |
| T4, sublinear excess and heat | Follows from T1-T3 and cited inputs. Unreviewed |
| Section 6 | Conjectures and failed attempts, not results |

## 1. Inputs and notation

- `C` is any nontrivial unitary fusion category, `D` its global dimension. `u` is symmetrically self-dual with one cup `R` as in PR151 VR0(iv), `uu` generating and containing 1. `ell = log d_u`.
- `F in End(uu)`, `0 < eta <= F <= r`, `S(F)=F`. No constant below depends on `eta, r`.
- `F` sits at each vertex of the square lattice. As `F=F^*` and `S(F)=F`, it is fixed by all symmetries of the square, reflections acting antiunitarily (PR162 HF7 <1>1, dihedral action). So a reflected annular band has the adjoint operator (A52.1 <1>1).
- *Diagonal frame.* `T_n = A^{1/2} B A^{1/2}` on `Hom(1,u^{2n})`, `Lambda_n = log||T_n||`. *Row frame.* `P_N` on `Hom(1,u^N)` is one row of `N` vertices round a ring, self-adjoint, `rho_N = ||P_N||`.
- PR158 S <1>1-2 on even `n >= 4`: `f = lim Lambda_n/n` is finite, `p_n := Lambda_n - fn >= 0` is nonincreasing. `kappa_n = n p_n`.
- The same statement for the data `T^row_{p,k} := P_{p,2k}^2`, `k in 2N`, exactly turned by A52.1: `phi = lim log rho_N/N` exists on `N in 4N`, and `log rho_N >= phi N`. Put `p'_N := log rho_N - (f/2)N`.
- PR157 A, PR125 S4 (8)-(9): for `X=u^n`, `M in End(XX)` is the `n` by `n` tile. `M>=0`, `S_X(M)=M`. On `X^{2K}`, `a=prod M_{2i-1,2i}` and `b=prod M_{2i,2i+1}` (cyclic) satisfy: `ab` has the nonzero spectrum of `T_{Kn}^n`.
- `R_a` is the nested cup of `u^a`, `||R_a||^2 = d_u^a`. `tr` is the categorical trace. For `sigma>=0`, `tr sigma=1`, `S_2(sigma) = -log tr sigma^2`, so `S_2 <= log d_X` on `End(X)`.
- PR162 HF1 (3) for the heat `w_n`.

Only the unit puncture is used for operators, so all their diagrams are planar. Other punctures enter only through the cited turn.

## 2. T0. The ratio is a sum of purities

**Output.** Let `rho = T_{1,l}^l/Z_1(l,l)` and let `S^w` be the weighted number `2 log J(2l,l) - log J(2l,2l)`. Then
`log[Z_1(l,l)^4/Z_1(2l,2l)] = 2 S_2(rho) + S^w - log D`, with `S_2(rho) = 2log Z_1(l,l) - log Z_1(l,2l)`.

**<1>1. QED. Proof.** VR0(i) gives `J(2l,l)=D Z_1(l,2l)` and `J(2l,2l)=D Z_1(2l,2l)`. Insert. This is a restatement, not progress on the bound.

## 3. T1. Excess against half-ring entanglement

**Output.** For even `n>=4` there is `x>=0` in `End(X)` with `L_1(x^v)=g x`, `g=lambda_n^{n/2}` (`v` is the transpose, `L_1` the CP map of PR157), and with `sigma = x^2/tr x^2`:
`f n^2 >= log tr x^4`, `tr x^2 >= g`, hence **`kappa_n <= S_2(sigma) <= n ell`**.

**<1>1.** `x` exists. With `chi=(1 (x) x)R_X` one has `chi=M^{1/2}xi`, `||xi||=1` after scaling, and `||chi||^2=tr x^2>=g`.

> **<2>1.** Let `J` be the half rotation of `Hom(1,XX)`. It sends `(1 (x) y)R` to `(1 (x) y^v)R` and is a self-adjoint unitary with `J M_12 J = M_21`. **Proof.** A1 items 1-4 at the unit puncture.
>
> **<2>2.** `G=M^{1/2} J M^{1/2}` is self-adjoint and `G^2` has the nonzero spectrum of `T_n^n`, so `||G||=g`. **Proof.** `G^2=M^{1/2}M_21M^{1/2}` and S4.
>
> **<2>3.** `MJ`, read on `End(X)`, is `y -> L_1(y^v)`. It preserves the positive cone and has spectral radius `g`, so a positive eigenvector `x` exists. **Proof.** `L_1` is CP, the transpose is positive, and `MJ`, `G` have the same nonzero spectrum. Use Perron-Frobenius for cones in finite dimension.
>
> **<2>4. QED.** `xi=g^{-1}M^{1/2}J chi` gives `M^{1/2}xi=chi` and `G xi=g xi`. Scale `||xi||=1`. Then `||chi||^2 >= <chi|J chi> = <xi|G xi> = g`.

**<1>2.** `lambda_{Kn}^n >= (tr x^4)^K` for all `K>=1`.

> **<2>1.** `M>=chi chi^*`, so `a>=|chi^K><chi^K|` on `Hom(1,X^{2K})` and `lambda_{Kn}^n=||b^{1/2}ab^{1/2}||>=<chi^K|b|chi^K>`. **Proof.** `xi xi^*<=1`, tensor products of positive operators, S4.
>
> **<2>2.** `<chi^K|b|chi^K>=tr(E^K)`, `E=c^{1/2}Mc^{1/2}`, `c=x^v (x) x`. **Proof.** Read the closed planar diagram round the ring. Each gate of `b` becomes `S(M)=M`, each pair `chi,chi^*` becomes `c`. **This uses the literal turn.**
>
> **<2>3. QED.** By `M>=chi chi^*` again, `E` has on its unit block norm at least `<chi|c|chi>=tr x^4`. All weights `d_c>=1` and `E>=0`.

**<1>3. QED.** Divide <1>2 by `K` and let `K->infinity`: `f n^2>=log tr x^4 = 2 log tr x^2 - S_2(sigma) >= n Lambda_n - S_2(sigma)`.

**The literal turn is needed.** For the face of PR158 T, turned into itself only up to an involution, `kappa_n=2n log d` while a half ring carries at most `n log d`. So T1 fails there.

## 4. T2. The strip inequality (I)

**Output.** For even `n>=4` and `1<=j<=n`:
`S_2(sigma) <= n log rho_{4j} + 4j ell - 2j Lambda_n`, hence `(n+2j)Lambda_n <= f n^2 + n log rho_{4j} + 4j ell`. (I)

**<1>1.** Let `W_j` be the region between the zigzag slice carrying `chi` and its shift by `j` periods. Then `W_j chi=lambda_n^j chi`.

**Proof.** `M=D_A^*D_A` (S4). `chi=g^{-2}M_12M_21 chi=D_A^*psi`, and `T_n^n psi=lambda_n^n psi` by S4 (9), so `T_n psi=lambda_n psi` as `T_n>=0`. As diagrams `W_jD_A^*=D_A^*T_n^j`.

**<1>2.** `W_j=VH`. `H` is an `n` by `j` rectangle on one side `X` and on the `j` adjacent strands of the other side at the valley. `V` is a `j` by `n` rectangle, moved along its own side by `j`, whose output is the other side and the `j` adjacent strands at the peak.

**Proof.** Put the valley at the origin, one side on `[0,n]x{0}`, the other on `{0}x[0,n]`, with period `(n,-n)`. Then `H=[0,n]x[0,j]` and `V=[0,j]x[j,n+j]`. Modulo the period they have disjoint interiors, total area `2nj`, and the stated sides.

**<1>3.** Let `Q_j in End(X)` be the `n` by `2j` rectangle whose rows `i` and `2j+1-i` are joined at both ends. Then `tr(sigma Q_j) >= d_u^{-j} lambda_n^j`.

> **<2>1.** For `Y>=0` in `End(ZX)`: `Y <= d_Z 1_Z (x) Tr_Z(Y)`. **Proof.** With `s=1_Z (x) R_Z (x) 1_X` and `t=Rbar_Z (x) 1_{ZX}`, `s^*t=1` and `tt^*<=d_Z`. So `1 (x) Tr_Z Y=s^*(1 (x) Y)s>=d_Z^{-1}s^*(1 (x) Y^{1/2})tt^*(1 (x) Y^{1/2})s=d_Z^{-1}Y`.
>
> **<2>2.** `Tr_Z(H^*H)=Q_j`, and `Tr_Z(VV^*)=Q_j` up to a rotation that fixes `Q_j`. **Proof.** Reflect the rectangle and join its free sides. The coupons are rotation invariant.
>
> **<2>3. QED.** `lambda_n^j||chi||^2=<chi|VH chi><=||V^*chi|| ||H chi||`. By <2>1-2 with `d_Z=d_u^j`, both squares are at most `d_u^j tr(x^2Q_j)`.

**<1>4.** `tr Q_j^2 = <R_{2j}|P_{4j}^n|R_{2j}> <= d_u^{2j} rho_{4j}^n`.

**Proof.** Read the closed diagram, a doubled `n` by `2j` rectangle, across its columns.

**<1>5. QED.** `tr sigma^2>=(tr sigma Q_j)^2/tr Q_j^2` by Cauchy-Schwarz. Insert <1>3-4 and use T1.

## 5. T3 and T4

**Output T3.** For `N=2q`, `q` even, `1<=i<=q`:
`(N+4i) log rho_N <= phi N^2 + q Lambda_{4i} + 8i ell`. (II)

**<1>1.** There is a tile `M' in End(X'X')`, `X'=u^{2q}`, centred at a face of the lattice with corners `(+-q,0),(0,+-q)`. The `q` vertices on each side carry half gates `F^{1/2}`, turned with the side. `M'>=0`, `S(M')=M'`, and the tiles fill the plane with centres on `(q,q),(q,-q)`.

**Proof.** Vertices have half-integer coordinates, so no corner is a vertex and each boundary vertex lies on one side. Two half gates glue to `F`, on the turned sides by `S(F)=F`. `F^{1/2}` is fixed by the reflection and the half turn that preserve its side, since `F` is. The horizontal line through the centre meets no vertex, so `M'=D'^*D'` with `D'` the lower half.

**<1>2.** `M'_aM'_b` on `X'^{2K}` has the nonzero spectrum of `P_{KN}^N`. **Proof.** Between consecutive centre lines lie `q` full rows, so `D'_BD'_A^*=P_{KN}^q`.

**<1>3.** T1 holds with `M',P_N,phi N^2` for `M,T_n,f n^2`. **Proof.** T1 used only `M>=0`, `S(M)=M`, the spectrum of `ab`, and `g>0`.

**<1>4.** <1>1-5 of T2 hold with rectangles of `q` cells by `i` periods in the diagonal frame, `d_Z=d_u^{2i}`, exact factor `rho_N^{2i}`, and `tr Q^2<=d_u^{4i}lambda_{4i}^q`. **Proof.** The shift is by `2i` rows, so all corners stay at faces. `P_N` is self-adjoint and `N` is even, so the vector `psi'` satisfies `P_N^2psi'=rho_N^2psi'`. The column reading is `T_{4i}` by `S(F)=F`.

**<1>5. QED.** Insert as in T2 <1>5.

**Output T4.** With `m in 4N`, `n` even, `4<=m<=n`:
**(a)** `p_n <= (1/2)p_m + 4 ell sqrt(m/n)`, and `p_n<=ell`.
**(b)** For `m_k=2^{2+k(k+1)}` and even `n>=m_k`: `p_n <= (1+4k)2^{-k} ell`. So `p_n->0` and `kappa_n <= C n (1+sqrt(log_2 n)) 2^{-sqrt(log_2 n)} ell` with an absolute `C`.
**(c)** For `n=4*2^i`: `w_n <= C' n (1+sqrt(log_2 n)) 2^{-sqrt(log_2 n)} ell`, `C'` absolute. The logarithm of the four-square ratio is at most `4w_n`.

**<1>1.** `f=2phi`, and `rho_{4j}>0`. **Proof.** `rho_{4j}>0` since (I) has a finite left side. In (I) use `Lambda_n>=fn` and let `n->infinity`: `2jf<=log rho_{4j}` for every `j`, so `f<=2phi`. In (II) use `log rho_N>=phi N` and let `N->infinity`: `8i phi<=Lambda_{4i}`, so `2phi<=f`.

**<1>2.** `p_n<=p'_{4j}+4j ell/n` for `1<=j<=n`, and `p'_{4j}<=(1/2)p_{4i}+2i ell/j` for `1<=i<=2j`. **Proof.** Subtract the bulk terms in (I) and in (II) with `N=4j`. Drop `2jp_n>=0` and `4ip'_N>=0`.

**<1>3.** (a) holds. **Proof.** Put `m=4i`, `j=ceil(sqrt(mn/8))`. Then `m<=8j`, `j<=n`, and the two errors add to at most `(2 sqrt2+1) sqrt(m/n) ell`. The bound `p_n<=ell` is T1.

**<1>4.** (b) holds. **Proof.** `m_{k+1}/m_k=4^{k+1}`, so `2^{k+1}p_{m_{k+1}}<=2^kp_{m_k}+4 ell`. Iterate and use that `p` is nonincreasing.

**<1>5. QED.** For (c), `w_4<=kappa_4+log dim Hom(1,u^8)<=12 ell`. By HF1, `w_n<=w_4+2 sum kappa_{4*2^j}` over the earlier sizes. The bound in (b) grows at least by the factor 1.6 per doubling, so the sum is geometric. `Z_1(2l,2l)e^{-4fl^2}>=1` gives the last claim.

## 6. Scope, obstacles, conjecture

**Uniformity.** T4 is uniform over all strict literal faces on `u`, all sizes and all `C`, for fixed `d_u`. Nothing is assumed about heat, spectrum or a Hamiltonian. (c) is stated on the orbit from size 4 only.

**What is not shown.** No bounded four-square ratio, no bounded `kappa_n`, no lower bound on `kappa_n`, no simple vacuum, no charged statement, no marks, no rule. T4 also covers contracting faces and selects nothing. Extra local data that single out a nonempty noncontracting family are **not found**.

**First obstacle.** Each strip pays `log d_u` per cut strand, `2j ell` at the open strands (T2 <1>3) and `2j ell` at the joined ends (T2 <1>4). For `kappa_n` constant the main term `(n/2)p_m` at `m=n/2` is just `kappa_{n/2}`, so only these corner costs prevent better bounds. I expect corners to cost a logarithm for a critical face, so sharp cuts alone should not give a bounded ratio. That is a heuristic.

**Conjecture (open).** There is an absolute `C` with `kappa_n<=C ell log n` for all strict literal faces. A first step is to bound the corner cost at scale `j` by a constant times `ell+sum_{s<=j}(p_s+p'_s)`, which would give a power `n^a`, `a<1`. *To falsify:* find a strict literal family with fixed `d_u` and `kappa_n` growing like a power.

**Failed or withdrawn.**
- An exponent near 1/2 came from cutting `W_j` into two full rectangles without open strands. That cut is wrong: the rectangles overlap at the valley and miss a square at the peak. The claim is withdrawn.
- Bounded diamond entropies would not settle the target: that they force `kappa_n->0` was not proved.
- Physical examples suggest no growing heat for strict faces, but I have no argument.

**Diagnostic, not evidence.** One script, trivial category, `d_u=2`, eight random strict faces, tiles `n=1,2`: no violation of T1 <1>2 (`K<=3` for `n=1`, `K<=2` for `n=2`) or of the first inequality of T2 (`j<=n`), and the two readings in T2 <1>4 agreed where tested. T3 and T4 were **not** tested. The script finished before the stop.

**Independence.** While checking the register I read the guide, not the proofs, of [PR176](../entropy-slope/README.md). It states an upper bound of a similar shape for flat arcs, with constants depending on ellipticity. The proofs above are my own, but a referee should compare them. No external literature was searched, and no novelty is claimed.

**For a referee, in order:** T2 <1>2 (the cut), T3 <1>1 and <1>4 (half gates, corner parity), T1 <1>2 <2>2 (orientation of the turn), and the use of PR158 S for `P_{2k}^2`.

# Review of W64

*16 December 2026. Writer’s record for [W64](../flux-gauges.md). The independent verdict follows below.*

Check that the unshifted labels still give the right zero mode at flux $-1$. In §3 the off-diagonal Fourier tail has a uniform operator-norm bound, whereas the diagonal part only has a bound on sectors of bounded excitation number. Both are needed to pass the exponential to the limit. In §4 the winding sign must agree with the order of the physical creator and annihilator. A proof up to phase would leave (2) and the displayed identity in §6 in doubt.

The groupoid maps do not assume [W62](../flux-wavelet.md). Only §6's transfer to wavelet towers uses its comparison, with a choice of phase at each end. The absence of a scalar defect is an assertion about two branches together. Check the choice of basis projection in the application of twisted duality and the normality and scope of the path action on the punctured circle.

## Independent review by Opus 5.5, 16 December 2026

**Verdict by statement.**

| Statement | Verdict |
|---|---|
| Strong convergence with adjoints of $J_{S,n}D_n(q)J_{T,n}^*$ to a unitary, for every smooth $q$ with $q(x+1)=S^{-1}q(x)T$ | accept |
| $D(p)D(q)=D(pq)$, $D(q)^*=D(q^{-1})$, $D(q)a_T^*(f)D(q)^*=a_S^*(qf)$, parity | accept |
| Constant conjugations without a sea phase | accept |
| §3, no infinitesimal phase, including the generator tail | accept |
| §4, winding sign and reduction of an arbitrary loop | accept, with the sign relative to the even sublattice (repaired) |
| §5, a loop supported in a proper arc lies in $\mathcal F(I)_{\rm even}$; the path action and (2) | accept |
| §6, exact cocycle identity, equivariant paths | accept |
| §6, transfer to wavelet towers | accept as a conditional statement, with its hypothesis now met by W62 under the stated convention for $T_i$ |

**Checked by hand.**

- *Reduction.* $u=b_S^{-1}qb_T$ is periodic, because $b_T(x+1)=b_T(x)T^{-1}$ and $S$ commutes with $b_S$. At finite $n$, $D_n$ is multiplicative because the even-site product of determinants is a character, and $J^*J=1$ makes compressed products exact. $D_n(b_T)$ sends the NS mode $(\pm,r)$ exactly to the twisted mode with offset $r+\alpha$, and the branches fill $r<0$ and $r>0$, including the positive periodic zero mode. Constant $k$ gives $D_n(k)D_n(b_T)\Omega_1=D_n(b_{kTk^{-1}})\Omega_1$ by the principal-logarithm equivariance $A_{kTk^{-1}}=kA_Tk^{-1}$ and $\Gamma(k)\Omega_1=(\det k)^{n/2}\Omega_1$.
- *Generator.* The scalar is $\tfrac12\sum_j\operatorname{tr}F-\sum_{j\,\rm even}\operatorname{tr}F=-\tfrac12\sum_j(-1)^j\operatorname{tr}F(j/n)$, which aliases only the frequencies $n/2+n\mathbb Z$. The pair blocks of the Fourier term $\ell$ connect at most $2|\ell \bmod n|\le2|\ell|$ momentum pairs, each with $d^2$ entries of norm at most $\|F_\ell\|$, so the tail bound is uniform in $n$ even with aliasing. The diagonal blocks are bounded by $k\|F\|_\infty$ on $k$ excitations. The series $\sum_m(|s|C_F)^m\prod_{j<m}(k+2j+1)/m!$ converges for $2|s|C_F<1$, dominating the exponential uniformly in $n$. The limits for $\pm s$ are mutually inverse and adjoint, since weak limits commute with adjoints.
- *Winding.* $e^{2\pi ix}$ lowers each momentum by one step. The even-site determinant is $e^{i\pi(n/2-1)}$, which cancels the reordering sign $(-1)^{m-1}$. The inverse loop gives the same count, and $D_n(u_*)D_n(u_*^{-1})\Omega=\Omega$ checks the pair. The labels are a particle at $(-,-\tfrac12)$ and a hole at $(+,-\tfrac12)$, as stated. The deformation field $K$ is skew-adjoint with $Kv=\dot v$, and the antipode argument needs $d\ge2$, as stated. Strong limits of products are products of strong limits, so $D$ is independent of the decomposition into factors.
- *Twisted duality.* I opened [Baumgärtel, Jurke and Lledó, Theorem 7.1, p. 27](https://arxiv.org/pdf/math-ph/0204029#page=27). It holds for **any** basis projection and **any** closed $\Gamma$-invariant subspace, with $\mathcal M(\mathfrak q)'=\tilde Z\mathcal M(\mathfrak q^\perp)\tilde Z^*$. This covers the Fock state of the filled projection. Even operators commute with $\tilde Z$, so membership in the twisted commutant gives $D(u)\in\mathcal F(I)$.
- *Path action.* Two periodic extensions differ by a loop supported in a proper arc disjoint from a neighbourhood of $\bar J$. By the previous item it is even and local there, so it commutes with $\mathcal F(J)$. Equation (2) and the cocycle identity follow by exact multiplication, which I rederived.
- *Transfer.* If $X_n\to W$ strongly with $\|X_n\|\le1$ and $W$ unitary, then $\|X_n^*Wx-x\|^2\le2\|x\|^2-2\operatorname{Re}\langle Wx,X_nx\rangle\to0$, so the adjoints converge strongly. Inserting $J_{S,n}^*J_{S,n}=1$ gives the three-factor product. The endpoint scalars are not lattice data, as the study says.

**Repairs made in the study.**

1. *The discrete sign is a convention.* The odd sublattice cancels the scalar of §3 equally well. The ratio of the two prescriptions tends to $(-1)^w$ on a loop of determinant winding $w$, a character of the gauge groupoid. On the §6 loops, $w=\operatorname{tr}A_{V(t)}+\operatorname{tr}A_{V(s)}-\operatorname{tr}A_{V(ts)}$, so the character is the coboundary of $f(t)=e^{i\pi\operatorname{tr}A_{V(t)}}$. The cocycle class does not depend on the choice. I added this to §4. "Winding fixes the discrete sign" is true once the sublattice is chosen.
2. In §2 the compositions are exact because $J^*J=1$. Convergence of the range projections is needed only for unitarity of the limit. I separated the two.

**Scope remarks.** The phases are fixed for vector-like rotations of both branches with one spatial gauge, as the study says. An isolated $D(q)$ between towers converges only together with the endpoint scalars. W62's $S$ is a seam and W64's $T$ a flux, with $S=-T$. The W62 review records that its label map, under the convention now written there, equals $J_{T,n}^*$ up to one scalar per size, which is the hypothesis of §6.

**Reducible faithful $V$ with $-1_V\in V(G)$.** Nothing in W64 uses irreducibility. §§1–5 concern arbitrary unitary $T$ and smooth $U(d)$ paths. §6 uses only the principal logarithm and $h\mid n/2$. The consequences are interpretive.

- Loops with values in the commutant $U(V)^G$ are $G$-invariant. For irreducible $V$ only the scalar $U(1)$ loops are. Supported in a proper arc, such loops give $D(l)\in\mathcal A(I)$, an invariant current algebra inside the observables. Some gauge changes are therefore invariant observables. This is consistent with the study, which asserts no such property for individual flux changes either way.
- Constant $k\in U(V)^G$ fixes every $T=V(t)$ and acts on each $\mathcal H_T$ without phase. It is a global automorphism of the invariant net, not an intertwiner. Flux changes from $T$ to $S$ are therefore determined only up to this group, not only up to scalars. The paths built from $A_{V(t)}$ remain a canonical equivariant choice, and the cocycle identity is unchanged.
- $N_{U(V)}(V(G))$ is larger, so W61's automorphism-related classes may be more numerous.

**Independent diagnostics** (scratch scripts, not committed). In an explicit Jordan–Wigner Fock space with $d=1$ and $n=4,8$, $D_n(u_*)\Omega=a^*_{l-1}a_r\Omega$ and $D_n(u_*^{-1})\Omega=a^*_{r+1}a_l\Omega$ held, and the opposite sign failed. With $d=2$, random noncommuting $T,S$ and a smooth $q$ from $T$ to $S$ with and without winding, the amplitude $\langle\Omega_S,\cdot\,|D_n(q)|\Omega_T\rangle$ was constant to $10^{-10}$ for $n=32$ to $256$. Without the determinant its phase drifted linearly in $n$. The odd-sublattice prescription converged to the same values without winding and to their negatives with winding one, which is the character noted above. The committed `tests.test_flux_gauges` pass.

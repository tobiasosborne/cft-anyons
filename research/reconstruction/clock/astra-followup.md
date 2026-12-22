# Independent check of the obstruction arguments and a second pass on the interaction

**PR122 · Proposal · 22 December 2026.** Historical independent checks by GPT-6.3 Astra and proposed new arguments. [§10](#10-the-remaining-selection-conjecture-and-the-exact-missing-step) supersedes the earlier selections and states the open finite-list test. See [PR123](astra-opus-check.md) for the comparison with the Opus proposal. The signed findings apply to the pinned submission. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Submission pins.** Repository `ec61d4bb6b8ecfb5d64f2be3de688800abb9de18`. Source N is [neon.md](neon.md), SHA-256 `1eaab832c72ab039f2848136368ef49d618192fd6f96ba4742348ccecc69a8db`. Source A is [astra.md](astra.md), SHA-256 `4c151554790fe5e73e7685ce040070aac97fff080104c1c54b80e01810d5fbff`. All N and A line numbers refer to the submissions and are preserved here. The reviews below are independent of N’s author. New results in this follow-up require their own independent review.

## 1. Signed assessment of N §2

**Theorem 1(a), N 101–114, 131–172.** Accepted on the stated hypothesis $n\Phi_n\to0$, including along any offending subsequence. The claim that *any* collection of transition squares is frustration-free in the introductory sentence at N 101 is false. Existence of a simultaneous solution of the rows, with all additional terms accounted for, is essential. Positive summands alone do not ensure it. The L92 program in particular need not have this property. This limitation does not affect the theorem as formulated at N 114.

**Checked proof.** N step 1 uses Cauchy–Schwarz on the direct sum of the positive word square roots. The second input can be the vacuum even though the first tests the joint space. All alias modes are covered by (1.4) for the *shifted* density. N step 2 / ⟨2⟩1 uses PR3 M2, PR2 V4 and V5 step 2 with exactly the hypotheses there. The nonzero excitation follows because a tensor-generating set of the nontrivial centre must contain a nonunit and Test 1 retains that label. N step 2 / ⟨2⟩2 bounds each positive heat on the vacuum by a summable series tending to zero. At its QED the affiliation identity of PR4 Q1 (2), for real tests supported in proper arcs, applies. To avoid any degeneracy ambiguity at N 168, use the extracted ordered basis vectors first, then extend by linearity in each finite-multiplicity space. One should not require an arbitrary linear combination within a limiting multiple eigenspace to be the limit of exact single eigenvectors. The vanishing on each arc and the real partition of unity then contradict the existence of the excitation. Equivalently, N 162–166 give (II), (III) for the shifted density, and PR1 §§2–3 force a positive second-harmonic heat norm. Test 1 and (I) depend only on the sum.

**Theorem 1(b), N 115–119, 174–188.** Accepted with (1.1) interpreted on the stated extraction. In N step 3 the same ordered-basis convention is needed at N 180. For each fixed $m$ the scalar shift cancels eventually. The normalised modes use $\lambda=1/v$. PR4 Q4 gives the norm on the energy-$m$ eigenspace equal in square to $c_\sigma(m^3-m)/12$. Bessel on the matching ordered vectors and (1.5) give (1.1) after multiplying by $v^2$. The positive charge is fixed on the common extraction before sending $m\to\infty$. No uniformity of finite-size matrix entries in growing $m$ is used. In particular this argument does not bound the **rate** of divergence.

**Theorem 1(c), N 120–123, 190–205.** Accepted. Averaging the length-$L$ open words over the ring counts $L-k+1$ occurrences of each term. The order bound on their translates does not require the representation of the local word to be faithful. The fixed-$L$ limit gives a true zero of the finite-dimensional open word. Completing one simple channel by a dual in $b$ sites and normalising by $\sqrt{d_c}$ leaves exactly $b+k-1$ untested terms. For $b+k\le n\le2k$ the transported individual terms remain well defined directly by A1, although A2's conventional range restriction is strict. The bound on a wrapped term here is only unitary invariance of its norm. The exhaustion of the support by powers follows as at A §5.1 step 1 / ⟨2⟩1, also if the definition of generation permits duals.

**Theorem 1(d), N 124–127, 207–209.** Accepted for the numerical bulk estimate stated there, and for PR10 (R) on its actual even-cell lengths. There is a scope condition. PR10 T-B (3) is for sufficiently large **even numbers of whole cells**, with its common subtraction. It must not be used directly on auxiliary odd-cell lengths. A reblocking or additive scalar must be converted consistently to the units of $\Phi_n$. For a schedule of all sufficiently large multiples of a fixed integer the even subsequence suffices to contradict a vanishing bulk coefficient. The following added detail gives the same full-sequence conclusion when the PR10 representation is available on an unbounded auxiliary sequence with the numerical bound, and passing is required on a common unbounded subsequence.

**Inputs.** Fixed PR1 site $Y$ containing the unit and generating, fixed density $h$ of range $k$, and the unit minima $e_n$ of its translates. Assume $|e_n-n f|\le K/n$ on the unbounded auxiliary sequence in literal-site units. Suppose full PR1 on an unbounded intersection.

**Output R1.** One has $\lim_{n\to\infty}\Phi_n(h)/n=f-\lambda_{\min}(h)>0$ on all lengths.

**⟨1⟩1.** For large $m,l$ one has $|e_{m+l}-e_m-e_l|\le C$, where $C$ depends only on the fixed data.

**Proof.** For the upper bound use the tensor product of the two unit minima and change the crossing terms at the cuts. For the lower bound remove a fixed cap of $b$ sites from each of the two consecutive blocks, $Y^b$ containing every simple. Each remaining open sum is bounded below by the corresponding unit minimum minus $(b+k)\|h\|$. Indeed every ordinary simple-output block of the open sum embeds into the unit ring by inserting its dual in the cap as in N step 4, with untouched internal action. Thus this is a lower bound in the full ordinary word algebra and remains one after padding. The omitted terms have total norm at most $2(b+k)\|h\|$.

**⟨1⟩2.** The limit of $e_n/n$ exists and equals $f$.

**Proof.** Fix a large block length $m$. Tile any sufficiently large $n$ by $r$ blocks of length $m$ and a remainder in $[m,2m)$. Step 1 and $|e_j|\le j\|h\|$ show $\limsup_{n\to\infty}|e_n/n-e_m/m|\le C/m$. Now send $m$ to infinity on the auxiliary sequence.

**⟨1⟩QED.** The difference $f-\lambda_{\min}(h)$ is nonnegative by positivity. If zero, $n\Phi_n$ is bounded on the intersection, contrary to Theorem 1(b). Use step 2 for the limit.

**Theorem 2, N 215–270.** Accepted, including the constants and the endpoint exclusions. In step 1 conservation is needed on each actual word. Step 2 uses the first-to-last bend and $e^{2\pi i m}=1$, giving the phase $e^{\pm 2\pi i M_0/n}$ relative to the ground. Both signs are orthogonal to the ground even when their momenta coincide with each other. In step 3 subtraction of $k(k-1)/4$ centres the generator of the twist in operator norm. The double commutator bound on the sum of the two conjugations is $k^2(k-1)^2\|h\|/2$ before integration, as written. Compressing by $Q_\ell$ is justified by conservation. The QED uses the factor $1/2$ and $\sum Q_\ell\le k M$, giving the displayed $\pi^2 k^3(k-1)^2/2$. Replacing $m$ by $1-m$ proves the other side. The statement at N 217 about single-head applications requires an actual translation-invariant common density, a locally conserved on-site count and a simple ground with nonsaturated count. A fixed distinguished mark or a process creating a head from an idle word does not automatically meet these hypotheses.

**Theorem 3(a), N 294.** The open sorting and **compressed return** are accepted within L92.1 and L90.1. The scalar is $J_p^* V_p I_p$. A single traversal without final projection need not refactor into the original vector and the recombined probe. L90 §2 uses extra operations for a deterministic output. Neither L92 nor L90 by itself gauges away arbitrary branching collisions.

**Theorem 3(b), N 295–299, 310–334.** Accepted with a trivial zero-count boundary convention. W11 item 2 only supplies a twisted wedge block at positive occupation. At $L_n=0$ in N 326 the unique vacuum-count vector has energy zero. Use the same scalar formula $f(0)=0$ and omit $\lambda,\gamma$. At every positive even count the centred wedge and the cosine sum give the stated upper bound. The truly negative orbital set in each twist is consecutive of cardinality differing from $n k_F/\pi$ by at most one, including an endpoint tie. The derivative estimate on the interval out to two grid steps uses $x/\sin x-1\le x^2/3$ for $0\le x\le\pi/4$, obtained from $\sin x\ge x(1-x^2/6)$. Thus $\pi^2/2+18\pi<81$ suffices. The exact improvement at $\mu=0$, $4\mid n$ uses W30 Lemma 1. The counting argument in step 1 uses self-duality of the whole object and Cauchy–Schwarz. If self-duality is dropped, A §5.2 instead gives a comparable exponential count on present unit powers, with a different prefactor.

**Theorem 3(c), N 300–306, 336–380.** Accepted for the energy and confinement inequalities. The final inference to Test 1 as a *generator* test at N 306 requires repair. A nontrivial topological spin does not by itself identify a member of every possible tensor-generating set. The repair in §2 below proves a stronger failure, an exact nonunit ground for every such Q-system.

* In N step 3 the Frobenius identity gives the three-leg product as a Hermitian square. Thus the projections commute, including the wrap by shifting through three distinct legs. At $p=3,4$ the required covariance and disjointness follow by A1 directly, since unwrapped products are ordinary postcomposition. The induction for the open product uses associativity, Frobenius and $mm^*=d_Q1$ with precisely $p-1$ scale factors.
* In step 4, moving the split tensor at the right boundary of the bend uses W11 §3 step 1 with the non-endomorphism giving the iterated comultiplication. The compression is independent of $p$. Iteration at N 366 requires that each successive image remains in the joint kernel. This is true since the cyclic bend permutes the projections in the sum, with the scalar full turn cancelling in conjugation. The consecutive lengths force $T_zg=g$ and $\theta_z=1$ on a nonzero isometric part. A proof with the orthogonal complement included is below.
* In step 5 the inverse monodromy is in the correct order. The first inverse crossing sends $pz$ to $zp$, so the second inverse crossing sends $zp$ to $pz$. Naturality of the recut on central maps between two central objects follows by substituting the crossing intertwiner equation in A1 §1. If all twists were one, the full monodromy would be identity and the rank-one row formula would contradict L90.1 unitarity.
* N 378–380 use W30 with a single length-two projector and $(p_0,a)=(3,1)$. The proof of W30 §§3–4 uses scalar full turns only in conjugations and rotation invariance, as recorded by L5 §3 step 5 and W74.3 step 1. Its constants depend on the rank-window data and gap $a$, not the coefficient space. Thus the lower bound with $c\min(1,\mu)$ is uniform in the indicated inputs, with the new threshold at least eight. The word projections commute with each other. The full hopping need not commute with the physical adjacency-weighted penalty.

**Signed review boundary.** I accept the foregoing exact statements and limitations at the stated N pin. The new arguments R1 and R2 are proposed additions, not endorsements already supplied by a different reviewer.



## 2. Q-system repair. The exact weighted size of the zero space

**Inputs.** Take precisely the standard symmetric special unitary Q-system $(Q,m,\iota)$ and vacancy-hopping rule of N 280–291. Write $d=d_Q$, $r=m^*\iota$, $P=m^*m/d$, $V_z=\operatorname{Hom}(Fz,Q)$ with the A1 trace metric. For a simple $z$ define
$$
      T_z g=d^{-1} m L_Q(m^*g),\qquad g\in V_z .
$$
Use A1 §§1–2 and W11 §§1–3, A52.1 step 2 / ⟨2⟩1 for the tube reading, and A60.1 step 2 for the dimension-weighted trace of a closed tube. A52 and A60 are used only for arbitrary finite diagrams, with no cup-chain asymptotic inputs.

**Output R2.** Each $T_z$ is an orthogonal projection. For $r_z=\operatorname{rank}T_z$ one has
$$
      \sum_{z\in\operatorname{Irr} Z(\mathcal C)} d_z r_z
                    =\mathcal D\,r_1,\qquad r_1\ge1.                  \tag{R2.1}
$$
In particular there exists a nonunit $z$ with $r_z>0$ for every nontrivial category. For every $n\ge6$ and every $\mu>0$, the model has an exact ground at the common unit subtraction in each sector with $r_z>0$, with at least that multiplicity. On $4\mid n$ the ground energy is the one in N 301. Thus the joint gap fails even when the surviving labels would suffice as generators. This is independent of whether the prescribed site generates.

**⟨1⟩1.** Each $T_z$ is a projection onto the common isometric subspace identified in N step 4.

> **⟨2⟩1.** For $p\ge3$ write $J_p g=\Delta^{(p)}g$, $A_p=J_p J_p^*=P_1\cdots P_{p-1}$, and $B_p=P_1\cdots P_p$ on $\operatorname{Hom}(Fz,Q^p)$. Then
> $$
>        J_p^* L_Q J_p=T_z,\qquad
>        T_z^*T_z=J_p^* B_p J_p.
> $$
>
> **Proof.** The first equality is the verified N 354–358. The second follows by inserting $A_p$ into $J_p^* L_Q^* A_p L_Q J_p$. Conjugation of the product gives $P_2\cdots P_p$, and $P_1$ acts as identity on $J_p$. Use the commuting projections of N step 3. Since $B_p\le A_p$, the last compression is an orthogonal projection.
>
> **⟨2⟩2.** On $E_z=\operatorname{ran}(T_z^*T_z)$ the operator $T_z$ acts as identity.
>
> **Proof.** The first substep gives $J_p E_z=\operatorname{ran}B_p$. This space is invariant under $L_Q$ by cyclic permutation of the commuting factors. Thus $L_QJ_p g=J_p T_zg$ there, including its iterates. By A1 items 3–4, $T_z^p g=\omega_z^{-1}g$ for $p=3,4$ on the same $E_z$. Comparing the two identities gives $T_zg=g$. Nonzero $E_z$ also forces $\omega_z=1$.
>
> **⟨2⟩QED.** The operator vanishes on the kernel of $T_z^*T_z$, and is identity on the range by ⟨2⟩2.

**⟨1⟩2.** The tube with time cut $Q$, side return $Q$ and coupon $P:QQ\to QQ$ has time action $T_z$.

> **⟨2⟩1.** The cup identities imply
> $$
>  (r^*\otimes1_Q)(1_Q\otimes m^*)=m,\qquad
>  T_zg=d^{-1}m(m\otimes1_Q)(1_Q\otimes g\otimes1_Q)
>                      (e_Q^z\otimes1_Q)(1_{Fz}\otimes r).
> $$
>
> **Proof.** For the first equation use $r^*=\iota^*m$ and $(m\otimes1)(1\otimes m^*)=m^*m$, then the adjoint unit law. Substitute into the defining A1 bend in $T_z$.
>
> **⟨2⟩2.** Equivalently
> $$
>       T_zg=\operatorname{ptr}^{L}_Q
>                    \big(P(g\otimes1_Q)(e_Q^z)^*\big).
> $$
>
> **Proof.** Replace $(e_Q^z\otimes1_Q)(1_{Fz}\otimes r)$ by $(1_Q\otimes (e_Q^z)^*)(r\otimes1_{Fz})$ by naturality at the cup. Now $(r^*\otimes1)(1\otimes P)=m(1\otimes m)/d=m(m\otimes1)/d$ by ⟨2⟩1 and associativity. This is exactly the partial trace expression using the chosen standard dual.
>
> **⟨2⟩QED.** Apply A52.1 step 2 / ⟨2⟩1. The trace of its action is the ordinary matrix trace on $V_z$, hence $r_z$ by step 1.

**⟨1⟩3.** If $\mathcal B$ is an orthonormal isometry basis of $\operatorname{Hom}(1,Q)$ then
$$
        \sum_z d_z r_z =
        \mathcal D\sum_{v\in\mathcal B}
            \operatorname{Tr}_Q\big((v^*\otimes1_Q)P(1_Q\otimes v)\big).
$$

**Proof.** Resolve both cut objects into simple isometric summands in the torus of step 2, using A52.1 step 3 / ⟨2⟩1. By A60.1 step 2 all nonunit side labels contribute zero to the weighted sum. For the unit-side labels $v$ the compressed time coupon is $(v^*\otimes1_Q)P(1_Q\otimes v)$. The remaining sum over simple time labels recombines by cyclicity to its categorical trace. The prefactor is exactly $\mathcal D$.

**⟨1⟩4.** Each summand on the right, before the factor $\mathcal D$, equals $\langle v,T_1v\rangle$.

**Proof.** Define $L_v=m(v\otimes1)$ and $R_v=m(1\otimes v)$. The coupon in step 3 is $L_v^* R_v/d$. By Frobenius and the unit law, $(L_v\otimes1)r=m^*v$. By step 2 / ⟨2⟩1, $T_1 v=m(R_v\otimes1)r/d$. Thus
$$
  \langle v,T_1v\rangle
   = d^{-1}r^*(L_v^*R_v\otimes1)r
   = d^{-1}\operatorname{Tr}_Q(L_v^* R_v)
$$
by the standard symmetric trace assumption in N 287.

**⟨1⟩5.** Equation (R2.1) holds, and some nonunit $r_z$ is positive.

**Proof.** Sum step 4 in step 3, then use step 1. The same formula for $T_1$ at $v=\iota$ yields $T_1\iota=\iota$ since $R_\iota=1$, $mr=d\iota$. The nonunit contribution is therefore $(\mathcal D-1)r_1>0$.

**⟨1⟩6.** For each occupation $p\ge3$ the common lower orbital energy at count $p$ is attained with at least multiplicity $r_z$ in every sector with $r_z>0$, and the penalty vanishes there.

**Proof.** By step 1 each $J_p g$ with $g\in E_z$ is fixed by the right bend and killed by each word cost. Position transport preserves the collection, including across the seam by W11 item 1. Thus every occupied adjacent penalty kills every positional vector tensored with $J_p g$. The twist of W11 item 2 is $\gamma=(-1)^{p-1}$. On an arbitrary twisted grid the largest sum of $p$ cosines is obtained by a consecutive run nearest zero and is at most $\sin(\pi p/n)/\sin(\pi/n)$ by the geometric series, including $p=0,n$. For the given twist the centred run with indices $-(p-1)/2,\ldots,(p-1)/2$ attains this bound. Apply W11 item 3.

**⟨1⟩QED.** The global lower bound $-2\sin(\pi\lfloor n/2\rfloor/n)/\sin(\pi/n)$ holds across all counts by the cosine bound and positivity. Count $\lfloor n/2\rfloor\ge3$ attains it in every sector of step 5 by step 6. This proves the claimed exact degeneracy for all lengths in scope. For $4\mid n$ it agrees with N 301, and the confinement of the complementary sectors on the W30 schedule is as in the review above.


## 3. What the smaller site and the reflected variation do supply

**Scope of this check.** I examined N §§3–5 specifically to decide what extends to the spectral problem. This is not a complete line-by-line sign-off on those sections. The following repairs affect their use.

* N 405 should distinguish the two Frobenius–Schur signs of the Ising input. In the negative-sign presentation the stated rule doubles the pseudoreal simple.
* At N 540–555 the listed vectors do not form a basis of the entire unit block if a pseudoreal simple is present. For each such simple $a$ the additional unit channels in $a_+a_+$ and $a_-a_-$ are missing. Thus the literal assertion of positivity on the whole block is false. Use the smaller plane of **marked dual** channels, as shown below. This corrects the proof of the projection test, leaving the simplicity argument intact.
* N 607 and 635 need only positivity of the eigenmatrix up to phase in each cut for the expectation formulas. If the same phase is desired at every cut, fix the all-vacancy overlap positive. It is nonzero and positive in every positive-matrix presentation because that pin is a nonzero positive projection after vectorisation. The unit recut keeps the pin fixed.
* N 631–668 uses a sound variance mechanism for the even-link perturbation. Distinct even links are equidistant from the indicated pair of cuts, lie in opposite halves, and are related by transpose. The covariance of the centred mirror insertions is nonnegative by the displayed trace square. The same-site variance estimate follows from the two extremal projections using (5.2), and the factor $10$ in the first moment follows by counting the two overlaps of each odd link. The isolated-top formula and Cauchy–Schwarz then bound the curvature on the alternating variation. It is a lower bound on a sum weighted by **inverse energy**, not a lower gap. Neither this calculation nor the convexity statement selects the uniform sign at the two-parameter endpoints. The constants written using the unspecified short-word bound are positive but not supplied as computed numbers.
* In N 759 one needs $-\tfrac12\omega([A_0,[L^{\rm cl},A_0]])$ with the usual commutator $[X,Y]=XY-YX$. The norm upper bound is unaffected. The Fourier orientations in N 768 can be interchanged depending on the sign convention for the shift, which disappears under the indicated symmetrisation. N 700 should refer to a bounded **scaled** mean or an $O(1/M)$ **microscopic** mean. The remark N 712 requires its own parity and support details and is not included in this check.
* At N 784 only the original, uncentred $S(A),S(B)$ were asserted strictly positive. The centred internal turn kills $r$ by design. N 797 goes beyond PR66, which is a conditional two-size certificate, not a generic mass result. N 800 also goes beyond the class of PR99. None of these remarks proves that the tiny coefficients in either proposed rule generate a massive phase.

**Inputs for the pseudoreal correction.** Use N 399–455, in particular the marked projections $P_\sigma$ and the symmetric signed cup, and use the transpose convention of PR20.1 step 4 and turn of A24 §1.

**Output R3.** Replace the basis assertion of N 540 by strict entrywise positivity on the marked dual subspace. The complementary unit subspace is zero for $T$ and for $T^\circ+\eta 1/D$. The turned top projections still have full rank.

**⟨1⟩1.** The extra directions in the full unit block are precisely the two same-copy unit channels per pseudoreal simple.

**Proof.** By rigidity $\dim\operatorname{Hom}(1,bc)=1$ when $c$ is isomorphic to $\bar b$ and zero otherwise. The two isomorphic labelled copies in N 399 are paired oppositely by the cup, leaving the two displayed directions unused.

**⟨1⟩2.** $W_{\rm br}^{(2)}$ preserves each ordered pair of marked summands.

**Proof.** Each term is an ordinary isotypic projection on $B_{\mathcal C}^2$. It commutes with the marked pair projections there. Repetition of the same isotypic projection on a doubled label does not change this property.

**⟨1⟩3.** The inverse turn of $W_{\rm br}^{(2)}$ is supported on the marked dual pairs, on input and output alike.

**Proof.** In N 414 let the middle operator take marks $(a,b)$ to $(a,b)$. Its appended cup supplies $b,\bar b$ and its first leg caps with the preceding $\bar a$. Thus input and output are $(\bar a,a)$ and $(b,\bar b)$ respectively. Apply step 2.

**⟨1⟩QED.** The zeroth-order and $rr^*$ terms have precisely the claimed unit support. The odd-occupation perturbation is zero on the whole unit space since $B_{\mathcal C}$ contains no unit. The nonconstant centring correction affects only $i$. Use step 3 and the trace entries of N 545–549 for strict positivity on the indicated subspace. The added zero eigenvectors leave the leading eigenvalue unchanged. The two endpoints of the Perron vector are nonzero on every marked dual pair, so the two positive diagonal factors in N 553–555 remain invertible on the *whole site*. This suffices for PR103 (1).

**What transfers to A.** The reasoning of N 631–660 gives positive curvature for any one-parity Hermitian, transpose-invariant local variation with two distinct spectral values in the reflected neighbourhood of A §§8–9. Use A's strict margins for the alternating halves as at N 607 and independently the two endpoint spectral projections in place of the parity pair. This comparison controls neither charge-zero eigenmatrices nor the level count. The moment estimate at N 774 gives an **upper** bound on the half-ring excess if the joint gap is assumed. The same sign and direction occur in A §7.1. As a result no combination of the two bounds reverses the inequality in A (36).

## 4. Test of the independently proposed dressed spectator

**Additional pin.** NF denotes only §3, lines 193–303, of `neon-followup.md`, SHA-256 `c7ab7d0071e1a5dd6e50c09f16b3330ee7c36bcd1bce0d9b9cf13ae7b18b9e0a`. The authorization for this check was specific to that section.

**Verdict.** NF does give a counterexample to the sufficiency of the uncharged stress–branch test A (11) together with the extensive subtraction in NF (F.1). Its stated density **fails** the first-harmonic condition in (V). There is a simple density correction preserving the Hamiltonian, the overlap, and the confinement. Neither construction is an example of a model satisfying full PR1.

* NF 199 requires a nonzero trivalent fusion of occupied nonunit labels, so its written version excludes the two rank-two pointed inputs. Moreover a trivalent vertex in that list need not have several simple outputs. For a nonpointed category one can pick two children $b,\bar b$ with $b$ noninvertible and a nonunit output of their product. This makes the selected vertex genuinely branching. The test in A (11) with the operator of NF 218 then probes that particular vertex.
* NF 209–265 checks out for a cell-local unitary conjugation. The coefficient from the two rotations of $e_+$ is $c_0(c_1+c_2)\theta+O(\theta^3)$ as stated. Take the option of using the full $Q_{\rm br}$ at NF 215 when describing subtraction of the full bare term. Even then adding $\kappa Q$ is a specified perturbation. It need not delete **all** entries in the dressed sum with those marks, because the conjugated terms also contribute.
* NF 299–301 correctly gives confinement for $\operatorname{Hom}(Fz,1)=0$ and failure of (O) on four nonempty, cell-aligned arcs in the scope of PR51.1. In fact every $z$ with $\operatorname{Hom}(Fz,1)\ne0$ has that many exact copies of the unit ground, so the joint gap also fails. The nonunit copies exist by L3 §2, for example by applying the closed-path decomposition at the empty word or by decomposing an arbitrary nonconstant height multiplier on the all-unit state. Thus categorical information still occurs in multiplicities and in the two-window order. The phrase “complete absence” is excessive if understood literally.
* The extra suggestion at NF 240 is unproved. Adding vacuum-to-cup entries does not implement both complete associator trees for every choice of simple output and all multiplicity indices, as required by A (10). A three-site cell with no such programmed matrix elements has no automatic version of that identity. Likewise the projection to the gapped ground supports one linear combination of unit channels, not a representation of all those transitions.

### 4.1 The density error and its repair

**Inputs.** Use NF 199–218 with $D=N(\widetilde H-e)$, and its definitions of the qubit density and the measured $O_{\rm cr}$. Optionally replace the **energy density only**, before dressing, by
$$
 h'_{\mathrm{cr},a}=-\tfrac12 X_{2a}-Z_{2a}Z_{2a+1}-X_{2a+1}
                   -Z_{2a+1}Z_{2a+2}-\tfrac12 X_{2a+2}.
$$
The sum is unchanged. The Pauli and parity dictionary is F6.1 and F7.1, with the on-site Hadamard as in PR65.2. The static test uses the formulas of PR68 §2 as scalar unit measurements. No use of the equivalence theorem outside its finite reflection hypotheses is intended.

**Output R4.** For the original density, the first static entry $F_N=M_{3,1,N}$ has positive lower limit. For the corrected density, the unit-ring (V) passes at speed $2\pi$, and the unit wave has nonzero second harmonic. Both choices satisfy (F.2). Conjugation by the cell unitary and the gapped factor leave the unit energy responses unchanged.

**⟨1⟩1.** Put $\delta=\pi/(2N)$, $\zeta=e^{-im\delta}$ and $z_j=(-i)^j\zeta$ for $j=0,1,2,3$. On the even-parity ground, the coefficients of $M_{m+jN}$ in the three Fourier modes in order (original energy, corrected energy, measured spin observable) are
$$
 q(z_j)=\tfrac14(1+z_j+z_j^2+z_j^3),\quad
 q'(z_j)=\tfrac12(1+z_j)q(z_j),\quad
 o(z_j)=\tfrac14(1+z_j).
$$
Here $q'$ names the corrected polynomial, not a derivative. For $m$ fixed and $N>|m|$, a contributing unordered pair $k\ne k'$ in the antiperiodic Majorana grid $(0,\pi)$ satisfies $k+k'=(m+jN)\delta\bmod 2\pi$. Its coefficient has modulus $2N|e^{-ik'}-e^{-ik}|$ and its energy is $4N(\sin k+\sin k')$.

**Proof.** Use the exact Fourier sum over the four positions in each cell as in NF 276–282, now with the two half endpoint weights and the three full interior terms for $q'$. In the inverse Fourier series for $\gamma_r$ each creation coefficient is $\sqrt{2/(4N)}e^{-ikr}$ in the convention of NF 274. The ordered pair sum for $-iN\sum_r e^{i(m+jN)\delta r}\gamma_r\gamma_{r+1}$ gives the stated amplitude upon antisymmetrisation. Distinct unordered pairs are orthogonal after heat or inverse powers. The energy follows from the NS dispersion of F6.1/F7.1.

**⟨1⟩2.** For $m=1$ the original $j=2$ contribution has a pair with limiting squared amplitude $\pi^2$ and limiting energy $4\pi$.

**Proof.** Take $k=3\pi/(4N)$, $k'=\pi-\pi/(4N)$. These have the required sum. The raw amplitude divided by $N$ tends to four, and $N|q(-\zeta)|\to\pi/4$. Thus $F_N$ has lower limit at least $\pi^2/(2(4\pi)^3)$ using this sign alone, and the first-harmonic positive heat output cannot vanish.

**⟨1⟩3.** For the corrected energy, at fixed positive $m$, the $j=0$ output has limiting squared norm
$$
                b_m=\pi^2(m^3-m)/6
$$
at energy $2\pi m$. The $j=2$ entire output tends to zero in norm. The $j=1,3$ outputs vanish after each fixed positive heat.

**Proof.** Write $k=r\delta$ with $r$ a positive half-integer. In the first group $0<r<m/2$, and the squared amplitude tends to $\pi^2(m-2r)^2$. Summing the arithmetic progression of squares gives $b_m$. At $j=2$ the corrected polynomial has a double zero at $-1$, so at most $2N$ pairs of individual amplitudes $O_m(N^{-1})$ remain. At $j=1,3$ the sum of the two sines is bounded below by $1/2$ eventually and the raw amplitudes are bounded by $4N$. Negative $m$ follows either by reality of the spin basis or by reflection of the grid.

**⟨1⟩4.** At the corrected density the escaped contribution to the first inverse moment is $C m^2+o(1)$ for a common finite constant $C$, and the higher inverse moments have none.

**Proof.** In each of $j=1,3$, $N^2|q'(z_j)|^2$ tends to a fixed multiple of $m^2$ by the simple zero at the respective fourth root of unity. By step 1 the remaining factor in the first moment is
$$
       \frac1N\sum_{k<k'}
          \frac{|e^{-ik'}-e^{-ik}|^2}{\sin k+\sin k'} ,
$$
a convergent grid sum with $k+k'=j\pi/2+m\delta$, whose limiting integral is independent of fixed $m$ by the lower bound on the denominator. The sum is over pairs in the indicated grid. For higher inverse powers there are additional factors $O(N^{-1})$. At $j=2$ use step 3 and the positive lower bound on energies of any nonempty pair, from the antiperiodic grid.

**⟨1⟩5.** The corrected (V) holds.

**Proof.** Steps 3–4 give $K_{m,N}\to \pi(m^2-1)/12+C m^2$ for $m=2,3$. Therefore $A_N\to2\pi/3$. They also give $F_N\to0$, $J_N\to1/(54\pi)$ and $Q_N\to1/(1944\pi^3)$. The limiting $A Q$ equals $J^2$, so the mixed-size comparison holds and $\sqrt{J/Q}/3=2\pi$.

**⟨1⟩6.** The measured $O_{\rm cr}$ has bounded heat norm at $m=\pm2$ for every fixed positive heat, and the spin cross response at time $a$ from NF (F.5) has lower limit at least $\pi^2 e^{-8\pi a}/2$ for either density.

**Proof.** At $j=0$ use step 3 with $o(1)=1/2$. At $j=1,3$ positive heat kills all terms. At $j=2$, $o(-\zeta)=O(1/N)$ and the raw pair amplitude is at most $4N$. The heat sum is bounded by geometric series at both grid ends using $\sin k\ge (2/\pi)\min(k,\pi-k)$ on $(0,\pi)$ and $D(k,k')\ge4N\sin k$. At the corrected density this part of the cross response tends to zero by step 3. At the original density it has nonnegative real part, since $q(-\zeta)=(1+\zeta^2)o(-\zeta)$.

**⟨1⟩QED.** NF step 4 at lines 291–293 is an exact product decomposition, with the error bound $N^2\|Q_{\rm br}\|e^{-a\Delta N/4}$ for the damped measured vector. The gapped energy insertion on its own vacuum is constant and thus disappears at fixed nonzero harmonic. These statements also hold for the corrected density. The coefficient $\alpha(\theta)$ is nonzero by NF step 2. This transfers steps 2, 5 and 6 to the dressed system. The unit purity at one sufficiently large $b$ follows from the free gap and the two free excitation products in F6.1/F7.1, whose tails are uniformly geometric by the same sine estimate. The gapped factor contributes $1+o(1)$ by NF 295. PR65.2 gives (S) on the spin factor, and exponentially small thermal weight outside the gapped product state changes every restricted expectation by $o(1)$. The sitewise unitary preserves all restricted operator balls. I do not invoke PR68.1 to infer (H) for a model lacking a verified (R) presentation.


## 5. A universal charged response with positive heat on both sides

There is a useful exact charged version of the first-harmonic diagnostic. It uses no microscopic ansatz for a charged endpoint. It distinguishes a sector-sensitive stress signal from stress confined to a critical factor carrying no categorical charges. The proved identity is for the total stress. Replacing an insertion by the genuine branch is an additional test.

**Inputs.** Let *any* interaction satisfy all of PR1 §2 on its full schedule, with physical speed $v>0$ and joint scaled gap $g>0$. Use $D_{z,n}$ and $E_{m,z,n}$ in the **unrescaled** PR1 units, and write
$$
 Z_{z,n}(b)=\operatorname{Tr}_{K_{z,n}}e^{-bD_{z,n}},\qquad
 \langle D\rangle_{z,b,n}
       =Z_{z,n}(b)^{-1}\operatorname{Tr}_{K_{z,n}}D_{z,n}e^{-bD_{z,n}} .
$$
For a second collection $B_{m,z,n}$ with $B_{m,z,n}^*=B_{-m,z,n}$ use the real correlation
$$
 C_{z,n}(t;E,B)=
 \frac{\sum_{m=\pm1}\operatorname{Re}\operatorname{Tr}_{K_{z,n}}
       \big(e^{-tD_{z,n}} E_{-m,z,n} e^{-tD_{z,n}} B_{m,z,n}\big)}
      {Z_{z,n}(2t)} .
$$

**Output R5.** At every fixed $t>0$,
$$
  C_{z,n}(t;E,E)-
       \frac{2v}{\sinh(tv)}\langle D\rangle_{z,2t,n}
                       \ \longrightarrow\ 0                         \tag{R5.1}
$$
jointly in the finite label set. At every sufficiently large fixed $t$ one has
$$
 \liminf_n\ \min_{z\ne1}
     \big(C_{z,n}(t;E,E)-C_{1,n}(t;E,E)\big)
             \ \ge\ \frac{v g}{\sinh(tv)}>0.                        \tag{R5.2}
$$
In particular this involves the *first* harmonic, whose vacuum vector alone vanishes under the wave test.

**⟨1⟩1.** On any PR1 extraction, the heat traces, the energy means and the two-insertion numerators with $B=E$ converge to the corresponding physical traces with $D=vH$ and $E_m=v(L_m^++L_{-m}^-)$ for $m=\pm1$.

> **⟨2⟩1.** The denominators are bounded away from zero at each fixed $t$, and the energy means converge.
>
> **Proof.** PR59.3, or PR2 V5 under the generating upper bound, gives uniform upper bounds on all puncture bottoms. PR1 §2 gives ordered convergence and trace-norm heat convergence. Use the fixed-time trace bound at a shorter time to estimate the tail weighted by $D$.
>
> **⟨2⟩2.** The numerator has a uniform summable tail outside finite energy windows.
>
> **Proof.** In an energy eigenbasis each summand is an absolute square with weight $e^{-t(E_i+E_j)}$. By (II) it is bounded by $C(2+E_i+E_j)^4 e^{-t(E_i+E_j)}$. Restricting to $\max(E_i,E_j)>R$ and using the product of two heat traces at $t/2$ bounds the tail by a constant times $\sup_{x>R}(2+x)^4 e^{-tx/2}$. The limit entries obey the same bound.
>
> **⟨2⟩QED.** The remaining finite comparisons use PR4 Q1 and Q4, preserving each sector since all energy matrices and spectral projections are block diagonal. Use cutoffs off the discrete limit spectrum and then send the cutoff to infinity.

**⟨1⟩2.** In a fixed limiting sector and sign let $A=L_1^\sigma$, $A^*=L_{-1}^\sigma$ on the finite-energy core, and $b=tv$. Define $T(X)=\operatorname{Tr}(e^{-2bH}X)/\operatorname{Tr}e^{-2bH}$ by diagonal matrix entries on that core. Then
$$
              T(AA^*)=e^{2b}T(A^*A),\qquad
              T(AA^*)-T(A^*A)=2T(L_0^\sigma).
$$

**Proof.** Sum over pairs of eigenvectors with energy difference one, using $[H,A]=-A$ from PR4 Q4. Reversing the pair gives the exponential factor. The bracket at $1,-1$ is $2L_0^\sigma$ with no central term. All sums are absolutely convergent by step 1 and the fixed transfer. This argument requires no trace cycling across an unbounded operator.

**⟨1⟩3.** Each of the two adjoint transfers for this sign contributes $T(L_0^\sigma)/\sinh b$ to the normalised sum before multiplication by $v^2$.

**Proof.** The two weights relative to $T$ are $e^bT(A^*A)$ and $e^{-b}T(AA^*)$. Substitute step 2. In each physical energy mode the contributions from the two rays have opposite transfers, hence no cross term in the trace square.

**⟨1⟩4.** Equation (R5.1) holds.

**Proof.** Sum step 3 over both signs and both transfers. Use $L_0^++L_0^-=H$ and $v^2T(H)=vT(D)$. This gives the identity on the common extraction. Every subsequence has such a further extraction, so the difference converges to zero on the full schedule.

**⟨1⟩QED.** The nonunit energy means are at least $g$. For $t\ge1$ the unit mean is bounded by a constant times $e^{-tg}$ by the uniform heat bound at $1/2$ and the vacuum contribution one in the denominator. Choose $t$ large enough to reduce that mean below $g/2$ and apply step 4.

**Extra proposed test for genuine branching.** Take $B$ to be the scaled genuine-branch harmonics, for instance from A §9 with a fixed global sign. Require for the chosen label or labels $\liminf_n Z_{z,n}(2t)>0$ as well as a nonzero limiting lower bound on
$$
                  |C_{z,n}(t;E,B)-C_{1,n}(t;E,B)| .                 \tag{R5.3}
$$
For a test strictly on physical outputs also require the uniformly vanishing tail of the two heat-sandwiched Hilbert–Schmidt products, for example by imposing the analogue of (II) on $B$ or a uniform bound for the corresponding squared heat matrix entries at a shorter positive time. This test is invariant under simultaneous basis changes of all the tested operators. It asks for a label-sensitive signal, not just a stress response at one neutral harmonic.

**Inputs for exclusion.** Consider any exact decomposition with $K_{z,n}=K_{\mathrm{s},n}\otimes K_{\mathrm{c},z,n}$, $D_z=D_{\mathrm{s}}\otimes1+1\otimes D_{\mathrm{c},z}$, $E_{m,z}=E_{m,\mathrm{s}}\otimes1+1\otimes E_{m,\mathrm{c},z}$, $B_{m,z}=B_{m,\mathrm{s}}\otimes1$. Assume the first-harmonic one-point functions vanish by translation covariance on the two factors. Alternatively consider NF §3 at its pinned parameters with the corrected density.

**Output R6.** The factorisation fails (R5.3) on every label. NF fails the required nonvanishing heat on the confined labels and has zero limiting difference on all remaining labels.

**⟨1⟩1.** In the exact decomposition the difference vanishes.

**Proof.** The $E_{\rm c}$ term factors into two first-harmonic one-point functions, hence is zero. The other term has a factor $\operatorname{Tr} e^{-2tD_{\mathrm{c},z}}$ which cancels, leaving a function of the common first factor alone.

**⟨1⟩2.** In NF the total heat outside the sector of gapped-cell ground states is exponentially small at every fixed positive physical time, even after any fixed polynomial in $N$.

**Proof.** After removing the product of cell unitaries, a letter of the gapped cell outside its unit ground has microscopic cost at least $\Delta/2$. The ordinary trace over the sector is bounded by $d_{Fz}$ times categorical trace, by resolving its ordinary output simples. Thus the complement trace is bounded by a fixed spin heat factor times $d_{Fz}((1+d_{Y_{\mathcal C}}^3 e^{-tN\Delta/2})^N-1)$. For the spin heat bound use the fixed-time products in step 6 and QED of R4. Harmonic operator norms here grow at most quadratically in $N$.

**⟨1⟩QED.** The gapped product space in sector $z$ is absent or consists of $\dim\operatorname{Hom}(Fz,1)$ copies of the spin factor. On it, after undressing, the measured harmonic is $\alpha(\theta)O_m^{\rm cr}$ times the multiplicity identity and the energy harmonic is the corrected spin mode. The scalar term disappears at nonzero harmonic. Step 2 suppresses all other terms in the two-heat trace by trace-norm and operator-norm inequalities. On present labels the multiplicity cancels from the normalised correlation. On absent labels the unnormalised heat already tends to zero.

**Scope.** The universal result is (R5.1)–(R5.2) with the total energy twice. No universal Ward identity for an arbitrarily chosen subinteraction $B$ has been assumed or proved. A nonzero value in (R5.3) alone would still require the other PR1 tests. In particular (11) in A remains a test against the restricted inert factorisation specified there, with no claim of sufficiency.


## 6. A proposed large-dimension obstruction to both branching rules

The previous tests do not address whether a nonunit charge can be carried through a whole cylinder of imaginary time. Here the absence of an ordinary unit in $Fz$ forces a component of occupied strands to connect both time boundaries. One can retain the *actual* semigroups in the spaces between a chosen collection of such components. The cost of the missing sites then competes against the number and norms of connected diagrams. This is a new proposed argument, independently reviewable from the preceding comparisons. In particular it uses no assumption of positive weights on branching histories.

### 6.1 Precise hypothesis and conclusion

**Inputs.** In a nontrivial unitary fusion category use A1–A2 conventions. Let $Y=O\oplus U$, where $O$ is a finite sum of copies of the unit and $U$ is symmetrically self-dual with symmetric standard cup $R$. Write $d=d_U\ge10^8$. Use the direct sum standard symmetric duality on $Y$. Let $T_0,T_1\in\operatorname{End}(Y^2)$ be fixed Hermitian heat bonds at the two link parities, including the uniform case. Require
$$
                T_i^\vee=T_i,\qquad S(T_i)\ge0\quad(i=0,1).
$$
For $n\in4\mathbb N$, $n\ge8$, write $L_{z,n}$ for the sum of the bonds on the literal sites in puncture $z$, with the usual A1 seam, and $\Lambda_{z,n}=\max\operatorname{spec} L_{z,n}$. Empty sectors can be omitted. Assume
$$
 f=\lim_{4\mid n,\ n\to\infty}\Lambda_{1,n}/n\ge1/2,\qquad
                   |\Lambda_{1,n}-nf|\le C/n .                      \tag{R7.1}
$$
A common scalar per link may be removed or added **before** checking these conditions, provided the resulting bond is used throughout the argument. All deficits are invariant under this change.

Allow the following five types of two-site matrix blocks in $T_i$. Every other block is assumed zero. For maps in the category put $\|X\|_2^2=\operatorname{Tr}(X^*X)$ with its categorical trace.

1. An arbitrary $OO\to OO$ term.
2. $OO\to UU$ of the form $R w_i^*$, $w_i:1\to OO$, and its adjoint, with $\|w_i\|\le a=1.001/\sqrt d$. The output cup here is **unnormalised**.
3. $OU\leftrightarrow UO$ hops. Resolve the incoming and outgoing $O$ by unit basis vectors. For either fixed direction of a hop let the sum of operator norms of the resulting $U\to U$ entries be at most $h=1.01/\sqrt d$.
4. Splittings $OU,UO\leftrightarrow UU$. Resolve each $O$ leg into unit basis vectors. The sum of categorical Hilbert–Schmidt norms of these $U\to UU$ and $UU\to U$ entries for both placements and both directions is at most $b=1/\sqrt d$ on each bond.
5. The $UU\to UU$ block has categorical Hilbert–Schmidt norm at most $c=1/64$.

All bounds are per bond, uniform in the two parities. The dimension threshold and constants are intentionally conservative. For type 5 regard all four legs as joined to **one** vertex, even if the coupon itself could factor into disconnected pieces.

**Output R7.** For every simple $z$ with $\operatorname{Hom}(Fz,1)=0$,
$$
                    \Lambda_{z,n}\le nf-1/100.                      \tag{R7.2}
$$
In particular for all sufficiently large $4\mid n$, the microscopic deficit is at least $1/200$ on every such puncture, with the original unit subtraction. At least one such puncture exists by N 368–376 and A1 item 4 applied to a map $Fz\to1$. Thus if the site generates, the joint gap, the PR1 heat growth and (I) cannot all hold by PR59.3. This conclusion concerns a protected **charged** gap. It does not assert an unscaled positive gap on the whole neutral excitation spectrum.

### 6.2 Open sums and diagram norms

**Inputs.** Keep §6.1. Use the standard positive vectorisation on a word from PR103.1 step 1 with $Z=1$, the spherical trace identities A1 (P),(T), and the elementary cut moves in A52.1 step 1.

**Output R7a.** On any open word of length $l$ starting at either parity, the top in the full ordinary word algebra of the internal heat sum is at most $fl$.

**⟨1⟩1.** If the top is $\lambda$, there is a vector on the unit open word of length $2l$ with mean heat at least $2\lambda$, with the open word on its right half.

**Proof.** Let $X=Y^l$ and $A$ be the nonzero projection onto the open top in $\operatorname{End}(X)$ normalised by $\operatorname{Tr}_X A^2=1$. Vectorise as $(1_{\bar X}\otimes A)R_X$ on $\bar X X$. The two internal half sums act by left and right multiplication by the original open sum. Reflection across a link preserves each link parity, and $T_i^\vee=T_i$. The central link acts by $B\mapsto J^*(S(T_i)\otimes B)J$ with $J=1_Y\otimes R_Y\otimes1_{Y^{l-1}}$ as in PR103.1 step 1 / ⟨2⟩1, an identity requiring just the one cut. Its expectation in the positive $A$ is nonnegative. The formula at $l=1$ also follows by the same zigzag.

**⟨1⟩2.** An open maximum on length $l$ is no larger than $\Lambda_{1,2^k l}/2^k+\max_i\|T_i\|/2^k$ for every $k$ large enough.

**Proof.** Iterate step 1 with the new top projections. The starting parity may change, but for a periodic even length the two parities are unitarily equivalent by a shift. At the final doubling use the actual unit-sector trial, and include the missing last link at a loss of at most its norm.

**⟨1⟩QED.** Send $k\to\infty$ using (R7.1).

**Inputs for a contraction estimate.** Consider a finite spherical planar graph of coupons, with paired legs joined using the spherical duality of A1. An edge at a single vertex is called a self-loop. Endpoints of the cylinder, when present, are capped by two arbitrary morphisms with one incoming and one outgoing central line $Fz$. This line may cross all ordinary strands via the unitary half-braiding as in A1. It is not counted among the ordinary edges. In applying this estimate the two boundary tensors are simply the input and adjoint output unit vectors for the trace inner product on $K_{z,n}$.

**Output R7b.** A scalar diagram with no vertex-free circles is bounded in modulus by
$$
           \sqrt{d_z}\ \prod_{\nu}\|V_\nu\|_2
                         \prod_{e\ {\rm ordinary\ self\!-\!loop}}\sqrt{d_e}
                                                                    \tag{R7.3}
$$
with $d_z=1$ when the extra central line is absent. Here $V_\nu$ denotes the map at an ordinary or boundary vertex. A vertex-free circle, if present, instead contributes its dimension before applying this bound. This estimate is used only when the ordinary graph is connected, or on its individual components without a central crossing between distinct components.

**⟨1⟩1.** Cyclically bending any legs of a coupon does not change its Hilbert–Schmidt norm. Contracting two distinct vertex tensors along an entire consecutive common bundle, with reversed dual orders, costs at most the product of those norms.

**Proof.** Use A1 (P) and the standard conjugate equations for the first claim. For the second, after bending the maps have the form $X\to B$ and $B\to Y$ for the bundle $B$. The norm of the composite is at most the product of the Hilbert–Schmidt norms, by $\|X'\|_{\mathrm{op}}\le\|X'\|_2$ in a unitary fusion category. Joining two consecutive dual legs of a *single* tensor costs at most $\sqrt{d_e}$ by the cap norm.

**⟨1⟩2.** An ordinary connected planar multigraph admits a sequence of the following contractions. Remove an empty monogon by capping. Otherwise join two distinct adjacent vertices along **all** their mutual edges in one consecutive bundle. The procedure creates no new self-loops.

> **⟨2⟩1.** If parallel edges prevent a bundle contraction, there is a monogon or digon bounding a disk with an interior vertex.
>
> **Proof.** In the spherical embedding, parallel edges partition the sphere into lenses. A lens with no interior vertices is empty unless it contains loops based at a boundary vertex or further parallel edges. Take consecutive parallel edges. In the first exception an innermost monogon is empty. With no empty monogon, if all but at most one lens are empty the whole bundle is consecutive at both ends, with the required order. A singleton mutual edge already gives such a bundle.
>
> **⟨2⟩2.** In the absence of an empty monogon choose such a disk with the smallest positive number of interior vertices. A vertex in its interior admits a contractible bundle to a distinct neighbour.
>
> **Proof.** Use an edge incident to this vertex. A loop based there would give a disk with fewer interior vertices or an empty monogon. Thus one may choose a distinct neighbour by connectedness. All parallel edges to this neighbour lie inside the chosen disk, allowing one endpoint on the boundary. All but at most one of their lenses lie inside the disk and exclude the chosen interior vertex from their interiors. By minimality these lenses have no interior vertices. Take the consecutive lenses and use ⟨2⟩1 to obtain emptiness.
>
> **⟨2⟩QED.** For one vertex the innermost loop is empty, unless no edges remain. In every larger graph contract a singleton bundle or the one from the preceding substeps. Only edges between the two vertices could become new self-loops, and they are all contracted.

**⟨1⟩3.** A single central return arc joining the two boundary tensors can be kept out of the interiors used in step 2. At the merge of its two endpoints it is closed at cost at most $\sqrt{d_z}$.

> **⟨2⟩1.** The arc can be slid past an ordinary coupon and its port at an endpoint can be moved past incident legs at unchanged Hilbert–Schmidt cost.
>
> **Proof.** For an interior coupon use naturality of $e^z$ and multiplicativity, including at dual cups and caps. The inverse crossings cancel by unitarity. At an endpoint, bend its ordinary legs to view it as a morphism $Fz\to X$ or an adjoint of one. Moving the port past a leg is exactly the first-to-last bend or its inverse in A1 item 1. This preserves the trace norm of the vector. A full lap acts by the unitary scalar twist by A1 items 3–4.
>
> **⟨2⟩2.** In each empty contraction disk the central arc may be routed along its exterior. If the disk merges both endpoints, the two central legs may be placed adjacent to the same edge of the bundle on its outer side.
>
> **Proof.** The central arc is an overcrossing line, not a cut forbidden to cross ordinary edges. On the sphere minus its two endpoint disks it may be deformed across all other edges and vertices by ⟨2⟩1. A relative winding of that annulus is accounted for by a full lap at an endpoint. Thus a connection outside a small disk of consecutive edges can be chosen, moving an incident port to the exterior side when needed. When both endpoints are involved take the connection immediately alongside the outer edge, so after the ordinary contraction the two central legs are consecutive. Contract by the cap of norm $\sqrt{d_z}$.
>
> **⟨2⟩QED.** Apply these operations at each step. The extra arc has only one pair of endpoints, so incur the last cost at most once.

**⟨1⟩QED.** Steps 1–3 bound every contraction by the product of the previous factors, paying each original ordinary self-loop at most once. This gives (R7.3). The connectedness requirement avoids needing any additional convention for a central arc between disconnected ordinary graphs.



### 6.3 Retaining exact propagation in the complement

**Inputs.** Use §6.1 and the results of §6.2. Fix $n,z$ with $\operatorname{Hom}(Fz,1)=0$, a microscopic time $T>0$, and arbitrary unit input and output vectors in $K_{z,n}$. Expand the matrix element of $e^{TL_{z,n}}$ in ordered times of local terms, resolving occupied and vacant marks and each of the five types. A drawing on the spatial cylinder connects each occupied strand vertically between events. At a type 2 event two occupied strands meet at a turn. At a type 3 event the occupied strand changes site. At a type 4 or 5 event join all its occupied legs into one vertex. The type 1 events have no occupied legs. Occupied components meeting both time boundaries will be called spanning components.

**Output R7c.** The absolute value of the matrix element is at most $C(n,z)e^{nfT}$ times a sum over nonempty marked collections of spanning components alone. Each collection has the following positive majorant, integrated over its event times.
$$
         \exp(-f\mathscr L)
          \prod_{\nu\ {\rm turns}}\! a
          \prod_{\nu\ {\rm hops}}\! h
          \prod_{\nu\ {\rm trivalent}}\! b
          \prod_{\nu\ {\rm four\!-\!leg}}\! c
           \ d^{j/2}.                                               \tag{R7.4}
$$
Here $\mathscr L$ is the sum of vertical lengths of the marked strands. Suppress every degree-two vertex in the marked graph by continuing through it, and let $j$ count edges returning to the same **interior** vertex in this reduced graph. The type and direction of a hop or turn in the count are determined by the incident site, bond and direction of following the strand. For the trivalent choices $b$ already sums over all their orientations and vacant labels. The prefactor can grow with $n,z$ but is independent of $T$.

**⟨1⟩1.** A contributing term has a spanning component. Its weight is unchanged by summing over nonempty marked subsets of its spanning components with sign $(-1)^{r+1}$ for a subset of size $r$.

> **⟨2⟩1.** Every term without a spanning component vanishes.
>
> **Proof.** The vacant object consists of copies of the unit. Resolve their indices and erase those ordinary unit strands. If no component crosses the cylinder, take a small regular neighbourhood of the bottom boundary and all occupied components meeting it, missing the top and the finitely many disjoint components. Its interior boundary includes an essential simple closed curve separating the two time boundaries, disjoint from occupied strands. Indeed the oriented boundary curves sum to the class of the bottom, so at least one is essential. The matrix element factors across this curve through $\operatorname{Hom}(Fz,1)$, by the isotopy and cut moves of A1 and A52.1 step 1. Equivalently straighten this circle to a time cut and apply the ordinary bend formula. The assumed space is zero. Declaring a type 5 vertex connected can remove such a separating curve but cannot invalidate the conclusion when the curve exists.
>
> **⟨2⟩QED.** For a nonempty family the subset identity is the binomial theorem. At fixed $n,T$ all expansions with this extra sum converge absolutely. There are at most $n$ spanning components because each uses a distinct initial leg. The finite number of local choices at a given event and the ordered time factorial give convergence.

**⟨1⟩2.** Fix the marked components, their placement, times and local entries. Between their consecutive event times the unmarked evolution on each remaining interval is the **full open heat sum** there. On a time segment of length $s$ with $m$ marked sites the product of its open propagator norms is bounded by $e^{sf(n-m)}$.

> **⟨2⟩1.** The exact exclusion rule between marked events is to delete the bonds touching a marked site.
>
> **Proof.** A marked site in such a segment carries $U$ along the segment. Every possible event on it would meet that occupied strand, and would belong to its component. Conversely all events using only the other sites are unrestricted. A marked event using an unmarked input or output slot requires $O$ there. Include the corresponding $O$ projection, insertion or cap at that event. In particular at the birth of two occupied strands the vacant inputs are contracted with the *one vector* $w_i$ of type 2, not with separately charged choices of each of its components. The same applies at the reverse turn. For the hops and trivalent terms use the specified resolution of the vacant legs; a hop need not carry its two vacant coordinates through the same component of the complement.
>
> **⟨2⟩2.** There are no restrictions on whether unmarked components also span.
>
> **Proof.** This is the reason for the signed subset sum of step 1. After fixing the marked collection the sign depends on that collection alone. Any expansion term on the remaining intervals satisfying the adjacent $O$ insertions gives exactly a choice of the same marked components. Reinsert the unmarked event times between the fixed times and sum the ordered expansions. Interleavings on disjoint intervals give the tensor product of their exponential series.
>
> **⟨2⟩QED.** There is at least one marked strand at every non-event time by connectedness across the whole cylinder. Thus all complementary intervals are open. Apply R7a separately to the intervals; their lengths sum to $n-m$.

**⟨1⟩3.** After removing the type 2–5 marked coupons' ordinary occupied factors, the complementary diagram can be contracted to ordinary coupons with a product of Hilbert–Schmidt norms at most
$$
      D_Y^{\,n}\exp(f(nT-\mathscr L)),
      \qquad D_Y=d_Y,
$$
when the scalar norms of the vacant parts have already been counted at the marked events. In particular this estimate is independent of the number of unmarked events.

> **⟨2⟩1.** One can work in a separate strip chart for each region of the complement of the marked graph. There is no spatial seam crossing left in these open evolutions.
>
> **Proof.** Choose a simple path in a marked connected component from bottom to top, with interior away from both boundaries. Cutting along it opens the annulus into a disk. Every complementary region lifts to the universal covering strip in the ordinary spatial coordinate, with each point represented once in that region. Equivalently, no closed path in the region can wind spatially because it would have to meet the chosen path. The central return line in the matrix element can be routed in a neighbourhood of the chosen path, crossing only marked strands, by the naturality and port moves of R7b step 3. This routing can also be performed before the unmarked times are resummed, on each finite diagram. The marked path is fixed in the resummation, and the same routing applies to every term. The vacant unit copies crossing that routing act trivially.
>
> **⟨2⟩2.** In a lifted region the contraction in increasing time is an ordinary composition of tensor products of the open propagators and the fixed insertions at its boundary.
>
> **Proof.** At a regular horizontal slice, order the unmarked intervals of the lifted region by the linear spatial coordinate. At an event, unchanged sites keep this order. A turn deletes two adjacent $O$ slots or creates them, in the same complementary region on the vacant side of the turn. Its normalised vacant map has norm at most one. A trivalent event inserts or removes one prescribed unit copy. At a hop, separate the incoming and outgoing vacant leg by the chosen matrix indices, so the two boundary maps each have norm one even if they belong to different regions. A type 5 event uses no vacant leg. Empty intermediate words are tensor units. Thus a split or join of the unmarked intervals needs only the indicated local maps and the unitary associativity identifications. There is no exchange of two surviving sites. These statements can be checked in the lifted two-site neighbourhood of each event. They remain true for an interval crossing the original spatial cut, because the lift is a single open interval.
>
> **⟨2⟩3.** A complementary region has at most one initial interval and at most one final interval on the two time boundaries. A region meeting neither contributes a scalar.
>
> **Proof.** In the disk chart of ⟨2⟩1, an interior path joining two separate initial intervals would cut off the intervening initial marked endpoint from the top and from the two copies of the cut path. Its marked component reaches the top or that cut path, a contradiction. Endpoints of the cut itself are viewed as ends of the linear bottom side of the chart. The final side is identical. Equivalently the unmarked bottom and top tensor factors in ⟨2⟩2 exhaust all the external legs of the region. All inserted vacant legs at marked events have already been supplied as unit-valued boundary maps.
>
> **⟨2⟩QED.** Multiply the operator bounds of ⟨2⟩2 using step 2. Integrating the number of marked sites in time gives $\mathscr L$. On each remaining region coupon replace operator norm by trace Hilbert norm with a factor at most the square root of the input dimension. Bending for a final placement preserves the latter norm. There are at most $n$ ordinary input sites in total, so the stated larger prefactor suffices.

**⟨1⟩4.** In the residual graph the degree-two occupied turns and hops can be suppressed at costs $a,h$ per event, respectively, and the only remaining dimension losses away from the boundary are the factors $\sqrt d$ in (R7.4).

**Proof.** At a turn first pay $\|w_i\|\le a$ for the vacant part. The remaining cup or cap is the *unnormalised* standard one. Along a chain of bivalent vertices cancel successive opposite bends by the symmetric zigzags, transposing any intervening hop entries. Transpose preserves the operator norm. A remaining unmatched bend simply specifies the dual orientation of the corresponding edge in a planar diagram. The operators on a chain can be moved to one incident vertex, with norm cost bounded by the product of the individual norms. There is no closed chain entirely of degree-two vertices without boundary, since only spanning components were selected. The remaining nonboundary vertices have the Hilbert–Schmidt bounds of §6.1. The input and adjoint output at the two ends are boundary tensors of norm at most one after restricting marked legs to $U$. Apply R7b with the region coupons of step 3. Each self-loop incident to a time-boundary tensor can be paid by a factor $\sqrt d$ with at most $2n$ such factors. No unmarked region coupon is joined to itself, since its remaining legs go only to boundary tensors. The interior self-loop count is precisely $j$. Sum the matrix-entry norm bounds for the resolved vacant labels of the mixed terms, using the budgets $h,b$. The coefficient $c$ already treats the whole four-leg map as one vertex.

**⟨1⟩QED.** Apply the triangle inequality **after** the exact resummation in step 2. Steps 3–4 leave (R7.4), with for example $C(n,z)=\sqrt{d_z}\,D_Y^n d^n$ sufficient. Inclusion–exclusion introduces no multiplicity beyond counting the selected collections themselves.


### 6.4 Counting the marked components

**Inputs.** In (R7.4) put $\gamma=49/100$ for the vertical cost retained in the counting argument. The constant $a$ pertains to a single turn after moving its *unnormalised* occupied strand through the drawing.

**Output R7d.** The sum in R7c, without the exterior prefactor $C(n,z)e^{nfT}$, is at most $3^n e^{-T/100}$.

**⟨1⟩1.** One can first remove $e^{-T/100}$ and replace $f$ in the negative length exponential by $\gamma$.

**Proof.** Each marked collection has a spanning path. The sum of its vertical lengths is at least $T$, and $f-\gamma\ge1/100$.

**⟨1⟩2.** For two specified legs at a fixed interior vertex, the entire path contribution of an interior self-loop after degree-two suppression is at most
$$
     B=\sqrt d\left(\frac{a}{2\gamma}+
                           \frac{s^2}{1-s}\right),\qquad
                    s=\frac{2(a+h)}{\gamma}.
 \tag{R7.5}
$$
This includes its factor $\sqrt d$ from the contraction bound.

> **⟨2⟩1.** A self-loop must use at least one degree-two event. With just one it must be a turn on the unique bond joining those two legs.
>
> **Proof.** The two legs are at the same time. A nonzero vertical segment is strictly monotone in time, so one must turn back. With only one turn the two legs are on neighbouring sites and point in the same time direction. The unique bond is fixed by their sites. The time integral of the two vertical lengths is bounded by $\int_0^\infty e^{-2\gamma u}\,du=1/(2\gamma)$. The zero-length coincidence of different events is a null set.
>
> **⟨2⟩2.** With $l\ge2$ degree-two events the bound before the self-loop factor is $s^l$.
>
> **Proof.** Start along one specified leg. From each current site there are two incident bonds. A turn must be the cap or cup selected by the direction of following the strand, and the same direction and incidence specify the hop on each bond. The next positive time distance can be integrated over $[0,\infty)$ at cost $1/\gamma$ after dropping restrictions. The last connection to the recorded vertex costs at most one by dropping its vertical damping. Proceed in order along the path regardless of changes of the time direction. No additional choice of ordering of its times is needed.
>
> **⟨2⟩QED.** Sum the geometric tail and use ⟨2⟩1. The factor $\sqrt d$ is paid only once per loop.

**⟨1⟩3.** A list of $r$ pending strand tips in a deterministic exploration has total continuation weight at most $F^r$, for any $F\ge1$ satisfying
$$
 1+sF+\frac{2b}{\gamma}(F^2+B)
          +\frac{2c}{\gamma}(F^3+3 B F)\ \le\ F.                    \tag{R7.6}
$$

> **⟨2⟩1.** Begin with the chosen set of marked lower boundary sites, each with a tip pointing upward. Process the first pending tip, following the vertical segment to the next recorded or new event or the time boundary. At a new event record its time, link and occupied legs, and put the remaining outgoing exploration tips ahead of the other pending tips in a fixed order. Here an exploration tip is directed **away from the vertex along its incident strand**, and may point towards earlier time. If two remaining legs form an interior self-loop after bivalent suppression, mark that pair immediately and trace the loop from one of its legs, fixed by the order, before proceeding with the rest.
>
> **Proof.** This is a deterministic description of any fixed collection, using the collection itself to tell whether such a self-loop occurs. When a vertex is first reached the already traced incoming edge originates at the boundary or a distinct vertex. It cannot itself be an interior self-loop. A trivalent vertex leaves at most one possible pair, a four-leg one leaves three possible pairs, and there cannot be two self-loops at a newly reached vertex. Each event in a spanning collection is reachable from a lower boundary tip. Each event time is recorded once. This parametrisation does not multiply the ordered-integral volume by a factorial. On every domain of distinct times it is just a permutation of the integration variables; disjoint orderings producing the same exploration description occupy disjoint subdomains of those variables.
>
> **⟨2⟩2.** The termination option costs at most one. A new bivalent event costs at most $s$ times one continuation. A new trivalent or four-leg event costs at most $2b/\gamma$ or $2c/\gamma$, respectively, times the continuation weights displayed in (R7.6).
>
> **Proof.** Without a new event, a tip is forced to stop at the nearest previously recorded obstruction on that column in that direction or the time boundary. Incompatible incidences contribute nothing. A meeting of two pending tips removes both, with no free choice of a second endpoint. Ignore damping on this last segment. For a new event the incoming distance costs at most $1/\gamma$ and there are two choices of bond. For a bivalent event use the turn and hop alternatives as in step 2. At a junction use the budgets for all its applicable entries. Each ordinary remaining leg costs at most one further tip. The immediately explored closed pair instead costs at most $B$ by step 2 and creates no further pending tips. These bounds permit dropping nonintersection and timing restrictions, so are uniform in the already recorded geometry.
>
> **⟨2⟩QED.** Induct first on a bound on the number of unrecorded events, and at equal bound on the number of pending tips. Termination reduces the number of tips, and a new vertex reduces the event budget. Even if a termination also removes a later pending tip, $F\ge1$ allows the bound $F^{r-1}$. The other alternatives cost at most $F^{r-1}$ times the last three terms of (R7.6) by ⟨2⟩2. Thus $F^r$ suffices. Remove the event bound by monotone convergence of the positive majorant.

**⟨1⟩4.** The choice $F=2$ satisfies (R7.6).

**Proof.** Since $\sqrt d\ge10^4$ one has $s\le9/\sqrt d$, $B\le1.001/(2\gamma)+81/(\sqrt d-9)<1.04$. The left side at $F=2$ is bounded above by
$$
  1+18/10^4+\frac{2(4+1.04)}{\gamma\,10^4}
                    +\frac{2(8+6\cdot1.04)}{64\gamma}<2.
$$
Only the fixed inequalities of §6.1 enter.

**⟨1⟩QED.** Sum the bound $2^r$ over all subsets of the $n$ lower sites, obtaining $3^n$. Include step 1.

### 6.5 Consequence and applications

**Inputs.** Keep §6.1. For the applications take either the final corrected rule of A §9 or the literal uniform or alternating spatial sums of N 565–571. Write $d$ for the dimension excluding the vacant multiplicity, so $O=0_+\oplus0_-$ for A and $O=1$ for N. Impose $d\ge10^8$ separately on each application.

**Output R7e.** Equation (R7.2) holds. The specified interactions of A and N both fail the proposed all-category rule for inputs above this dimension threshold. This does not decide the small-site regime or all possible strengths.

**⟨1⟩1.** The thermal growth bound of R7c and R7d implies (R7.2).

**Proof.** The norm of the positive operator $e^{TL_{z,n}}$ is at most $C(n,z)3^n e^{T(nf-1/100)}$ and equals $e^{T\Lambda_{z,n}}$ on a nonempty sector. Take logarithms, divide by $T$ and let $T\to\infty$ at fixed $n,z$. The finite boundary factors disappear. Then (R7.1) gives the microscopic comparison in §6.1.

**⟨1⟩2.** For A §9 one may use $T_i=\widetilde T+\beta 1/D$ at both parities.

> **⟨2⟩1.** The bulk and reflection conditions of §6.1 hold for this representative.
>
> **Proof.** Adding the scalar adds $\beta rr^*/D$ to the turn and cancels exactly the subtracted identity in A (5). The original centred representative has the PR10 (R) hypotheses on paired cells by A §§8–9, since all the later arrows change both marks and are included with their transpose companions. Thus PR10 T-B (3) gives the required bulk estimate on $4\mid n$ after multiplying the paired energy density by $1/2$ to use literal-site units and adding the scalar. The dimer trial of A §6 step 2 and §10 step 2 now gives $\Lambda_{1,n}/n\ge1/2$. This trial uses neither an asymptotic gap nor a choice of basis at the final perturbation.
>
> **⟨2⟩2.** The bounds on all five types hold.
>
> **Proof.** The vacant block is unrestricted. In $J$ the input vector is $R_0/\sqrt{2d}$, of norm $1/\sqrt d$. The unperturbed hops have at most two terms of weight $\mu\le1/(64\sqrt{2d})$ per direction. The extra three switches and partners in A (29) have at most twelve terms of weight $\epsilon\le\beta/100$. This gives the stated $h$. The total mixed-to-double perturbation and its adjoint have operator norm at most $\beta/4+3\beta/100<\beta$, by A (6), (30) and §9 step 1. Each of at most eight resolved trivalent entries has Hilbert–Schmidt norm bounded by $\sqrt d\,\beta$ using the single occupied leg as the smaller side. Their sum is at most $8\sqrt d\,\beta=1/(8\sqrt d)<b$. The four-occupied-leg part is exactly $\beta RR^*$, with trace Hilbert norm $\beta d=1/64$. All remaining maps were included in the other types.
>
> **⟨2⟩QED.** Apply step 1, restoring the common scalar on both sides of the comparison.

**⟨1⟩3.** For N use the original uncentred $T_{\mathcal C}(t;\varepsilon_2,\eta)$, with the appropriate $t$ at each parity.

> **⟨2⟩1.** Both turns are positive and the common leading bulk constant exists as in (R7.1).
>
> **Proof.** The square formula N 511–515 and the symmetric cup calculation give the required turns and transposes. N 611–615 supplies a centred first bond with positive turn off the cup and a second with Hermitian turn, by moving symmetric one-site terms. This leaves the sum unchanged, so PR10 T-B gives (R7.1) apart from the lower bound. On a disjoint dimer use $(i+R/\sqrt d)/\sqrt2$. The pair exchange of $T_0$ contributes $1/2$ per site, the vacancy projection contributes at least $1/16$, and the hop and trivalent terms have zero expectation by dimer parity or total parity. The $\eta rr^*$ term is positive. The remaining $\varepsilon_2^2 S^{-1}(W_{\rm br}^{(2)})$ has norm at most $2D\varepsilon_2^2<1/16$. This proves the claimed lower bound at either arrangement.
>
> **⟨2⟩2.** The two-leg bounds hold.
>
> **Proof.** N (4.4) gives the coefficient $1/\sqrt d$ of the unnormalised cup. The extra $\eta rr^*$ contributes $\eta=1/(200D)$ to this coefficient, so their sum is at most $1.001/\sqrt d$ at the threshold. The only hop is the exchange of coefficient $1/\sqrt d$. The inverse turn of $W_{\rm br}^{(1)}$ has three occupied legs, and that of $W_{\rm br}^{(2)}$ has four by the marked-leg turn rule PR61.1 step 2.
>
> **⟨2⟩3.** The junction bounds hold.
>
> **Proof.** The turn is a trace Hilbert isometry by PR79.1 step 1. In N (4.2) the maps $v_\sigma f_\sigma^*$ have mutually orthogonal ranges on the mixed pairs. Their squared Hilbert norms sum to at most $2\sqrt d$. The adjoints are orthogonal to the original collection in the trace metric by placement, so $\|W_{\rm br}^{(1)}\|_2\le2d^{1/4}$. Summing the four trivalent blocks after rotation costs at most twice their combined Hilbert norm by Cauchy–Schwarz. Thus the total is at most $4d^{1/4}/(200D)\le1/\sqrt d$. The fully occupied part consists of $\eta RR^*$ and $\varepsilon_2^2 S^{-1}(W_{\rm br}^{(2)})$. The latter has Hilbert norm at most $2d\varepsilon_2^2$ since $W_{\rm br}^{(2)}$ acts only on $U^2$ with operator norm at most two. The sum is below $1/64$.
>
> **⟨2⟩QED.** Step 1 applies on the literal ring. If two adjacent sites are treated as a single cell, the same microscopic deficit is multiplied by $n/2$ instead of $n$. Either way it diverges in scaled units.

**⟨1⟩4.** The obstruction concerns an unbounded class of categorical inputs.

**Proof.** Both choices contain every nonunit ordinary simple among the occupied letters, so unbounded rank suffices for the threshold, without any restriction on associators or fusion multiplicities. In particular for each input with that rank the estimate applies. Large *actual* occupied dimension also suffices regardless of rank. The argument does not require the marks of A to obey a hidden free group grading or any residual continuous symmetry.

**⟨1⟩QED.** The nonunit twist supplied by N 368–376 has no unit in its forgetful image by A1 at the ordinary unit. Apply steps 1–3. Under joint scaled gap, heat growth and preparation, PR59.3 would bound every puncture bottom above in scaled units on the schedule. The linear divergence contradicts that implication. Step 4 specifies the range. On the full sign-conserving A model the upper winding estimate on neutral excitations remains compatible with this conclusion, since the argument concerns only sectors with no unit summand.

**Independent checks still needed.** The main novelty and risk in R7 are the simultaneous planar contraction and rerouting in R7b, the exact exterior resummation in R7c, and the treatment of returning paths in R7d. A noncommuting expansion in which all unmarked amplitudes were replaced by absolute values at the outset would give an error exponential in area and would not prove (R7.2). No uniform conclusion has been extrapolated below the stated threshold.


## 7. Second audit. Independent pointed bound and comparison of the two graph proofs

**Pins.** The preceding §§1–6, through line 567, were frozen with SHA-256 `a232473f9f73645ee706f20b7674c6bfa0c97fa0a64dc3bbc897ca3e4570f337`. NC denotes `neon-critical.md`, SHA-256 `3e394c4eaa4283e4c36800f715bb3fca05101ad4ac7d4bdd09f3b80f7ef8f06f`. I read NC after recording R7. The two arguments reach the same obstruction independently. They differ in how they establish the spatial bound, how they represent the seam, what parts of the graph are summed exactly, and which dimensions enter the convergence criterion.

### 7.1 Signed assessment of NC C1

**Verdict.** I accept the mass and generator obstruction for the stated pointed family after the root-record and exponent repairs below. I do not accept the inference about the *second* ratio from PR10 T-C alone, which uses both hypotheses in step 3. Section 7.2 proves the single-ratio assertion independently. No blanket endorsement of NC C2 or its nonpointed extrapolation is meant.

* NC 105–134. The cyclic Schatten factorisation is correct. The nonuniform ring trace is nonnegative in the fine mesh, since in the direct reading each of the two staggered layers is a tensor product of positive factors for sufficiently small mesh step, and the trace of a power of their product is nonnegative by moving the positive square roots. An upper bound by $(n/2)\lambda_{\max}$ suffices on the single-parity ring. The dimer trial and the two-dimensional top calculation justify $c_0=0.49$ including all marked-site subsets. The combinatorial count $n_{00}\ge |W|$ works also for an isolated retained bond. A site with both bonds deleted contributes its own distinct pair.
* NC 136–168. The label multiplicities are $u=v=m$, and the claimed $d=8m^2+4m$ and the norm lower bound $\sqrt m$ for the coefficient denominator follow. A basis in which all entries of the cup literally equal $+1$ on marked partners is unnecessary and need not exist in the stated cocycle gauge. Use the paired basis with unit-modulus coefficients, one on each directed partner pair. Event norm comparisons are at fixed scalar coefficients. One should not recompute the coefficients in a different category and assert equality of those recomputed norms. An internal elementary marked block is a scalar times a partial isometry up to phase or a vacancy matrix independent of the exterior fusion path. Equivalently, A1–A2 give the *upper* operator norm bound by the word norm directly, including at the seam. This latter argument needs no basis in the central multiplicity space.
* NC 148–168, nonabelian seam. Cyclically recutting an ordered word of grades conjugates its product. A1 item 2 transports each actual site mark as a projection under the unitary shift. A matrix half-braiding on the central multiplicity changes the amplitude, but the exterior letter test and the nonidentity **conjugacy class** are unchanged. The step of deleting a component that misses a slice is a formal change of its degree record only. All other event equalities remain degree equalities in their original order. At its missed slice the product is unchanged, and at the seam only its conjugacy class is used. Erasing components one after the other therefore works without commuting the group elements.
* NC 172–194. The marked subset sign is independent of every complementary history, including any extra spanning components. The projectors surviving at each step are those fixing the marked letters only. Between marked times the compressed generator is the indicated omitted-bond sum minus $\beta e_W/D$, where $e_W$ denotes the number of omitted bonds. Both endpoints of each interval agree on these marked projections. Integrating an arbitrary time gap and its continuation across $T=0\bmod t$ is consequently legitimate, including the trace over the auxiliary multiplicity. There are at most $n$ disjoint spanning components, so the inclusion–exclusion interchange is justified at fixed $n,t$. In this pointed setting no reduction via a planar Hilbert–Schmidt estimate is required.
* NC 205–214. Given the arrival side, the two incident links give the stated hop and turn budgets. A four-leg event determines the partner on the arriving side and leaves $d$ choices on the other side. The $m$ choices for an exterior label and the row or column $\ell^1$ bound are correct in the orthonormal compressed basis. The coefficient bounds are sufficient, and the sign multiplicities use the actual partner phases as above.
* NC 218–229. A root incident edge chosen at time zero may be a bridge in an unsigned spanning graph. The criterion “meets every slice” does not guarantee a cycle through that edge. The encoding in NC marks only the remaining incident edges as possible tree edges, which at the root needs the following extra bit. Also the nominal $c_1=(0.49-\rho_{\rm tot})/2$ does not yield all three stated numerical conclusions. The estimates below correct both problems.

**Inputs.** Use NC 92–95 with the preceding checks, $\rho=\rho_{\rm tot}$ of NC (C.5), and fixed $c_0=0.49$ from (C.2).

**Output R8.** The exponential mass inequality holds with $c_0-\rho$ in place of its stated exponent, and therefore with the smaller lower bounds in NC line 95.

**⟨1⟩1.** The one-component term with $V\ge1$ vertices is bounded, for every $\rho<u<c_0$, by
$$
     2 n d\,t\,e^{-(c_0-u)t}\rho^V u^{1-V}.
$$

**Proof.** Choose the root exactly as at NC 220, but flag *all* its incident half-edges as possible tree edges. The edge approaching the first vertex from the initial slice may now be followed backwards on discovering a previously unvisited vertex. This at most doubles the arrival sum of NC 205. A later vertex omits just the tree edge on which it was first discovered. When all vertices have been recorded the next occupied incidence on a given column is forced cyclically. In particular a time-wrap edge need not be short, but its length is uniquely determined in $(0,t]$ when it is a non-tree edge. A vertex at once entering and leaving the same column can yield a full-time self-edge. Such an edge is not a tree edge and can be dropped from the damping budget after using total length at least $t$. If there are multiple possible starting crossings at time zero, choose the first by any fixed order or overcount by the $nd$ starts. The map from the root time and the tree lengths to the labelled times has triangular Jacobian of absolute value one on each choice of wrap integers. Its inverse is given by the unique directed time differences modulo $t$, so the change of variables does not add a separate sum over wrap integers. The tree lengths may now be integrated over $(0,\infty)$ at cost $1/u$ each. The power bound follows.

**⟨1⟩2.** The conclusive bound is $c_0-\rho$.

**Proof.** Sum step 1 over the vertex counts, with geometric ratio $\rho/u<1$. Add the vertex-free loops $nd e^{-c_0t}$. NC (C.4) gives the spectral deficit at least $c_0-u$ by taking the large-$t$ logarithmic slope at *fixed* $n,u$. Now take $u\downarrow\rho$. This latter step does not require the prefactor to remain bounded.

**⟨1⟩QED.** The expression (C.5) decreases in the integer $m\ge6$ and tends to $1/4$. For explicit slack, at $m=6$ its four terms are below $0.227,0.0026,0.251,0.0012$ respectively, by squaring the positive bounds. Their sum is below $0.484$. At $m=7$ they are below $0.196,0.0022,0.251,0.0012$, with sum below $0.47$. The only nonconstant numerator growing with $m$ relative to $d$ is proportional to $\sqrt m/(8m+4)$, which decreases there. Hence the lower bounds $0.006$, $0.02$ and limiting lower bound $0.24$ follow. The proof does not need the smaller contested decimal increments at NC 229.

**Scope note on NC C2.** For the abstract pin bound at NC 252–266 use
$\min(\Lambda_1/n,3\Lambda_1/n-\lambda_{\max})$,
unless the desired comparison between those two numbers is separately proved. Taking $W$ to be the entire ring already shows the first number is an upper cap on any pinning cost. Use absolute values of hop and four-leg coefficients in activity bounds. The four-leg scalar subtraction in NC 186–188 uses $\beta\ge0$. I have not independently checked the asserted nonpointed extensions at NC 242 with their individual coefficients.

### 7.2 The second spatial ratio really is obstructed

**Inputs.** Use PR10 T-A and T-B, including (R), on all sufficiently large even paired lengths $n$. Suppose a fixed simple $z$ is absent or has a uniform microscopic deficit $\delta>0$ at every such size. This holds for the confined labels in R7 after reblocking or in R8.

**Output R9.** The second ratio of PR10 T-C (4) alone cannot have lower limit strictly greater than $1/2$. This uses no a priori joint heat bound.

**⟨1⟩1.** If the ratio passed at $b>0$, then for some $c>0$ independent of size,
$$
            F_z(n,bn)\ge c F_1(n,bn).
$$

**Proof.** The first sentence of PR10 T-C step 3 uses just that ratio and T-A to give $\sum_{w\ne1}d_w G_w\le \eta G_1$ with $\eta<1$, at those sizes and times. The inverse-turn unit column and the bound $|(C^{-1})_{zw}|\le d_zd_w/\mathcal D$ give $F_z\ge d_z(1-\eta)G_1/\mathcal D$ and $F_1\le(1+\eta)G_1/\mathcal D$. No deduction of bounded bottoms from M3 is used.

**⟨1⟩2.** Write $Z_{1,n}(s)=e^{-sn\Lambda_n}F_1(n,sn)$. Then
$$
 c\,e^{bn\delta} Z_{1,2n}(b)
         \le d_z Z_{1,2n}(b/2)
         \le C_0 Z_{1,n}(b)^2.
$$

**Proof.** Use step 1 at $2n$, retain the deficit $\delta$ for half the microscopic evolution and apply $F_z\le d_z F_1$ of T-A to the other half. For the upper bound use $F_1(2n,bn)\le\mathcal D F_1(n,bn)^2$ from the positive even-power spatial moments of T-A or A60.1 with the trace square bound. The factor after subtraction is $\exp(bn(2\Lambda_n-\Lambda_{2n}))$, uniformly bounded by T-B (3).

**⟨1⟩QED.** With $a_n=n^{-1}\log Z_{1,n}(b)\ge0$, step 2 implies $a_{2n}\le a_n-b\delta/2+O(1/n)$. Every doubling from a sufficiently large size would decrease a nonnegative quantity by at least $b\delta/4$, a contradiction.

### 7.3 Stress test of R7 after comparison

* R7 examines an **open** time cylinder matrix element, so it avoids any need to reconstruct an unoriented time-wrap edge. Its depth-first count starts with all marked legs at the lower time boundary. Each tip has a prescribed direction; entering a new bivalent vertex is through an actual edge from another discovery or from the boundary. This is the reason the root issue in NC 220 does not change R7d.
* In R7c the unmarked intervals are full fusion words. Their exact propagators are retained before any norm estimate. A charged seam is present only as a unitary central return arc between two boundary tensors. It can be chosen along a spanning component, by moving it across ordinary coupons using half-braiding naturality and moving the boundary port using A1. Even a component winding repeatedly in space changes at most a unitary endpoint bend or scalar twist in this operation. There is no assumption that a nonabelian crossing is a scalar. NC uses a different, simpler estimate available in the basis of group labels.
* In R7b the ordinary self-loop loss is $\sqrt d$, not $d$ per vertex. A chain contributing this loss must return to the same interior event. It then uses at least one turn. At a first visit to a four-valent event at most one such loop can be among its three unexplored legs. The case of a one-turn loop has one possible adjacent bond and two equal vertical lengths. Counting it instead by an arbitrary pair of sites or by a single vertical length would spoil the numerical check in (R7.6). An edge returning to an end tensor can be paid at fixed $n$ without any length-based gain.
* For R7e the marginal corrections in A (29) act between mixed pairs or as one trivalent arrow, so there is no hidden diagonal $OU\to OU$ action. In N the $\eta 1$ on the turned side contributes the rank-one $rr^*$ before turning, while the fully occupied $W_{\rm br}^{(2)}$ is treated in trace Hilbert norm. For either application the slack in (R7.6) at $d=10^8$ is greater than $0.08$ with the stated conservative bounds. I have found no need to change the R7 threshold. The independent nonpointed check of its planar arguments remains important.

**Signed reviewer conclusion for NC.** I accept C1's pointed mass and generator conclusion at the pin above with the explicit repairs R8 and R9 proposed here. For a pointed input all labels over the group identity form a proper tensor subcategory, so any tensor-generating set must include a confined label. This last assertion needs no implication from the spin of each individual generator. The energy of a sector over the identity was not estimated by the graph proof. In particular NC 288 is a possible further question, not a result of this audit.


## 8. A single stronger junction rule surviving the diagram test

Here is a replacement conjecture. The crucial changes are to set the strength using the **one-leg marginals** of the junctions and to use strict positivity of the turn itself to control the top. They allow substantial branching without relying on a small perturbation of a two-dimensional eigenvalue calculation. The site has at most two copies of each simple. It is the economical site of N except for its missing occupied trivalent channel on the two rank-two pointed inputs.

### 8.1 Data and strength

Take the marked site and symmetric occupied cup of N 390–412, with one named vacancy $0$. If all the occupied splitting spaces in N 421 are empty, add one occupied copy of $1$ with its ordinary cup. This case is exactly $\mathrm{Vec}_{\mathbb Z_2}^{\omega}$ by N 505. Write $Y=0\oplus U$, $R$ for the occupied cup, $d=d_U$, $D=1+d$, $i$ for the pair of named vacancies and $r=i+R$. Write $m_a$ for the multiplicity of the ordinary simple $a$ in $U$, $J=\{a:m_a>0\}$, and $L=\max_a d_a$. A mark $\sigma$ of type $a$ means one of those $m_a$ copies. Denote the two isometric mixed placements by $l_\sigma,r'_\sigma$ as in N. Put
$$
 \mathcal N=\sum_{a\ne1,\ b,c\in J} d_a d_b d_c N_{bc}^{a},
 \qquad \alpha=\sqrt d/\mathcal N,\qquad
 v_\sigma=d^{-1/4}(l_\sigma+r'_\sigma).
$$
For each marked parent $\sigma$ of nonunit type $a$, use all marked child pairs $\tau,\nu$ of types $b,c\in J$. In each $\operatorname{Hom}(a,b_\tau b_\nu)$ choose the basis and its conjugate partner by the transpose-adjoint rule N (4.1), N 481–503. Form $f_\sigma$ as the sum of those marked basis inclusions, with coefficient per inclusion
$$
                  \sqrt{\frac{\alpha d_b d_c}{m_a m_b m_c}} .
 \tag{R10.1}
$$
Put $f_\sigma=0$ on an added ordinary-unit parent. These maps need not be isometries. Use the same weights on the reversed dual child pair. For a finite tie-breaking convention one may take the supplied ordered bases on the chosen halves of two-element orbits, and real Gram–Schmidt of the real and imaginary fixed parts of that list on a fixed real block, skipping dependent vectors. Write
$$
 W_0=\sum_\sigma v_\sigma v_\sigma^*,\qquad
 W_1=\sum_\sigma(v_\sigma f_\sigma^*+f_\sigma v_\sigma^*),\qquad
 W_2=\sum_\sigma f_\sigma f_\sigma^*.
$$
Define the positive number $\ell$ and **fixed** coefficient $\tau$ by
$$
 \ell=\max\big\{\|\operatorname{ptr}^L_U W_2\|,
                  \|\operatorname{ptr}^R_U W_2\|\big\},\qquad
              \tau=\ell^{-1/2},\qquad \eta=1/(200D).
$$
For the proof use the path $-\tau\le t\le\tau$ of bonds
$$
   T(t)=S^{-1}\big(W_0+tW_1+\tau^2 W_2+\eta 1_{Y^2}\big),
        \qquad Z=S^{-1}(W_1).
 \tag{R10.2}
$$
Only **one** density is proposed for the experiment. Use the generating cell $Y^2$, put $T(\tau)$ inside and $T(0)$ between cells, and use the symmetric physical density
$$
       h_j=-T(0)_{2j+1}
                    -\tfrac12\big(T(\tau)_{2j}+T(\tau)_{2j+2}\big).
 \tag{R10.3}
$$
Use every sufficiently large even number $N$ of cells, common unit subtraction and $D_N=N(S_N-e_N)$. All expectations and tests below refer to these actual ring operators. $T(0)$ retains the $\tau^2 W_2$ term.

**Output R10.** This is a finite rule for every input. Both turns are strictly positive. Both bonds satisfy PR103 (1), and the ring has a strict simple unit maximum for the heat sum at every sufficiently large even $N$. The literal *cell* density passes (II). At the active parity the sum of the four occupied-trivalent block Hilbert–Schmidt norms is exactly $4\tau$. Each type of mixed-to-double block of $\tau Z$ has operator norm at most $d^{-1/4}$, and at least one has norm exactly $d^{-1/4}$. The norm of the entire bond is bounded by $2.005+2d^{-1/4}$, independently of the input. The ordered-integral convergence argument R7d cannot apply even with its free parameters optimised. There is a strictly positive extensive energy gain from the branch and a uniform lower bound on its signed mean on each bounded band, with constants allowed to depend on the input. These claims are proposed, not a proof of PR1.

### 8.2 Proof of the strength and local margins

**⟨1⟩1.** One has $\mathcal N>0$, $\operatorname{Tr}W_2=\sqrt d$ and $0<\ell\le3\sqrt2$.

> **⟨2⟩1.** Without the added unit, $\mathcal N=(\mathcal D-1)(\mathcal D-2)$. With it, $\mathcal N=\mathcal D(\mathcal D-1)=2$.
>
> **Proof.** The sum over all three labels including units is $\mathcal D^2$ by dimension multiplicativity. For each of the three positions the contribution with the unit there is $\mathcal D$, and the case with any two units forces the third. Only the parent unit has to be removed in the exceptional case. Positivity follows by the choice of site.
>
> **⟨2⟩2.** The trace has the claimed value and either marginal has norm at most $\alpha\mathcal D L$.
>
> **Proof.** Sum the squares of (R10.1) with parent trace $d_a$ and all $m_a m_b m_c$ mark choices. This gives $\alpha\mathcal N$. For the marginal on the $b$-multiplicity space, its ordinary matrix trace is the sum of the contributions with that left child divided by $d_b$. It is
> $\alpha\sum_{a\ne1,c\in J} d_a d_c N_{bc}^a\le \alpha\mathcal D d_b$.
> This bounds the positive block norm even for repeated copies. The other marginal is identical with the child roles reversed.
>
> **⟨2⟩QED.** Without the added unit use $d\le2(\mathcal D-1)$, $L\le\sqrt{\mathcal D-1}$, and $\mathcal D\ge3$. The last bound holds at rank at least three, and at nonpointed rank two follows from $a^2=1+k a$ with $k\ge1$. Thus $\alpha\mathcal D L\le\sqrt2\,\mathcal D/(\mathcal D-2)\le3\sqrt2$. On the two exceptional inputs $d\le3$ and $\alpha\mathcal D L=\sqrt d$. The positive trace forces both marginal norms nonzero.

**⟨1⟩2.** Each $T(t)$ is Hermitian, transpose invariant, with $S(T(t))\ge\eta 1$ and both partial traces $\eta 1_Y$.

**Proof.** Each summand involving a parent in the turned expression is $(v_\sigma+t f_\sigma)(v_\sigma+t f_\sigma)^*+(\tau^2-t^2)f_\sigma f_\sigma^*$. The transpose-adjoint identities N (4.1) and N 489–497 give transpose invariance because the weights agree on partners. They use just the symmetric cup, and are unchanged by a marked occupied unit. The terms $v_\sigma$ are all orthogonal to the site cup. Each nonzero $f_\sigma$ factors through a nonunit simple. Thus the turned operator sends $r$ to $\eta r$. Apply A24.1 and the turn-adjoint identity of PR20.1 step 4.

**⟨1⟩3.** The trivalent and four-leg norm estimates are
$$
 \sum_{\rm four\ trivalent\ blocks}\|(\tau Z)_{\rm block}\|_2=4\tau,\qquad
 \|\tau Z\|\le 2d^{-1/4},\qquad
                 \|\tau^2 S^{-1}(W_2)\|\le1.                       \tag{R10.4}
$$

> **⟨2⟩1.** Each of the four blocks of $Z$ has squared trace Hilbert norm one.
>
> **Proof.** For example $d^{-1/4}\sum_\sigma l_\sigma f_\sigma^*$ has squared norm $d^{-1/2}\operatorname{Tr}W_2=1$ by orthogonal placements. The same holds for the other placement and their adjoints. Each block turns bijectively to one of the four direct trivalent blocks by the labelled rule of PR61.1 step 2. Use the trace isometry PR79.1 step 1. This also covers the marked occupied unit.
>
> **⟨2⟩2.** On $0U$ and $U0$ the two splitting arrows of $Z$ have squared operator norms equal to $d^{-1/2}$ times the norms of the two respective marginals of $W_2$.
>
> **Proof.** Assemble the $f_\sigma$ as one map $F:U\to UU$, so $FF^*=W_2$. In the inverse turn A24.1 the $0U\to UU$ block is $d^{-1/4}(F^*\otimes1_U)(1_U\otimes R)$ after cancelling the vacancy cap. Its square is $d^{-1/2}\operatorname{ptr}^R_U W_2$. The adjoint of the $UU\to U0$ block is $d^{-1/4}(1_U\otimes F^*)(R\otimes1_U)$ from the inverse turn with a vacancy cup. It gives the left marginal. Hermiticity supplies the two reverse entries. Each arrow plus its adjoint on orthogonal placements has norm equal to the one-way norm.
>
> **⟨2⟩3.** The four-leg norm is bounded by the geometric mean of the two marginal norms before multiplying by $\tau^2$.
>
> **Proof.** On $UU$ factor the inverse turn as $B_L^*B_R$, where
> $B_L=(1_U\otimes W_2^{1/2}\otimes1_U)(R\otimes1_{UU})$
> and
> $B_R=(1_U\otimes W_2^{1/2}\otimes1_U)(1_{UU}\otimes R)$.
> Their squares after taking adjoints are precisely the padded marginals. Outside $UU$ the term is zero.
>
> **⟨2⟩QED.** Use $\tau^2\ell=1$. The larger of the two one-way operator norms after multiplication by $\tau$ is exactly $d^{-1/4}$. Combine the other bounds by the triangle inequality.

**⟨1⟩4.** For every $|t|\le\tau$ the full bond has norm at most $2.005+2 d^{-1/4}$. The small-activity conclusion of the method of R7d is unavailable.

**Proof.** By the two cup identities and the marked hops of N (4.4), $S^{-1}(W_0)$ is the orthogonal sum of a unit-sized vacancy pair conversion and the mixed exchange of norm $1/\sqrt d$. The scalar on the turned side contributes $\eta rr^*$ of norm $1/200$. Use step 3. If (R7.6) holds with any positive vertical cost $\gamma\le f$, then $1+(2b/\gamma)F^2\le F$ requires $b\le f/8$. On this rule $b\ge4\tau\ge4/\sqrt{3\sqrt2}$ at the active parity, whereas $f\le4.005$. Even the parity mean $2\tau$ exceeds $4.005/8$. The four marked blocks with one vacancy are each single vacancy-index blocks, so splitting their coefficients further cannot reduce the triangle-inequality norm budget. This excludes the displayed convergence criterion in the stated marking and expansion, not all possible reorganisations.

### 8.3 Strict positivity of the turn at arbitrary strength

**Inputs.** Let $Y$ have a symmetric standard cup $r$ and dimension $D$. Suppose $T=T^*=T^\vee$, $S(T)\ge\eta1$ with $\eta>0$. No small perturbation or multiplicity restriction is imposed. Assume additionally that $\operatorname{ptr}^L_Y T$ is scalar only for the last assertion about $T^\circ$.

**Output R11.** The top eigenspace of $T$ in the full finite word algebra is a single unit line. Its spectral projection $E(T)$ has strictly positive turn. For scalar partial trace the same is true of $E(T^\circ)$.

**⟨1⟩1.** On $\operatorname{End}(YZ_0)$, for an arbitrary spectator object $Z_0$, use
$$
 \Phi_{Z_0}(B)=J^*(S(T)\otimes B)J,\qquad
 J=1_Y\otimes r\otimes1_{Z_0}:YZ_0\to YYYZ_0.
$$
It is trace self-adjoint. On a rectangular block $B:Ya\to Y$ for $Z_0=1\oplus a$ it is unitarily equivalent to postcomposition by $T$ on $\operatorname{Hom}(a,YY)$.

**Proof.** This is the single central cut of PR103.1 step 1 / ⟨2⟩1 and step 2 with no open-bond or wrapped terms. No central structure on $a$ enters that cut. Explicitly vectorise the block by $(1_Y\otimes B)(r\otimes1_a)$; unbending the action gives
$(r^*\otimes1_Y)(1_Y\otimes T)(1_{YY}\otimes B)(1_Y\otimes r\otimes1_a)$.
Use $S(T)=S^{-1}(T)$ and the inverse bend to obtain the displayed formula. For the entire algebra use the nested cup of $YZ_0$ and the same central pair with the other legs spectators.

**⟨1⟩2.** There is $A>0$ with $\Phi_1(A)=\lambda A$ for the top $\lambda>0$ of $\Phi_1$.

**Proof.** For $B\ge0$, $\Phi_1(B)\ge\eta\operatorname{Tr}_Y(B)1_Y$ by the contraction with $J$. In particular the top is positive. Its spectral projection preserves the positive cone by the exponential series for the positive-cone map $\Phi_1$, followed by taking the top limit. Since the cone spans, take a nonzero positive eigenmatrix and use the same lower bound to make it strictly positive. Normalise $\operatorname{Tr}_Y A^2=1$.

**⟨1⟩3.** In the whole algebra of step 1 every eigenvalue is at most $\lambda$, and the $\lambda$-eigenmatrices are exactly $A\otimes g$, $g\in\operatorname{End}(Z_0)$.

> **⟨2⟩1.** Set $P=A\otimes1_{Z_0}$, $C=P^{1/2}$ and
> $$
> W=\lambda^{-1/2}(S(T)^{1/2}\otimes C)J C^{-1},\qquad
> \Psi(F)=W^*(1_{YY}\otimes F)W .
> $$
> Then $W^*W=1$, and $\Psi$ preserves the faithful functional $\vartheta(F)=\operatorname{Tr}(P^2F)$.
>
> **Proof.** Use $\Phi_{Z_0}(P)=\lambda P$ and
> $\Psi(F)=\lambda^{-1}C^{-1}\Phi_{Z_0}(C F C)C^{-1}$. Move $\Phi$ to the factor $P$ by step 1 in the trace pairing with the latter expression.
>
> **⟨2⟩2.** If $\Psi(F)=F$, then $G=C^{-1}FC$ satisfies $(1_{YY}\otimes G)J=J G$.
>
> **Proof.** The defect square of $(1_{YY}\otimes F)W-WF$ is $\Psi(F^*F)-F^*F$. Its faithful expectation is zero by ⟨2⟩1. Cancel the invertible $S(T)^{1/2}$ on the first two outputs and the factors of $C$ in the resulting equality.
>
> **⟨2⟩QED.** Close the middle cup with $1_Y\otimes r^*\otimes1_{Z_0}$, obtaining $G=1_Y\otimes D^{-1}\operatorname{ptr}^L_Y G$. This commutes with $C$ and gives exactly the announced eigenmatrices after undoing the similarity. The norm contraction of $\Psi$ follows from the isometry $W$ and bounds all the eigenvalues after the similarity. Conversely $A\otimes g$ is plainly an eigenmatrix.

**⟨1⟩QED.** In the $a\to1$ block only $a=1$ can contribute at $\lambda$; there it gives the single vector $(1_Y\otimes A)r$. Its turn as a rank-one projection is a tensor of the positive invertible $A$ and its transpose by the two zigzags, hence strictly positive. Subtracting a scalar multiple of identity does not alter this projection, as required for $T^\circ$.

### 8.4 Finite tests, extensive gain and the new conjecture

**Inputs.** Use (R10.1)–(R10.3) with the fixed external bond $T(0)$ throughout the proof path. Write $\Lambda_N(t)$ for the unit heat top when $T(t)$ acts on the even links, $X=\sum_{j=0}^{N-1}Z_{2j}$, $L(t)=L(0)+tX$. Use all large even $N$.

**Output.** The remaining assertions of R10 hold. In particular there is $c_{\mathcal C}>0$ such that
$$
     \Lambda_N(\tau)-\max_{\rm joint}L(0)\ge c_{\mathcal C} N,\qquad
     N^{-1}\langle \tau X\rangle_\psi\ge c_{\mathcal C}-K/N^2
 \tag{R10.5}
$$
for $\|\psi\|=1$ with $\langle D_N\rangle_\psi\le K$.

**⟨1⟩1.** The two possible reflecting cuts give strictly positive unit half matrices, and the joint leading line is simple and in the unit puncture.

**Proof.** By §8.2 step 2 and R11 the finite PR103 tests hold for each individual bond. At either cut parity the two opposite bonds are identical and the internal bonds reflect to their transpose by the even number of cells. In PR103.1 steps 1–3 use that common cut bond. The successive boundary commutator at PR103.1 step 4 uses the centred top of the *actual* next bond, invertible after turn by R11 at either parity. Its iteration is unchanged. PR103.2 steps 1–5 then use the two cuts and the same internal commutator condition. The last centrality conclusion uses the vacancy and generation by $Y$. This proves the assertion, including on the entire variation.

**⟨1⟩2.** The energy bound (II) holds and all nonzero fixed word effects have positive lower expectations on bounded bands, uniformly in $t$.

**Proof.** Use internal bond $T(t)-(\eta/D)1$ and external bond $T(0)+(\eta/D)1$. The partial trace assertion and §8.2 step 2 give (R) of PR10, and the two scalar changes cancel exactly in the symmetric density. Apply T-B. For the local estimate take the polynomial for the top projection by multiplying $(x-\lambda_j)/(\lambda_1-\lambda_j)$ over all nonleading eigenvalues in all finite simple-output blocks. The degree is fixed and its coefficients are uniformly bounded by simplicity in R11 and compactness in $t$. The turned top projections have a common positive lower bound by continuity. In PR103.3 use the corresponding cut at each reduction, allowing both parities as in step 1. In its Dyson estimate all local norms and finite commutator constants are uniform on the compact path. This yields the short-word bound at every translate.

**⟨1⟩3.** There is a common $c>0$ with $\Lambda_N''(t)\ge cN$ throughout this variation.

> **⟨2⟩1.** The variance of $X$ is at least $c' N$ in the unit ground.
>
> **Proof.** The nonzero Hermitian $Z$ changes occupied parity. Its projections onto the two extremal eigenvalues $\pm\|Z\|$ are nonzero and by step 2 have probabilities bounded below. Thus each one-link variance is bounded below. For distinct even links use the reflection between them as at N 631–638. They are in opposite open halves in one of the positive vectorisations of step 1, and $Z^\vee=Z$. The covariance of the centred links is the trace of the square of a Hermitian matrix $A^{1/2}(Z-\omega(Z))A^{1/2}$ with the appropriate half-ring padding. It is nonnegative. Sum over the links.
>
> **⟨2⟩2.** With $H=\Lambda_N(t)-L(t)$, unit ground $\Phi$, and $\xi=(X-\langle X\rangle)\Phi$, one has $\langle\xi,H\xi\rangle\le C N$.
>
> **Proof.** Use the double commutator as at N 656. Each internal heat term overlaps one of the disjoint insertions and each external heat term overlaps two. The norm estimate of §8.2 step 4 supplies the uniform constant.
>
> **⟨2⟩QED.** Differentiating the simple isolated top eigenvalue twice gives $\Lambda_N''(t)=2\langle \xi,H^{-1}\xi\rangle$ on the complement of the ground, by differentiating the eigenvector in the orthogonal gauge. Cauchy–Schwarz bounds this below by $2\|\xi\|^4/\langle\xi,H\xi\rangle$. Apply both substeps. No uniform bound on the inverse has been assumed.

**⟨1⟩QED.** The global parity of marked occupancy, counting also the occupied unit if present, sends $L(t)$ to $L(-t)$ and fixes $L(0)$. Thus $\Lambda_N'(0)=0$. Integrate step 3 twice and use step 1 at zero. Subtract the joint upper bound for $L(0)$ on any vector of the stated energy. This gives (R10.5) with $c_{\mathcal C}=c\tau^2/2$ and completes R10.

**Proposed conjecture.** The single finite prescription (R10.3) passes PR1 on every sufficiently large even number of cells for every nontrivial unitary fusion category. In addition, for some simple $z$ with $\operatorname{Hom}(Fz,1)=0$ and some fixed $t_0>0$, the mixed charged test (R5.3) has positive lower limit with
$$
      B_{m,N}=-\frac{\tau N}{2}\sum_{j=0}^{N-1}e^{2\pi i m j/N}
                                 (Z_{2j}+Z_{2j+2}).
$$
Require also the positive-heat tail condition from §5 at that time, in the unit and the tested sector. For specificity, a sufficient version is boundedness of the sum of the two squared Hilbert–Schmidt norms $\|e^{-t_0 D/4}B_{m,N}e^{-t_0D/4}\|_2^2$, $m=\pm1$, in each of those two labels using the ordinary Hilbert-space trace. This is an extra falsifiable requirement. The universal statement R5 was only for total energy. The conjecture supplies no continuum spectrum and no coupling depending on ring size. The interaction has no conserved clock readout.

**What is open.** There is no proof that this larger junction selects a continuous transition. A single large local norm can still describe a massive or coexisting phase. The first unproved estimate here is the uniform scaled joint gap or an equivalent sufficient unit-ring certificate together with its extra hypotheses. Heat growth, preparation, and the speed remain open, as does the mixed charged test. In particular the previous winding proof used the extra sign and does not apply to this smaller site. The strong rule is deliberately one alternative surviving the *specific* R7d convergence test; the charged comparison R5 and the no-go results above are the proved implications proposed for review.


## 9. A second falsification. The strong rule is massive on the coherently phased regular heights at high rank

The original 816-line pin, through §8, has SHA-256 `39911621ec0b3ccb9d85dd94416b81c661cc5229226ce3f49a60c6c1f55c3991`. The purpose of preserving it is to identify exactly which conjecture is falsified. Its local estimates survive. This obstruction differs from R7. Here the large four-leg block produces a high-energy penalty on nonuniform **height** states. The proof is uniform over all sufficiently large finite groups, abelian or otherwise, in the unphased pointed presentation. It does not claim uniformity in a nontrivial associator.

### 9.1 A dimension-independent stability lemma

**Inputs.** On finite periodic tensor-product chains of arbitrary on-site dimensions let $\Omega=\bigotimes_j\Omega_j$ be a product of unit vectors, $P_j=1-|\Omega_j\rangle\langle\Omega_j|$ on one site, and $G=\sum_j G_j$ a sum of Hermitian interactions with supports of diameter bounded by $r$ at their respective sites and norms at most $M$. Suppose
$$
          G\Omega=0,\qquad G\ge g\sum_j P_j
$$
for $g>0$ independent of length and dimensions. Take $V=\sum_j V_j$ with the same range bound and $\|V_j\|\le\epsilon$.

**Output R12.** For $\epsilon\le\epsilon_0(g,r,M)$, with a strictly positive constant independent of all dimensions and the length, $G+V$ has a simple lowest eigenvalue and gap at least $g/2$ above it.

**⟨1⟩1.** The following propagation bound is dimension independent. For a time-dependent Hermitian interaction $\sum_X K_X(s)$ on intervals let
$$
 a_p=\sup_{s,i}\sum_{X\ni i}|X|\|K_X(s)\|(1+\operatorname{diam}X)^p .
$$
If the associated unitary $U$ is generated by $i\sum_X K_X(s)$, an initially supported $A$ on $S$ and $B$ on a disjoint set $T$ satisfy
$$
 \|[U(s)^* A U(s),B]\|\le
  2 |S|\|A\|\|B\| e^{2a_p |s|}
           (1+\operatorname{dist}(S,T))^{-p} .                     \tag{R12.1}
$$
With the exponential weight $e^{\operatorname{diam}X}$ throughout, the final distance factor can instead be $e^{-\operatorname{dist}(S,T)}$.

**Proof.** In differentiating the commutator only the $K_X$ meeting $S$ enter the derivative of the evolved $A$. By the Jacobi identity separate the commutator of the evolved sum of these terms with the quantity being bounded. Its propagator preserves operator norms. The other terms cost at most $2\|A\|$ times the integrals of the commutator norms for the evolved $K_X$. Iteration as in L83.2 steps 1–2 gives paths of successive overlapping supports joining $S$ to $T$. For the time-dependent iteration one applies the bound to a fixed observable $K_X(s')$ at its evaluation time $s'$, with the preceding evolution from time zero. Along a path the product of the displayed weights is at least the weight of the distance traversed. The sum of norms of paths of length $l$ with those weights is bounded by $|S|a_p^l$, charging the choice of the next intersection site to the cardinality of the preceding support. Integrating gives $|s|^l/l!$. The same path bound controls the vanishing remainder. This proves both estimates without a dependence on $|T|$.

**⟨1⟩2.** On any parameter interval $0\le s\le s_0\le1$ where $G(s)=G+sV$ has simple bottom and gap at least $g/2$, there is a unitary $U_s$ transporting the product ground to the ground of $G(s)$, with
$$
 U_s^*G(s)U_s=G+\sum_X B_X(s),\qquad
 \sup_i\sum_{X\ni i}|X|^2\|B_X(s)\|\le C\epsilon.                   \tag{R12.2}
$$
One may take the $X$ to be intervals shorter than half the ring or the full ring. Constants depend only on $g,r,M$, for $\epsilon\le1$.

> **⟨2⟩1.** A self-adjoint generator $K(s)$ for $U_s'=iK(s)U_s$ with $U_0=1$ is
> $$
> K(s)=\int_{\mathbb R}F(t)e^{itG(s)}V e^{-itG(s)}\,dt,\qquad
>      \int F(t)e^{it\omega}\,dt=i(1-\chi(\omega))/\omega,
> $$
> where the smooth even real $\chi$ equals one near zero and vanishes on $|\omega|\ge g/2$.
>
> **Proof.** For the real even inverse Fourier transform $k$ of $\chi$, take $F(t)=\operatorname{sgn}(t)\int_{|t|}^{\infty} k(u)\,du$. Then $F'=\delta_0-k$ in distributions and $F$ has all absolute moments finite by integration by parts for $k$. This gives the indicated transform. On a ground-to-excited matrix element $iK(s)$ multiplies $V$ by the negative inverse energy difference, the derivative of the ground vector in the orthogonal gauge by differentiating its eigenvalue equation. The ground-to-ground entry is zero. This proves transport.
>
> **⟨2⟩2.** The generator has a decomposition into terms centred at $j$, of radius $R+r$ and norms at most $C_l\epsilon(1+R)^{-l}$ for every desired fixed $l$.
>
> **Proof.** For each evolved $V_j$ take the normalised partial-trace conditional expectation onto the radius $R+r$ interval. Its difference in norm from the evolved operator is bounded by the supremum of commutators with complement unitaries, by averaging their conjugations. Use the exponential bound of step 1 with $G(s)$ for $|t|\le c R$, taking $c$ small enough for exponential spatial decay. Outside this time interval use $2\epsilon$ and the arbitrarily high moments of $F$. Integrate and then difference successive conditional expectations. The resulting shell estimates are independent of dimension. At a radius covering the ring the conditional expectation is identity.
>
> **⟨2⟩3.** Equation (R12.2) holds.
>
> **Proof.** The derivative of the conjugated Hamiltonian is $U_s^*(V+i[G(s),K(s)])U_s$. Before conjugation the commutator has the shell estimate of ⟨2⟩2 with arbitrary powers, since at most $C(R+1)$ terms of $G(s)$ meet a shell and the enlargement is bounded. The interaction $K(s)$ has bounded $a_p$ for every fixed $p$ by ⟨2⟩2 and one-dimensional interval counting. Apply the polynomial version of step 1 to each shell in the derivative, and difference the conditional expectations on further enlargements of radius $l\ge0$. This gives a bound
> $C_{p,q}\epsilon(1+R)^{-q}(1+l)^{-p}$
> with arbitrary fixed $p,q$, absorbing the shell cardinality into the initial decay. At any specified site the number of possible centres of a radius $R+l+r'$ interval is at most $C(1+R+l)$ for fixed $r'$. Promoting terms of size at least half the ring to full support increases this count and the cardinality bounds by at most fixed factors. With $p,q\ge8$ the sum weighted by $|X|^2$ is finite and bounded by $C\epsilon$. Integrate in $s$ and group equal supports.
>
> **⟨2⟩QED.** The construction uses only the gap on the given parameter interval and the stated uniform data.

**⟨1⟩3.** For a Hermitian sum $B=\sum_X B_X$ as in (R12.2) with $B\Omega=b\Omega$, one has
$$
   |\langle\psi,(B-b)\psi\rangle|
                 \le C'\epsilon \sum_j\langle\psi,P_j\psi\rangle .
                                                                    \tag{R12.3}
$$

> **⟨2⟩1.** After subtracting the individual vacuum expectation from $B_X$, its part between two copies of $1-P_X^0$, where $P_X^0$ is projection onto the product vacuum on $X$, satisfies the claimed bound upon summation.
>
> **Proof.** Its norm is at most $2\|B_X\|$ and $1-P_X^0\le\sum_{j\in X}P_j$. The vacuum-to-vacuum block is zero.
>
> **⟨2⟩2.** The sum of the remaining off-diagonal blocks can be rewritten as a sum of vacuum-annihilating blocks at cost at most $2|X|^2\|B_X\|$ for each original support.
>
> **Proof.** Write the outgoing column as $|w_X\rangle\langle\Omega_X|$ where $w_X=(1-P_X^0)B_X\Omega_X$. Resolve the commuting site projections into their exact nonempty defect sets. For each such set choose its shortest containing cyclic interval $J$, breaking ties in a fixed order on the whole ring. For a support shorter than half the ring the hull is uniquely inside it, and for full support it is also contained. Group the orthogonal pieces by $J$. Then
> $$
>       w_X=\sum_{J\subseteq X} w_{X,J}\otimes\Omega_{X\setminus J},
>          \qquad\sum_{X\supseteq J} w_{X,J}=0.
> $$
> The second identity is the projection of $(B-b)\Omega=0$ onto the fixed-hull subspace, removing the outside product vacuum. Each summand is orthogonal to $\Omega_J$ and has norm at most $\|B_X\|$. Thus the full outgoing-column sum is unchanged on replacing
> $$
> |w_{X,J}\rangle\langle\Omega_J|\otimes P^0_{X\setminus J}
> \quad\text{by}\quad
> |w_{X,J}\rangle\langle\Omega_J|\otimes(P^0_{X\setminus J}-1)
> $$
> with identities outside $X$. Both this operator and its adjoint kill $\Omega_X$. The number of possible hull intervals is at most $|X|^2$, also on a full ring. Add the adjoints.
>
> **⟨2⟩QED.** Apply the projection bound of ⟨2⟩1 to ⟨2⟩2 and use (R12.2).

**⟨1⟩QED.** On the interval of step 2, the sum in (R12.2) has $\Omega$ as an eigenvector. Step 3 gives a gap at least $g-C'\epsilon$ by the lower bound on $G$. Choose $\epsilon_0\le1$ with $C'\epsilon_0<g/2$. By continuity of the ordered finite-dimensional eigenvalues the interval can never reach a first gap of $g/2$. Start at $s=0$ and continue to $1$. All constants used before continuity were independent of the ring and of on-site dimensions.

### 9.2 The strong rule in regular height coordinates

**Inputs.** Take any finite group $G$ of order $m\ge3$, the untwisted category $\mathrm{Vec}_G$ with literal group multiplication and canonical positive inclusions in the one-dimensional fusion spaces. Use the actual corresponding choice in (R10.1), with the ordinary group cups. The reversal and conjugate choices then preserve the specified positive inclusions. Set $d=m-1$ and $D=m$. Use the physical closed height ring of PR1 §1. No step assumes commutativity of $G$.

**Output R13.** For all sufficiently large $m$ and all sufficiently large even cell counts, the closed-height Hamiltonian of (R10.3) has a simple vacuum and a positive microscopic gap bounded below independently of both $m$ and ring length. This falsifies the unqualified all-input conjecture at the 816-line pin, without challenging its finite tests.

**⟨1⟩1.** The closed ring is an ordinary tensor product of $2N$ copies of $\mathbb C^m$, with the orthonormal basis of height lists $(h_j)$. The one-site word label between heights $h_j,h_{j+1}$ is $h_j^{-1}h_{j+1}$. On three consecutive heights write the outer labels $l,r_0$ and the middle label $x$. Put
$$
   |+\rangle=m^{-1/2}\sum_{x\in G}|x\rangle,\qquad
   p=|+\rangle\langle+|,\qquad P=1-p .
$$
On every such block the contribution of the four-leg term of (R10.2) is
$$
 \frac{1}{d-1}\sum_{\substack{x,y\notin\{l,r_0\}\\x\ne y}}
                                  |y\rangle\langle x| .             \tag{R13.1}
$$

> **⟨2⟩1.** Here $f_\sigma$ has coefficient $d^{-1/4}/\sqrt{d-1}$ on each nonidentity pair with product $\sigma\ne1$, $\ell=d^{-1/2}$ and $\tau=d^{1/4}$.
>
> **Proof.** There are $d$ nonunit labels, each with $d-1$ nonunit pair realisations. Insert this in (R10.1). On a fixed left or right leg the partial trace sums $d-1$ squared coefficients and is diagonal in the distinct group labels.
>
> **⟨2⟩2.** Under the inverse turn, the nonunit product condition for the two occupied strands of $W_2$ becomes $x\ne y$.
>
> **Proof.** The original direct input and output pairs are $(l^{-1}x,x^{-1}r_0)$ and $(l^{-1}y,y^{-1}r_0)$. The two pairs tested in $W_2$ are $(x^{-1}r_0,r_0^{-1}y)$ and $(x^{-1}l,l^{-1}y)$ by the inverse cup formula A24.1. Both products equal $x^{-1}y$. Occupancy of all four legs means the displayed exclusions. The group cups and inclusions contribute coefficient one in this gauge.
>
> **⟨2⟩QED.** Multiply the squared coefficient by $\tau^2$ to obtain (R13.1). The path basis and the wrapped update follow from L3 §2 and the untwisted group rule, all simple dimensions being one.

**⟨1⟩2.** Uniformly in the outer labels and either parity, the direct heat link differs in operator norm by $O(d^{-1/4})$ from
$$
       p_j+B_j+\tfrac1{200}C_j ,
 \tag{R13.2}
$$
where $j$ is the middle height, $P_{\rm out}=P_{j-1}P_{j+1}$, and
$$
 B_j=P_{\rm out}
   \left(\sum_a |a,a\rangle\langle a,a|_{\rm out}
                \otimes(P|a\rangle\langle+|+|+\rangle\langle a|P)_j\right)
              P_{\rm out},\qquad
 C_j=P_{\rm out}
   \left(\sum_a |a,a\rangle\langle a,a|_{\rm out}\otimes p_j\right)
              P_{\rm out}.
$$
The final norm comparison is on the full three-site spin space.

> **⟨2⟩1.** Equation (R13.1) differs from $p_j$ by $O(d^{-1/2})$ in each outer block.
>
> **Proof.** Remove at most two coordinates from the uniform vector, at cost $\sqrt{2/m}$ in norm before renormalising. The diagonal subtraction and the change from $1/m$ to $1/(d-1)$ each have operator norm $O(1/m)$ in the indicated expression.
>
> **⟨2⟩2.** On the equal outer heights $a,a$, the remaining cup exchange before compression of the outer legs is $|a\rangle\langle u_a|+|u_a\rangle\langle a|$ with $u_a=d^{-1/2}\sum_{x\ne a}|x\rangle$. On unequal heights it vanishes. The mixed hop has norm at most $1/\sqrt d$, and the extra $\eta rr^*$ is exactly $\tfrac1{200}p_j$ on equal outer heights and zero otherwise.
>
> **Proof.** These are the direct vacancy exchange, occupied hop and full cup in §8.2 step 4, using the three heights of step 1. In particular a total unit word means equal outer heights, and the unnormalised full cup there is $\sum_x |x\rangle$.
>
> **⟨2⟩3.** Replacing $u_a$ by $|+\rangle$ and $|a\rangle$ by $P|a\rangle$ costs $O(m^{-1/2})$ on the whole block diagonal. Compressing the two outer legs by $P_{\rm out}$ costs $O(m^{-1/2})$.
>
> **Proof.** The first differences are uniform in $a$. If $E=\sum_a|a,a\rangle\langle a,a|$, one has $E(p\otimes1)E=E/m=E(1\otimes p)E$. Thus $\|(1-P_{\rm out})E\|\le\sqrt{2/m}$. Apply on both sides of the bounded diagonal operators.
>
> **⟨2⟩QED.** The trivalent term itself is bounded by $2d^{-1/4}$ by (R10.4). Combine the estimates. The auxiliary compression is a comparison of operators on the original spin space; it does not reduce the actual physical Hilbert space.

**⟨1⟩3.** The comparison Hamiltonian
$$
          G=\sum_j \left(P_j-B_j-C_j/200\right)
$$
annihilates the product $|+\rangle^{\otimes 2N}$ and satisfies $G\ge\tfrac1{10}\sum_j P_j$ uniformly.

> **⟨2⟩1.** Write $F_j=P_{j-1}P_{j+1}$ and $E_j$ for the projection that the two commuting binary projections $P_j,P_{j+2}$ have different values. Then $B_j=F_jB_jF_j$, $\|B_j\|\le1$, and $B_j$ exchanges the two $E_j$ subspaces.
>
> **Proof.** In each uncompressed outer block the central matrix is off-diagonal between $p_j$ and $P_j$ with norm $\|P|a\rangle\|\le1$. Outer compression preserves these properties and does not touch $j+2$ on the lengths under consideration. The exchange assertion means both diagonal blocks vanish.
>
> **⟨2⟩2.** In any unit vector put $r_*=\sum_j\langle P_j\rangle$, $f_*=\sum_j\langle F_j\rangle$. Then
> $$
> \sum_j\langle B_j\rangle
>       \le\min\{f_*,\,2\sqrt{2(r_*-f_*) f_*}\}
>       \le\tfrac89 r_* .
> $$
>
> **Proof.** The first bound is support and norm. For the second use the exchange in ⟨2⟩1 and Cauchy–Schwarz with $F_j E_j$ and $F_j(1-E_j)$, summing over $j$. Their probabilities sum respectively to at most $\sum_j\langle E_j\rangle=2(r_*-f_*)$ and $f_*$. The minimum is at most $8r_*/9$ by separating $f_*\le8r_*/9$ from its complement.
>
> **⟨2⟩QED.** $0\le C_j\le F_j$, and $f_*\le r_*$. Thus $G\ge(1/9-1/200)\sum_j P_j$. Each term kills the displayed product vector.

**⟨1⟩QED.** Subtracting a scalar per site, the microscopic Hamiltonian differs from $G$ by finite-range terms tending to zero uniformly in norm by step 2. Step 3 and R12 apply with $g=1/10$ and bounded local constants independent of group size. The closed ring consequently has a simple bottom and a microscopic gap at least $1/20$ for all sufficiently large $m$ independent of the size. Its unit component is the true unit maximum of R10. A nonunit closed label exists by L3 §2, since the rank exceeds one, and is thus confined. Equivalently a PR1 limit with nontrivial centre would require unit excitations at bounded scaled energy by PR2 V5. Either contradicts full PR1.

**Interpretation.** The proof refers to the canonical coherent splitting phases specified in §9.2. Coherent sums here create the uniform-height projection (R13.1). Arbitrary phase choices need not do so. The result gives no computed group threshold because the perturbation radius in R12 is existential. The earlier threshold $10^8$ in R7 is unchanged; it concerns a different prescription.


## 10. The remaining selection conjecture and the exact missing step

The two negative results force different choices of interaction. Small junctions can make a charged strand too costly to traverse a cylinder. Increasing the rank-one junction coherently can instead penalise nonuniform modes of the regular heights. Moving one coefficient to the boundary of these two failed regimes need not produce a conformal theory. PR66 §1 is a sufficient certificate for a separated massive band. Its coexistence construction shows why failure of a certificate on a path cannot be read as a critical point.

Here is **one surviving conjecture**, stated as a compact finite-size selection problem. The explicit proposals in A §11 and §8.4 above are superseded, rather than reinterpreted as claims about a different coefficient.

**Family.** Take the finite site $Y=0\oplus U$ of §8.1 and the cell $Y^2$. Vary two Hermitian, transpose-invariant two-site heat bonds $A,B$ of norms at most one with $S(A),S(B)\ge0$ and $S(A)r=0$. Use the actual symmetric density $h_j=-B_{2j+1}-(A_{2j}+A_{2j+2})/2$ of PR68 §1. The variational family is compact in a finite real vector space specified by the category. It includes independent matrices, including phases, in the nontrivial channel blocks. There is no prescribed proportionality between the splitting strengths and the full four-leg couplings. Overall positive rescaling fixes the norm budget. A scalar on the internal bond can be transferred to the external bond as at R10 without changing the physical density.

Let $Q(T)$ retain, in a heat bond $T$, the mixed-to-double and reverse occupied blocks with at least two of the three occupied simple labels nonunit. For a nonpointed category further require that the ordered pair of children has more than one simple output counting multiplicities. For a pointed input retain the nontrivial product transitions, including the marked occupied unit when present. This is a fixed real linear operation in the supplied marked decomposition. Write $B^{\rm br}_{m,N}$ for the PR1 nonzero harmonics of the resulting contribution to $h$, retaining its sign. Define $Z_{z,N}(s)$ and $C_{z,N}(t;E,B^{\rm br})$ as in §5, and write $W_N(s)=\sum_z d_z Z_{z,N}(s)$.

**Conjecture.** For every nontrivial unitary fusion category there exist fixed positive $b,t,\delta,L$, one proper arc $I$, one simple $z$ with $\operatorname{Hom}(Fz,1)=0$, one even lower size $N_0$ and one nonincreasing sequence $r_N\downarrow0$, such that the following finite constraints are feasible for **every** upper cutoff $M\ge N_0$. A single bond pair is required over the entire list $N_0\le N\le M$ of even cell counts. It may depend on the cutoff at this finite stage.

1. The joint thermal purity $W_N(2b)/W_N(b)^2$ is at least $1/2+\delta$. The left side of PR68 §4 (T) at that individual length, with $I_1=I$ and the same $b$, is at least $1/2+\delta$.
2. With the five unit measurements of PR68 §2 (V), one has $F_N\le r_N$, $J_N\ge\delta$, and for each pair of tested sizes
$$
       (A_N+A_{N'})(Q_N+Q_{N'})-(J_N+J_{N'})^2
                                \le r_{\min(N,N')}.
$$
Here $A_N,Q_N$ are the static numbers of that test, not the bond $A$ or the operation $Q$.
3. Deleting the selected branch from both parities lowers the joint heat top by at least $\delta N$. In the unit and the chosen charged label require
$$
 \sum_{m=\pm1}\|e^{-tD/4} B^{\rm br}_{m,N} e^{-tD/4}\|_2^2\le L
$$
using the ordinary Hilbert-space trace in the respective label. Finally require
$$
 Z_{z,N}(2t)\,
   |C_{z,N}(t;E,B^{\rm br})-C_{1,N}(t;E,B^{\rm br})|
                       \ge\delta .
$$

The last constraint is deliberately unnormalised in the tested charged sector. It rules out an apparent signal obtained solely by conditioning on a thermally absent sector. This is a stronger question than PR0. In particular a generic relevant microscopic field need not obey the boundedness demanded of this subinteraction.

**Conditional output R14.** Feasibility with those fixed data gives one pair passing all four PR1 conditions and the sector-sensitive branch test with positive heat on both intermediate states. The test on the branch is imposed separately. No implication from the other conditions is used.

**⟨1⟩1.** Each finite-cutoff feasible set is closed within the compact bond family.

**Proof.** By PR10 T-A the common subtracted energy is nonnegative. At any length with the first purity constraint, $W_N(b)\le (1/2+\delta)^{-1}<2$ since the weighted numerator is at most $W_N(b)$. It contains the unit ground term one. Thus all other scaled energies have a uniform strictly positive lower bound, including any other unit eigenvalue, since $d_z\ge1$. The ordered lowest unit eigenvalue and the purities are continuous in the two finite matrices. On that closed purity sublevel for $W_N(b)$ the unit eigenprojection and the reduced inverse used in (V) are continuous as well. Choose $N_0$ large enough for every tested sector to be present kinematically, possible by generation and the unit. All displayed heat and trace constraints are then continuous, as is the maximum after deletion.

**⟨1⟩2.** One pair satisfies every constraint on the full schedule.

**Proof.** The sets in step 1 are nested, since the same constants and error sequence are used. Apply compactness to the nonempty sets.

**⟨1⟩3.** All PR1 tests hold on that schedule.

**Proof.** The first joint purity gives the joint gap and heat growth by PR10 T-C steps 1–2. PR67.3 steps 1–2 give (I) from (T). PR59.3 supplies bounded energies on every puncture, without assuming the wave or stress. PR10 T-B supplies (II) for the actual symmetric density. The unit gap and the static constraints supply (III) by PR63.5 steps 1–2 at the one speed $\tfrac13\lim\sqrt{J_N/Q_N}$. All these uses require the full even schedule, provided by step 2.

**⟨1⟩QED.** The sector heat at $2t$ is uniformly bounded above by the heat growth just obtained. Thus the unnormalised lower bound gives a positive difference in the normalised mixed response. The shorter-time squared Hilbert–Schmidt bound removes the high-energy tails at time $t$ by factoring the extra dampings at the two ends and applying Cauchy–Schwarz with (II) and heat growth, as in R5 step 1. The deletion cost holds on every size by step 2. PR1 §2 now supplies the two physical nets, their ordered inclusion, products, sectors and physical time on joint subsequences. No claim is made of whole-sequence marked comparison.

**Why this is still open.** Compactness proves the implication, not feasibility. The first substantive task is to get strictly positive margins on the same pair simultaneously for the joint purity and the charge-sensitive thermal response over arbitrarily many lengths. The argument does not give a finite stopping rule for the cutoff, a way to compute a limiting pair from finitely many checks, or an all-category analytic selection. A gapped phase of R7 or R13 fails the required simultaneous margins by the conditional implication. A nearly degenerate extra phase fails the joint purity, and the thermal arc comparison is needed independently for a bounded-energy hidden component. The separate wave test is retained to exclude different surviving velocities. These exclusions supply no positive lower bound for the minimax problem. I have not established the requested general PR0 construction.

**Signed conclusion.** Independent Astra check, 22 December 2026. My conclusions on N §2 and NC C1 are the signed and qualified ones in §§1 and 7. The repairs and new estimates R1–R14 are proposed for cross-model review. NF's uncharged overlap is a viable warning after the density correction in R4. The charged first-harmonic identity R5 is universal under PR1. The two massive regimes R7 and R13 are distinct and leave the general selection question open.

# Can repeated quarter-turn averaging and a wider imaginary-time step select a branching Hamiltonian?

**PR124 · Proposal · 22 December 2026.** Proposals by GPT-6.3 Astra. [PR125](spatial.md) introduces spatial blocking and [PR126](physical.md) asks what physical fidelity then requires. All new results await a different-model review. [Guide and source provenance](README.md) · [Claim register](../../README.md)

The scale in this note is the width of one heat face. No spatial block is discarded. For the main estimate read §§1 and 11. Section 5 gives an additional case of automatic balance, and §6 treats attraction. The tunable-width fixed point in §§2–4 and 9 has extensive hopping and genuine trivalent activity but fails the joint gap. Sections 7–8 give single-width constructions and finite-size estimates. Section 10 separates face and transfer symmetries.

## 1. Balanced doubling has just one strictly positive fixed ray

**Inputs.** Use a nontrivial unitary fusion category in [A1 §§1–2, A2](../../annulus-lattice.md) conventions. Take a symmetrically self-dual site $Y$ containing the unit and generating, with common standard cup $r:1\to YY$. Put $D=d_Y\ge2$, $U=rr^*$, $p_0=U/D$, and let $I$ be the identity of $YY$. Use the unnormalised spherical trace $\operatorname{tr}$ and its Hilbert norm. Read $S$ as the rightward turn of [A24 §1](../../turned-strip.md). We use $S(I)=U$, $S(U)=I$, $S^2(X)=X^\vee$ (nested transpose), $S^4=1$, $S(X)^*=S^{-1}(X^*)$, and the trace Hilbert isometry of the turn, by [PR20 §1 step 4](../cut-bonds.md) and [PR79 §1 step 1](../twist-determinant.md). Write
$$
 E=\{X=X^*\in\operatorname{End}(YY):SX=X\},\qquad
 \Pi=\tfrac14(1+S+S^2+S^3).
$$
On Hermitian elements $\Pi$ is the orthogonal projection to the real space $E$. In particular $\Pi(F^s)=(F^s+S(F^s))/2$ for $F\in E$ positive definite and real $s$, since transpose preserves powers. Write *balanced* for $Fr$ proportional to $r$. For $F\in E$ this says that both one-strand partial traces are scalar, by A24.1 at depth zero (or directly by bending $S(F)r$).

**Output 1.** Suppose $F\in E$ is strictly positive in every simple block and balanced. Then
$$
                      \Pi(F^2)\ \propto\ F
                 \quad\Longleftrightarrow\quad F\ \propto\ I+U ,
$$
with positive proportionality constants. This conclusion needs no logarithmic reflection hypothesis.

**⟨1⟩1.** For $B=B^*=B^\vee$ with $S(B)\ge0$ and $Br=k r$, every eigenvalue of $B$ has modulus at most $k$. If $S(B)>0$, the eigenvalue $k$ on $r$ is simple and all other eigenvalues have modulus strictly less than $k$.

> **⟨2⟩1.** On $\operatorname{End}(YY)$ the operator of a bond $B$ at the middle of the four-site unit word, in half-word coordinates, is a positive map $\Phi$ with $\Phi(I)=kI$.
>
> **Proof.** The unit vectorisation of [PR103 §1 step 1 / ⟨2⟩1 and step 2](../branching-turn.md) gives
> $$
> \Phi(C)=J^*(S(B)\otimes C)J,\qquad J=1_Y\otimes r\otimes 1_Y .
> $$
> This single-cut identity needs only the indicated transpose and zigzags. For $C=I$ the middle pair of the nested cup is $r$, giving the claim. Positivity follows by compression.
>
> **⟨2⟩2.** Every eigenvalue of $B$ occurs in this representation and has modulus at most $k$.
>
> **Proof.** For a nonzero spectral projection $Q$ of $B$, the vector $(1\otimes Q\otimes1)(r\otimes r)$ has squared norm $\operatorname{tr}(Q)>0$ by the two traces. A real eigenvalue of the represented action has a nonzero Hermitian eigenmatrix, since the map preserves adjoints. Apply $\Phi$ to $-\|C\| I\le C\le\|C\| I$ for such an eigenmatrix.
>
> **⟨2⟩QED.** For the strict case choose $\varepsilon>0$ with $S(B)-\varepsilon I\ge0$. Apply ⟨2⟩2 to $B-\varepsilon U$ whose eigenvalue on $r$ is $k-\varepsilon D$. On $1-p_0$ it agrees with $B$. This gives the strict conclusion.

**⟨1⟩2.** Normalise $Fr=r$ and put $\Pi(F^2)=\lambda F$. Then $0<F\le I$, the largest complementary eigenvalue $u$ lies in $(0,1)$, and
$$
       \operatorname{tr}F=D,\qquad 2\lambda=1+\mu,\qquad
                    \mu=\operatorname{tr}(F^2)/D .
$$

**Proof.** Use step 1 with $B=F$. For any $X$ the trace identities $\operatorname{tr}(SX)=r^*Xr$ and $r^*S(X)r=\operatorname{tr}X$ follow by the closure in [A27 §2 step 1](../../turned-heat.md), which uses no simplicity. Apply them to $F$ and $F^2$.

**⟨1⟩3.** For every real $t$ one has
$$
                (1-u)(\mu-u-2t)+Dt^2\ \ge\ 0 .
$$

**Proof.** Turn the positive square and use the fixed point equation,
$$
 B=S((F-tI)^2)=(1+\mu-2t)F-F^2+t^2 U.
$$
It is Hermitian and transpose invariant, with $S(B)=(F-tI)^2\ge0$. On $r$ it acts by $\mu-2t+Dt^2$. On a complementary $u$-eigenvector it acts by $(1+\mu-2t)u-u^2$. Compare by step 1.

**⟨1⟩QED.** At $t=(1-u)/D$, step 3 gives
$$
             u\le\frac{\operatorname{tr}(F^2)-1}{D-1}
               =\frac{\operatorname{tr}((I-p_0)F^2)}
                       {\operatorname{tr}((I-p_0)F)}\le u.
$$
All complementary eigenvalues equal $u$ by faithfulness and strict positivity. Step 2 gives $u=(D-1)/(D^2-1)=1/(D+1)$. Conversely $U^2=DU$ gives $\Pi((I+U)^2)=(D+3)(I+U)/2$.

**Scope.** The balance condition is an input to Output 1. Merely conjugating by four leg weights also changes the contraction on the joined legs. A classification of a rule that rebalances after every square requires its own argument.

## 2. A tunable real width gives an exact, branching fixed ray

**Inputs.** Let $w$ be the sum of all simples of the input, one of each. Use standard cups $R:1\to w\bar w$ and $\bar R:1\to\bar w w$ in the [A47 §1](../../torus-words.md) orientation. Take the actual site, its dimension, its unit inclusion, and its common standard cup to be
$$
 Y=w\bar w,\qquad d=d_w\ge2,\qquad D=d^2,\qquad v=R/\sqrt d,\qquad
 r=(1_w\otimes\bar R\otimes1_{\bar w})R.
$$
Write
$$
 J=1_w\otimes(\bar R/\sqrt d)\otimes1_{\bar w}:Y\to YY,\quad
 P=JJ^*,\quad V=U/D=p_0,\quad F_c=I+U+cP\quad(c>0).
$$
Use $E,\Pi$ of §1, and consider the projective iteration $F\mapsto\Pi(F^s)$ on positive turn-invariant faces, with a fixed real $s>1$ wherever defined. A scalar factor on $F$ shifts the generator by a scalar. Replacing $F$ by $F^s$ changes the width of that face alone.

**Output 2.** For every sufficiently large $c$ there is $s=s(c)\in(1,2)$ with $\Pi(F_c^s)\propto F_c$. The exponent is then held fixed during iteration. These rays are repelling along their one-parameter family. For all $c>0$ the face is strictly positive and turn-invariant. Its logarithmic heat generator $T=\log F_c$ satisfies
$$
 T=\alpha P+bV,\qquad \alpha=\log(1+c),\quad b=\log(1+D/(1+c)),
 \qquad S(T)=\alpha P+(b/D) I>0.                       \tag{2.1}
$$
In particular $S(e^{tT})>0$ at every $t>0$. There is an analogous positive turn for each open even strip of the summed heat generator, at every $t\ge0$. This prescription uses no braiding on $Y$.

**⟨1⟩1.** The site is symmetrically self-dual, generates and contains the unit. The map $J$ is isometric, $Jv=r/d$, $S(P)=P$, and $PV=VP=V$.

**Proof.** The nested cups are those of A47.1 step 1 with $u=w$, in the one-object rigid 2-category case. Their equality uses the dual pair of cups even for pseudoreal summands. Since $\bar w$ contains the unit, $w$ embeds in $Y$. The norm and the displayed vacuum identity follow by contraction. For the turn either use the two four-leg resolutions in A47.1 step 1 with $\mu=J^*$ or use A24.1 on $Y=w\bar w$. The middle bond is the normalised cup $\bar R\bar R^*/d$ on $\bar w w$. Its turn is $1_{w\bar w}/d$, with outer embedding $J$ and padding factor $d$. This gives $P$. The vacuum identity gives the last relation.

**⟨1⟩2.** The three mutually orthogonal projections $I-P,P-V,V$ have respective $F_c$-eigenvalues $1,1+c,D+1+c$. Formula (2.1) and the turn assertions hold.

**Proof.** Use step 1 and §1. In fact for $t>0$
$$
 S(F_c^t)=U+((1+c)^t-1)P
              +\frac{(D+1+c)^t-(1+c)^t}{D}\,I .
$$
For an even strip the central bond has positive padded turn by A24.1. Every pair of other bonds is related by transpose since $T=T^\vee$. As in [A24 §5 steps 5–6](../../turned-strip.md), the turns of that pair are adjoints with vanishing compression off the strip cup. The turn of the strip heat is positive by A24.5. This strip assertion is semidefinite.

**⟨1⟩3.** In projective coordinates on the family the iteration is
$$
 c\longmapsto g_s(c)=
   \frac{2[(1+c)^s-1]}{1+[(D+1+c)^s-(1+c)^s]/D}.
$$
At $s=2$ this gives $g_2(c)=c(c+2)/(c+(D+3)/2)$, decreasing to zero on iteration from every $c>0$.

**Proof.** Half the sum of the unturned and turned powers in step 2 has coefficient $[(1+c)^s-1]$ at $P$ and common coefficient $[1+((D+1+c)^s-(1+c)^s)/D]/2$ at $I,U$. Substitute $s=2$ and use $D>1$ and continuity. The coefficient ratio is well-defined since the three projections in step 2 are nonzero, of traces $D^2-D,D-1,1$.

**⟨1⟩4.** For all sufficiently large $x=1+c$ there is a root $s=2-k/x$, with $k$ between $(D-1)/2$ and $2(D-1)$, of
$$
 f_s(x)=2\,\frac{x^s-1}{x-1}-1-\frac{(x+D)^s-x^s}{D}=0.
$$
At that root the partial derivative $\partial_x f_s(x)$ with $s$ fixed is positive.

> **⟨2⟩1.** Uniformly for $7/4\le s\le2$ as $x\to\infty$ at fixed $D$,
> $$
> f_s(x)=(2-s)x^{s-1}-1+
>       \left(2-\tfrac D2s(s-1)\right)x^{s-2}+O_D(x^{-1}).
> $$
> The remainder has $x$ derivative $O_D(x^{-2})$ at fixed $s$.
>
> **Proof.** Expand $(1-x^{-1})^{-1}$ through the linear term, with exact remainder $x^{-2}/(1-x^{-1})$. Expand $(1+D/x)^s$ through the quadratic term. The third derivative is uniformly bounded on the indicated $s$ interval and $0\le D/x\le1$. The derivative of the Taylor error in $D/x$ is bounded by a constant times $(D/x)^2$. Substitute and include the term $-2/(x-1)$.
>
> **⟨2⟩QED.** On the indicated fixed compact $k$ interval, $f_{2-k/x}(x)=k+1-D+o(1)$ and $x(\partial_x f_s)(x)|_{s=2-k/x}=k+o(1)$ by ⟨2⟩1. The endpoint signs and continuity give the root and the second estimate gives the derivative. The first root in that closed interval, for example, is a definite finite-dimensional prescription.

**⟨1⟩QED.** Steps 1–2 give the face and its heat. By step 3 the difference $g_s(c)-c$ equals $c f_s(1+c)$ divided by the positive denominator of $g_s$. At the root of step 4, $g_s'(c)>1$.

**Scope.** The variable $s$ is selected with the face. Nothing in Output 2 claims a fixed point at universal doubling, or $S(F_c^s)\propto F_c$. It is the *average* after the width change which returns to the ray. The site has multiplicities. Resolution into $w,\bar w$ writes the interaction entirely in fine cup diagrams. Section 3 verifies what its branching does in the actual charge basis of $Y$.

## 3. Active hopping and fusion at positive density in the summed Hamiltonian

**Inputs.** Take §2 and the literal two-site Hamiltonian $h=-T$ at every link. Use all punctures of [PR1 §§1–2](../principle.md) once, $M$ sites, even and sufficiently large. Write $L=\sum_j T_j$, $\Lambda$ its unit maximum, and $D_M=M(\Lambda-L)$, with the same subtraction in every puncture. Assume for the trivalent assertion that $x,y,a$ are nonunit simples and $t:a\to xy$ is any isometry. Choose isometric inclusions $i_x:x\to w$, $j_y:y\to\bar w$, $e:1\to w$, $\bar e:1\to\bar w$, with $(\bar e^*\otimes e^*)\bar R=1$. Put
$$
 u=(i_x\otimes j_y)t:a\to Y,\quad l=v\otimes u,\quad l'=u\otimes v,\quad
 f=(i_x\otimes\bar e\otimes e\otimes j_y)t:a\to YY .
$$
For the hop alone allow any isometry $u:a\to Y$ for any nonunit simple $a$. Set
$$
 B_{l,z}=\gamma(lz^*+zl^*),\qquad
 (z,\gamma)=(l',1/d^2)\quad\text{or}\quad(f,1/d^{3/2}).
$$

**Output 3.** The two displayed choices give the true vacancy hop and a true trivalent transition between the indicated orthogonal placements. Their coefficients in $T$ are $\alpha\gamma$. For all sufficiently large $c$ there is $\kappa>0$ such that, separately for either choice and every unit vector $\psi$ on the joint ring with mean deficit $\Delta=\langle\Lambda-L\rangle_\psi$,
$$
       \frac1M\left\langle \alpha\sum_j(B_{l,z})_j\right\rangle_\psi
                \ge \kappa-\frac{\Delta}{M}.                         \tag{3.1}
$$
Thus deleting the selected off-diagonal pair at every link lowers the joint maximum by at least $\kappa M$. Constants can be taken simultaneously for every unit splitting vector, allowing arbitrary fusion multiplicities. Occupied input and output placements each have mean probability bounded below on fixed scaled bands. The only categories lacking all triples of nonunit simples as above have the fusion rules of the pointed group of order two.

**⟨1⟩1.** The three placements are isometric and mutually orthogonal whenever defined, and $J^*l=J^*l'=u/d$, $J^*f=u/\sqrt d$.

**Proof.** The marked vacancy is $v$ and its orthogonal complement is the occupied subobject. The two legs in $f$ lie in nonunit summands. For $l,l'$ close one cup against the adjacent cap by the two zigzags. For $f$ the middle cap contributes $1/\sqrt d$ by the choice of inclusions. Since $a$ is nonunit, $V$ kills these placements. This gives the asserted matrix elements by $P=JJ^*$.

**⟨1⟩2.** For $A=Juu^*J^*$ there is $\eta>0$, depending only on $d$ and the choice of hop or trivalent entry, with
$$
                 I-P+B_{l,z}\ \ge\ \eta(I-P+A).
$$

> **⟨2⟩1.** In the multiplicity space of $a$, the vector $Ju$ has positive coordinates $a_1=1/d$, $a_2=1/d$ or $1/\sqrt d$, and $a_3=\sqrt{1-a_1^2-a_2^2}>0$ in an orthonormal triple beginning with $l,z$. The restriction of $P$ there is the projection onto that vector.
>
> **Proof.** Use step 1. Subtract the first two components and normalise the residual to get the third basis arrow. All three are orthogonal to the image by $J$ of every other copy of $a$, again by step 1. The bound $d\ge2$ gives strict positivity of the residual.
>
> **⟨2⟩QED.** On this triple $P-B_{l,z}$ is the rank-one real matrix $(a_i a_j)$ with entries $(1,2),(2,1)$ deleted. Its top is strictly below one. Indeed its real quadratic form is dominated by that of the full matrix on entrywise absolute values, and equality at one would require those absolute values proportional to the positive vector, making the deletion strict. Off the triple $B_{l,z}=0$ and $A=0$. Take the smaller of one and the deficit of the triple's top from one.

**⟨1⟩3.** Put $G_j=P_{j-1}P_jP_{j+1}$. These are projections, and
$$
              G_j A_j G_j=(d_a/D)\,G_j .
$$

**Proof.** The $P_i$ are disjoint dimer projections on the fine pairs $\bar w_i w_{i+1}$. For the compression the central projection inserts $J$ and its adjoint, leaving $uu^*$ on the two outer fine strands. Each such strand belongs to one of the neighbouring dimers. Closing them by those normalised cups takes the spherical trace of $uu^*$ divided by $d^2$. The computation uses four consecutive whole sites, so any wrap can be moved outside by A1–A2.

**⟨1⟩4.** With $y_0=M^{-1}\sum_j\langle I-P_j\rangle$ and $y_1=M^{-1}\sum_j\langle A_j\rangle$, one has $y_0+y_1\ge\varepsilon_D>0$ in every state.

**Proof.** Averaging gives $M^{-1}\sum_j\langle I-G_j\rangle\le3y_0$. For an effect $A_j$ its expectation changes by at most $2\|(I-G_j)\psi\|$ on replacing $\psi$ by $G_j\psi$. Apply Cauchy–Schwarz and step 3 to get $y_1\ge(d_a/D)(1-3y_0)-2\sqrt{3y_0}$. For example, take $\varepsilon_D=1/(192D^2)$. When $y_0$ is less than this number the right side exceeds $1/(2D)$ using $d_a\ge1$. Mixed states follow by linearity of the resulting bound.

**⟨1⟩5.** The upper bound on the modified top is $M[\alpha(1-\eta\varepsilon_D)+b]$, whereas $\Lambda\ge\alpha M$.

**Proof.** Use steps 2 and 4 and $V\le I$ for the modified upper bound. In the actual unit puncture a recut by one fine strand identifies the disjoint fine dimers with cells $\bar w w$. Their product vacuum $(\bar R/\sqrt d)^{\otimes M}$ is a common top vector for all $P_j$. The extra terms are positive.

**⟨1⟩QED.** Choose $c$ large enough that $\kappa=\alpha\eta\varepsilon_D-b>0$ using the smaller $\eta$ of the two cases. Step 5 gives (3.1). On a fixed scaled band $\Delta=O(M^{-1})$. Bound the left side in modulus by $2\alpha\gamma$ times the geometric mean of the two mean placement probabilities by Cauchy–Schwarz. This proves both positive lower bounds. If there are two distinct nonunit simples, choose nonunit $x,y$ with $y\ne\bar x$, so $xy$ has no unit and contains a nonunit simple. If the unique nonunit $x$ has no nonunit in $x^2$, rigidity gives $x^2=1$. In this exception no such trivalent transition is kinematically available. The hop test still applies.

## 4. Exponentially small charged deficits in the active family

**Inputs.** In §§2–3 take even $M\ge6$. For a central simple $z$ let $a_z$ be its underlying object and put $m_z=\dim\operatorname{Hom}(a_z,1)$. Choose $c$ once and for all, sufficiently large for §§2–3 and for
$$
 \max\big\{\exp(-\alpha/d^2)+b,\ 2d^2/c\big\}
                \le q_*=\exp(-32(1+\log d))/24.                     \tag{4.1}
$$
This is a finite inequality. Define the two readings of time separately, each with the actual half-braiding at the seam.
* For continuous time use $\mathcal Z_z(M,T_0)=\operatorname{Tr}\exp(T_0 L_z)$.
* For integer time, with $A=\sum_{j\ {\rm even}}T_j$, $B=\sum_{j\ {\rm odd}}T_j$, use $\mathcal Z_z(M,T_0)=\operatorname{Tr}(e^{A_z/2}e^{B_z}e^{A_z/2})^{T_0}$. Take one even and one odd layer per period.

**Output 4.** For either choice and every integer $M\le T_0\le \lceil e^M\rceil$,
$$
            \frac{\mathcal Z_z(M,T_0)}{\mathcal Z_1(M,T_0)}
                       = m_z+O_{\mathcal C}(e^{-M}).                 \tag{4.2}
$$
For the continuous-time sum, the unit top is simple, the joint gap is strict at every such size, and for each nonunit $z$ with $m_z>0$ the actual deficit obeys
$$
                 0<\Lambda-\max\operatorname{spec} L_z
                            \le C_{\mathcal C} M e^{-M}             \tag{4.3}
$$
for large even $M$. There is at least one such $z$. The uniform scaled gap in PR1 therefore fails. The compressed energy estimate (II) still holds on sufficiently large multiples of four.

**⟨1⟩1.** There is a common positive reference sum $\mathcal Z_*$ over diagrams of nonintersecting fine loops on the torus. Its loop weight on a history with $n_P,n_V$ events and $\ell$ loops is
$$
                              d^{\,\ell-n_P-2n_V}.                 \tag{4.4}
$$
For the actual traces the same scalar activity is multiplied by the categorical evaluation in place of $d^\ell$.

> **⟨2⟩1.** In continuous time take independent Poisson processes of rates $\alpha,b$ at every link, respectively for $P,V$. Include the common factor $\exp(MT_0(\alpha+b))$ in the reference sum. In integer time take one choice at each link in its layer of each period, with activities $1,c,D$ for $I,P,V$.
>
> **Proof.** The time-ordered Poisson expansion is the norm-convergent exponential series in each fixed finite ring, split into words with simplex volume $T_0^k/k!$. In integer time use cyclicity to join consecutive half-layers, then use $e^{T_j}=I+cP_j+DV_j$ on disjoint pairs.
>
> **⟨2⟩2.** At a $P_j$ event the middle two fine strands close below and reopen above with scalar $1/d$. At a $V_j$ event also close the outer two fine strands below and reopen above, with total scalar $1/d^2$.
>
> **Proof.** Expand $J$ and the nested $r$ in §2. Every other strand continues vertically. The two fine labels alternate $w,\bar w$. The labelled torus with the specified fine cups is legitimate since $w$ lies in the input category, and [A52 §1 step 1](../../turned-ring.md) permits general labels, bends, recuts and planar identities. The fine recut through a cell agrees with the whole-cell prescription by composition in A1.
>
> **⟨2⟩QED.** Combining the two substeps gives (4.4). The positive reference sum is finite at fixed $M,T_0$, since introducing an event changes the loop count by at most one for $P$ and two for $V$. Indeed reconnecting a pair of line segments can join two loops, split one, or leave the number unchanged. The nested reconnection uses two such changes.

**⟨1⟩2.** On normalising the reference sum to probability, any $k$ distinct bad boxes have joint probability at most $q_*^k$, with the following definition of a bad box. Use a column $j$ for the dimer $(\bar w_j,w_{j+1})$ and a time slab $[n,n+1)$ for each integer $n$ modulo $T_0$. The box $(j,n)$ is bad if its time slab has no $P_j$ or contains a $V_j$. In the discrete reading put its two layers inside one slab at distinct interior times.

> **⟨2⟩1.** In continuous time, conditioned on all other processes and the exterior of the box, the conditional probability of missing all $P_j$ there is at most $\exp(-\alpha/d^2)$ even if the $V_j$ history there is fixed. With $P_j$ fixed, the conditional probability of any $V_j$ is at most $1-e^{-b}$.
>
> **Proof.** Relative to no such event each successive $P$ insertion multiplies (4.4) by at least $d^{-2}$. Summing the simplex volumes bounds the total relative mass below by $\exp(\alpha/d^2)$. Each successive $V$ insertion multiplies (4.4) by at most one. For the latter comparison the relative mass is at most $\exp b$. Coincident times have zero measure.
>
> **⟨2⟩2.** In integer time the conditional probability of a defect given all other boxes is at most $2d^2/c$.
>
> **Proof.** Compare with $P$ at that box. Replacing it by $I$ removes one reconnection and changes the factor $d^{-1}$ to one, so costs at most $d^2/c$ in relative weight. Replacing it by $V$ adds one reconnection and a $d^{-1}$, with activity ratio $D/c$, also at most $d^2/c$.
>
> **⟨2⟩QED.** Use the union bound after removing the extra conditioning in ⟨2⟩1, use ⟨2⟩2 in the other case, then apply (4.1). Condition successively on the exterior of each selected box.

**⟨1⟩3.** A loop of nonzero winding entails a connected path of at least $\lfloor M/8\rfloor$ distinct bad boxes with successive distances at most two in the periodic maximum metric. Consequently its occurrence has probability at most
$$
                     M T_0(24q_*)^{\lfloor M/8\rfloor}.             \tag{4.5}
$$

> **⟨2⟩1.** In the universal cover, a winding loop gives a walk of bad boxes with successive distances at most two and net displacement a nonzero period vector.
>
> **Proof.** Collapse each dimer horizontally to its column. This bounded periodic deformation preserves winding. A $P$ cuts both vertical lines there. A $V_j$ stays within columns $j-1,j,j+1$. If there are visits to $V$ events, start at one and record the centre box of each visit, including the final translated visit. Between successive visits the line stays in one column and cannot pass through a $P$ there. Record in time order, increasing or decreasing as appropriate to the net passage, a box in that column for every complete intervening time slab. Each recorded intervening slab lacks a $P$ since passing from one temporal boundary to the other requires crossing any such cut. All event centres are bad. The first and last column distances to a centre are at most one. Two consecutive centres with no intervening whole slab differ by at most two columns and at most one slab. If there are no $V$ visits, winding requires crossing every time slab in a single column without a $P$, which supplies the walk directly.
>
> **⟨2⟩2.** The projected connected set contains a simple path of the claimed size.
>
> **Proof.** In the lifted walk, before accumulating a nonzero period vector some coordinate reaches distance at least $M/3$ from its start. At the first such box both coordinates are at distance at most $M/3+2$. Both periods are at least $M$. Thus for large $M$ its projected distance is at least $M/4$. Erase loops between the endpoints of the projected subwalk. Each step covers at most two units. For the bounded remaining sizes with $\lfloor M/8\rfloor\le1$ a single box suffices. Equivalently one can use the first passage of $\lfloor M/2\rfloor$ in the coordinate with nonzero period, which gives distance at least $\lfloor M/2\rfloor-1$ for every $M\ge6$.
>
> **⟨2⟩QED.** There are $M T_0$ choices of start and at most 24 neighbours per step. Apply step 2 and a union bound.

**⟨1⟩4.** Off the winding event the ratio of the actual evaluation to the reference weight is $m_z$. On the event its absolute value is at most $d_z d^{2M}$, where $d_z=d_{a_z}$.

> **⟨2⟩1.** Remove contractible loops from the inside out at factor $d$ each. The empty torus evaluates to $m_z$.
>
> **Proof.** Apply A52.1 step 1 and evaluate the empty-word trace on $\operatorname{Hom}(a_z,1)$.
>
> **⟨2⟩2.** The remaining essential loops, if any, can be read as parallel straight representatives of one primitive unoriented slope.
>
> **Proof.** Use the simple-curve reduction of A47.2 step 4 and [PR82 §1 steps 3–4](../auxiliary-stiffness.md) with the fine labels retained. In particular disjoint essential simple curves have zero intersection, hence the same primitive slope up to sign, and cut the torus into annuli. Moving them by isotopy uses A52.1 step 1.
>
> **⟨2⟩3.** If the slope has nonzero time component then a minimal time slice meets at most $2M$ fine strands, giving the bound $d_z d^{2M}$ before division by the remaining reference loop factors.
>
> **Proof.** Between events an original time slice had $2M$ legs. The minimal count is the sum of absolute time winding numbers, attained on the parallel straight curves. Reading them gives a unitary cyclic recut, dualising downward labels, by A1. Its ordinary trace is bounded in modulus by $\dim\operatorname{Hom}(a_z,X)\le d_z d_X$ with $d_X\le d^{2M}$.
>
> **⟨2⟩QED.** For horizontal essential loops, each acts on the empty-word carrier by a traced unitary crossing as in A52.1 step 2. Its norm is at most $d$ by the two standard bends, for either orientation. Divide by $d$ for each such reference loop. Together with ⟨2⟩1–3 this gives the claim.

**⟨1⟩5.** Equation (4.2) holds and the unit is accompanied by at least one simple $z\ne1$ with $m_z>0$.

**Proof.** Divide by $\mathcal Z_*$. Steps 3–4 give the value $m_z$ with error at most $(d_z d^{2M}+m_z) M T_0(24q_*)^{\lfloor M/8\rfloor}=O_{\mathcal C}(e^{-M})$ uniformly in the stated time range by (4.1). Use $m_1=1$. The empty torus has the same vector $(m_z)$ in both readings. Its unit row under A52.1 and [A60 §1](../../cup-pressure.md) gives $\sum_z d_z m_z=\dim\mathcal C>1$.

**⟨1⟩6.** The continuous heat sum has a strict simple joint top in the unit, and PR1 (II) holds for the stated schedule.

> **⟨2⟩1.** The three tests of [PR103 §1 (1)](../branching-turn.md) hold.
>
> **Proof.** In (2.1) the full turn is strictly positive and the generator is Hermitian and transpose invariant. The top projection is $V$ with $S(V)=I/D$. The partial traces of $T$ are scalar since $S(T)r=(\alpha+b/D)r$. Thus the one-sided centring only subtracts a scalar and the centred top has the same projection. Apply PR103 §§1–2.
>
> **⟨2⟩QED.** For the internal bond take $A'=T-(\alpha+b/D)I/D$ and for the boundary $B'=2T-A'$. Since $S(I)=U$, [PR10 (R)](../pressure.md) holds. The difference $T-A'$ is scalar. Group starting on either parity and apply PR10 T-B and the two-parity argument of [PR87 §1 steps 3–4](../vacancy-chain.md). In detail each grouped sum equals $L$, its subtracted scaled energy is $D_M/2$, and the two grouped modes with the boundary-link phases sum at $k=2\pi m/M$, $0<|m|\le M/4$, to $(M/2)(1+\cos k)\sum_j e^{ikj}(-T_j)$. Nonzero Fourier phases remove the scalar. The prefactor can be inverted with a bounded loss relative to $M$. For $m=0$ use $D_M$ and for larger $|m|$ the full $O(M^2)$ bound suffices.

**⟨1⟩QED.** At $T_0=\lceil e^M\rceil$ and $m_z>0$, step 5 gives $\mathcal Z_z\ge\mathcal Z_1/2\ge e^{T_0\Lambda}/2$ for the continuous sum and large sizes. Also $\mathcal Z_z\le d_z D^M\exp(T_0\max\operatorname{spec}L_z)$. Taking logarithms gives (4.3), with strictness from step 6. This excludes the PR1 uniform joint scaled gap even though (3.1) holds. The discrete trace comparison in step 5 is separate and uses no identification of either generator with the logarithm of the other transfer.

## 5. When balance follows from doubling

**Inputs.** Return to §1 without the balance hypothesis. For $a\in\operatorname{End}(Y)$ use $[a]=(1_Y\otimes a)r$. Let $F>0$ lie in $E$ and satisfy $\Pi(F^2)=\lambda F$. Write $A_a=(a^\vee\otimes1_Y+1_Y\otimes a)/2$.

**Output 5.** The top of $F$ is simple, in the unit channel, with normalised eigenvector $v=[q]$ for $q>0$ on $Y$. If $q^\vee=q$, then $q$ is scalar, so §1 classifies the ray. In particular this is unconditional for a multiplicity-free $Y$ all of whose summands are self-dual. This includes the usual multiplicity-free $1\oplus\rho$ Haagerup site.

**⟨1⟩1.** Suppose $B=B^*=B^\vee$ and $S(B)\ge0$. If $q>0$, $a=a^*$, and $B[q]=[(a q+q a)/2]$, then $B\le A_a$ on the whole word algebra.

> **⟨2⟩1.** In the four-strand coordinates of §1 step 1, the represented difference is the generator
> $$
>             C\longmapsto\Phi(C)-\{a\otimes1_Y,C\}/2 .
> $$
> Its semigroup is positive and fixes $q\otimes1_Y$.
>
> **Proof.** The two terms of $A_a$ become right and left multiplication by the displayed matrix, by the transpose identity of A1. The equality on $[q]$ then gives stationarity on the nested four-strand vector corresponding to $q\otimes1_Y$. For positive times the exponential of $\Phi$ preserves positivity by its series and the other exponential is congruence by $e^{-t a/2}\otimes1_Y$. Use the finite-dimensional Lie product limit.
>
> **⟨2⟩QED.** Every Hermitian matrix is between fixed positive and negative multiples of $q\otimes1_Y$. Applying the semigroup gives a time-uniform bound. Hence the self-adjoint generator has no positive eigenvalue. The representation detects every eigenvalue by §1 step 1.

**⟨1⟩2.** After a positive scalar normalisation the full top is one with the claimed form of $v$, and $Z=vv^*$ has $S(Z)=q\otimes q^\vee>0$.

> **⟨2⟩1.** In unit coordinates the restriction of $F$ is a self-adjoint positive definite operator sending nonzero positive matrices to positive definite matrices.
>
> **Proof.** Use the one-strand version of the cut map in §1 step 1. Its turned coefficient $F$ dominates $\eta I$ for some $\eta>0$. Replacing that coefficient by $\eta I$ gives $C\mapsto\eta\,\operatorname{tr}(C)1_Y$. Hilbert positivity is ordinary positivity of $F$.
>
> **⟨2⟩2.** The unit top admits an eigenvector $[q]$ with $q>0$.
>
> **Proof.** The powers divided by the unit top to the same powers converge to the unit top projection. This projection preserves the positive cone and cannot kill it since that cone spans. Apply ⟨2⟩1 again to its nonzero positive output, then normalise $\operatorname{tr}q^2=1$.
>
> **⟨2⟩QED.** Scale $F$ by its unit top. Bending the two legs of $Z$ gives $S(Z)=q\otimes q^\vee$ by the zigzags. For sufficiently small $\varepsilon>0$ apply step 1 with $B=F-\varepsilon Z$ and $a=(1-\varepsilon)1_Y$, using strict positivity of $S(F)$. This gives the full simple top.

**⟨1⟩3.** Write $\mu=2\lambda-1$. Then $S(F^2)=(1+\mu)F-F^2$ has simple full top $\mu$ on $v$, and every complementary eigenvalue $x$ of $F$ satisfies $0<x<\mu$.

**Proof.** The fixed equation gives the polynomial and its action on $v$. Its turn $F^2$ is strictly positive. Apply the last argument of step 2 subtracting $\varepsilon Z$ from this polynomial instead of $F$. Thus $x(1+\mu-x)<\mu$, giving the claim since $x<1$.

**⟨1⟩4.** For $H=F-F^2$, $K=F^2-\mu F=S(H)$, and $s_0=\operatorname{tr}q$ one has
$$
                  \operatorname{tr}(K A_{q^{-1}})\le0.              \tag{5.1}
$$

> **⟨2⟩1.** For all real $t$ one has
> $$
>   B_t=S((F-tI)^2)\le(\mu-2t)I+t^2s_0 A_{q^{-1}}.
> $$
>
> **Proof.** By step 3, $B_t v=(\mu-2t)v+t^2s_0 r$. Apply step 1 with $a=(\mu-2t)1_Y+t^2s_0 q^{-1}$.
>
> **⟨2⟩2.** For each spectral projection $Q_x$ at $x<1$,
> $$
>    (1-x)\operatorname{tr}Q_x\le
>       (\mu-x)\operatorname{tr}\big(Q_x(s_0 A_{q^{-1}}-U)\big).
> $$
>
> **Proof.** Trace ⟨2⟩1 against $Q_x$ using $B_t=(1+\mu-2t)F-F^2+t^2 U$. Set $t=\mu-x>0$ and divide by $\mu-x$.
>
> **⟨2⟩QED.** Multiply by $x$ and sum, using $\operatorname{tr}(Z A_{q^{-1}})=s_0$ and $\operatorname{tr}(Z U)=s_0^2$. The result is $\operatorname{tr}H\le -s_0\operatorname{tr}(K A_{q^{-1}})+\operatorname{tr}(KU)$. Since $S(I)=U$, the last trace equals $\operatorname{tr}H$.

**⟨1⟩5.** Under the additional hypothesis $q^\vee=q$ the left side of (5.1) is nonnegative, with equality only if $q$ is scalar.

> **⟨2⟩1.** The left side of (5.1) equals $\operatorname{Re}\langle[q^{-1}],Hr\rangle$.
>
> **Proof.** By bending $S(A_a)=([a^\vee]r^*+r[a^\vee]^*)/2$ for Hermitian $a$. Use the trace isometry, $S(K)=H$, and the added hypothesis.
>
> **⟨2⟩2.** Let $q=\sum_i q_i e_i$ be the distinct-value decomposition. The real symmetric matrix $h_{ij}=\operatorname{Re}\langle[e_i],H[e_j]\rangle$ has nonpositive off-diagonal entries and kills $(q_i)_i$.
>
> **Proof.** By step 3, $K=(1-\mu) Z-R_+$ with $R_+\ge0$ supported away from $Z$. Thus $H=(1-\mu)q\otimes q^\vee-S(R_+)$. The first term acts diagonally on these vectors using $q^\vee=q$. The second term before subtraction sends positive unit-coordinate matrices to positive ones by the same cut representation as in step 2. Finally $Hv=0$.
>
> **⟨2⟩QED.** By the zero row sums of $(q_i h_{ij}q_j)$, the scalar in ⟨2⟩1 equals
> $$
>    \sum_{i<j}(-h_{ij})q_iq_j
>                 (q_i^{-2}-q_j^{-2})(q_i^{-1}-q_j^{-1})\ge0 .
> $$
> Vanishing forces every off-diagonal entry zero, whence every diagonal entry zero as $q_i>0$. Positivity of $H$ and its simple kernel from step 2 then imply $r$ lies on $v$.

**⟨1⟩QED.** Combine steps 4–5 and Output 1. For a multiplicity-free sum of self-dual simples the transpose fixes each simple projection and these span $\operatorname{End}(Y)$. This verifies the extra hypothesis there.

**Orientation caveat.** For a general site, (5.1) pairs $Hr$ with $[(q^{-1})^\vee]$. Also $S(Z)$ acts by sandwiching with $q^\vee$ in unit coordinates. Step 5 does not establish a sign without its extra hypothesis.

## 6. Instability and the effect of removing the endpoint directions

**Inputs.** In §1 let $\|\cdot\|_2$ be the spherical trace Hilbert norm. For $s>1$ let
$$
     \mathcal T_s(F)=\Pi(F^s)/\|\Pi(F^s)\|_2
$$
on the positive definite unit sphere of $E$, whenever the numerator is positive definite. Also put $\mathscr B=\{F\in E:Fr\in\mathbb R r\}$ and write $\Pi_{\mathscr B}$ for its real orthogonal projection. The balanced variant at $s=2$ uses $\Pi_{\mathscr B}$ in place of $\Pi$, on the balanced sphere wherever the resulting face is positive definite. This is a particular linear way to remove the one-site directions.

**Output 6.** The function $\operatorname{tr}F^{s+1}$ strictly increases under either rule except at a fixed point. No strictly positive fixed point of $\mathcal T_s$ attracts a full neighbourhood on the sphere of $E$. Under balanced projection at doubling the cup ray is locally attracting and is the only possible strictly positive attracting fixed ray. For the unbalanced doubling the linear multipliers at the cup ray are
$$
 \frac4{D+3}\ \ (Xr=0),\qquad
 \frac{D+6}{D+3}\ \ (\text{transpose even fields}),\qquad
 \frac{D+2}{D+3}\ \ (\text{transpose odd fields}).                  \tag{6.1}
$$
Absent subspaces count for nothing. These assertions are local in the strictly positive cone. Boundary limits and attraction in further restricted families are separate.

**⟨1⟩1.** Integer widths $s\ge2$ are defined on the whole indicated sphere for the unbalanced map. Real widths work wherever $S(\log F)$ is conditionally positive, meaning its compression off $p_0$ is positive.

**Proof.** By [A24 §5 step 1](../../turned-strip.md), the turn of a product is the compression of the tensor product of its turns in reverse order by a surjective middle cap. Positivity is preserved, including strict positivity. This proves the integral case. Transpose invariance implies $S(\log F)$ Hermitian. Apply A24.5 to obtain $S(F^s)\ge0$ in the second case. The average with $F^s>0$ is positive definite. No such global positivity assertion is imposed on the additional orthogonal projection to $\mathscr B$.

**⟨1⟩2.** Write $G$ for the image of $F$ under either of the two rules. Then $\operatorname{tr}G^{s+1}\ge\operatorname{tr}F^{s+1}$, strictly unless $G=F$.

**Proof.** Orthogonal projection and the unit sphere give $\operatorname{tr}(F^s G)\ge\operatorname{tr}(F^s F)$, with equality only if $F=G$. Pairing eigenprojections of $F,G$ with nonnegative trace overlaps gives
$\operatorname{tr}(F^s G)\le(\operatorname{tr}F^{s+1})^{s/(s+1)}(\operatorname{tr}G^{s+1})^{1/(s+1)}$ by scalar Hölder.

**⟨1⟩3.** Every strictly positive fixed ray of the unbalanced rule has an expanding tangent direction. In fact there are at least $\dim_{\mathbb R}\{a=a^*=a^\vee\in\operatorname{End}(Y)\}-1$ expanding eigenvalues, counting multiplicity.

> **⟨2⟩1.** At a fixed representative $F$ of arbitrary norm, write $\Pi(F^s)=\lambda F$. For any Hermitian transpose-even $a$ let $P_a=a\otimes1_Y+1_Y\otimes a$ and $X=\{P_a,F\}$. Both $X$ and $\{P_a,X\}$ belong to $E$.
>
> **Proof.** Acting on both inputs and both outputs with $e^{ta}$ gives $e^{tP_a}F e^{tP_a}$. A bend replaces the weight by its transpose, equal to itself. Thus the whole curve is in $E$. Take two derivatives at zero.
>
> **⟨2⟩2.** Choose $X\perp F$. If $X\ne0$, then
> $$
>             \operatorname{tr}(X\,D(F^s)[X])-\lambda\|X\|_2^2>0,
> $$
> where $D(F^s)[X]$ denotes the derivative of the power map at $F$ in direction $X$.
>
> **Proof.** By ⟨2⟩1, $\lambda\|X\|_2^2=\operatorname{tr}(F^s\{P_a,X\})$. In a simple block diagonalising $F$ with entries $x_i$, the derivative on an $ij$ entry multiplies by $(x_i^s-x_j^s)/(x_i-x_j)$, with its continuous diagonal value. This follows by termwise differentiation of the binomial series about a scalar larger than the spectral maximum, uniformly on a neighbourhood in the positive cone. Substitute $X_{ij}=(x_i+x_j)(P_a)_{ij}$. The difference in the display is the sum with the positive block trace weights of
> $$
>   2x_i x_j(x_i+x_j)
>       \frac{x_i^{s-1}-x_j^{s-1}}{x_i-x_j}\, |(P_a)_{ij}|^2 .
> $$
> Every nonzero term is positive.
>
> **⟨2⟩QED.** The derivative on the spherical tangent is the orthogonal compression of $D(F^s)$ to that tangent divided by $\lambda$, using any fixed-radius representative. It is self-adjoint by the same entry formula. The map $a\mapsto X$ is injective by the entry formula for $X$ and partial trace of $P_a$. Orthogonality to $F$ removes one real dimension. Apply the finite-dimensional min-max principle to ⟨2⟩2. At least one such direction exists since the unit isotypic projection and the identity are independent and transpose-even.

**⟨1⟩4.** Formula (6.1) holds and the restriction with balanced projection is a strict local contraction at the cup ray.

> **⟨2⟩1.** Write $F_0=I+U$. The tangent $X\in E$ orthogonal to $F_0$ satisfies $Xr=[a]$ with $a$ Hermitian and traceless. For traceless Hermitian $b$ put $Q_b=[b]r^*+r[b]^*$. Then
> $$
>          S(Q_b)=b\otimes1_Y+1_Y\otimes b^\vee,\qquad
>          \Pi(Q_b)r=[(D b+2b^\vee)/2] .
> $$
>
> **Proof.** In unit coordinates the cut map for $X$ respects adjoints since $S(X)=X$ is Hermitian. Apply it to the identity. Orthogonality is equivalent to zero trace of $a$ by the closure identities of §1. The turn formula follows by bending the two terms, giving the second identity on applying to $r$.
>
> **⟨2⟩2.** The tangent is the direct sum of the kernel of $X\mapsto Xr$ and the images under $\Pi(Q_b)$ of the two transpose signs on traceless Hermitian $b$.
>
> **Proof.** In ⟨2⟩1 the map on the two signs is scalar $(D\pm2)/2$. At $D=2$ the site is the unit plus one other invertible self-dual simple, so the odd subspace is zero. This proves the splitting. The kernel is orthogonal to both images by the formula for $Q_b$.
>
> **⟨2⟩QED.** Before spherical normalisation the derivative sends $X$ to $2X+\Pi Q_a$. Divide by $(D+3)/2$ from §1 and apply ⟨2⟩2. The balanced projection retains only the kernel on the tangent, giving multiplier $4/(D+3)<1$. By continuity of the derivative in local spherical coordinates there is a contracting neighbourhood, chosen within the open positive definite region.

**⟨1⟩5.** Any other strictly positive balanced fixed ray for the rule with $\Pi_{\mathscr B}$ has a direction of positive second variation of the cubic trace on the sphere.

> **⟨2⟩1.** Normalise $Fr=r$ and put $a_0=2D/(D+1)$, $a=\operatorname{tr}F^2$. If $F$ is off the cup ray then $a_0<a<D$. The multiplier $\Pi_{\mathscr B}(F^2)=\lambda F$ is $\lambda=(D+a)/(2D)$.
>
> **Proof.** By §1 step 1 all complementary eigenvalues lie strictly between zero and one and the trace is $D$. Cauchy–Schwarz on the complement gives the lower bound with equality only for the cup ray. Pair the equation with $F_0\in\mathscr B$ to get the multiplier.
>
> **⟨2⟩QED.** Use $X=F_0-2DF/a$ in the spherical tangent. Since $\operatorname{tr}(F^3)=\lambda a$ and $\operatorname{tr}(F F_0^2)=D(D+3)$, expansion gives
> $$
>    2\operatorname{tr}(F X^2)-\lambda\operatorname{tr}(X^2)
>           =(D+1)(D-a)(a-a_0)/a>0.
> $$
> This is the second variation divided by three, as follows by normalising $F+tX$ back to radius $\sqrt a$.

**⟨1⟩QED.** For the unbalanced rule the expression in step 3 / ⟨2⟩2 is likewise the second variation divided by $s+1$, by normalising the tangent line. There are arbitrarily close faces of higher trace potential than the fixed one, which cannot converge to it by step 2. Step 5 does the same for the balanced rule off the cup ray, and step 4 gives local attraction there at the cup. These exclusions still apply in open sets with strict logarithmic reflection margins.

## 7. A single-width construction on smaller sites, with full strict reflection

**Inputs.** Let $Y=1\oplus A$ in §1, with no unit summand in $A$, and with a symmetric standard cup $r=i+R_A$ using the marked unit cup $i$. Suppose $a,x,y$ are nonunit simple summands of $A$ and $t:a\to xy$ is a prescribed isometry. Fix inclusions. Write $l:a\to1a\subset YY$ and $f:a\to xy\subset YY$ for the vacancy placement and trivalent placement. Let $H$ move $1A$ to $A1$ by the identity of $A$, extended by zero. No trivalent data are required for an input where no such triple exists.

**Output 7.** Whenever a triple is present there is an exactly turn-invariant, strictly positive, balanced $F$ with $S(\log F)>0$, and nonzero matrix elements of $T=\log F$ for the prescribed trivalent transition, every vacancy hop and the vacuum pair conversion. For every fixed finite list of such transitions one can make them nonzero simultaneously. The same reflection and hopping assertion without the trivalent clause holds otherwise. This works independently of signs or complex splitting gauges. Each branch has a positive mean square on all bounded scaled bands as specified in §8. The construction imposes no width-iteration fixed equation.

**⟨1⟩1.** A site covering every possible triple is available with at most two copies of each nonunit simple.

**Proof.** Take one copy of each nonself-dual simple and its partner, one copy of each symmetrically self-dual simple and two paired copies of any remaining self-dual simple. Use the paired cups of [PR61 §1 step 1](../interaction-seed.md) and direct sums, as in [PR87 §1 step 1](../vacancy-chain.md). The marked unit occurs once. This gives a multiplicity-free site when the paired duplication is unnecessary. The same proof below uses a smaller symmetric generating $A$ when the requested data already occur there.

**⟨1⟩2.** The space of balanced tangent vectors $X\in E$ with $Xr=0$ contains $H+H^*$ and a vector with $f^*Xl\ne0$.

> **⟨2⟩1.** The hop turns into its adjoint, and both annihilate $r$.
>
> **Proof.** Insert the two placements in A24.1. The input vacancy of $H$ and its output vacancy bend by the two unit cups. This gives $S(H)=H^*$. The transpose of the whole hop on $A$ is itself because one moves the identity and the common symmetric standard cup identifies $A$ with its dual. This gives $S(H^*)=H$. Each has just one occupied factor on each side.
>
> **⟨2⟩2.** For $Z=f l^*$ one has $f^*\Pi(Z)l=1_a/4$, and every turn of $Z$ or $Z^*$ annihilates $r$.
>
> **Proof.** Exactly one external slot is a vacancy. By the labelled bend of PR61 §1 step 2, each successive turn moves this slot to a different position. Only the original term contributes to the indicated matrix element. At every turn one side has a single nonunit charge with the vacancy, so the unit-channel block vanishes by rigidity and simplicity.
>
> **⟨2⟩QED.** At least one of $\Pi(Z+Z^*)$ and $\Pi(i_{\mathbb C}(Z-Z^*))$, with $i_{\mathbb C}^2=-1$, has nonzero indicated matrix element by complex linearity and ⟨2⟩2. These matrices are Hermitian by the turn-adjoint identity, and have no hopping support. This also covers a pseudoreal component or a repeated fusion channel.

**⟨1⟩3.** Choose $X$ in this tangent space with all the prescribed entries nonzero. Then for sufficiently small $\varepsilon>0$ the face $F=I+U+\varepsilon X$ has the asserted properties.

**Proof.** To choose $X$ take the hop plus a real linear combination of the selected vectors of step 2. A finite union of proper linear subspaces cannot fill the coefficient space. Concretely use consecutive powers of one real parameter, avoiding the finitely many roots of the nonzero entry polynomials. Take $\varepsilon\|X\|\le1/2$. Since $UX=XU=0$,
$$
  T=\frac{\log(1+D)}{D}U+\log(I+\varepsilon X),\qquad
  \|\log(I+\varepsilon X)-\varepsilon X\|\le 2\varepsilon^2\|X\|^2.
$$
This preserves all the selected nonzero entries for small enough $\varepsilon$. The vacuum conversion stays nonzero since the corrections vanish on the entire unit channel for this choice of $X$. Finally $\|S(\log(I+\varepsilon X))\|\le\|\log(I+\varepsilon X)\|_2\le2D\varepsilon\|X\|$ by the trace norm comparison. Keep this below $\log(1+D)/D$.

**⟨1⟩QED.** Steps 1–3 give the claims. Since $S(T)>0$, every positive-time turned exponential is strictly positive by the expansion into positive turns of powers from A24.5 step 1, retaining already the linear term. Arbitrary deleted-bond even strips have positive turned heat by the same mirror argument as in §2. No entrywise positivity in a height basis is inferred. The height signs studied in [A94 §§1–2](../../trivalent-faces.md) and [A95 §§2–3](../../positive-heights.md) are separate conditions.

## 8. Strict turns suffice for the finite-size and compressed-energy tests

**Inputs.** Take any site of §1, any $T=T^*$ with $S(T)>0$ on $YY$, and $h=-T$ on the literal site. Write $M=2N$ and $D_M=M(\Lambda-L)$ as in §3. The turn-adjoint identity gives $T^\vee=T$.

**Output 8.** There is a simple joint unit top at each even $M\ge6$. The short-word bound of PR103 §3 holds with $B_0=8$. In particular every nonzero fixed local transition $B$ has $\langle B^*B\rangle$ bounded away from zero at each placement on every fixed scaled band for all sufficiently large sizes. The literal density passes PR1 (II) on sufficiently large multiples of four, even with unequal endpoint partial traces.

**⟨1⟩1.** The uses of [PR103 §1 (1)](../branching-turn.md) in §§1–3 there hold with the polynomial $T$ itself in place of its top projection, and a linear polynomial in $T^\circ$ in place of its top projection.

> **⟨2⟩1.** With $T^\circ=T-1_Y\otimes D^{-1}\operatorname{ptr}^{L}_Y T$, one has $S(T^\circ+I)$ invertible.
>
> **Proof.** By A24.1, $S(T^\circ+I)=(I-p_0)S(T)+D p_0$. This is block triangular with invertible diagonal blocks $D p_0$ and $(I-p_0)S(T)(I-p_0)$ on their ranges.
>
> **⟨2⟩2.** The finite strictness argument applies unchanged with these polynomials.
>
> **Proof.** In PR103 §1 step 3 / ⟨2⟩3 the positive cut already dominates a strictly positive multiple of the partial-trace-and-padding map since $S(T)>0$. In §1 step 4 / ⟨2⟩2 commute with $T^\circ+I$ and cancel its turn by ⟨2⟩1. In §2 step 4 / ⟨2⟩2 use the polynomial $p(t)=t$, so the middle matrices in the two squares are the strictly positive $S(T)$. All other hypotheses and calculations of §§1–2 are the same.
>
> **⟨2⟩QED.** In PR103 §3 steps 2–4 it likewise suffices to take $p=1$ as the degree bound since the first power of the cut gives the same positive domination in §3 step 4 / ⟨2⟩3. The rest of §3 yields $B_0=4(1+1)$ and the stated lower bound by applying it to the effect $B^*B/\|B\|^2$.

**⟨1⟩2.** Up to the same scalar per link and a difference of endpoint fields, $T$ has the form required by the pairing trick of PR87 §1.

**Proof.** Let $A$ be obtained by centring both endpoint traces, so $S(A)=(I-p_0)S(T)(I-p_0)$ by A24.1. There is a decomposition
$$
      T=A+cI+w\otimes1_Y+1_Y\otimes w^\vee
        =T'+a\otimes1_Y-1_Y\otimes a
$$
with $w=w^*$ traceless, $a=(w-w^\vee)/2$, and
$T'=A+cI+(w-a)\otimes1_Y+1_Y\otimes(w-a)$. Indeed the normalised trace-and-padding projections commute, their product gives the scalar, and transpose interchanges them. In particular $a^\vee=-a$. The divergence cancels in $L$ on every ring by A1. Take $A$ internally and $2T'-A$ across cells. This gives the same sum in either grouping, since $T'-A$ has equal endpoint terms. The turns obey PR10 (R), so PR87 §1 steps 3–4 give (II) for $-T'$.

**⟨1⟩3.** For the odd term $a$ the compressed norm of $\sum_i e^{iki}a_i$ on $D_M\le K$ is $O(\sqrt K)$ uniformly for $|k|\le\pi/2$ at ring momenta $k=2\pi m/M$.

> **⟨2⟩1.** Write $C_j=a_{2j}+a_{2j+1}$. There exists $\rho>0$ independent of size with
> $$
>            D_M-M\sqrt\rho\sum_j h_j C_j
>                      \ge -\tfrac M2\sum_jh_j^2
> $$
> for every real list $(h_j)$, and likewise on the shifted pairing.
>
> **Proof.** Choose $\rho$ small enough that $S(T)\ge\rho[a][a]^*$ by strictness. Use [PR61 §3 steps 1–4](../interaction-seed.md) with $v'=\sqrt\rho[a]$. The bend $S(\sqrt\rho(a\otimes1_Y+1_Y\otimes a))=v'r^*-r(v')^*$ follows from $a^\vee=-a$. Thus the same two-column factorisation gives the field with this coefficient. Positivity of the boundary layer follows from $U+\epsilon S(T)\ge0$. The trace Hölder argument and its large-time slope use neither conservation nor the size of the spectrum of $a$, nor annihilation of $r$ by the turn, as in [PR87 §2 step 2](../vacancy-chain.md). The unperturbed maximum is $\Lambda$ by step 1. Multiply the slope bound by $M$.
>
> **⟨2⟩2.** Each Fourier sum $\sum_j e^{2ikj}C_j$ has compressed norm $O(\sqrt K)$.
>
> **Proof.** Test the last inequality on unit band vectors for positive and negative multiples of the cosine profile and optimise the multiple. Since the squared profile norm is at most $M/2$, the resulting real expectations are bounded by $\sqrt{K/\rho}$. Repeat for the sine and add norms. Do the same for the shifted pairing.
>
> **⟨2⟩QED.** Add both paired sums, choosing the phase at each left endpoint. The result is $(1+e^{-ik})\sum_i e^{iki}a_i$. Divide by that scalar, of modulus at least $\sqrt2$.

**⟨1⟩QED.** At low momentum the difference between the two energy modes has compressed norm $O(M|1-e^{-ik}|\sqrt K)=O(|m|\sqrt K)$ by step 3. This fits PR1 (II). At higher momentum use the full $O(M^2)$ bound, and at zero use $D_M$. Combine with step 2. The finite strictness and the probability conclusion are step 1. These results leave the preparation comparison at fixed angular lengths open.

## 9. A stronger, open obstruction for the continuous-time sum

**Inputs.** Use the actual $Y$-site sum of §§2–3. One optional modification for the pointed order-two fusion rules is to include a second copy of the nonunit simple in $w$. Use its dual copies in $\bar w$ with the standard paired cup. Write $\mathcal D=\dim\mathcal C$. For a neighbourhood allow any Hermitian transpose-invariant two-site heat generator on $Y$. As in §8 these generators can be represented by the symmetric paired density of [PR10](../pressure.md) on $N=M/2$ cells with $N$ even. The summed heat itself is unchanged by that grouping. No width-iteration assumption is made on neighbours.

**Output 9.** For every sufficiently large $c$ the sums of §2 and an open neighbourhood of them have the massive band of [PR66 §1](../massive-certificate.md) on $4\mid M$. Exactly $m_z$ levels in each puncture lie within $O(e^{-\eta M}/M)$ of the joint top, and all others have unscaled deficit at least $g>0$ for some $\eta,g>0$. Both dimension-weighted purity comparisons in PR10 T-C tend to $1/\mathcal D$. For sectors with $m_z=0$ the joint-subtracted heat is exponentially small at every fixed positive scaled time, and the unnormalised mixed first-harmonic signal in the 22 December briefing vanishes. The neighbourhood can retain (3.1), strict logarithmic reflection, large mean occupancy and exact self-duality of the face at one width within the self-dual slice. There are also such nearby faces outside the fine cup algebra.

**⟨1⟩1.** The active example can include children with competing fusion outcomes in every nonpointed input, and a nontrivial group multiplication in every pointed input.

**Proof.** In a nonpointed category choose a noninvertible simple $x$, put $y=\bar x$, and take a nonunit $a\subset x\bar x$, possible since the unit has multiplicity one and $d_x>1$. In a pointed group with more than two elements use the triple of §3. For order two, modify $w$ as stated and choose $i_x$ into the first nonunit copy, $j_y$ into the dual of the second, and $a=1$. The isometry $u=(i_x\otimes j_y)t$ is a marked occupied unit orthogonal to $v$ by the choice of copies and $t:1\to x\bar x$. Then $J^*l=J^*l'=u/d$ and $J^*f=u/\sqrt d$ still hold. These imply $V$ kills all three placements since $V=Jvv^*J^*$. Every step of §§2–4 still applies. This last case uses an occupied unit and the nontrivial product into it, with no assertion of competing simple outputs in a pointed category.

**⟨1⟩2.** The normalised heat generators $T/\alpha$ approach a PR66-certified point at $P$.

> **⟨2⟩1.** On $M=2N$ sites the sum of the $P_j$ has top $M$ in the unit puncture, with exact multiplicities $m_z$ at $M$ and every other deficit at least one.
>
> **Proof.** Recut to the disjoint fine dimers as in §3 step 5. All $P_j$ are commuting projections. Their product has range obtained by postcomposing $\operatorname{Hom}(a_z,1)$ with the product dimer inclusion. The spectrum consists of integers.
>
> **⟨2⟩2.** The generator $P$ has the required paired representation. The same holds continuously for the indicated normalised generators near it whenever their turns are positive.
>
> **Proof.** Centre both endpoint traces as in §8 step 2 and use the paired internal and boundary terms there. This only uses a positive semidefinite turn to obtain PR10 (R), which holds for $S(P)=P$ and for the normalised family of (2.1). All transformations are linear. For each fixed large $c$ a sufficiently small neighbourhood of $T/\alpha$ has strictly positive turn.
>
> **⟨2⟩3.** All PR66 seed comparisons hold with arbitrarily small error at $P$ for some fixed even $n$ and sufficiently large fixed time.
>
> **Proof.** The vector $m$ obeys the required condition by PR66 §§2,4, using the empty-torus calculation and twist-one support there. Fix an even $n$ in the PR10 schedule. On the finite rings with $N=n,2n$ paired cells, $\exp(-2NT_0)\mathcal Z_z(2N,T_0)\to m_z$ as $T_0\to\infty$ by ⟨2⟩1. The turned vector has the same limit after the same scalar since $Cm=m$ by A52.1. Thus the label ratios approach $m_z$ and both unit purities approach one. The scalar cancels in each comparison.
>
> **⟨2⟩QED.** Use a fixed error smaller than the threshold of PR66.1. The seed involves finitely many ordinary exponentials and continuous ratios with positive denominators, so it persists by continuity. Since $b/\alpha\to0$, this includes all sufficiently large $c$ and the strict-turn neighbourhoods of ⟨2⟩2.

**⟨1⟩3.** The claimed band, purity limits and mixed-signal failure follow.

**Proof.** Apply PR66.1 on the even paired schedule from step 2. Restoring the fixed $\alpha$ rescales microscopic gaps and inverse times. The change between $N$ and $M=2N$ likewise only rescales the energy unit. For clarity write $Z_z(t)=\operatorname{Tr}e^{-tD_z}$ with the common ground subtraction, and for $m=\pm1$ let $E_m,B_m$ be the scaled modes of the full density and a fixed branch contribution. Each has norm $O(M^2)$. Set
$$
 C_z(t)=\frac{\sum_{m=\pm1}\operatorname{Re}\operatorname{Tr}
                (e^{-tD_z}E_{-m}e^{-tD_z}B_m)}{Z_z(2t)} .
$$
By Hilbert–Schmidt Cauchy–Schwarz each numerator term is bounded by $O(M^4)Z_z(2t)$. When $m_z=0$, PR66.1 makes $Z_z(2t)|C_z(t)-C_1(t)|$ exponentially small for each fixed $t>0$. This uses the definition of the diagnostic in the [clock guide](../clock/README.md#the-open-selection-conjecture) and no proposed theorem there.

**⟨1⟩4.** A positive mean occupancy and the deletion bound persist on an open neighbourhood.

**Proof.** For a perturbation $W$ per link the variational lower bound using the dimer state gives $\Lambda\ge M(\alpha-\|W\|)$. Thus on mean deficit $\Delta$, the mean failure probability $y$ of a dimer satisfies $y\le(b+2\|W\|+\Delta/M)/\alpha$. Compression by $P_{j-1}P_j$ gives the normalised trace of any one-site effect by the two closures of §3 step 3. As in §3 step 4, its spatially averaged expectation differs from that trace by at most $2y+2\sqrt{2y}$. Apply to the projection $1_Y-vv^*$ of trace fraction $1-1/D$. The selected off-diagonal deletion is a fixed bounded real-linear operation on a finite-dimensional bond space. Hence both tops per site in the deletion comparison are Lipschitz in $W$ uniformly in size. Shrink the neighbourhood to keep at least half the strict gain in §3.

**⟨1⟩5.** The neighbourhood includes exact one-width self-dual faces outside the fine cup algebra.

**Proof.** Take a nonzero traceless Hermitian $e\in\operatorname{End}(w)$, for example the unit projection minus its trace fraction. Put $a=e\otimes1_{\bar w}+1_w\otimes e^\vee$ on $Y$, and $Z=\Pi(a\otimes1_Y+1_Y\otimes a)$. Here $a=a^\vee$. By §6 step 4, $Zr=(D+2)[a]/2$. If $Z$ were in the fine cup algebra, bending $Zr$ back would give $a$ in the two-fine-strand cup span of identity and $RR^*$ by the planar closure rule of [PR20 §1 step 2](../cut-bonds.md). Their outer partial traces are scalar, whereas that of $a$ is $d e$. Thus for nonzero small $t$, $F_c+tZ$ is outside that algebra. Its logarithm is outside as well by exponential closure. It lies in the prescribed neighbourhood of $T$ by continuity, and the face remains strictly positive and turn-invariant.

**⟨1⟩QED.** Combine steps 1–5. The neighbourhood assertion concerns the summed Hamiltonian. For the exact real-width fixed point use $t=0$ in step 5 with §2. No claim is made that the neighbouring non-cup perturbations solve the wider-step equation.

## 10. A face, a heat semigroup and a transfer matrix

**Inputs.** Use §1 with a Hermitian transpose-invariant two-site heat generator $T$, and when specified take the §2 generator. On an even $M$-site ring put $A=\sum_{j\ {\rm even}}T_j$, $B=\sum_{j\ {\rm odd}}T_j$ in each actual puncture. No additional orientation spin or central lift is used.

**Output 10.**
1. There is at most one positive width $t$ with $S(e^{tT})$ a positive multiple of $e^{tT}$. Iterating the turn or taking lazy averages alone has no dynamical selection content.
2. Suppose $(I-p_0)S(T)(I-p_0)$ is strictly positive on $I-p_0$. If $S(e^{t_\ell T})=c_\ell e^{s_\ell K}$ for a fixed Hermitian $K$, $c_\ell,s_\ell>0$ and $t_\ell\downarrow0$, then both generators are positive cups modulo scalars and positive rescalings. This allows different widths.
3. For any strictly positive self-dual face the ordinary puncture traces of the repeated even/odd checkerboard obey the torus turn with exchanged periods. For (2.1), at each even $M\ge8$ and every $t>0$, in at least one actual puncture the symmetric step $e^{tA/2}e^{tB}e^{tA/2}$ is not proportional to $e^{t(A+B)}$.

**⟨1⟩1.** A positive self-dual heat face is unique in width if it exists.

**Proof.** By $S^4=1$ the proportionality must be one. If $F=e^{tT}$ is self-dual, the Perron argument of §5 step 2 uses only $F>0$ and $S(F)=F$. Normalise its top to one and take the simple top projection $Z$ there. If also $S(F^s)=F^s$ for $s>1$, then $F-F^s$ is nonzero positive semidefinite by simplicity and $D>1$. But
$\operatorname{tr}((F-F^s)S(Z))=\operatorname{tr}((F-F^s)Z)=0$ contradicts $S(Z)>0$. The raw turn has period dividing four, and $(1+S)/2$ iterated tends to $\Pi$ by its eigenvalues on fourth roots of unity. Even the lazy average can lose positivity on general inputs. Let $a$ act by $+1$ on the unit isotypic subobject and $-1$ on its complement, so $a=a^*=a^\vee$. Then $S([a][a]^*)=a\otimes a$ by the two bends in §5 step 2. On the mixed summands the lazy average of $[a][a]^*+\epsilon I$ has value $(\epsilon-1)/2<0$ for $0<\epsilon<1$.

**⟨1⟩2.** In the width-changing assertion, normalise $\max\operatorname{spec}K=0$. One has $s_\ell\to\infty$, $c_\ell\to D$ and the top projection of $K$ is $p_0$.

**Proof.** The norm on the right is $c_\ell$, and the left tends to $D p_0$. Any bounded subsequence of widths has a further subsequence with invertible limiting exponential, impossible. Taking the limit at diverging widths gives the projection.

**⟨1⟩3.** All lower eigenvalues of $K$ are equal and $T$ has the asserted form.

**Proof.** On each fixed unit eigenvector with eigenvalue $-\delta<0$ the right-hand matrix element is $c_\ell e^{-\delta s_\ell}$, the left-hand one $a t_\ell+O(t_\ell^2)$ with $a>0$ by the complementary strictness. The ratios for two such eigenvectors have positive finite limits, forcing equal $\delta$. Hence the turned faces, and therefore the faces, belong to the span of $I,U$. Taking the self-adjoint logarithm gives $T$ in that span and the complementary derivative fixes the sign. This is the strict-derivative subcase of [A27 §3](../../turned-heat.md), proved here for arbitrary symmetric sites. With only semidefinite compression its first-order argument need not apply.

**⟨1⟩4.** For a positive self-dual face $F$ let $f_z(n,m)$ be the trace of $m$ periods on $2n$ sites. Then $f(m,n)=C f(n,m)$ with the appropriate turn convention. The finite-width transfer is positive after symmetric splitting.

**Proof.** The two layers are positive products on disjoint pairs, with the boundary pairs recut by A1. By cyclicity the trace of their repeated product equals that of the positive sandwich to the same power. Use the checkerboard geometry of [A97 §2 step 2](../../square-detector.md) and PR10 T-A step 2 before taking any limit. A quarter turn exchanges the periods with the same coupons, using the common symmetric cups. A52.1 gives the assertion.

**⟨1⟩5.** For the specific (2.1), $[A,B]\ne0$ in at least one puncture at every even $M\ge8$.

> **⟨2⟩1.** The three-site commutator $C_0=[T_{12},T_{23}]$ is nonzero and has zero trace over either outer site.
>
> **Proof.** If zero, apply the bent cancellation of PR103 §1 step 4 / ⟨2⟩2 directly to $T$ on the first two sites and $G=T$ on the last two. The turn of $T$ is invertible, so $G$ is an identity on its first site. This is impossible since its turn would be supported on the cup row by A24.1. The endpoint traces vanish by the scalar partial traces of $T$ and the commutator.
>
> **⟨2⟩2.** For any unwrapped word $X$ on the whole ring and any $W\in\operatorname{End}(X)$,
> $$
>        \sum_z d_z\,\operatorname{Tr}_{K_z(X)}(W)
>                               =\mathcal D\,\operatorname{tr}_X W .
> $$
>
> **Proof.** Apply A52.1 and A60.1 to the vertical trace with this one coupon. Its turned unit trace closes all legs by the ordinary spherical trace, by A52.1 step 2 with the empty cut word. In particular the formula applies to products of local words after a common recut avoiding all their supports.
>
> **⟨2⟩QED.** The commutator of the two layers is the signed sum of the translates of $C_0$. Distinct translates are orthogonal in the weighted joint trace by ⟨2⟩2. Indeed the union of two triples has a free cut and there is an end of one triple outside the other. Trace that end first by ⟨2⟩1. Each squared norm is positive by ⟨2⟩1–2.

**⟨1⟩6.** On any finite Hilbert space where $[A,B]\ne0$ for Hermitian $A,B$,
$$
      \operatorname{Tr}(e^{tA}e^{tB})>\operatorname{Tr}e^{t(A+B)}
                      \qquad(t>0).
$$

> **⟨2⟩1.** For positive definite $X,Y$ and integer $n\ge1$,
> $\operatorname{Tr}(XY)^{2n}\le\operatorname{Tr}(X^2Y^2)^n$.
>
> **Proof.** In an orthonormal triangularising basis of $Z=XY$, the diagonal entries are its positive eigenvalues, by similarity to a positive definite sandwich. For each basis vector $e$,
> $|\langle e,Ze\rangle|^{2n}\le\langle e,Z^* Z e\rangle^n\le\langle e,(Z^*Z)^n e\rangle$
> by Cauchy–Schwarz and scalar convexity on spectral weights. Sum and use cyclicity.
>
> **⟨2⟩QED.** Substitute $X=e^{tA/(2n)}$, $Y=e^{tB/(2n)}$ and iterate on dyadic $n$. The first inequality is strict since at $n=1$ its difference is $\|XY-YX\|_{\rm HS}^2/2$, and commuting exponentials would have commuting Hermitian logarithms. The dyadic products converge to the continuous exponential by the finite-dimensional Lie formula.

**⟨1⟩QED.** Steps 1–3 give the first two clauses. For the last, combine steps 4–6. On the noncommuting block, any proportionality of the two positive steps would have scalar one by equality of determinants. The strict trace inequality excludes it. The limit of infinitesimal steps still gives the true sum at each fixed size. This argument makes no assertion about impossibility of a different quasi-local logarithm or about exchanges of limits uniform in size.

**Open.** None of these width operations eliminates spatial degrees of freedom. The fixed ray in §2 demonstrates failure of one possible criterion even with extensive local activity. A spatial blocking rule would need its own estimates on the retained and discarded sectors, preparation on physical arcs and a common nonzero stress response. [PR68 §§1–4](../neutral-reconstruction.md) supplies the separate tests for its reflected settings. The clock packet's proposed arguments were not used as theorems here. The strict-turn simplification in §8 overlaps its Opus §4. The divergence estimate in §8 concerns the actual unpaired density.

## 11. An explicit error bound, including re-exponentiation and widths at least two

**Inputs.** In §1 let $F\in E$ be balanced, normalised by $Fr=r$, and $F\ge m I$ for a given $m>0$. Use the operator norm, on all simple blocks. Set
$$
     F_*=\frac{I+U}{D+1},\qquad C_D=8(1+\sqrt D).
$$
For the general form take $g(x)=g_0+x f(x)$ on $[0,1]$ with $g_0\ge0$, $f$ continuously differentiable, convex and strictly increasing. Write $\ell_m>0$ for a lower secant slope of $f$ on $[m,1]$. It exists since $f'(m)\ge(f(m)-f(0))/m>0$. For any real $\lambda$ put
$$
                    \epsilon=\|\Pi(g(F))-\lambda F\|.
$$

**Output 11.** No additional spectral gap hypothesis is required. One has
$$
 \boxed{\quad
     \|F-F_*\|\ \le\ \frac{C_D\,\epsilon}{m^2\ell_m},\qquad
     \|\log F-\log F_*\|\ \le\ \frac{C_D\,\epsilon}{m^3\ell_m}.
       \quad}                                                     \tag{11.1}
$$
In particular $\ell_m=1$ for doubling. For any width $s\ge2$ take $g(x)=x^s$ and $\ell_m=(s-1)m^{s-2}$. The classification at zero error also holds for positive mixtures of integer powers with a genuinely nonlinear term and for $g(x)=e^{t x}$, $t>0$. A balanced strictly positive fixed ray for any of these rules is the cup ray. When $g$ is not homogeneous the test is made at the chosen normalisation, or with the corresponding rescaling of its argument.

**⟨1⟩1.** Put $Q=I-p_0$, let $u$ be the largest complementary eigenvalue and $u_*=(D+1)^{-1}$. Then
$$
    m\le u_*\le u\le1-Dm,\qquad
              0<a=(1-u)/D\le u_* .
$$

**Proof.** By §1, $\operatorname{tr}F=D$ and the mean of the complementary eigenvalues with spherical trace weights is $(D-1)/(D^2-1)=u_*$. Now $S(F-mU)=F-mI\ge0$. Apply §1 step 1 to $F-mU$ with eigenvalue $1-Dm$ on the cup. This proves all inequalities.

**⟨1⟩2.** With $\mu=\operatorname{tr}(g(F))/D$ there is $R'=R'^*$ with $\|R'\|\le4\epsilon$ such that
$$
       S(g(F))=(g(1)+\mu)F-g(F)+R' .
$$

**Proof.** Write $R=\Pi(g(F))-\lambda F$. Pair $2R$ with $p_0$, using the closure identity of §1 step 2. This gives $2\lambda=g(1)+\mu-2\operatorname{tr}(p_0R)$. Substitute and take $R'=2R-2\operatorname{tr}(p_0 R) F$, using $\|F\|=1$.

**⟨1⟩3.** The shifted positive function gives
$$
       \mu\ \ge\
          \frac{u g(1)-g(u)}{1-u}+\frac{g(a)}a
                         -\frac{4(1+\sqrt D)\epsilon}{1-u}.         \tag{11.2}
$$

> **⟨2⟩1.** Put $t=g'(a)$, $b=a t-g(a)$ and $B=S(g(F)-tF+bI)$. Then $S(B)\ge0$ and $B$ has operator norm at most $\mu-t+Db+4\sqrt D\,\epsilon$.
>
> **Proof.** The derivative $g'=f+x f'$ is increasing, so the scalar tangent inequality makes the original operator positive. Its transpose equals itself. By step 2, $Br=(\mu-t+Db)r+R'r$. In the four-strand cut representation of §1 step 1, $\Phi_B(I)$ equals $(\mu-t+Db)I$ plus the matrix corresponding to $R'r$ padded by one identity. Its operator norm error is at most $\|R'r\|_2\le4\sqrt D\,\epsilon$, using unit vectorisation before padding and simple dimensions at least one. Positivity gives $0\le\Phi_B(I)\le(\mu-t+Db+4\sqrt D\,\epsilon)I$. The order-unit argument of §1 step 1 now bounds every eigenvalue in modulus, even though $r$ need not be an exact eigenvector of $B$.
>
> **⟨2⟩QED.** On a normalised complementary $u$-eigenvector the expectation of $B$ is at least $(g(1)+\mu-t)u-g(u)-4\epsilon$ by step 2. Compare with ⟨2⟩1. After collecting terms use $(1-u)t-Db=Dg(a)$ to obtain (11.2).

**⟨1⟩4.** Write $\Delta=\operatorname{tr}\big(Q F(f(u)I-f(F))\big)$. Then
$$
              0\le\Delta\le\frac{4D(1+\sqrt D)\epsilon}{1-u}.
$$

> **⟨2⟩1.** The difference of $\mu$ and the two non-error terms on the right of (11.2) is
> $$
>  g_0(D+1-1/a)+ f(u)-f(a)
>      -(u-a)\frac{f(1)-f(u)}{1-u}-\Delta/D .
> $$
>
> **Proof.** By the definition of $\Delta$ and $\operatorname{tr}(QF)=D-1$,
> $\mu=D g_0+[f(1)+(D-1)f(u)-\Delta]/D$. Substitute $g(x)=g_0+x f(x)$ and use $a=(1-u)/D$.
>
> **⟨2⟩QED.** The $g_0$ term is nonpositive by step 1. The next difference is nonpositive by the monotone secant slopes of the convex function $f$ at $a\le u<1$. Use (11.2) and the definition of $\Delta$.

**⟨1⟩5.** Equation (11.1) follows.

**Proof.** The positive complement has $\Delta\ge m\ell_m\,\operatorname{tr}(Q(uI-F))$. Its mean is $u_*$. Thus
$$
 \|F-F_*\|\le\operatorname{tr}(Q|F-u_*I|)
         \le 2\operatorname{tr}(Q(uI-F))
         \le\frac{8D(1+\sqrt D)\epsilon}{m\ell_m(1-u)}.
$$
The first inequality uses the common eigenvalue on the cup and trace weights at least one. Apply $1-u\ge Dm$ from step 1. Since $F$ commutes with $F_*$ and both are bounded below by $m I$, the scalar logarithm estimate gives the second inequality.

**⟨1⟩QED.** Steps 1–5 prove the error bound. For $s\ge2$, $f(x)=x^{s-1}$ has the stated slope. For the exponential use $g_0=1$, $f(x)=\sum_{j\ge1}t^j x^{j-1}/j!$ with positive coefficients, and use the same coefficient argument for finite nonnegative mixtures of integer powers. Conversely $g(F_*)$ lies in the span of $I,U$, so its turn average is on the cup ray whenever the common coefficient is positive, as it is for the listed rules. For a different positive input scale $b_0$ replace $g(x)$ by $g(b_0 x)$ when this satisfies the same hypotheses, as it does for all listed rules.

### 11.1 Allowing an error in the balance condition

**Inputs.** Take $F\in E$ with $\operatorname{tr}F=D$ and $F\ge m I$, without $Fr=r$. Set
$$
 \delta=\|Fr-r\|_2,\qquad
 \sigma_D=\begin{cases}(D-2)/2&D>2,\\ (D+2)/2&D=2,\end{cases}
 \quad \eta=2\sqrt D\,\delta/\sigma_D,\qquad
 \epsilon=\|\Pi(F^2)-\lambda F\|.
$$
Assume $\eta\le m/2$. Here $\|\cdot\|_2$ on the cup error is the ordinary norm of a vector from the unit.

**Output 11.1.** At doubling,
$$
       \|F-F_*\|\ \le\
         \eta+\frac{4C_D}{m^2}
               \left(\epsilon+[D(2+\eta)+|\lambda|]\eta\right).      \tag{11.3}
$$

**⟨1⟩1.** There is $G\in E$ with $Gr=r$, $\|F-G\|\le\eta$ and $G\ge mI/2$.

**Proof.** Apply §6 step 4 to $X=F-F_*$. It is tangent there since $\operatorname{tr}X=0$ and $SX=X$. Write $Xr=[a]$ with $a$ traceless Hermitian. Solve $(D b+2b^\vee)/2=a$ on the two transpose signs as there, with $\|b\|_2\le\delta/\sigma_D$. Take $G=F-\Pi Q_b$. Use the trace Hilbert contraction of $\Pi$ and $\|Q_b\|_2\le2\sqrt D\|b\|_2$. The lower bound follows from the assumed size of the correction.

**⟨1⟩QED.** Since $\|G\|=1$ by Output 11 step 1, $\|F^2-G^2\|\le(2+\eta)\eta$. The estimate $\|\Pi W\|\le D\|W\|$ follows from the trace Hilbert contraction. Thus $\|\Pi(G^2)-\lambda G\|\le\epsilon+[D(2+\eta)+|\lambda|]\eta$. Apply (11.1) at $m/2$ and add $\eta$.

**Limits of these estimates.** At fixed lower bound $m$, a genuine vacancy hop or nonunit trivalent amplitude in the logarithm is bounded by the right side of the logarithm estimate in (11.1), because $\log F_*$ is a scalar plus a cup and has neither entry. No extra gap enters besides the face bound. The estimates deteriorate as $m$ goes to zero. They treat the local map, without spatial compression, and impose no estimate on $D_nV_n-V_nD_m$ for the physical Hamiltonians. Automatic balance of an arbitrary strictly positive unbalanced doubling fixed point when $q^\vee\ne q$ remains unresolved here. The unconditional exclusion of an attracting strictly positive ray in §6 does not require that orientation hypothesis.

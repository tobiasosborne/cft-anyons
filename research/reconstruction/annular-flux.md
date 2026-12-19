# Does the balanced Haagerup bond keep the \(b\) puncture at bounded scaled energy?

*19 December 2026. PR85, proposed.*

The balanced bond of PR76 has a \(b\) state at unscaled energy at most \(C/N\) above the same neutral ground. An annular cup calculation identifies both charge-zero heat maxima with one positive transfer problem at two different loop weights. It also identifies the quantity that still needs a lower estimate of order \(1/N\).

## 1. Positive annular pressure

**Inputs.** Use the balanced bond, \(M=2N\), \(D=1+d_\rho\), \(\mu=1-d_\rho^{-1}\), auxiliary ring \(\mathcal V_N\), and unshifted heat traces of [PR82 §§1–2](auxiliary-stiffness.md). Use [A1–A2](../annulus-lattice.md) for all bends and seam bonds, [A47.1 steps 2–3](../torus-words.md#1-cutting-the-torus) and [A52.1 steps 1–2](../turned-ring.md#1-changing-the-direction-of-the-trace) for invariance under isotopy and moving cuts. Use the disc reconnection word of [H19 step 3](../field.md) for ordinary noncrossing matchings of a linearly ordered boundary. For the twist comparison extend \(\widetilde L_N(\theta)\) algebraically in \(\theta\) by using \(e^{i\theta s}\) and its inverse in the seam. For \(u\in[0,2]\) take \(\theta(u)=\arccos(u/2)\). For \(u\ge 2\) take \(\theta(u)=i\operatorname{arccosh}(u/2)\). At the latter twists write \(\lambda_N(\theta(u))\) for the real Perron value, without a scalar shift.

**Output PR85.1.** There is an explicit finite nonnegative matrix \(A_N(u)=B_N+uC_N\) for \(u\ge0\), with nonnegative \(B_N,C_N\), such that
\[
 P_N(u)=\rho(A_N(u))-M/4,\qquad
 \lambda_N(\theta(u))=P_N(u)\quad(u\ge0),\qquad
 \Lambda_{1,N}^0=P_N(D),\quad \Lambda_{b,N}^0=P_N(\mu).               \tag{1}
\]
Here \(\rho(A_N(u))\) denotes the matrix spectral radius. The function \(P_N\) is strictly increasing on \([0,\infty)\), \(s\mapsto P_N(e^s)\) is convex, and
\[
             \frac{d}{ds}P_N(e^s)\big|_{s=\log 2}=s_N .              \tag{2}
\]
In particular the \(b\) space in charge zero is nonzero and the auxiliary top at \(\theta(\mu)\) exceeds the auxiliary top at \(\pi/2\).

**⟨1⟩1.** The states of \(A_N\) are the oriented noncrossing perfect matchings of the \(M\) outer boundary points of an annulus, with no inner endpoints and no closed components. They form a finite set.

**Proof.** Fill the hole to get a disc matching. In the reverse direction choose the complement face containing the hole. Each face meets an outer boundary gap: cutting a disc by an arc between boundary points splits a face into discs each with a boundary interval next to an endpoint, and the endpoints are distinct. A cut from the inner boundary to such a gap reduces the arcs to an ordinary disc matching in the resulting linear order. This also shows that the disc matching and its specified face determine the annular matching up to isotopy fixing the outer points. An orientation of each arc gives opposite signs at its two outer endpoints. There are finitely many disc matchings, face choices and arc orientations.

**⟨1⟩2.** The following action defines \(A_N(u)\) and its stated affine form. A diagonal event on two opposite signs contributes \(1/2\) times the same state. At an exchange of two opposite signs, attach a cap to those endpoints and replace by the short cup with reversed signs. The output is one matching, with outgoing coefficient \(1\), \(D\) or \(u\), according as no loop, a contractible loop or an essential circle closes. Every other local action is zero.

**Proof.** This is the shifted bond expansion of PR82.1 step 1 on an annulus with no through strands. An exchange reconnects the arcs of the two acted endpoints, and it closes at most one loop. All coefficients are nonnegative for \(u\ge0\). Sum over the \(M\) positions to obtain \(A_N(u)\), which represents the shift by \(M/4\).

**⟨1⟩3.** For \(u>0\) the formal Perron value \(P_N(u)\) is realised in the corresponding auxiliary ring at \(\theta(u)\). It is also realised in the categorical puncture \(1\) at \(u=D\) and in \(b\) at \(u=\mu\).

> **⟨2⟩1.** An annular pattern defines an actual cup vector in each of these representations, and local bonds act on the vectors by the matching rule of step 2.
>
> **Proof.** In the categorical ring choose a norm-one \(p_z\in\operatorname{Hom}(Fz,1)\) for \(z=1,b\). Open the annulus along a gap of the puncture face, evaluate the disc cup vector after \(p_z\), and use the bends of A1 to return to the original cut. Moving between two gaps of that face moves a whole cup subdiagram across the puncture, and does not change the evaluation by naturality. A full recut also acts trivially by A1 items 3–4, since \(p_z\ne0\) and the empty word recut is the identity. In the auxiliary representation use the two displayed cups of PR82 and the algebraic cyclic recut carrying \(e^{i\theta s}\) on the moved factor, or its inverse for the reverse move. Their zigzags hold term by term because \(\sqrt{w_j}w_j^{-1/2}=1\). Moving a complete cup subdiagram across the cut leaves it invariant because each pair has signed tag sum zero. A full recut is likewise the identity. The auxiliary vector lies in \(\mathcal V_N\) since any oriented noncrossing pairing of equal tags at its opposite-sign ends reduces the free word to the identity. At a bond act by the local cup-cap and diagonal maps in this annulus, recutting if the bond wraps. Contractible circles cost \(D\) by the cup norms. An essential circle acts on the categorical vacuum carrier by \(D\) in \(1\) and \(\mu\) in \(b\), by PR82.1 step 5 / ⟨2⟩1. In the auxiliary space its tag sum is \(e^{i\theta}+e^{-i\theta}=u\). This equality is unchanged for the reverse circle orientation. These local identities give step 2 in each representation.
>
> **⟨2⟩2.** Any nonzero nonnegative linear combination of matching vectors is nonzero in the categorical spaces and at real auxiliary twist with \(u>0\), or at the indicated imaginary twists.
>
> **Proof.** For a categorical or real auxiliary twist, glue the reflected first annulus to the second. Its inner product is zero when the signs disagree, and otherwise is a product of the same contractible and essential circle weights as in ⟨2⟩1. Reflection of the auxiliary holonomy uses its adjoint inverse-direction phase, so the closed loop uses the same \(u\). Every Gram entry is nonnegative, and every Gram diagonal is \(D^{M/2}>0\) by opening in a face and the unitarity of the recut. Thus the squared norm of the combination is positive. For an imaginary twist the recut has nonnegative entries (positive factors on its nonzero permutation entries) and each cup has nonnegative entries. Every vector is nonzero because the opening has nonzero norm and the recut is invertible. This gives the assertion directly in the auxiliary coordinates.
>
> **⟨2⟩3.** The formal Perron eigenvalue produces a nonzero eigenvector of the actual shifted operator in each case.
>
> **Proof.** Choose a nonzero nonnegative Perron vector of \(A_N(u)\). Map it to the linear combination of the matching vectors. It is nonzero by ⟨2⟩2, and intertwining of the shifted bond follows from ⟨2⟩1. The categorical vector has charge zero because every pair has opposite signs.
>
> **⟨2⟩QED.** The three substeps prove the realisation, including nonempty charge-zero spaces in both punctures.

**⟨1⟩4.** For each \(u>0\) the corresponding actual trace, shifted by \(M/4\), is bounded above by a finite factor depending on \(N,u\) times the sum of all the entries of \(e^{tA_N(u)}\). This holds for the auxiliary trace at \(\theta(u)\), and for the categorical \(Q=0\) traces in \(1,b\) at \(u=D,\mu\), respectively.

> **⟨2⟩1.** For a given ordered history and a compatible periodic input sign string of charge zero, let \(l_0,r_0\) count its contractible and essential closed loops already present before time closure. Its torus trace contribution, with that input sign string, has absolute value at most
> \[
>       K_{N,u}\,D^{l_0}u^{r_0}
> \]
> times its common scalar activity, with \(K_{N,u}\) independent of the history and its duration.
>
> **Proof.** Each new component created by time closure meets at least one of the \(M\) boundary identifications, so there are at most \(M\) new components. For the auxiliary trace, the combinatorial proof of PR82.1 step 6 applies also to imaginary twist, by replacing the seam phases by their real exponential values. If an essential spatial circle is present after closure, all the essential circles have spatial slope, and the entire weight is \(D^l u^r\) where \(l,r\) include the additional circles. Otherwise \(r_0=0\) and the spatial twist is one on each allowed tag assignment by PR82.1 step 6 / ⟨2⟩2. The tag sum for every essential component is bounded above by two per loop and contractible circles contribute \(D\). For the categorical trace use the two cases of PR82.1 step 5. If there are spatial circles the weight is \(D^l u^r\) exactly. If there are none the factor remaining after removal of all contractible circles has modulus at most \((2d)^M\), counting all choices of essential labels and using the cut dimension bound. For example \(K_{N,u}=(2d)^M\max(1,D,2,u)^M\) suffices in all cases.
>
> **⟨2⟩2.** For that same history and input sign string, there is a starting pattern whose formal matching coefficient under the ordered events is at least
> \[
>       \min(1,D,u)^M D^{l_0}u^{r_0}
> \]
> times the same activity.
>
> **Proof.** Choose a disc matching of the \(M\) bottom signs into opposite pairs, by repeatedly deleting adjacent opposite signs from the balanced linear word. Restore those pairs as nested arcs, locating the puncture outside their disc. This supplies one annular pattern with precisely the given input signs. Apply the same history on top of it. The orientations are compatible because this initial sign string uniquely determines all subsequent signs in the history by the flip and diagonal rules. All loops that were already closed before time closure still occur, and their type of homotopy is unchanged by attaching the pattern. All additional loops meet some bottom identification, so there are at most \(M\) of them. By step 2 their factors are each \(D\) or \(u\), giving the bound.
>
> **⟨2⟩3.** The comparison survives summing over periodic input sign strings and all histories.
>
> **Proof.** For a fixed ordered history the chosen starting patterns for different sign strings are distinct because their outer sign labels differ. Thus the matching sum bounds the absolute contribution of all sign strings using \(\,K_{N,u}/\min(1,D,u)^M\) from ⟨2⟩1–2. Include all other patterns as nonnegative contributions. Sum over the ordered history times and event indices. This gives the entry sum of \(e^{tA_N(u)}\), since step 2 defines its local matrices with the same scalar activity. Restore the shift as in PR82.1 step 1.
>
> **⟨2⟩QED.** This proves the claimed finite comparison.

**⟨1⟩5.** Equation (1) holds for every stated value.

**Proof.** At fixed \(N,u>0\) take logarithmic large-\(t\) rates in step 4. The entry sum has rate \(\rho(A_N(u))\) by finite-dimensional Perron–Frobenius and finite matrix power growth. The trace has rate its top eigenvalue for each Hermitian operator. For the non-Hermitian auxiliary twist the shifted matrix can be made nonnegative with positive diagonal, and it is irreducible by the same graph as in PR82.2 step 1, since all seam factors are positive at imaginary twists. Its simple Perron eigenvalue strictly exceeds the real parts of its other unshifted eigenvalues, and hence gives the trace rate. This bounds all the corresponding tops above by \(P_N(u)\). The opposite inequality is step 3. Continuity of the finite spectral radius and the Hermitian top at the endpoint \(u=0\) gives the auxiliary assertion there.

**⟨1⟩6.** The matrix \(A_N(u)\) is irreducible for every \(u>0\), and the coefficient of \(u\) is nonzero.

> **⟨2⟩1.** A disc reconnection word connects any annular matching to its adjacent-pair matching for a cut in its puncture face, in both directions after forgetting orientations.
>
> **Proof.** Fix the cut. In its linear order let \(P_g\) be the consecutive adjacent-pair matching. Let \(E_g\) be the product of ordinary uncoloured Temperley–Lieb cap-cup diagrams on those disjoint pairs, with \(P_g\) as both top and bottom matching. H19 step 3 gives an ordinary disc word \(w_P\) taking \(P_g\) to \(P\). The cylinder diagram \(w_P E_g\) has top \(P\), bottom \(P_g\), and no through strands. Its adjoint gives the reverse diagram. All circles these disc words produce are contractible. The annular \(P_g\) has short adjacent cups and its hole in the face outside those cups, with parity determined by the cut \(g\).
>
> **⟨2⟩2.** Either direction is realised in \(A_N(u)\) between any assigned orientations of the two matchings.
>
> **Proof.** In the no-through diagram obtained in ⟨2⟩1 the top arcs and the bottom arcs are distinct components. Orient them to agree with the desired output and input signs at their respective endpoints, and choose any direction on the closed components. At each original cap-cup vertex the desired input and output sign patterns are each mixed. If their orders are reversed, use one exchange. If the orders agree, use two consecutive exchanges on the same pair; the intervening order is reversed and the additional small circle is contractible with weight \(D\). This replaces every uncoloured vertex by an oriented history. On the specified input annular matching its coefficient is positive because any loops formed have weight \(D\) or \(u>0\).
>
> **⟨2⟩3.** There are positive words from each adjacent-pair parity to the other, containing a spatial-circle factor.
>
> **Proof.** Compose the two ordinary full adjacent-pair layers on opposite parities. The inner union of oppositely staggered adjacent pairs forms one circle going once around the hole, using all the cyclic neighbour gaps in turn. The bottom and top matchings are the initial and final adjacent-pair parities. Apply the orientation procedure of ⟨2⟩2 to realise any specified signs. The essential circle remains in the composed diagram and has weight \(u\); additional circles from double exchanges are contractible. Hence at some step of this word an essential circle closes, which gives a nonzero \(u\)-coefficient in \(A_N(u)\).
>
> **⟨2⟩QED.** The two parities and the two directions of ⟨2⟩1–2 connect every oriented annular pattern to every other, using ⟨2⟩3. That substep also gives the dependence on \(u\).

**⟨1⟩7.** \(P_N\) is strictly increasing on \([0,\infty)\), \(s\mapsto P_N(e^s)\) is convex, and (2) holds.

> **⟨2⟩1.** If \(0\le u<v\) then \(\rho(A_N(u))<\rho(A_N(v))\).
>
> **Proof.** Step 6 gives an entrywise difference and irreducibility of the larger matrix. Strict Perron monotonicity applies, including when the smaller matrix is reducible.
>
> **⟨2⟩2.** The spectral radius is convex as a function of \(\log u\) for \(u>0\).
>
> **Proof.** The sum of all the entries of \(A_N(u)^k\) is a polynomial with nonnegative coefficients. Hölder's inequality bounds the value at \(u^\gamma v^{1-\gamma}\), \(0<\gamma<1\), by the geometric interpolation of the values at \(u,v\). Take \(k\)-th roots and use the finite matrix spectral radius formula on this entry sum. This proves log-convexity in \(\log u\), which implies convexity. Subtracting \(M/4\) preserves the latter.
>
> **⟨2⟩3.** The derivative in (2) exists and equals \(s_N\).
>
> **Proof.** For \(u>0\) the Perron eigenvalue of the affine matrix is simple by irreducibility and is locally analytic. By (1) at \(u=2\cos\theta\) near \(\theta=0\), \(P_N(2\cos\theta)=\lambda_N(\theta)\). The left side has second derivative \(-2P_N'(2)\) at zero. Use PR82.2 to identify \(2P_N'(2)=-\lambda_N''(0)=s_N\), which is the derivative with respect to \(\log u\) at \(u=2\).
>
> **⟨2⟩QED.** Combine the substeps.

**⟨1⟩QED.** Steps 3–7 prove (1) and (2), and yield \(\lambda_N(\pi/2)=P_N(0)<P_N(\mu)=\lambda_N(\theta(\mu))\).

## 2. Bounded scaled energy at \(b\)

**Inputs.** Keep §1, and PR61.3 as applied to this balanced interaction in PR76.4. Set \(\eta=\operatorname{arccosh}(D/2)\), \(B=\|\widetilde T\|\) for the auxiliary two-site bond at twist zero, and \(G_N=P_N(D)-P_N(\mu)\).

**Output PR85.2.** The charge-zero gap is exactly \(G_N\). With the true common unit subtraction, the full \(b\) gap satisfies
\[
  \min\{G_N,\,1/(2N)\}\le \Lambda_{1,N}-\Lambda_{b,N}\le G_N,\qquad
  0<G_N\le \frac{2B\eta^2 e^{2\eta}+4B\log(2/\mu)}{M}.               \tag{3}
\]
The lower-bound question is equivalently whether \(\liminf_N NG_N>0\) on the schedule. The imaginary auxiliary tilt gives the lower comparison
\[
       G_N\ge\lambda_N(i\eta)-\lambda_N(0)\ge\log(D/2)s_N .           \tag{4}
\]

**⟨1⟩1.** For real or complex \(\theta\), the conjugation by
\[
          \bigotimes_{i=1}^{M} \exp\big(i\theta (i-1)s/M\big)
\]
distributes the seam twist of \(\widetilde L_N(\theta)\) as the same conjugation of the right site by \(e^{i\theta s/M}\) on each oriented bond.

**Proof.** Every exchange preserves the sum of the two \(s\) values, because the two cap endpoints and the two cup endpoints have the same tag and opposite signs. The diagonal commutes with both values. On an unwrapped bond the left and right conjugations thus combine by subtracting their coefficients, leaving \(1/M\) on the right. On the wrapped bond the difference is \(-(M-1)/M\) and its initial twist supplies the remaining coefficient one. Every conjugation preserves the word basis subspace and is invertible, unitary for real \(\theta\).

**⟨1⟩2.** \(s_N\le 4B/M\).

**Proof.** Use the real normalised Perron vector at twist zero as a trial after the unitary change of gauge in step 1. Its expectation is even in \(\theta\), because complex conjugation interchanges the signs of the twist in this gauge. At each bond the norm of the second derivative of the rotated bond is bounded by \(4B/M^2\), using \(\|s\|=1\) and the double commutator. Its expectation at \(\theta\) is therefore at least its value at zero minus \(2B\theta^2/M^2\). Sum over the \(M\) bonds and use the Rayleigh principle to get \(\lambda_N(0)-\lambda_N(\theta)\le2B\theta^2/M\). Differentiate at the isolated top as in PR82.2 to obtain the bound.

**⟨1⟩3.** \(\lambda_N(i\eta)-\lambda_N(0)\le 2B\eta^2 e^{2\eta}/M\).

**Proof.** In the similarity gauge of step 1, the Hermitian part of every bond is the average of its conjugations by \(e^{\eta s/M}\) and \(e^{-\eta s/M}\) on its right site. Its difference in norm from the zero-twist bond is at most \(2B\eta^2 e^{2\eta/M}/M^2\) by the double-commutator integral bound, using \(\|s\|=1\); the odd first derivative cancels. Sum this estimate over all bonds. For a normalised right eigenvector of the similar matrix at the real Perron value, the expectation of the Hermitian part is the Perron value. Bound that expectation by the zero-twist top plus the norm difference.

**⟨1⟩4.** \(0\le P_N(2)-P_N(\mu)\le s_N\log(2/\mu)\), and \(P_N(D)-P_N(2)\ge s_N\log(D/2)\).

**Proof.** Apply the left and right tangent inequalities of convexity in \(\log u\) from §1 steps 6–7. At \(u=2\) the tangent slope is \(s_N\), by (2). The bound on the left difference has the indicated upper sign because \(\log\mu<\log 2\). Monotonicity gives nonnegativity.

**⟨1⟩5.** The bound on \(G_N\) in (3) and (4) hold.

**Proof.** Write \(G_N\) as \(P_N(D)-P_N(2)+P_N(2)-P_N(\mu)\). The first term equals \(\lambda_N(i\eta)-\lambda_N(0)\) by (1), and is bounded above by step 3. Bound the second by steps 2 and 4. Strict positivity follows from §1 step 7, and retaining the first term for a lower bound gives (4).

**⟨1⟩QED.** The two charge-zero maxima are the two pressures in (1). By PR76.4 and PR61.3 the true neutral top is charge zero, and every nonzero charge has unscaled deficit at least \(1/(2N)\) from this unit top. The true \(b\) top is the maximum over its charge blocks and at least its charge-zero top. Combine these facts with step 5 to give (3). Multiplying the sandwich by \(N\) gives the equivalence in the output.

**Open.** These bounds do not give an inverse-size lower bound on \(P_N(D)-P_N(\mu)\). The imaginary twist in (4) can detect pressure growth away from \(u=2\) even if \(Ns_N\) vanishes. The small-size [diagnostic in the PR82 review](../reviews/reconstruction/auxiliary-stiffness.md#diagnostic) suggests that the whole scaled difference may vanish. Proving or refuting that behaviour is separate from the exact identification of the two charge-zero tops.

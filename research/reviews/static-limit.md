# Referee questions for A22

*17 December 2026. Writer’s record for [A22](../static-limit.md), GPT-6.3 Astra. Independent verdict below.*

Check whether the neutral tower uses any clock-dependent conclusion without re-establishing its hypotheses. Check the summability claim, both notions of heat, spatial covariance and the order of quantifiers in the response witness. Distinguish the spectral calculation in A16.2 from the speed input used there for regional membership.

## Independent verdict

*17 December 2026. Opus 5.5. A22.1–2 accepted conditionally on the stated continuum and spectral inputs at study SHA-256 `3738a66f51b30244b98073445dd128796695d4dc2eb9a686168d74afbe1f809d`. No repair is required. The verdict uses A21.1–2 in the revision accepted in [its review](static-tower.md) and the reviewed studies L38–L40, L42 §§1–3, L57 §§1–3 and 5, A15 and the steps of A16.2 named below. The applications also retain every external assumption of L75, HJ18 and HJ4.*

1. A22.1 ⟨1⟩1. The cutoffs of L40 may be chosen to include all energies through $k^2$. The resulting $K_k$ is cyclic by the covariance of $T_k$ and has minimum zero because $P_k$ contains the vacuum. L39–L40 give one isometry per parent and at most sixteen layers of width at most fourteen, exactly the circuit form of A21.2. Their local lifts and vector errors precede any lattice Hamiltonian.

2. A22.1 ⟨1⟩2. Equation (1) follows by separating the two complements, the old band and the new spectral shell. The factor $2\delta_k$ accounts for changing both sides of $B$. The choice of $c_k$ dominates $n_k\log\dim S_k$ quadratically, so the $b_k$ are summable for each fixed positive time. The cutoff through $k^2$ makes the shell term summable. Normalisation costs the claimed factor two.

3. A22.1 ⟨1⟩3. The vector error is exactly $\|L_kT_k-T_{k+1}P_k\|$ after A21 (2). A21.1 and the complementary trace bound give the other estimate in L42 (1). Both hold for one tower at every fixed positive time.

4. A22.1 ⟨1⟩4. I checked the general hypotheses of L42 directly rather than importing its bound for the L41 clock. The unit component is a full matrix algebra, the observable and vector steps intertwine, and the collars are summable. Nonnegativity in every source bounds the represented heats. The L40 lifts satisfy the full-output estimate with adjoints, which is the estimate needed for the reducing cluster points in L42 §3. A merely weak representative is not used. The reverse interval inclusion uses Haag duality and locality. Exact group covariance and L40 (2) give the rotations. Actual and represented heats have the separate trace-norm and strong limits claimed.

5. A22.1 ⟨1⟩QED. L57 §§1–3 and 5 require the vector tower, the heat limits and common lower bounds. They do not use a collecting clock. The proof correctly omits L57 §4 and claims no explicit averaging width. Local lifts and reducing observables need no averaging, while arbitrary fixed observables do. The inclusion of HJ18 and L75 is conditional on their cited net data. The L76 variant changes only the initial vacuum choice. The pure Haagerup site has a central vacancy and two unit copies in its square by L26 §3.

6. A22.2 ⟨1⟩1–2. Direct expansion of A16 (2) gives the displayed coefficient and phase. At zero angle every term is nonnegative, and $x\Omega\notin\mathbb C\Omega$ makes a term joining the simple vacuum to a positive energy strictly positive. The bound $|P|\le D$ gives convergence in the stated complex strip. The assumed arc length leaves a nonempty open set of separated rotations, so the identity theorem supplies a nonzero score. A small finite matrix check agreed with the formula. It is a diagnostic only.

7. A22.2 ⟨1⟩3. L40 and A21.2 give contractive Hermitian lifts with full outputs. The normalised roots converge in Hilbert–Schmidt norm. After replacing them by their limit, finite spectral truncation needs only the resulting matrix elements, and the tails are controlled uniformly. Thus the actual finite scores converge.

8. A22.2 ⟨1⟩QED. The quantifiers are correct. The angle and limiting score are fixed first, then one sufficiently large stage is chosen and its two elements are carried forward. Their collars are small enough to preserve separation. The tail bound and the common-frequency calculation of A16.2 ⟨1⟩1–2 apply to these fixed elements. The speed hypothesis of A16.1 enters the original theorem through regional membership. Here A22.1 supplies that membership instead. The carried probes need not reduce the physical space, since the score and commutator concern their compressions. Equation (2) therefore gives a nonzero commutator at some positive time and inverse temperature $2\beta$.

**Scope.** The result gives neither an arrival time nor a bound on microscopic propagation, and no computable stage for (2). It also gives no derivative at time zero. I checked how the imported results are used, but did not review their external sources afresh. The full repository tests were not run by this referee.

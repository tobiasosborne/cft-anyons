# Cross-check of the conditional reconstruction theorem (principle.md)

18 December 2026. Signed by the independent **Claude Opus 5.5** cross-checker. The author is GPT-6.3 Astra, so this is a different model. Reviewed `principle.md` at SHA-256 `68a9c4809adac36b4ea2294bf98e2d3f99d41435855b76615606ebdbe72a3ed1` against cft-anyons `352baea`. My remit was the joins between the hypotheses and the conclusions. I read the module notes at these hashes: windows `b871…a337`, pressure `e6d6…5f06`, seams `1144…f858` and wave `ef77…a741a`, each matching its review, plus overlap `d5ff…19ab`, inclusion `40ca…030d`, height `c89f…585e`, puncture `667b…306d` and vacuum (the V4–V5 statements only) `1b24…db8`. No numerics or searches were used.

## Verdict

**No falsification found.** On every join I traced, the implication *inputs 1–4 of §2 ⟹ the §2 conclusions on joint subsequences* holds as stated. The same is true of the §3 equivalence and the §4 reduction, provided the imports listed under "Not checked" hold. I found no circularity. In particular:

- W3 obtains (V) from (S) without stresses or charged endpoints.
- Q needs V4–V5, and these come from (I) by M2. Nothing in Q feeds back into them.
- D1 uses Q4 only for covariance.
- W3 ⟨1⟩6 uses G2 only in the necessity direction, which §4 ⟨1⟩2 does not use.

The objections below concern scope and wording. The first is the one that most needs a change in the memo.

## Strongest objections

**O1. The data that selects $\mathcal C$ inside its Morita class is chosen, not reconstructed.** See the §2 bullet "the oriented inclusion determines the original $\mathcal C$" and the headline "recovered from its local operations".

- The object $\bigoplus_p m_p\,p$ comes from C1 (left display) and L3. It is fixed by the choice $K^{\rm cl}=\bigoplus_{a\in{\rm Irr}\,\mathcal C}\operatorname{Hom}(a,aY^n)$, which is the regular module.
- The multiplication is C1 (4). It is an exact finite identity.
- The braiding is the exact lattice exchange $W_{yx}=K(c)W_{xy}$ (D2 ⟨1⟩2 QED, D5 ⟨1⟩1, A70.3).
- D4 ⟨1⟩1–3 and D5 transport these identities to the limit. Inputs 1–4 enter only through survival: V4–V5 unitarity and separation, and D1 irreducibility and factoriality.

So the theorem shows that the categorical kinematics survive the limit faithfully. It does not show that the dynamics single out $\mathcal C$. From the neutral net $A$ alone, D3 gives only $Z(\mathcal C)$, that is, the Morita class. F-B–C confirms that a different height choice returns the dual category. The memo says some of this (§1 last sentence; the D-scope says "The abstract larger net alone is not the datum used here"), but the headline and the §2 bullet do not. **Suggested wording:** "the inclusion built from the regular height ring has module category $\mathcal C$; the Morita representative is fixed by the choice of height observables."

**O2. The seams are not independent physical evidence.** S-A ⟨1⟩1 gives each seam space as $\bigoplus_q H_q\otimes\operatorname{Hom}(d,Fq)$, with the puncture energies and no seam energy. It uses the same limits $H_q$ and the same endpoint families. S-A–S-D therefore offer a second algebraic route from the same D1–D3 and V data. They are not an independent realisation. The phrase "independent physical realisation by line defects" in §2 should say "independent algebraic route". S-C works with half-line endomorphisms of $\mathfrak B_R$ at a cut. It does not give line defects on the circle, and the memo's scope admits this.

**O3. §4 is not available on an arbitrary schedule.** This is a hidden schedule requirement, though correctly stated in §4 itself.
- W1 and W3 ⟨1⟩4 need (S), and the ring of length $20n$, at every target size $n$.
- T-B ⟨1⟩4 and QED compare all large even lengths to obtain (3).
- T-C ⟨1⟩2 uses an auxiliary even $l\le T/b_+$.

The §2 framing "Use an unbounded size schedule" therefore cannot be combined with §4 on a lacunary schedule. §4 rightly says "every sufficiently large even $n$". §2's subsequence conclusions are then subsequences of that full even schedule, and §5 should state that the R63 instance satisfies this.

**O4. The weakest external join is the exhaustion step D3 ⟨1⟩4–5.** It applies KLM Theorem 33 and Corollary 39, which are formulated for local nets on the line under KLM's axioms (Definition 8, modular PCT), to the *time-zero line net of a 2D net*. It supplies modular PCT only through L76 §2 and A88.1. I did not check KLM Definition 8 against the D1 outputs. If that transfer failed, "these punctures exhaust the localised sectors" and $\mu_A=\mathcal D^2$ would fall. D2, the inclusion index $[B(I):\pi A(I)]=\mathcal D$ from D3 ⟨1⟩1–2, and $\mu_B=1$ from C3 and P4 would survive, so D4–D5 would still identify $\mathcal C$ from the inclusion. The conclusion would then fail only at "braided equivalent to $Z(\mathcal C)$", which would weaken to "contains a full braided copy of $Z(\mathcal C)$". The memo should record this dependency.

**O5. The tiny-arc and sidewise transfer (W1–W3) is sound, but its mechanism is kinematic.** I re-derived the following.
- Hölder (3) with even powers: Cauchy–Schwarz against $|S|^{n-k}$, then scalar Hölder.
- Nonnegativity of the reflected turned traces, with even $m-2k$.
- The bound $g_w\le(\mathcal D/d_w)f_1^m$ by the positive unit row.
- The stationary-implies-translation-invariant argument (W3 ⟨1⟩1): commuting projections at norm distance one, on finite blocks.
- The passage from the global commutant into every arc (W3 ⟨1⟩3 ⟨2⟩1): exact finite duality on the unit puncture, A54.2, followed by L78.3 $\mathcal R(M)=\mathcal W(M')'$.

The last step relies on **exact finite Haag duality**. It holds for the full word algebra $\operatorname{End}(Y^{|J|})$ on $\operatorname{Hom}(1,Y^n)$ and for the full fixed-endpoint path algebras of the closed variant. It fails if the observables are cut down, for example to the Temperley–Lieb algebra generated by the cup bonds in the half-$E_8$ example. §1's "all categorical endomorphisms" is therefore essential to §4 and to D1 single-interval duality. The memo should say so where it states the reduction. Without it, a hidden sector of the unit puncture would no longer be forced into small windows. This is the very failure (S) is designed to detect.

**O6. Equal ray charges are left open.** The theorem allows $c_+\ne c_-$ (Q4, R4). That is consistent: modular PCT in D3 does not exchange chiralities. Physically one expects $c_+=c_-$ for a finite-dimensional local chain, but nothing in inputs 1–4 forces it, and I give no proof. This is not an error. Any downstream statement that uses reflection must carry the R4 symmetry, as the memo does.

**O7. Citation nit in §5.** The alias correction for R38.2 (2) is in wave.md "Checks and boundaries" and in the wave review Q1 ⟨2⟩1. It is not in Q4. The claim "18 central labels" for $Z(\tfrac12E_8)$ is not checked here.

## Requested attacks that failed

- **Trace normalisation in (I).** (I) does not depend on how the matrix blocks are weighted; see Lemma X below. M2's convention "taking multiplicities into account" is therefore harmless.
- **(P) ⟺ (III), §3 ⟨1⟩1–3.**
  - The profile coefficients are $r^{|m|}e^{-tv|m|}$ for $|m|\ge2$ and $re^{tv}$ for $|m|=1$.
  - The $|m|=1$ multiplier is bounded below by $r(e^{tv}-1)$.
  - The shift phases are distinct for $n>2L$.
  - Aliases are covered by (II), since $|m|\ge n$ at an alias.

  The equivalence holds.
- **Purity tests ⟹ input 1 (T-C).** The first ratio is at most $1/S_+$, so $S_+<2-\delta$ forces a uniform gap on the whole joint sum. The second ratio, by (1), gives $\eta<1$ in M3. Both checked.
- **Spurious sectors.** Several candidate counterexamples are excluded by the stated inputs:
  - spontaneous breaking, through the joint gap;
  - a symmetry acting trivially in the infrared, through the joint gap in twisted punctures or unbounded charged energies;
  - two speeds, through (P), with F-A as control;
  - a hidden phase label in the unit puncture, through (S) and O5.

  The critical XX chain with $\mathcal C=\mathrm{Vec}$ or $\mathrm{Vec}_{\mathbb Z_2}$ would, if it passes inputs 1–4, be assigned $\mu_B=1$ and $\mu_A=\mathcal D^2$ even though its chiral algebras are not rational. I see no contradiction: the Narain lattice is self-dual and the orbifold index is finite. The theorem rightly makes no chiral claim.

## Lemma X (new, proposed): (I) is independent of trace weights

**Inputs.**
- $M=\bigoplus_s M_{k_s}$ is finite-dimensional.
- $\rho,\sigma$ are states on $M$.
- The weights $\lambda=(\lambda_s)$ are positive, and $\tau_\lambda=\sum_s\lambda_s\operatorname{Tr}_s$.
- $R_\lambda,S_\lambda\ge0$ are the densities of $\rho,\sigma$ with respect to $\tau_\lambda$.
- $0<t<1$ and $L>0$.

**Output.** $\tau_\lambda(R_\lambda^{1-t}S_\lambda^{t})$ and $\tau_\lambda((R_\lambda-LS_\lambda)_+)$ do not depend on $\lambda$.

**⟨1⟩1.** $R_\lambda=\bigoplus_s\lambda_s^{-1}R_s$ and $S_\lambda=\bigoplus_s\lambda_s^{-1}S_s$, where $R_s,S_s$ are the densities at $\lambda\equiv1$.
**Proof.** $\rho(x)=\sum_s\operatorname{Tr}_s(R_sx_s)=\sum_s\lambda_s\operatorname{Tr}_s(\lambda_s^{-1}R_sx_s)$. Densities are unique because $\tau_\lambda$ is faithful.

**⟨1⟩2.** On block $s$, $R_\lambda^{1-t}S_\lambda^t=\lambda_s^{-1}R_s^{1-t}S_s^t$ and $(R_\lambda-LS_\lambda)_+=\lambda_s^{-1}(R_s-LS_s)_+$.
**Proof.** Functional calculus acts blockwise, and positive scalars factor out: $(1-t)+t=1$ for the first identity, and the positive part is homogeneous of degree one for the second.

**⟨1⟩QED.** Apply $\tau_\lambda$ to ⟨1⟩2. The weight $\lambda_s$ cancels $\lambda_s^{-1}$ in every block, so both expressions equal their values at $\lambda\equiv1$.

## Not checked

- The imported register items R10, R11, R31, R34, W36, L76, A54, A58, A70, A88, L78 and L83. I took their reviewed status on trust, apart from reading the L78.3 statement.
- KLM Definition 8 and Theorem 33 against D1 (see O4).
- E-C in energy.md, J1–J3, F-A–C, P1–P4, G1 and G3.
- The R63 external assumptions and the half-$E_8$ label count.
- The existence conjecture of §6.

Scope of this signature: the exact statement of principle.md at the hash above. Lemma X is a proposed result and needs review by a different model.

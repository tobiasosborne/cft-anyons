# Referee questions for L50

*16 December 2026. Writer’s record for [L50](../chiral-groups.md). Independent review below.*

Try to falsify the passage from permutation soliton energies to all summands, including multiplicity shifts. Check the index inclusions, hypotheses of Kac–Longo–Xu and the actual construction in Evans–Gannon, including the chirality and cocycle convention. Distinguish an existence theorem from an effective presentation. Does any step need an unproved assertion about all rational nets having trace-class heat?

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Read [L50](../chiral-groups.md) in full, [L49](../chiral-realisation.md) and [HJ6 §1](../haagerup-tower.md). External sources reopened at the cited pages:*

- *[Kawahigashi, Longo and Müger](https://arxiv.org/pdf/math/9903104v2): Corollary 32, p. 24; Corollaries 39 and 40, p. 27; Appendix B, p. 36.*
- *[Dong and Xu, Corollary 3.19, p. 14](https://arxiv.org/pdf/math/0411499#page=14).*
- *[Kac, Longo and Xu](https://arxiv.org/pdf/math/0312512): standing hypothesis, p. 30; Definition 6.5, p. 32; Theorems 8.5 and 8.7, p. 37.*
- *[Longo and Xu](https://arxiv.org/pdf/math/0309366): standing hypotheses of diffeomorphism covariance and split property; formula (14), p. 10; Theorem 6.3, pp. 27–28.*
- *[Evans and Gannon](https://arxiv.org/pdf/1804.11145): the remark on nets, p. 6; Theorem 2, p. 19; Theorem 3, p. 20; proof of Theorem 3, p. 36.*
- *[Carpi, Gaudio, Giorgetti and Hillier, Theorem 3.2, p. 11](https://arxiv.org/pdf/2211.12790#page=11).*

### Verdict

**Accept L50**, with five citation repairs to the study listed below. Every unitary group-theoretical fusion category has a completely rational chiral net realising its centre, with trace-class heat in every irreducible sector. L49 therefore applies to this whole class. No step assumes trace class for rational nets in general. Heat is proved directly for one lattice net and then carried through restriction to fixed points and through finite-index extension. The result is an existence statement. The study says so.

### Step-by-step audit

1. **§1, heat up a finite-index inclusion.** Let $\pi$ be an irreducible sector of $B$. KLM Corollary 39 gives finite statistical dimension when $B$ is completely rational. The chain of four algebras then has finite index at each step, so $\pi|_A$ has a finite-dimensional commutant. It is a finite sum $\bigoplus_i\sigma_i\otimes1_{n_i}$ of irreducibles of $A$.

   Write $U_\pi$ for the unique positive-energy implementation of $\pi$ (KLM Corollary 40) and $W=\bigoplus_iU_{\sigma_i}\otimes1$. The ratio $V(g)=U_\pi(g)W(g)^*$ commutes with $\pi(A)$, so it lies in $\bigoplus_i1\otimes M_{n_i}$. Since $W$ commutes with that algebra, $V(gh)=V(g)V(h)$.

   A continuous finite-dimensional unitary representation of the universal cover of $\mathrm{PSL}(2,\mathbb R)$ is trivial, because $\mathfrak{sl}(2,\mathbb R)$ is simple and not compact. Hence $D_\pi=\bigoplus_iD_{\sigma_i}\otimes1$, and the heat trace is a finite sum. **No multiplicity or energy shift can occur.** Here "common conformal action" must mean that the vacuum Möbius representation of $B$ restricts to that of $A$. This holds for fixed-point subnets and for the local extensions used.

2. **§2, the lattice net.** Dong and Xu Corollary 3.19 gives complete rationality with $\mu=|Q^*/Q|=1$. KLM Corollary 32 then says there are no nontrivial sectors. The heat trace $Z(t)$ is the standard lattice theta series times 24 oscillators and is finite. This is not a general assertion about rational nets.

3. **§2, solitons.** KLX Theorem 8.5 is stated for the full permutation orbifold $\mathcal D^{P_n}$. It says every irreducible DHR representation occurs in some restricted soliton $\pi_{\psi,p}$, under the completely rational standing hypothesis of p. 30. With a holomorphic base $\psi$ is trivial. By Definition 6.5 the soliton is a tensor product over the cycles of $p$ on one copy of the base vacuum space per cycle.

   Longo and Xu assume diffeomorphism covariance and the split property. The lattice nets of Dong and Xu are conformal nets of this kind. Theorem 6.3(b) identifies the Virasoro implementation of the cycle soliton with the one transported by the $\ell$-fold cover. Formula (14) gives $L_0/\ell+c(\ell^2-1)/(24\ell)$. Theorem 6.3(e) gives spins $i/\ell+c(\ell^2-1)/(24\ell)$, consistent with it. So (1) is exactly the heat trace of the soliton. It is finite since $Z(t/\ell)<\infty$.

   The product of the cyclic fixed nets of the cycles contains the symmetric fixed net with finite index. Item 1 applied to this restriction shows that each irreducible summand carries its own conformal Hamiltonian, so its heat is at most (1). This covers every sector of $(B_0^{\otimes m})^{S_m}$.

4. **§2, arbitrary $H\subset S_m$.** $(B_0^{\otimes m})^{S_m}\subset(B_0^{\otimes m})^H\subset B_0^{\otimes m}$. The outer inclusion has Jones index $m!$, so the inner one has finite index. A finite-group orbifold of a completely rational net is completely rational by a standard result of Xu, which I did not recheck. Item 1 then passes heat up to every sector of the $H$-orbifold. Going up from the symmetric orbifold avoids stabiliser conventions, as the study says.

5. **§3, Evans–Gannon.** Theorem 3 gives a net with representation category $D^\omega(G)$ for every $G$ and every class $\omega$. The proof on p. 36 starts from **any** holomorphic net of central charge 24. It takes a finite group $\tilde G$ mapping onto $G$ on which the inflation of $\omega$ is trivial, and a Cayley embedding $\tilde G\subset S_{|\tilde G|}$. Theorem 2 makes the twist of the permutation orbifold trivial because 24 divides $c$, so the orbifold has $D(\tilde G)$. A type-1 extension then gives $D^\omega(G)$.

   Evans and Gannon state the net version "by the same arguments" (p. 6). The step from a commutative haploid algebra in the unitary modular category to a commutative Q-system is supplied by CGGH Theorem 3.2: rigid haploid algebras in a C\*-tensor category are equivalent to Q-systems. Longo–Rehren then gives the local extension. Its index is the dimension of the algebra object, which is finite. Items 1–4 give heat in every sector. With $B_0=(E_8)^{\oplus3}$ as base this choice is legitimate.

6. **Chirality and cocycle convention.** Theorem 3 covers every class in $H^3(G,\mathbb T)$. The opposite of a pointed unitary category is pointed with a unitary cocycle. Reversing the braiding therefore stays within the class, and the convention cannot exclude any target. The twists are preserved, since the pseudo-unitary ribbon structure is unique.

7. **Group-theoretical scope.** By definition a group-theoretical category is Morita equivalent to some $\mathrm{Vec}_G^\omega$. Every class has a unitary representative. Morita transport is as in L49 §3. The example of $\mathrm{Vec}_{S_3}$ (6 simples), $\mathrm{Rep}(S_3)$ (3) and $D(S_3)$ (8) is correct.

### Falsification attempts

- *A summand with an energy shifted relative to the soliton.* Excluded by item 1. The only freedom is a homomorphism of a connected noncompact simple group into a compact group.
- *Infinitely many summands with unbounded multiplicity.* Excluded by finite index. Even without it, each summand's heat is bounded by (1).
- *A sector of the orbifold not reached by any soliton.* Excluded by KLX Theorem 8.5. Its hypothesis, a completely rational base, holds.
- *Hidden use of the general conjecture.* None. Every sector heat is bounded explicitly by a lattice theta series through finitely many restrictions and extensions.
- *Dependence on the particular holomorphic net.* Evans and Gannon allow any holomorphic net of central charge 24. The scope note that the net is not unique is correct.

### Strongest objection

The weakest link is external. The net form of Evans–Gannon Theorems 1–2 is asserted by analogy with VOAs (p. 6). I did not re-verify the twist computation of Theorem 2 or the identification of the local modules with $D^\omega(G)$. The extension step is independently supported by CGGH Theorem 3.2 and Longo–Rehren. The orbifold category of a holomorphic net is a twisted double by standard results. So a residual error could affect which cocycle is reached, not whether a twisted double is reached. Since every class is claimed, such an error would shrink the class to those twisted doubles that are actually reached. I regard this as unlikely but unchecked.

### Repairs made to the study

1. §1. KLM citation corrected to Corollaries 39 and 40 on p. 27 and Appendix B on p. 36. It previously cited Corollaries 32 and 39 with a link to p. 24.
2. §2. Holomorphy of $B_0$ now cites Dong and Xu for $\mu=1$ and KLM Corollary 32 for the absence of sectors.
3. §2. The completely rational standing hypothesis of KLX (p. 30) is recorded. The page of Definition 6.5 is corrected to p. 32.
4. §2. "The covariance calculation, p. 28" was replaced by Longo and Xu Theorem 6.3(b) and (e), pp. 27–28.
5. §3. "A holomorphic charge-24 net" now reads "any", matching Evans and Gannon. Untwistedness of the double for $24\mid c$ is cited to their Theorem 2, p. 19.

### Open

- An effective presentation of the local operator lists for these nets. The study claims none.
- Group-theoretical categories are a small part of all fusion categories. Haagerup, for instance, is not covered. Its chiral realisation is open.
- Status header, register and plan are left to the coordinator.

### Diagnostics

None beyond reading the sources. No numerics bear on these steps.

— Claude Opus 5.5, independent referee, 16 December 2026

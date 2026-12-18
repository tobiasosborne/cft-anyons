# Independent referee report on Q1–Q4 (wave.md)

18 December 2026. Signed by the independent Claude Opus 5.5 referee. Reviewed `wave.md` SHA-256 `ef77c9fa6e0a81e8c227022d22137c967011163d0f81709f48389ead509c741a` against repository revision `352baea4a177488a5a291ec51b448493097316aa`. V4–V5 of `vacuum.md` are taken as given, as instructed. The proof is by GPT-6.3 Astra, so this counts as a review by a different model. No numerics, simulations or searches were used.

**Verdict.** Pass for Q1–Q4 as a conditional stress-reconstruction criterion, within the scope below. Every numbered step was checked. No mathematical error was found. Read the inputs as importing **all** V3–V5 hypotheses, including the uniform simple gap of V5 on the whole joint sum. Points R1–R3 are scope or editorial and need no change to the argument. Item R4 is an added Lamport lemma. It is a proposed result and needs its own review.

## Q1

- **⟨1⟩1.** (Q) bounds every entry once both energies lie in a fixed band, so diagonal extraction applies. $E_{m,N}^*=E_{-m,N}$ because $h_{j,N}$ is self-adjoint. For an output at limiting energy $e$, the (W+) multiplier is $(e^{-te}-e^{-t|m|})e^{-ae}$. It vanishes only at $e=|m|$, and the multiplier at $\pm1$ never vanishes. Correct.
- **⟨2⟩1.** The multiplier is $\hat g(e'_N-e_N)$. On the output band $[j,j+1)$, (Q) at level $K+j+1$ gives $C(2+K+j+|m|)^2$. Rapid decay of $\hat g$ and of $\hat f_m$ makes the tail uniform. Aliases are harmless. For $m\not\equiv0 \pmod N$, $E_{m,N}$ is periodic in $m$. At $m\in N\mathbb Z\setminus\{0\}$ the scalar is $O(N^2)\le O(|m|^2)$, which matches the note's check. Finite ordered coordinates below a regular cutoff come from V2. Correct.
- **⟨2⟩2.** Without its scalar, $\sum_m\hat f_mE_{m,N}=\lambda N\sum_j f(j/N)h_{j,N}$ is local with norm $O(N^2)$. The collar error in L83.2 is exponential in $N$ at fixed physical $r$, because the speed is $O(1)$ in turns per unit time. The representatives $Y_N$ are uniformly bounded and converge on limits of convergent sequences. Correct. This is the same mechanism as the reviewed E-A ⟨2⟩4.
- **⟨2⟩QED.** R29.1 step 4 applies. Well-definedness and symmetry follow from (2) with $Y=Y_1^*Y_2$. Correct.
- **⟨1⟩3.** The identity is d'Alembert's for transfers $\pm m$. Here $\widehat{(f_u)}_m=\hat f_m e^{-imu}$, and $\tau_{\pm u}$ multiplies a transfer $\delta$ by $e^{\pm iu\delta}$. On $\Omega$ the outputs lie at $|m|$, so both sides give $2\cos(mu)$, including when $m$ and $-m$ share an output energy. Uniqueness needs only that $\mathcal A(I)'\Omega$ is dense, which is equivalent to separation (V4). *Editorial:* $\tau_u(E_g(f))=E_{g(\cdot-u)}(f)$ already lies in step 2. Citing L83.3 (6) is unnecessary.
- **⟨1⟩4 and QED.** Choose $g\ge0$ with $\hat g(e'-e)\ne0$. Then $\cos((e'-e)u)=\cos(mu)$ on an interval, so $|e'-e|=|m|$. The bound $\|E_m\Pi_K\|\le C'(2+K+|m|)^2$ follows. Dominated convergence as $g\to\delta$ after the size limit is valid with weights $|\hat g|\le1$. **Q1 is a genuine weakening of E-A.** The note does not need (B), (T) or (G), nor full-norm convergence of $E_{m,N}\Omega_N$. Only matrix-entry limits are claimed, and nowhere is a raw lattice product passed to the limit.

## Q2

- **⟨1⟩1.** $D^\sigma(f)$ equals $\tfrac12(\text{spatial derivative})-\tfrac12[H,E^\sigma(f)]$. The time derivative is taken on fixed inputs. This is legitimate because $E(f)\xi\in\operatorname{Dom}H$ follows from fixed transfers and $\sum|\hat f_m|(e+|m|)^3<\infty$. Adjoint partners are consistent: $(i[H,E(f)])^*=i[H,E(\bar f)]$. Thus $D_m^*=-D_{-m}$ and $A_m^*=A_{-m}$. The convention $D_0=0$ agrees with the formula. Correct.
- **⟨1⟩2.** The bounded approximants $T(1+T^*T/b)^{-1}$ lie in $\mathcal A(I_1)\subset\mathcal A(I_2)'$, and the limit on $\mathcal V$ uses $\mathcal V\subset\operatorname{Dom}T\subset\operatorname{Dom}T^*$. The product crossing is the reviewed R24 §3 step 7 argument with truncations. Correct.
- **⟨1⟩3.** The commutator distribution is supported on the diagonal and has finite order. This gives polynomial dependence in the first index at fixed total index. The degree bound comes from growth: $|m|\cdot(e+|k-m|)^2(e+|m|)^2$ is of order five. Correct.
- **⟨1⟩4.** On the mixed diagonal the transfer is $-(2m-k)$, so a fixed entry is nonzero for at most one $m$ and the polynomial vanishes. $b_k(m)/m$ has degree at most four and is odd about $k/2$ on an infinite set, hence cubic. Correct, including $b_k(0)=0$ and the exclusion of $m=k$, where $A_0=0$ is only provisional.
- **⟨1⟩5.** Write $F_k=\alpha(m-k/2)+\beta(m-k/2)^3$. Then $F_k(k)=kA_k$ gives exactly (4) with $C_k=\beta$. At $k=0$, $F_0=Rm+C_0m^3$. The adjoints $F_k(m)^*=F_{-k}(m-k)$ give $C_k^*=C_{-k}$. Correct.
- **QED (6).** The fourth difference of the quartic $b_{u+v}(u+j)$ is $4!\,C_{u+v}$, and the convolution gives $\chi g=g$. Correct.

## Q3

- **⟨1⟩1.** $A_{n+i}\xi_j=0$ for large $n$ by positivity of $H$. Then $n^{-3}F_{i-j}(n+i)\to C_{i-j}$, and the lower-order $R$ and $A_k$ terms drop out. Correct.
- **⟨1⟩2.** $S_{2n}-2S_n=6n^3C_0$ is checked. With $n=\lfloor K\rfloor+1$, $\|C_0\Pi_K\|\lesssim(1+K)^4/n^3=O(1+K)$. Single-transfer components are bounded by the full mode by orthogonality. Correct.
- **⟨1⟩3.** A $2\times2$ instance of (7) gives $|\langle\eta,C_l\xi\rangle|^2\le\langle\eta,C_0\eta\rangle\langle\xi,C_0\xi\rangle$, and (8) follows. Hence $\|C_lx\|\le C(1+|l|)^{1/2}\|Px\|$ and $[P,C_l]=-lC_l$. The E1 §3 step 6 criterion, as stated in `research/energy.md`, then applies exactly. The positivity proof via $C(|u|^2)$ and $\sqrt{f+\epsilon}$ is correct. Maximality identifies the affiliated extension.
- **⟨1⟩4.** The vacuum polynomial $p(n)=\langle\Omega,[C_n,C_{-n}]\Omega\rangle$ is odd, and by (8) at $e=0$ it grows at most linearly. Hence $p(n)=bn$ with $b\ge0$. Correct.
- **⟨1⟩5.** I recomputed the kernel. With $z=e^{2\pi i(y-x)}$, $\sum_{n\ge1}nz^n=z/(1-z)^2=-1/(4\sin^2\pi(x-y))$. With real tests, $\overline{\hat f_{-n}}=\hat f_n$, so the pairing is $\gamma^2\hat f_0\hat g_0+b\sum_n n\hat f_n\hat g_{-n}$, as stated. Positivity for separated bumps holds because the two closures are positive operators affiliated with commuting algebras. Take the product of commuting bounded spectral truncations, then take limits on $\Omega$, which lies in both domains. A positive $b$ gives a strictly negative pairing for close disjoint bumps. **The argument is correct, and it is the main new mechanism.** It replaces the twelve vacuum identities of R30.2 by locality plus positivity.
- **QED.** $C(f)-\gamma\hat f_0$ is local, symmetric and kills $\Omega$, so the uniqueness argument of Q1 step 3 applies. Correct.

## Q4

- **⟨1⟩1.** I checked the Jacobi computation. $(n^2-n-2)+(-n^2-n+2)=-2n$. For $n=\pm1$, the substitution, for example $A_1=[A_3,A_{-2}]/5$, gives $[L_0,A_1]=-A_1$. Also $R=2L_0-\gamma$ and $c=12\gamma$. Correct.
- **⟨1⟩2.** The displayed bracket holds at every pair $(m,k)$, including $m=0$ and $m=k$. The second difference has coefficient $2\cdot2!=4$. The scalar series converges. Correct.
- **⟨1⟩3.** (W+) gives $L^\sigma_{-1}\Omega=0$, and the brackets with $L^\sigma_1$ then give $L^\sigma_0\Omega=0$. The mode cancellation leaves $\hat f_0(H-L_0^+-L_0^-)$, which is local and kills $\Omega$, so it vanishes. Correct.
- **⟨1⟩4.** This imports E-C ⟨1⟩5–6 as reviewed, under the same conditions: adjoints, the invariant span, scalar centres, $H\ge0$ with finite bands, and weak locality. Accepted on that basis. I did not recheck R10 or R11.
- **QED.** $c_\sigma=2\|L^\sigma_{-2}\Omega\|^2$, and $L^+_{-2}\Omega=E_{-2}\Omega$ and $L^-_{-2}\Omega=E_2\Omega$. If both charges were zero, every mode would kill $\Omega$, giving $H=0$. Correct.

## Points of scope and the requested attacks

- **R1 (hypotheses, editorial).** State in the inputs that V3–V5 are imported with all their hypotheses: the defect on all proper arcs at one $\beta$, the fixed-range O(N)-strength word interactions, and the **uniform simple gap of V5 on the whole joint sum**. Also state that $h_{j,N}$ is a common neutral word density, so that $H_N=E_{0,N}$ is the V3 Hamiltonian. The sentence "Only those properties … are used" covers §1 only. §§2–4 also use L78.3 (4), R29.1 step 4, R24 §3 step 7, R39.1, R30.1, E1 §3 step 6, R10, R11 and E-C ⟨1⟩5–6.
- **R2 (the quadratic exponent is used at its limit).** Replace (Q) by the exponent $b$. Q3 ⟨1⟩2 then gives $\|C_0\Pi_K\|=O(K^{2b-3})$, so the E1 criterion in Q3 ⟨1⟩3 needs $2b-3\le1$, that is $b\le2$. Separately, (9) stays linear only for $b<3$. An $n^3$ term would give the kernel $(4+2\cos\theta)/(16\sin^4(\theta/2))>0$, and positivity would then not contradict it. So the route works as written only for $b\le2$. In a unitary positive-energy Virasoro representation the compressed modes grow like $(1+K+|m|)^{3/2}$, so (Q) is not restrictive for the intended limit.
- **R3 (statement, central charges).** The equality $c_+=c_-$ is honestly left open. D1 is fed through R34.1, which I find does not itself require equal charges. Downstream uses that need equal charges, such as modular or reflection statements, must carry the extra condition. R4 gives a finite-size sufficient test.
- **Requested attacks, none fatal.**
  - *Derivative locality:* valid, by differentiating translates on fixed inputs (Q2 ⟨1⟩1).
  - *Hidden regularity:* only (Q), (W+), heat bounds and locality enter. No lattice product, current or tail estimate is used.
  - *Central term:* fixed by Q3 and normalised by $E_0=H$ together with the frequency fixed by (W+).
  - *Q3's disjoint positive fields:* correct, by strong commutation of affiliated positive closures.
  - *Chirality:* the mixed brackets vanish by the transfer count.
  - *Zero modes:* $A_0=0$ is provisional and consistent. $L_0$ is defined by bracket and identified through $H$.
  - *Caveat:* the limit is the weak entry limit. Without R4 ⟨1⟩1, $c_\sigma$ need not equal the limit of the **undamped** lattice weight $2\|E_{\mp2,N}\Omega_N\|^2$.

## R4. Added lemma: central charges from the damped lattice weight (proposed, Claude Opus 5.5)

**Inputs.** The inputs of Q1–Q4, including (Q) and (W+) at the fixed $a>0$. For all large $N$, a unitary or antiunitary $\Theta_N$ on the joint finite space with $\Theta_NH_N\Theta_N^{-1}=H_N$ and $\Theta_NE_{2,N}\Theta_N^{-1}=\zeta_NE_{-2,N}$, where $|\zeta_N|=1$. Examples are complex conjugation in a basis in which every $h_{j,N}$ is real, or a reflection taking $h_{j,N}$ to $h_{c-j,N}$.

**Output.** For fixed $m\ne0$, $e^{-aH_N}E_{m,N}\Omega_N\to e^{-a|m|}E_m\Omega$ in full output norm, and $c_\sigma=2e^{4a}\lim_N\|e^{-aH_N}E_{-2\sigma,N}\Omega_N\|^2$. Under the symmetry hypothesis, $c_+=c_-$.

**⟨1⟩1.** The damped vacuum vectors converge in full norm.
**Proof.** $\Omega_N\in\operatorname{ran}P_N(j+1)$, so (Q) gives $\|1_{[j,j+1)}(H_N)E_{m,N}\Omega_N\|\le C(2+j+|m|)^2$. After damping, the tail above $L$ is at most $\sum_{j\ge L}Ce^{-aj}(2+j+|m|)^2$, uniformly in $N$. Below a regular cutoff $L$ the ordered coordinates eventually form a fixed finite set (V2), and their entries converge by Q1 ⟨1⟩1. By Q1 ⟨1⟩1 and ⟨1⟩4 the limit is supported at energy $|m|$, so it equals $e^{-a|m|}E_m\Omega$.

**⟨1⟩2.** $c_+=2\|E_{-2}\Omega\|^2$ and $c_-=2\|E_2\Omega\|^2$.
**Proof.** Q4 QED, with $E_{\pm2}=A^+_{\pm2}+A^-_{\mp2}$ and $A^\pm_2\Omega=0$ by transfer.

**⟨1⟩3.** $\|e^{-aH_N}E_{2,N}\Omega_N\|=\|e^{-aH_N}E_{-2,N}\Omega_N\|$ for all large $N$.
**Proof.** The V5 gap makes $\Omega_N$ the unique joint zero vector up to phase. $\Theta_N$ preserves $\ker H_N$, so $\Theta_N\Omega_N=\omega_N\Omega_N$. $e^{-aH_N}$ is a real function of $H_N$, so it commutes with $\Theta_N$ in either case, and $\Theta_N$ preserves norms.

**⟨1⟩QED.** ⟨1⟩1 with $m=\mp2$ and ⟨1⟩2 give the formula for $c_\sigma$. ⟨1⟩3 makes the two limits equal.

**Scope checked.** Unitary fusion categories with the V3–V5 hypotheses on a common extraction, a common local neutral density with one scalar subtraction, and (Q) and (W+) on that extraction. **Not shown:**
- (Q) or (W+) for any concrete family
- comparison across extractions
- convergence of raw lattice products or undamped vacuum weights
- $c_+=c_-$ without an R4-type condition
- R4 itself, which is unreviewed
- any recheck of R10, R11 or E-C ⟨1⟩5–6 beyond their import as reviewed results

# Can we omit the third harmonic altogether?

*18 December 2026. R44, after a proof by the GPT-6.3 Astra prover, developed by the GPT-6.3 Astra coordinator. [Review record](reviews/two-harmonics.md).*

**Question.** In [R41.2](one-wave.md) the second harmonic must have a single energy, and a separate inequality compares the static responses at two and three. Is that inequality independent?

**Idea.** Use the affine bracket from [R43](scalar-cubic.md) at total index two. It identifies the conserved current on the second vacuum excitation. The energy bracket then computes a moment of the third excitation. The reflected inequality from R41 leaves no room for variance.

## 1. The third frequency is forced

**Inputs.** Take [R42 §§1–2](current-bracket.md), R43 and R41 on their common extraction under the uniform cup and buffered crossing hypotheses. Work in the neutral vacuum component and use [R39 §1](three-harmonics.md) for $\mu_m,M,C_s$, with $H=\lambda D$ and $E_m,P_m$ in those units. Suppose
$$
                 E_{\pm1}\Omega=0,\qquad
                   H E_{\pm2}\Omega=2 E_{\pm2}\Omega .                \tag{1}
$$
The second assertion includes domain membership.

**Output R44.1.** Every $E_m\Omega$ has energy $|m|$ or vanishes. Thus (1) suffices for both tests of [R33](cup-wave.md).

**⟨1⟩1.** Write $u_s=E_{2s}\Omega$ for $s=\pm1$. Then
$$
       P_0\Omega=P_s\Omega=0,\qquad
                  P_{2s}\Omega=s u_s,\qquad P_0 u_s=2s u_s .
$$

> **⟨2⟩1.** The first two equalities hold.
>
> **Proof.** Apply R42.1 (2) to $\Omega$ using (1) and $H\Omega=0$. In particular $[E_{-1},E_1]\Omega=2P_0\Omega$. All identities first hold against finite energy test vectors, which determine the negative half-scale outputs.
>
> **⟨2⟩2.** On $\Omega$, $b_{2s}(s)$ vanishes and $b_{2s}(2s)$ equals $-2s u_s$.
>
> **Proof.** Evaluate $[P_s,E_s]$ using the two vanishing outputs. For $[P_{2s},H]$ use ⟨2⟩1 and (1).
>
> **⟨2⟩QED.** The function $b_{2s}$ is affine by R43.2. At zero its value on $\Omega$ is twice its value at $s$ minus that at $2s$, giving $2s u_s$. This is $[P_0,E_{2s}]\Omega=P_0u_s$ by ⟨2⟩1 and conservation.

**⟨1⟩2.** The current output at $3s$ is a Hilbert vector with
$$
                         \|P_{3s}\Omega\|^2=4\|u_s\|^2 .
$$

**Proof.** The energy bracket of R42.1 (2) gives $E_s u_s=sP_{3s}\Omega$ and $E_{-s}u_s=3sP_s\Omega=0$ as forms on finite vectors. The left sides are actual vectors by (1). Evaluate $[E_{-s},E_s]=2sP_0$ between $u_s$ and itself and use step 1. The norm difference is the asserted square.

**⟨1⟩3.** For the probability measure $d\nu(e)=e\,d\mu_3(e)/M(9)$, the mean is three.

**Proof.** By R41.1 step 1, $M(x)=B x(x-1)$ with $B>0$. Hence $M(9)=6M(4)=12\int d\mu_2$. By R42.1 (2) the energy coefficients of $H E_{3s}\Omega$ equal those of $3sP_{3s}\Omega$. Step 2 gives square summability, hence domain membership and $\int e^2\,d\mu_3(e)=36\int d\mu_2$. Divide.

**⟨1⟩4.** The second moment of $\nu$ is at most nine.

**Proof.** For $t>0$, R41.1 (2) gives $C_t(9)\ge M(9)/(9+t^2)$ under (1). Thus
$$
        \int\frac{t^2e^2}{e^2+t^2}\,d\nu
         =t^2\left(1-\frac{t^2 C_t(9)}{M(9)}\right)
                                \le\frac{9t^2}{9+t^2}.
$$
Increase $t$ to infinity and apply monotone convergence.

**⟨1⟩QED.** Steps 3–4 imply zero variance. Hence $\mu_3$ is supported at three by the gap of R39.1 step 1. Apply R39.3 with indices one, two and three. The two signs are included since a vanishing sum of nonnegative spectral masses forces both to vanish. Use R33.1 step 1.

## 2. Two static tests

**Inputs.** Drop (1). Use the limits $K_1,K_2,V,a$ from R41 §2 at $\lambda=1$ on the same extraction. The coefficient $a$ is obtained from the finite double commutator by [R40.1](current-moments.md).

**Output R44.2.** A time unit $\lambda>0$ passing both R33 tests exists exactly when
$$
                    K_1=0,\qquad V^2\ge-12a K_2 .                       \tag{2}
$$
Under these conditions both the inequality and the omitted third-harmonic condition in R41.2 are equalities, and
$$
                    \lambda=\sqrt{K_2/(-3a)},\qquad
                           c=2\lambda^2 V=-12\lambda^3a .              \tag{3}
$$

**⟨1⟩1.** If (2) holds then $a<0$, $K_2>0$ and (1) holds after the change of units in (3).

**Proof.** By R41.2 step 2 the opposite inequality holds under $K_1=0$, with equality forcing a single positive energy in the second harmonic. Its value at unit scale is $\sqrt{-12a/K_2}$ since $M(4)=-12a$ and the inverse moment is $K_2$. The first harmonic vanishes by positivity of the inverse moment and the gap. This proves the claims after scaling.

**⟨1⟩QED.** Apply §1 to step 1. For the converse and the constants use R41.2, which also gives $3K_3=8K_2$. The [R34](cup-conformal.md) conclusion applies when the tests pass.

**Scope.** The equivalence concerns one extraction. Neither condition in (2) has been proved here for the uniform cups. In particular a sum of contributions at different speeds could pass the first condition and fail the equality in the second.

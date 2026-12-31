# Arithmetic factors for the four index-one families

30 December 2026 · Research proof for review

I use the ordinary tensors and quartet of [S6-wild §§1–3](S6-wild.md). Write $p=\pm\mathrm i$, $w_p=\exp(\mp 2\pi\mathrm i/16)$ with the corresponding sign, and $C_p^0=\operatorname{Ind}_{L/F}\beta_p$ for the raw monomial,
$$
 L=F(u),\qquad u^4=t(1+u),\quad
 \beta_p(u)=1,\quad\beta_p(1+u)=p,\quad
 \beta_p^2=\chi=\operatorname{AS}(1/u).
$$
The centered test is $C_p=C_p^0\nu_{w_p}$, where $\nu_w(t)=w$ is unramified. In particular $w_p^4=p^{-1}$, $W(C_p)^2=w_p^2$ by [S6q-monodrop §1](S6q-monodrop.md). Use symplectic $R_e,D,D(u)$ for $e=0,1$, with $D$ the rank-two Swan-one entry and $D(u)$ its analogue over $L$. The rows $X$ are centered lifts of
$$
 X_{R_e}^0=R_e\otimes D,\qquad
 X_{C_p}^0=\operatorname{Ind}_{L/F}(\beta_p D(u)).
$$
Put $P=W(X\otimes Y)$, $W=W(X)$. I obtain the following sixteen entries in the normalization of [S6p-assembly §3](S6p-assembly.md).

| Row subscript $U$ | Test $Y$ | Pair Swan | Invariant |
|---|---|---:|---|
| Any | $U^\vee$ | 19 | $P^2/W=W(Y)^2$ |
| $R_e$ | $R_{1-e}$ | 20 | $P/W^2=-1$ |
| $C_p$ | $C_p$ | 20 | $P/W^2=p$ |
| $R_e$ | $C_p$ | 22 | $P/W=(-1)^e w_p^{-2}$ |
| $C_p$ | $R_i$ | 22 | $P/W=(-1)^i p$ |

These agree with [S6r-one](S6r-one.md). I calculate over $F=\mathbf F_2((t))$ with the constant-coefficient sign and trace pullbacks. The final representations and products have highest break at most $3/4$, so the full table transfers by [Dyadic §4](Dyadic.md). The intermediate higher breaks in the proof are used only in equal characteristic. Induction constants have square one here by duality for permutation representations and $-1=1$ in the field.

## 1. Standards and the mixed pairs

The orthogonal determinant-one tensor $R_e D$ has root one by [Deligne (1.4)–(1.5)](https://publications.ias.edu/sites/default/files/Number26.pdf#page=3) as in [S6q-towers §1](S6q-towers.md). Against $R_e$ the product is self-dual, so the closest square is one as well. For the other raw row $X_{C_p}^0$ the determinant at $t$ is $\beta_p(t)^2=-1$ and the root is $W_L(\beta_p)^2=p$, by strict twisting and the quartic sum in S6q-monodrop §1. Write $X_{C_p}=X_{C_p}^0\nu_z$ with $z^8=-1$, so $W=z^6p$.

Here is the common square used on the two mixed pairs.
$$
 W_L\big(\beta_p R_e|_L\big)^2
 =W_F(C_p^0\otimes R_e)^2=(-1)^{1+e}.                       \tag{1}
$$
For the second equality pass to the unramified quadratic $E$. In [S6q-mixed §5 (4)](S6q-mixed.md) use $j=1$, $\ell(1)=-1$, $\ell(\omega)=-p$ for a primitive residue unit $\omega$. The three factors over $E$ are $-1,-p,(-p)(-1)^e$, giving $(-1)^e$. The unramified quadratic induction constant disappears in rank sixteen and the unramified sign acts at exponent eleven by S6-wild §2, proving (1).

The representation $\beta_p R_e|_L$ is pure of break $7/4$ by the quartic index change from $11/16$. Thus $D(u)$ of break $1/2$ is strictly below half. Strict twisting with its trivial determinant gives the square (1) as the raw pair root for $X_{C_p}^0$ against $R_e$. After dividing by $W$ the shift is $z^{16}=1$, giving $(-1)^e p$.

In the other order $D|_L=\chi T$ for a tame rank-two $T$ of determinant one by [S4-wild, quartic induction](S4-wild.md). Absorb $\chi$ into $\beta_p$ and apply the same strict twisting rule with $T$. This gives (1) with $p$ replaced by $-p$. Centering the test contributes $w_p^{22}=-w_p^{-2}$. This proves both Swan-22 rows.

## 2. The two monomial tests on the quartic inductions

Write $q=\pm\mathrm i$ for the raw test label. Over $L$ decompose
$$
 \beta_p C_q^0|_L=\beta_p\beta_q\oplus B,\qquad
 B=\operatorname{Ind}_{M/L}\mu .
$$
Here $M=L(w)$, $w^3=t$, and $\mu$ is the product of the pullback of $\beta_p$ and the conjugate pullback of $\beta_q$ under $u\mapsto u+w$. This is the single off-diagonal orbit of [S5-Q4 §1](S5-Q4.md). Its line has break five and $B$ has break $5/3$. With prime $s=w/u$ the conjugation acts by $s\mapsto s/(1+s)$, and $1/u=s^{-3}+1$. Hence
$$
 \mu^2=\operatorname{AS}(s^{-2}+s^{-1}+1)=\operatorname{AS}(1).
$$
This is the unramified quadratic sign. The trace additive character has conductor ideal exponent zero on $L$ and $-2$ on $M$. Thus the unramified sign acts at exponent $6+2=8$ on the line root. By $\mu^\vee=\mu\mu^2$ and duality, $W_M(\mu)^2=1$ and therefore $W_L(B)^2=1$.

Strict twisting by $D(u)$ on this rank-three summand gives exactly that square. The raw pair is therefore $W_L(D(u))$ when $q=-p$, with square one, and $W_L(D(u)\chi)=-1$ when $q=p$ by [Binary-transfer §4](Binary-transfer.md). The determinant is trivial in both rank-two calculations. After centering the two answers are
$$
 \frac{P_{19}^2}{W}=z^{32} w_{-p}^{38}/p=w_{-p}^2,\qquad
 \frac{P_{20}}{W^2}=-z^8 w_p^{20}/p^2=p .
$$

## 3. A quadratic line for the product of distinct towers

It remains to prove $W_F(R_0R_1D)=-1$. The following odd tame restrictions preserve the signs we need. For a self-dual determinant-one entry of even rank, pure positive break and even Swan, the root after totally tamely ramified restriction of odd degree with trace additive character is its odd power. Indeed induction multiplies by the tame permutation representation whose determinant is unramified of order at most two, since inertia acts by an odd cycle. Its determinant correction has even exponent by [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22), and the induction constant disappears. The additive character may be rescaled on a determinant-one entry.

Take $U=F(v)$, $v^5=t$, and use
$$
 Y^{16}+Y=v^{-3},\qquad T^{16}+T=v^{-1},\qquad N=U(T).
$$
I claim that $(R_0R_1)|_U$ is induced from a quadratic line $\alpha$ on $N$ of break 35. On inertia the line is
$$
 \operatorname{AS}\big(T^{35}+T^{25}+T^5\big).                       \tag{2}
$$
To prove this take $y_0=Y$, $y_1=Y+T^8$ in [S6-wild §2](S6-wild.md). The simultaneous projective translation group on inertia is the full product of the two groups of order sixteen, since the Artin–Schreier spaces of $Y,T$ over enlarged constants are independent by their distinct pole orders. Let $H$ be its kernel. The product on $H$ is scalar with sign given by $T^5+Y^8/v$ by the central calculation there. Modulo Artin–Schreier differences,
$$
 Y^8/v=Y^8(T^{16}+T)\sim YT^2+Y^{16}T^2=v^{-3}T^2 .
$$
Thus $T^5+Y^8/v\sim T^{50}+T^{35}+T^{20}$, which gives (2).

The tensor has zero trace on inertia outside $H$, since in either nonzero projective coordinate conjugation can change the sign by the nondegenerate translation commutator. In particular its inertia character has norm squared $16^2/256=1$. On $I_N$ the inner product with (2) is $16/[I_N:H]=1$. Induction gives the asserted isomorphism on inertia, hence over $U$ up to an unramified shift. Both representations are self-dual and irreducible on inertia, so the shift has square one. Absorb it into $\alpha$. The prime $z=T^{-1}$ of $N$ shows the break is 35. The extension $N/U$ has single permutation jump one by the same translation equation.

The original tensor with $D$ has Swan twenty and is self-dual. Restriction to $U$ preserves its sign, then the induction constant from $N$ is squared. Consequently the desired root is $W_N(\alpha D|_N)$. Here $D|_N$ has break $1+16(5/2-1)=25$. The product has break 35 and Swan 70. We may again preserve its sign by the tame cubic $C=N(r)$ with $r^3=z$.

## 4. The rank-two boundary after restriction

I first identify $D|_C$. Use the equations of [Quaternion §1](inputs/Quaternion.md). Over the tame cubic in the original tower, writing $w^3=t$, the projective coordinate satisfies $x^4+x=w^{-1}$. In $C$ take
$$
 v=\frac{z^{16}}{1+z^{15}},\qquad w=r^{80}(1+r^{45})^{-5/3}.
$$
Changing $x$ by $r^{-20}+r^{-5}$ gives right side
$$
 r^{-80}(1+r^{45})^{5/3}+r^{-80}+r^{-5}
      =r^{-35}+r^{-5}+O(r^{10})=s^{-35}
$$
for a prime $s$ of $C$ by odd-power extraction. Take $D'$ to be the pullback of the determinant-one Swan-one model over $\mathbf F_2((s^{105}))$. Its cubic prime is $s^{35}$. Its projective representation on $C$ agrees with that of $D|_C$. Indeed the two projective actions are read from the translations of the same root of $X^4+X=s^{-35}$ and the action on $\mathbf F_4$. The change just made is defined over $C$, and both actions use the same quaternion projective matrices. Choices of a root just conjugate the action. As both determinants are one,
$$
 D|_C=D'\kappa,\qquad \kappa^2=1 .
$$
The respective breaks are $75$ and $105/2$, so $\kappa$ has break 75. Set $\delta=\kappa\alpha|_C$, quadratic of break 105.

Over $C$ the entry $D'$ is induced from a line $\lambda$ over a quadratic $A/C$ of jump 35. Indeed if $X^4+X=s^{-35}$, the element $X^2+X+\omega$, $\omega^2+\omega=1$, satisfies the quadratic equation with right side $s^{-35}+1$. This is the cyclic stabilizer construction of Quaternion §1 over the cubic field, followed by tame degree 35. The line has break $35+2(105/2-35)=70$. Write $\Delta$ for the quadratic permutation sign of $A/C$. The determinant condition gives $\lambda|_{C^\times}=\Delta$.

Normalize the additive character on $C$ to conductor ideal exponent one. Its trace pullback to $A$ has exponent $2-36=-34$. Take a linearizer $c$ of $\delta$ on $1+\mathfrak p_C^{53}$, of valuation $-105$ over $C$. The pullback $\delta_A$ has break $35+2(105-35)=175$. I claim that its linearizer $c_A$ on $1+\mathfrak p_A^{88}$ satisfies
$$
 v_A(c_A/c-1)=70.                                                \tag{3}
$$
Indeed for $x\in\mathfrak p_A^{88}$ we have $v_C(\operatorname{Tr} x)\ge(88+36)/2=62$ and $v_C(Nx)\ge88$. The norm of $1+x$ gives
$$
 \delta_A(1+x)=\psi_A(c x)\,\psi_C(c N x).
$$
The second term is additive there because its cross term is the trace of an element of degree at least 176, hence has valuation at least 106 in $C$ before multiplication by $c$. It vanishes as a character on $\mathfrak p_A^{106}$ and is nontrivial on degree 105 by the binary residue field. Trace duality therefore gives $v_A(c_A-c)=-34-106=-140$. Since $v_A(c)=-210$, this proves (3).

Finally $70<175/2$ and $35<105/2$. Strict twisting over $A$, then over $C$ for $\Delta$, gives
$$
 \begin{aligned}
 W_C(D'\delta)
 &=\lambda(c_A)^{-1} W_C(\delta)W_C(\Delta\delta)\\
 &=\lambda(c_A)^{-1}\Delta(c)^{-1}W_C(\delta)^2\\
 &=\lambda(c_A/c)^{-1}=-1 .
 \end{aligned}
$$
The first line uses induction on the two terms with common pullback $\delta_A$. The last sign uses (3) and the exact break 70 of $\lambda$ over a binary residue field. This proves the remaining entry.

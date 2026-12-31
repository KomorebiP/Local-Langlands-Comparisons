# Swan six, the four repeated binary classes

30 December 2026 · Equal-level comparison for review

I use the four ordinary quartic tests of [S6-wild §2](S6-wild.md), with the symplectic lifts of $R_0,R_1$. For $C_\pm$ I use the inducing line with prime value one and $\beta(1+u)=p=\pm i$, followed by the unramified shift
$$
 w=w_\pm=\exp(\mp2\pi i/16).
$$
Thus $C_+^\vee=C_-$ and $W(C_\pm)^2=w^2$, $W(C_\pm)^4=p^{-1}$ by [S6q-monodrop §1](S6q-monodrop.md). Write $F$ for the binary ground field in either characteristic, $t$ for its prime and $\psi$ for the additive character of conductor ideal $\mathfrak p_F$. I use $U,Y$ for tests and also for their matrix partners. The lower input identifies quartic determinants, standard factors, twists and duals. I do not assume comparison of quartic pairs.

## 1. Statement

Let $E/F$ be unramified quadratic. Take any one of the four $U$ and a tame irreducible $\tau$ of rank two induced from $E$ with nontrivial residue character of $\mathbf F_4^\times$. Put
$$
 X=U\otimes\tau,\qquad \alpha=\det\tau(t),\qquad \alpha^4=1 .
$$
These give exactly the four repeated inertial families of [S6p-upper-two §1](S6p-upper-two.md) with all their centered lifts. Indeed the two nontrivial residue characters form one Frobenius orbit, the inducing prime value is $-\alpha$, and $U$ has determinant one. Take the matrix family $\Pi$ assigned there with $W=W(\Pi)=W(X)$. Then
$$
 W=W(U)^2\alpha^3.                                                 \tag{1}
$$
For $P=W(X\otimes Y)$ or $W(\Pi\times Y)$ I get the same table. The entry $s$ denotes **half** the pair Swan. The last two rows use the mixed calculation of [S6q-cross](S6q-cross.md).

| $U$ | $Y$ | $s$ | $P$ | Invariant of [S6p-assembly §3](S6p-assembly.md) |
|---|---|---:|---|---|
| Any | $U^\vee$ | 9 | $-\alpha^9$ | $P/W^3=-W(U)^{-6}$ |
| $R_e$ | $R_{1-e}$ | 10 | $\alpha^{10}$ | $P/W^2=1$ |
| $C_\pm$ | $C_\pm$ | 10 | $-\alpha^{10}$ | $P/W^2=p^{-1}$ |
| $R_e$ | $C_\pm$ | 11 | $(-1)^e w^{-2}\alpha^{11}$ | $P/W=(-1)^e w^{-2}$ |
| $C_\pm$ | $R_e$ | 11 | $(-1)^e w^{-2}\alpha^{11}$ | $P/W=(-1)^e p$ |

Here $p,w$ in a mixed row refer to its $C$ entry. The exponents $2s$ are the already matched conductors in the Swan convention. The Euler factors are one.

## 2. The simultaneous scalar

For any Weil representation $V$ without wild invariants,
$$
 W(V\otimes\tau)=W(V)^2\alpha^{\operatorname{Sw}V}.                  \tag{2}
$$
In fact $\tau-1-\det\tau$ is a tame virtual representation of dimension zero and determinant one. Apply the tame twist formula to each positive-break summand, as in [Ueda R, Lemma 18.17](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125). Since binary tame determinants are unramified, this proves (2) and in particular (1).

On the split side write $B$ for the quartic minimal coefficient of index three and $K=F[B]$. Use its repeated action on $K^2$ for $\Pi$. Write $\Lambda_U,\Lambda_\Pi$ for the extended types and put
$$
 r(y)=\Lambda_\Pi(yI_2)\Lambda_U(y)^{-2},\qquad y\in K^\times .
$$
This denotes the ratio of scalar actions. The strict and weak full groups coincide by odd minimal index. On principal simultaneous units the simple character is the product of the diagonal characters. The remaining finite cuspidal acts trivially on scalar units, and a simultaneous field prime acts by a scalar since it commutes with the finite group and normalizes the character. Hence $r$ is unramified. For a prime $\pi_K$, $r(\pi_K)^4=1$ by the two centered actions at $t$. Applying [S6-standard §1](S6-standard.md) **before** taking fourth powers gives
$$
 W(\Pi)/W(U)^2=r(B^{-1})=r(\pi_K)^3.
$$
The trace phase on the doubled space cancels the two single phases. Thus $r(\pi_K)=\alpha$ by (1). This determines the action on a simultaneous prime even though the central condition alone only gives its fourth power.

## 3. The closest test

For $Y=U^\vee$ let $V=\operatorname{End}(U)-1$ be the actual traceless summand. It has no wild invariants by wild irreducibility, Swan nine by [S6-two](S6-two.md), and is self-dual with determinant one. Hence $W(V)^2=1$. On the invariant line the remaining factor is $W(\tau)=-1$. Indeed the unramified quadratic induction sign is $-1$ and the normalized nontrivial cubic Gauss sum on $\mathbf F_4$ is one. The prime value has exponent zero. This proves $P=-\alpha^9$ by (2).

On the split side use [R, Theorem 16.2](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=88) with degree four and multiplicities two and one. Take the field operator of the single copy to be $\Lambda_U$ on $K^\times$. The simultaneous operator is its square by the tensor construction of R, Lemma 16.6, here with trivial Heisenberg quotient. The two remaining extensions have characters $r,1$. The finite sign character of the residue field is trivial and the central sign of (16.1) is one. The depth-zero comparison is the finite cuspidal of $\mathrm{GL}_2(\mathbf F_2)$ with prime value $\alpha$ against the trivial line over $K$. For conductor ideal $\mathfrak p_K$ its root is $-1$ by [R, Proposition 21.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=157) and the same Gauss sum.

The additive character in Theorem 16.2 is actually $\psi\circ\ell$, with $\ell$ the last coefficient on $1,B,B^2,B^3$. These four powers have distinct valuations modulo four, so $\ell$ sends $\mathfrak p_K^{-8}$ into $\mathfrak p_F$, while $\ell(B^3)=1$ and $v_K(B^3)=-9$. Thus the conductor ideal is $\mathfrak p_K^{-8}$. Relative to conductor ideal $\mathfrak p_K$ the scaling element has valuation nine. The change law contributes $\alpha^9$, proving the first row.

## 4. Reduction for all disjoint tests

Now $Y\ne U^\vee$. On the arithmetic side $U\otimes Y$ has no wild invariants, so
$$
 P=W(U\otimes Y)^2\alpha^s .                                      \tag{3}
$$
On the split side use the normalized generic product
$$
 \Pi^\circ=U\boxplus(U\nu_\alpha),\qquad \nu_\alpha(t)=\alpha
$$
with $\nu_\alpha$ unramified, acting by determinant. This has the same center as $\Pi$ since $\alpha^4=1$. I use only the split statement [R, Proposition 18.18](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=125) and the construction of the initial spaces in the [proof of Proposition 18.19](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=130).

For detail, take the sufficiently small common cut there. In $\Pi$ the prescribed upper field shear character occurs on the regular Whittaker line of the finite cuspidal. The compact extension contributes trivially on these field shears by R, Lemma 16.6 with trivial Heisenberg quotient. Thus the nontrivial finite sign on the shear is retained. The simple character gives the required diagonal action and trivial action on the lower entries. In the product use the section supported on the lower parabolic times the strict group, taking the tensor of the two single vectors at the identity and extending on the right by the prescribed character. This is well defined since the character is trivial on the lower shears. These spaces give the initial modules by 18.18(i), here one-dimensional. By (ii) it suffices to compare simultaneous $yI_2$ for $y\in K^\times$. The modulus on the section is one since the diagonal determinants have the same absolute value. The product action is
$$
 \Lambda_U(y)^2\nu_\alpha(N_{K/F}y)=\Lambda_U(y)^2\alpha^{v_K(y)},
$$
exactly the action on the repeated space by §2. Thus the quotient character of 18.18(iii) is trivial. Applying (iii) against the dualized second slot and then multiplicativity gives
$$
 P=W(U\times Y)^2\alpha^s .                                       \tag{4}
$$
In particular this reduction uses no matching of a general disjoint pair from R, Theorem 18.1. For $R_e$ and $R_{1-e}$ both squares in (3)–(4) are one by duality and the trivial central characters. For the two mixed orders both squares are $(-1)^e w^{-2}$ by S6q-cross. It remains to prove the same-subscript $C$ row.

## 5. The square for $C_\pm$ against itself, arithmetic

I work first in equal characteristic with the constant-coefficient additive sign. Before centering, let $C^0=\operatorname{Ind}_{L/F}\beta$ with $u^4=t(1+u)$ and $\beta(u)=1$, $\beta(1+u)=p$. Put $M=L(d)$ with $d^3=t$ and $x=u/d$. Then $x^4+x=1/d$ and $q=1/x$ is a prime of $M$. The two orbits of $W_L$ on the four letters give
$$
 C^0\otimes C^0
  =\operatorname{Ind}_{L/F}\beta^2
    \ \oplus\ \operatorname{Ind}_{M/F}\delta,\qquad
 \delta=\beta_M\beta_M^\sigma ,
$$
where $\sigma$ fixes $d$ and sends $x$ to $x+1$, and $\beta_M$ denotes restriction. Indeed fixing a second letter is equivalent to fixing the difference $d$ with the first. The two induction constants have square one by duality in characteristic two. The first line has order two, so its root has square one as well.

We have $\beta^2=\operatorname{AS}(1/u)$, with trivial prime value. Since $1/u=x^3+1$, the square of the second line is
$$
 \delta^2=\operatorname{AS}\big(x^3+(x+1)^3\big)=\operatorname{AS}(1),
$$
the unramified quadratic character of $M$. Its twist interchanges $\delta$ and $\delta^{-1}$. The break of $\delta$ is five. Indeed the ratio of the two conjugates has break five by [S6-wild §2](S6-wild.md) and $\beta_M^2$ has break three. The trace additive conductor on $M$ has exponent $-2$, since
$$
 \frac{\mathrm dt}t=\frac{\mathrm du}{1+u},\qquad
 u=\frac{q^3}{1+q^3}.
$$
Thus the unramified twist exponent is $6-(-2)=8$. Duality gives $W_M(\delta)^2=1$. The uncentered square is therefore one. Centering both copies contributes $w^{40}=-1$ to the square because the pair Swan is ten. This proves
$$
 W(C_\pm\otimes C_\pm)^2=-1.
$$
The finished representation, tensor and factors transfer by [Dyadic §4](Dyadic.md) since all final breaks are below one. The centered quartic labels are recovered by the fourth power and the actual standard root. The intermediate lines over $M$ need no transfer.

## 6. The square for $C_\pm$ against itself, split side

I give the calculation directly in either characteristic. The first slot has ordinary type $C=C_\pm$. For the second slot in [R, (7.9) and (7.12)–(7.13)](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=41) the representation on which the translated vector is evaluated is $C^\vee$. Use the following companion polynomials, with $x=tB$ and $x'=tD$,
$$
 \begin{aligned}
 P_B(Z)&=Z^4-Z^3-t^{-2}Z-t^{-3},\\
 P_D(Z)&=P_B(Z)-t^{-1}Z^2,\\
 x^4&=t(1+x+x^3),\qquad
 x'^4=t(1+x'+x'^2+x'^3).
 \end{aligned}                                                     \tag{5}
$$
These are degree-four minimal parameters of index three by the Eisenstein equations for $x,x'$. Both give second label $b=1$ from the first correction of $t^3 B^4,t^3 D^4$. By the minimal construction of [S6-top-matrix §2](S6-top-matrix.md) each realizes both binary simple characters in that group by the two choices on the first field digit. So we may use these parameters, choosing the actual centered extensions for $C,C^\vee$.

### 6.1. Which first digits meet?

Write $\xi=\Lambda_C(x)$, $\xi'=\Lambda_{C^\vee}(x')$. Both traces in (5) equal one, so the strict standard calculation gives
$$
 W(C)=-\xi^{-1},\qquad W(C^\vee)=-{\xi'}^{-1}.
$$
In particular $\xi^4=p$, $(\xi')^4=p^{-1}$. For the two models the strict character is trivial on the third field digit and is $-1$ on the nonzero second digit by [S6-top-matrix §2](S6-top-matrix.md). Thus centering and (5) imply
$$
 \theta_B(1+x)=\xi^4=p,\qquad
 \theta_D(1+x')=-{\xi'}^4=p .
$$
The identical values here occur on **different** arguments.

Identify the powers bases of $B,D$ using $e_j=Z^j$ for $0\le j<4$, with ground weights $-3j/4$, and let $\ell$ take the last coefficient. Then
$$
 \Delta=D-B=t^{-1}e_2\otimes\ell
$$
has shift $-1/4$. The common full simple-character group is
$$
 H=1+\big(\mathfrak p_{F[B]}+\mathfrak P^2\big)
   =1+\big(\mathfrak p_{F[D]}+\mathfrak P^2\big),
$$
where $\mathfrak P$ is the chain radical. Indeed $x'-x=t\Delta$ has shift $3/4$. On $1+\mathfrak P^2$ the strict trace characters coincide. On $1+x$ one has
$$
 \frac{\theta_D(1+x)}{\theta_D(1+x')}
  =\psi\left(\operatorname{tr}\big(-D t\Delta(1+x')^{-1}\big)\right)
  =-1
$$
since $\operatorname{tr}(D t\Delta)=\ell(D e_2)=1$ and higher terms have positive shift. Also $\operatorname{tr}(\Delta x)=1$. It follows on all $1+v\in H$ that
$$
 \theta_D(1+v)=\theta_B(1+v)\psi(\operatorname{tr}(\Delta v)).         \tag{6}
$$
The last multiplier is a character since the product of any two increments has shift at least $1/2$. This verifies the common approximation and the distinct characters at contact $1/4$ in the actual powers frames. Equivalently in the block variable $P_B$ the two one-block relations differ by the nonzero leading term $t^{-1}B^2$ of valuation $-5/2$, the weight $-9/4-1/4$ at this cut. They are coprime.

### 6.2. Evaluation at the common flag

At separation the half cut is $1/8$ while the chain jumps in quarters. Both rectangular lattices are $H-1$ under the identification above by [R, §7.1](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=35). The same groups occur down to the initial cut, so the inducing lines already supply the terminal vectors. The maps $L,L'$ of (7.11) are identities. In (7.13) the variable part is
$$
 \psi(-\operatorname{tr}((B-D)v))\theta_B(1+v)\theta_D(1+v)^{-1}=1
$$
by (6). Both monic frame factors are one since the subleading coefficients are integral and their multiplicities are four. The central sign is one. Thus the phase is just the inverse first translation and direct second translation, the remaining positive constants canceling by unitarity. Here
$$
 T=P_D(B)=-t^{-3}x^2,\qquad S=P_B(D)=t^{-3}{x'}^2.
$$
The centers are trivial. Therefore
$$
 W(C\times C)=\xi^{-2}{\xi'}^2=W(C)^4=p^{-1}.
$$
In the final equality I used $W(C^\vee)=W(C)^{-1}$. Its square is $-1$, as required for (4). This also displays why a common choice of strict character on the second group suffices only after accounting for the change on $1+x$.

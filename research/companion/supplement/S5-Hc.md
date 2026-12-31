# Primitive cubic comparison at Swan five

I use [S5-arith §§1–2](S5-arith.md) and work in equal characteristic. For the two towers $H_e$ and the determinant-one cubic tests $B(b)$ with $\beta(1+w)=b=\pm i$, my result is
$$
 G(b)=W_F(H_e\otimes B(b))=(-1)^e b^{-1}.
$$
Consequently the unit labels of the two towers are $U=(-1)^e$.

Write $v^9=t$, $w=v^3$, $K=\mathbf F_2((v))$ and $E=\mathbf F_2((w))$. By induction the root in question equals $W_E(H_e|_E\,\beta)$. Tame cubic restriction to $K$ takes this value to its cube by the comparison with the permutation representation, whose determinant is unramified and enters at even exponent sixteen. To descend a cube it suffices to know that $G(b)$ has two-power order. This follows from DH 4.2 applied to $H_e-8\mathbf1$ against $B(b)$, since $W(B(b))^8=1$.

## 1. A cyclic quotient

Use the tower coordinate $y$ with $y^{64}+y=v^{-5}+e v^{-32}$ and central equation $Z^2+Z=y^9+e v^{-9}$. In enlarged constants fix $d^2+d=1$ and $q^2+q=d$. Put
$$
 X=y^8+y+d,\quad X^8+X=v^{-5}+e v^{-32}+1,\quad
 Y=y+y^2+y^4+q .
$$
Thus $Y^2+Y=X$. Define $N=K(X)$. I use a faithful line $\lambda$ on $N$ of the cyclic quartic
$$
 Y^2+Y=X,\qquad S^2+S=X Y+e v^{-9}.
$$
Here the second equation realizes the central sign on inertia. Indeed $y^9+(y^8+y)(y+y^2+y^4)$ reduces to $y$ modulo Artin–Schreier differences. The remaining linear terms reduce to $(d^2+d)y$ because $q^{1/8}=q+d$. Thus over algebraically closed constants $S$ differs from $Z$ by a polynomial in $y$. The central sign is nontrivial by [S5-arith §2](S5-arith.md). The quotient is cyclic of order four, since $Y\mapsto Y+1$ lifts by $S\mapsto S+Y$.

The eight conjugates of $X$ correspond to the quotient by translations $\mathbf F_8$ of $y$. Their permutation determinant is one by the affine action. The inertia representation induced from $\lambda$ is precisely the unique degree-eight representation with this central sign. Indeed over inertia the translations $\mathbf F_8$ form a maximal isotropic plane and either faithful line restricts to a weight of its abelian preimage. Thus $H_e|_K$ is induced from $\lambda$ up to an unramified shift. I absorb the shift in $\lambda$. Its values on units are unchanged and $\lambda|_{K^\times}=1$ by determinant transfer.

## 2. The line digits

Set $x=X+e v^{-4}$, so $x^8+x=v^{-5}+e v^{-4}+1$. This gives the degree-eight extension with permutation break five. Choose the prime $\pi$ by $x=\pi^{-5}$ and write $h=\pi^8/v$. Then
$$
 h^5+e\pi^8h^4=1+\pi^{35}+\pi^{40},\qquad h=1+e\pi^8\bmod\pi^{14}.
$$
The lines $\lambda,\beta_N$ have breaks ten and thirteen by the subgroup rule applied to $45/8,6$ respectively. In particular $\lambda$ is trivial on units of index eleven.

To evaluate $\lambda$, set
$$
 g=e(v^{-2}+v^{-1}+\pi^{-4}+\pi^{-2}+\pi^{-1}),\quad
 D=Y+g,\quad A=X+g^2+g .
$$
Then $D^2+D=A$ and the second equation becomes, modulo Artin–Schreier differences,
$$
 S^2+S\ \sim\ A D+T,\qquad T=e v^{-9}+Xg+g^2 A .
$$
This uses $(g^2+g)D\sim g^2 A$. Here
$$
 A=\pi^{-5}+e(\pi^{-1}+1)+O(\pi^{24}),\qquad
 T\sim e(\pi^{-9}+\pi^{-3})
$$
up to integral terms in $T$. For a check, expand the unit $h$ from its equation modulo $\pi^{128}$. For $e=1$ the positive pole orders in $T$ before reduction are $72,64,48,36,34,17,9,6,3,1$.

On norms from the quadratic field of $D$, the line is given by the last quadratic equation. For $z=\pi^i$, write $n_i=1+z+z^2 A=N(1+zD)$. By the logarithmic residue rule and trace to $N$,
$$
 \lambda(n_i)=(-1)^{\operatorname{Res}_\pi
 \frac{(A+T)\mathrm dz+T z^2\mathrm dA+A^2 z\,\mathrm dz+A z\,\mathrm dA}{1+z+z^2 A}}.
$$
Indeed multiply $(AD+T)\mathrm d(1+zD)$ by $1+z+zD$ and use $\mathrm dD=\mathrm dA$ and $\operatorname{Tr}(D)=1$. Substitution gives

| $i$ | $10$ | $9$ | $8$ | $7$ | $4$ |
|---|---|---|---|---|---|
| residue | $1$ | $e$ | $0$ | $e$ | $1$ |

In particular the sign digits of $\lambda(1+\pi^j)$ at $j=7,8,9,10$ have exponents $0,0,e,1$ on $-1$, since $n_7=1+\pi^7+\pi^9\bmod\pi^{11}$. Also for
$$
 V=1+\pi^3+e\pi^4,\qquad V/n_4=1+(1+e)\pi^4+\pi^7+\pi^8+\pi^{10}\bmod\pi^{11}
$$
we obtain $\lambda(V)=1$. The digit at four is trivial because the line on units has order four.

For $\beta_N$ the exponents on $b$ of the values at $1+\pi^j$ in increasing order $1\le j\le13$ are
$$
 (1,2,3,0,0,2,0,0,0,0,0,0,2).
$$
For verification take the multiplication determinants over $K$ modulo $v^7$, by expanding in the triangular basis $v^a\pi^i$ for $0\le a\le6$, $0\le i\le7$, with $v=\pi^8/h$. The next norm to $E$ takes $1+v^m$ to $1+w^m$ for $3\nmid m$, and to $(1+w^{m/3})^3$ otherwise. This gives $\beta_N(V)=b^{3-2e}$. The finite calculations above are implemented in [S5a_H.py](S5a_H.py).

## 3. The surviving unit

Use argument $v^{-6}$ in the conductor-fourteen Tate sum. Indeed
$$
 v^{-6}\,\mathrm dv/v=\pi^{-14}h\,\mathrm d\pi
$$
by differentiating the equation for $h$. The exterior factor is one since $\lambda$ is trivial on $K^\times$ and $\beta_N(v^6)=1$. Averaging on units of index seven makes the coefficients of degrees zero through six in the surviving unit times $h$ equal the sign digits of $\lambda\beta_N$ read from thirteen down through seven. Thus the surviving unit modulo $\pi^7$ is exactly $V$ above. The additive sign is positive since $[\pi^{13}]Vh=0$. The induction constant is one by the permutation determinant in characteristic two, hence
$$
 G(b)^3=W_N(\lambda\beta_N)=b^{2e-3}=(-1)^e b.
$$
This proves the claimed answer by two-power descent.

## 4. Additional comparison with rank four at Swan three

For either tower I obtain $W(H_e\otimes Y)=W(Y)^8$ for every rank-four Swan-three test. Work with the two cases of [S4-wild §6](S4-wild.md) as in [S5-Q4](S5-Q4.md). In the projective case choose a symplectic lift of $Y$. Then the tensor is orthogonal of determinant one and its root is one in characteristic two by Deligne. Also $W(Y)^8=1$ by duality. Unramified shifts preserve the quotient by equality of exponents.

In the other case write $Y$ as induction from a line $\gamma$ of break two on $L/F$ with $u^4=t(1+u)$. By induction the quotient in question is
$$
 R=\frac{W_L(H_e|_L\,\gamma)}{W_L(\gamma)^8}.
$$
It has two-power order by DH 4.2. Pass to $K'=KL$ and its unramified cubic extension $T$. These tame restrictions replace $R$ by $R^{27}$ since the permutation determinants are unramified and the comparison exponents agree. For the degree-nine step one can also take two tame cubic steps. The tower over $T$ is induced from the pullback of $\lambda$ on $M=NT$. Indeed the upper group at five over $K$ fixes $T$ since the permutation of $K'/K$ has break three by tame base change. It acts transitively by translations on the eight conjugates of $X$ in §1, proving the induction and total ramification of $M/T$. This octic is elementary abelian since the constants contain $\mathbf F_8$. Its sole break is $3+4(5-3)=11$, and the tower has break $3+4(45/8-3)=27/2$. Thus on $M$ the inducing line has break $11+8(27/2-11)=31$ and $\gamma_M$ has break $11+8(18-11)=67$.

### 4.1. A norm estimate for the octic

I need a linearizing coefficient for $\gamma_M$ that comes from $T$ to sufficient precision to test the inducing line. I prove
$$
 N_{M/T}(1+z)\equiv1+\operatorname{Tr}_{M/T} z\pmod{\mathfrak p_T^{19}}
 \qquad(v_M(z)\ge36).
 \tag{1}
$$

First construct a prime $\varpi$ of $M$ so the prime $p=\pi$ of $N$ in §2 satisfies $p=\varpi^4+O(\varpi^8)$. Write $r^9=u$ so $v=r^4/(1+r^9)^{1/9}$ and put
$$
 h_0=1+e p^2+e p^8,\quad a=p^2/h_0,\quad
 B=(r/a+1)/p^4,\qquad C=p/h_0^{9/2}.
$$
Here $h_0$ is a square. The equation of §2 gives $h=h_0^4+O(p^{35})$ and $v=a^4(1+O(p^{35}))$. Thus $v_M(B)=2$ and
$$
 B^4=C^2(1+p^4 B)+O(p^{19})
$$
by expanding $(1+r^9)^{1/9}=1+r^9+O(r^{72})$. Consequently
$$
 \varpi=(B^2+C)/(C p^2),\qquad \varpi^2=B+O(p^{13})
$$
is a prime and $C=B^2+C p^2\varpi$ proves the desired expansion.

The extension $M/N$ over the enlarged constants has different exponent twelve. Indeed $K'/K$ has different twelve by its index-four action of break three, while the two octic differents are $42$ and $84$, giving $8\cdot12+84-4\cdot42=12$. In particular $p'=\mathrm dp/\mathrm d\varpi$ has valuation twelve. For the translations indexed by $c\in\mathbf F_8$ write $\Delta_c=\sigma_c(\varpi)-\varpi$, of valuation twelve for $c\ne0$. Since $p^{-5}=x$ changes by $c$,
$$
 \sigma_c(p)-p=c p^6+O(p^{11}),\qquad
 \Delta_c=c p^6/p'+O(\varpi^{18}).
$$
In the second equality the quadratic coefficient in the expansion of $p(\varpi+\Delta_c)$ has valuation at least six by $p=\varpi^4+O(\varpi^8)$. The cubic and higher terms also have valuation at least thirty.

Write $P(Z)=Z^8+\sum_{j=1}^8 a_j Z^{8-j}$ for the minimal polynomial of $\varpi$. The coefficient of $Z^2$ in $P(\varpi+Z)$ has valuation at least $6\cdot12+6=78$, since the leading differences $c p^6/p'$ have zero sixth elementary sum. But that coefficient is
$$
 a_2\varpi^4+a_5\varpi+a_6 .
$$
The terms have distinct valuations modulo eight. Thus for $j=2,6$ one has $v_M(a_j)-j\ge72$. For odd $j$ this difference is at least $77$ by the different exponent $84$ and distinct residues in $P'(\varpi)$. All other differences are nonnegative by integrality and the prime equation.

The second elementary symmetric function of the conjugates of $\varpi^m$ is homogeneous of weight $2m$ in the $a_j$ with weights $j$. It vanishes if only $a_4,a_8$ are nonzero since the roots then occur with multiplicity divisible by four. Every monomial therefore gains at least $72$ in valuation. For $m\ge37$ this gives at least $146$, hence at least $152$ since the value belongs to $T$ and $e(M/T)=8$. For $m=36$ square the bound for $m=18$. For sums use the cross term $\operatorname{Tr}(z)\operatorname{Tr}(z')+\operatorname{Tr}(zz')$, which has $T$-valuation at least $\lfloor(72+84)/8\rfloor=19$ for terms of $M$-valuation at least $36$. This proves the required bound for the second sum. The third follows by Newton from the traces of powers and the second sum. The fourth has valuation strictly larger than $144$ since all conjugates agree on the leading graded digit and $\binom84$ is even. The higher sums follow from their degree. This proves (1).

### 4.2. Two line comparisons

Let $D$ linearize $\gamma_T$ on the tenth unit group with the trace additive convention. By (1) it linearizes $\gamma_M$ on the thirty-sixth group, since the trace of the thirty-sixth ideal lies in the fifteenth ideal. Use $D$ in the two conductor-sixty-eight Tate sums on $M$ for $\gamma_M$ alone and with $\lambda_M$. Its valuation is correct by the different $84$ and $8\cdot19-84=68$. Averaging on the thirty-sixth group forces the surviving units to be one modulo $\varpi^{32}$. Thus $\lambda_M$ has no effect on the unit sum. The exterior factor $\lambda_M(D^{-1})$ is one by the induction determinant and the even permutation action. It remains by induction to compare the octic permutation twisted by $\gamma_T$ to eight copies of $\gamma_T$.

The permutation splits over $T$ as the sum of quadratic lines $\theta$ in a binary space of dimension three, all of break at most eleven. For each choose $h_\theta$ of valuation at least seven, additively in $\theta$, with
$$
 \theta(1+z)=\psi_T(D h_\theta z)\qquad(v_T(z)\ge9).
$$
This is possible by additive duality on the ninth through eleventh digits. In the conductor-nineteen Tate sum with argument $D$, averaging on the tenth group forces the surviving units for $\gamma_T\theta$ to be $(1+h_\theta)(1+z)$ with $v_T(z)\ge9$. Relative to the sum for $\gamma_T$ the terms in $z$ cancel against the new cross term since the additive signs have order two. The multiplier is therefore
$$
 \theta(D^{-1})\,\gamma_T(1+h_\theta)^{-1}
 \theta(1+h_\theta)^{-1}\psi_T(Dh_\theta).
$$
Its product over the eight choices equals one. Indeed the exterior and additive terms cancel by linearity. The $\theta$-term on units is a quadratic sign on the space because all products of two shifts have valuation at least fourteen. For the $\gamma_T$-term, write each shift as the sum of a subset of three basis shifts. Modulo the nineteenth ideal $1+h_\theta$ is the product of the corresponding $1+h_i$ and the pair corrections $1+h_i h_j$ since all triple products vanish there. Each single factor occurs four times and each pair twice, which kills them by the valuations seven and fourteen. Thus $R^{27}=1$, proving the comparison.

## 5. The upper endpoint for all sixteen families

Let $X$ be any **centered** entry in S5-arith. In either characteristic, for every irreducible test $Y$ of rank at most four and break $y\ge5/4$,
$$
 W(X\otimes Y)=W(Y)^8 .
$$
Above $5/4$ this is strict DH. At equality the rank is four and the Swan number is five. Wild irreducibility follows from coprimality as in [S3-fields §2](S3-fields.md). The last wild group acts by scalars since its image is central in the wild image. Take a finite-image lift and apply central Brauer induction as in [DH 2.2](https://publications.ias.edu/sites/default/files/Number43.pdf#page=13). Every inducing subgroup contains the scalar subgroup and the lines agree there with the given central character. Thus each inducing field $T/F$ has permutation break strictly below $5/4$ and each inducing line has break $\Psi(5/4)$, where $\Psi$ is the upper index change to $T$.

The extension cannot be tame, since then the line break $5e(T/F)/4$ would be nonintegral. The index change is convex, starts at zero and has a strict increase of slope at a positive permutation break below $5/4$. Hence $2\Psi(5/8)<\Psi(5/4)$. Strict twisting against the inducing line now applies to $X|_T$, with trivial determinant. Inducing back in dimension zero and summing the virtual comparison proves the formula. The unramified shift exponents agree, so the finite-image choice imposes no restriction.

## 6. Independent unit sum in a second prime

For a cross-check on §§1–3 I used a different prime and evaluated the order-four line by Witt residues. Keep $x=X+ev^{-4}$, and use $p=v^2x^3$ and $G=v^5x^8$. Then
$$
 v=p^8G^{-3},\quad x=p^{-5}G^2,\quad
 G=1+ev+p^{35}G^{-13}+v^5 .
$$
This final equation determines the unit by iteration from one, gaining at least eight digits per step. The Witt equation of §1 has data $(X,e v^{-9})$, since in length two addition in characteristic two contributes the product of first coordinates. With either consistent choice of faithful fourth root, the unit exponent modulo four can be read using the last ghost formula of [Kosters and Wan, §4.3, p. 17](https://arxiv.org/pdf/1607.00523#page=17). For $1+p^j$ I take
$$
 \operatorname{Res}\left((\widetilde X^2+2\widetilde{ev^{-9}})
      \,\mathrm d\log(1+p^j)\right)\pmod4 .
$$
Use coefficient lifts zero and one in the two Laurent series, squaring **after** lifting. The first pole orders are at most 32 and 72 respectively. Keeping 104 unit digits suffices for the residues. The sign convention of reciprocity interchanges the two faithful choices. Both can be used in §1.

Use the multiplication determinant for $N/K$ modulo $v^7$, and the identity
$$
 N_{K/E}(a+vb+v^2c)=a^3+wb^3+w^2c^3+wabc
$$
for $a,b,c$ in $E$. The test digits are the same as in §2. Differentiation gives $v^{-6}\mathrm dv/v=p^{-14}G^5\,\mathrm dp$. The additive digit is therefore the coefficient of $p^{13}$ in the unit times $G^5$. In [s5_primitive.py](s5_primitive.py) I enumerate the $2^{13}$ subset products of $1+p^j$ for $1\le j\le13$. The unnormalized Gaussian sums are

| Tower | $b=i$ | $b=-i$ |
|---|---:|---:|
| $H_0$ | $128i$ | $-128i$ |
| $H_1$ | $-128i$ | $128i$ |

These are values **before** division by 128 and odd descent. They agree with §3. The two verifications share the cyclic quotient of §1 and the same local-constant conventions.

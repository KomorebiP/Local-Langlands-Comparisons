# The first wild layer over every local field with two residue elements

Research proof for review · 30 December 2026

**Theorem.** In the notation of [Swan bound §1](Swan-bound.md), let $F$ be any nonarchimedean local field with residue field $\mathbf F_2$, including $\mathbf Q_2$ and all its finite totally ramified extensions. Then for every $N$ the finite statement $C_F(N,1)$ holds, subject to the local results used below and in [the equal-characteristic proof](Wild-route.md). The same labels work for all $N$. The comparison against characters extends to *all* character conductors.

I prove this by transferring the Weil representations of slopes strictly below one and doing the matrix calculation directly. A character of conductor two has slope **one**. Including it in the length-one transfer would be an error. Section 4 below handles the remaining endpoint without a transfer of that character.

## 1. Transferring only the shallow Weil entries

Write $F_0=\mathbf F_2((t))$. Normalize determinants and centers on a uniformizer to one. For the calculation use an additive character $\psi$ trivial on $\mathfrak p$ and nontrivial on $O$. Return to conductor ideal $O$ by the determinant change law at the end. All normalized entries of rank $d>1$ in the table have determinant or center one. Indeed the Swan-one level $1/d$ on the Weil side precludes a determinant of positive integral break, and the corresponding centers are tame by simple-type theory. The unit group has no nontrivial tame character.

Use Deligne's equivalence at length **one** in the form given by [Česnavičius and Imai, *The remaining cases of the Kramer–Tunnell conjecture*, §§2.1–2.11](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AED3400555AFC87AC15756A2A6510705/S0010437X16007624a.pdf/div-class-title-the-remaining-cases-of-the-kramer-tunnell-conjecture-div.pdf#page=3). Their Theorem 2.4 gives the isomorphism up to inner automorphism of the Weil quotients by the upper groups $I^1$. The discussion in §§2.6–2.8 gives preservation of ramification filtrations, and Proposition 2.11 gives root number comparison. The triples are both a residue field, its one-dimensional module $\mathfrak p/\mathfrak p^2$ and the zero map to the residue field. Definition 2.9 compares the additive characters on $O/\mathfrak p$ since their $N$ there is $-1$. There is exactly one nontrivial such residue character.

Every irreducible of dimension $d>1$ in the table has largest break at most $1/d<1$. Transfer is an equivalence in both directions, preserves dimension, irreducibility, inertia and unramified twists, and carries tensor products to tensor products. In particular it exhausts the corresponding Weil entries of $F$. It preserves the central epsilon values, and the upper filtration gives the conductors. This also works for a pair, as long as both entries have largest break below one. Trivial determinants are preserved. For tame entries use the usual tame inertia coordinates, identifying Green labels by the common residue field.

In more detail, the unramified quotient is identified by Frobenius. One can see compatibility of the tame labels by adjoining prime-to-two roots of the uniformizer over unramified extensions. In the associated length-one triples the root is sent to a uniformizer of the tame extension with the same leading power relation, and the ratios of conjugates on its cotangent line are the corresponding roots of unity in the common residue extension. Changing the chosen root changes the description by conjugation. In fact even a permutation of the tame labels would suffice here provided tame–tame pairs are matched separately by the depth-zero formula. The mixed rows in [Wild-route §1](Wild-route.md) are independent of the individual tame label.

The normalized Swan-one classes in rank $d>1$ therefore have precisely the labels $z_d=W(X_d)\in\mu_d$, one class per value. Their standard root numbers have exponent one for the present additive character. We can construct them by finite enumeration and this label test, with transfer used to prove exhaustion. Rank one is handled by reciprocity.

## 2. Matrix calculations and the role of characteristic two

Match the depth-zero classes by [Ueda, Proposition 21.5](https://www.kurims.kyoto-u.ac.jp/~fueda/papers/GLn_Red.pdf#page=157) and the Swan-one classes by the rotation value $\zeta_d=z_d$. The matrix classification and counts of [Wild-route §2](Wild-route.md) use only the residue field. Tame–tame comparisons are covered by that proposition. I spell out why the other integral arguments in §3 of that note apply in mixed characteristic for smaller rank $r>1$, and also for the trivial character.

Use the inverse additive character on the smaller Whittaker model. Then cancellation of unipotent changes of representatives is exact, including outside $O$. In the first calculation, the sign from negating the free rectangular variables is absorbed by changing variables. The first column of $Y$ is zero. In the inverse matrix the block $tY$ becomes $-\varpi Y$ and its integrality and the bottom-left character test are unchanged. The values remaining on the two compact terms are read modulo $\mathfrak p$. This also handles the trivial test and identifies $W(\pi_d)=\zeta_d$ for the affine model.

In the second calculation, for the translation $1+\varpi^{-1}E_{1,r+1}$ the denominator is restricted to $g\in I_r$ modulo left unipotents. The extra argument $g_{r1}/\varpi$ is integral since $r>1$. It cancels the inverse compact character. In the dual integral take $Z=-\varpi Y$, so $Z_1=-e_1$. The first compact column still reduces to $e_1$. At an allowed pivot the transformation of a subsequent column is now
$$
 (x_2-x_1 d_{j,2}/d_{j,1},\ldots,x_r-x_1 d_{j,r}/d_{j,1},
                 -\varpi x_1/d_{j,1}).
$$
Thus $L_j$ in that calculation has first column $(-1,-d_{j,2},\ldots,-d_{j,r})^t/d_{j,1}$ and all other columns those of the identity. It belongs to $I_r$ and $L_1=1$. The entries of the upper unipotent read off from the next pivot and the last block now have the negative sign. They are integral because $d_{j+1,r},P_{r1}$ lie in $\mathfrak p$. All the signs evaluated on these entries, on the diagonal-block Iwahori terms, and on their inverses are the same as over $\mathbf F_2((t))$. The lower-left exceptional term cannot occur since $b=n-r\ge r>1$. The Jacobians affect only positive volumes, as in the original phase calculation. Central signs at $-1$ are one for the smaller rank $r>1$. Consequently the same formulas hold. No equality $\psi=\psi^{-1}$ on all of $F$ has been assumed.

## 3. Character tests and the remaining endpoint

Use [Character twists](Character-twists.md). For the normalized wild character of conductor two the matrix answer is $W(\chi)^n$ except for a Swan-one larger entry in rank two, when it is $-W(\chi)^2$. The general formula handles all higher character conductors as well. There is no assumption that $W(\chi)$ equals one. For the normalized conductor-two character one has $W(\chi)^2=\chi(-1)$, which can be negative. Deligne–Henniart gives the same answer on the arithmetic side except for the rank-two endpoint. This is the sole remaining comparison.

## 4. A norm calculation uniform in the absolute ramification index

Here use an additive character $\psi_0$ of conductor ideal $O$. This makes no change to the central root number of the normalized determinant-one tensor $X_2\otimes\chi$ or to $W(\chi)^2$ since $\chi^2=1$. The intermediate $X_0\otimes\chi$ has determinant $\eta$ and is evaluated with $\psi_0$ before normalization. Use the finite quotient, fields and characters of [Quaternion §1](inputs/Quaternion.md) over $F_0$. The top field has last upper break $1/2$, by the displayed lower groups and faithfulness on inertia. Transfer this **whole quotient with its subgroups** to $F$ at length one. Total ramification degrees, lower groups on subgroups and different exponents carry over by the filtration and Herbrand assertions in [Česnavičius–Imai §2](https://doi.org/10.1112/S0010437X16007624). The virtual identities in the finite group give, with the same names for the transferred objects,
$$
 X_0=\operatorname{Ind}_B^F\lambda-\operatorname{Ind}_M^F\beta,\qquad
 \Theta=\operatorname{Ind}_B^F1-\operatorname{Ind}_M^F1 .
$$
Here $B,M$ are totally ramified of degrees $6,4$ respectively, with different exponents $6,4$. The conductors of $\lambda,\beta$ are $3,2$. The determinant of $X_0$ is unramified quadratic $\eta$, while $\Theta$ has dimension two, determinant one and largest break at most $1/3$. The determinant law for induction gives $\lambda|_{F^\times}/\beta|_{F^\times}=\eta$. All of these facts use the finite group and the ramification labels. We have transferred **no** prescribed mixed-characteristic values of a norm on units.

Let $A=B$ or $M$, $e=[A:F]$, and write $\chi_A=\chi\circ N_{A/F}$. For $x\in\mathfrak p_A^{e/2}$,
$$
 N(1+x)\equiv 1+\operatorname{Tr}(x)+E_2(x)\pmod{\mathfrak p_F^2},
$$
where $E_2$ is the second elementary symmetric sum on conjugates. Higher terms have valuation at least $3/2$ in base units and are in $F$. The trace ideals are $\operatorname{Tr}(\mathfrak p_A^j)=\mathfrak p_F^{\lfloor(j+e)/e\rfloor}$. Thus $\chi_A$ has conductor $e$, by taking $j=e-1,e$ where the quadratic contribution vanishes.

If $v_A(x)>e/2$, then $E_2(x)$ vanishes modulo $\mathfrak p_F^2$. At $v_A(x)=e/2$ all conjugate ratios $\sigma x/x$ reduce to one. In fact $x^2/\varpi$ is a unit of $A$ with residue one, so the squares of these ratios reduce to one, which has a unique square root in residue characteristic two. Therefore
$$
 E_2(x)/\varpi\equiv {e\choose 2}\pmod{\mathfrak p_F}.
$$
This residue is **one for $B$ and zero for $M$**. This is the point of using both inductions.

Take $C_M=\varpi^{-2}$ and $C_B=\varpi^{-2}(1+w^2)$ for any uniformizer $w$ of $B$. On the group $1+\mathfrak p_A^{e/2}$ the character $\chi_A$ equals
$$
 1+x\longmapsto\psi_0(\operatorname{Tr}_{A/F}(C_A x)).
$$
Indeed the linear part uses $\varpi^{-2}$ since the last unit character is the unique nontrivial one. For $B$, multiplying $x$ by $w^2$ carries the third digit to the fifth. The trace on the fifth digit is nonzero modulo $\mathfrak p_F^2$ by the trace ideals, so this adds precisely the extra quadratic bit. The sixth and higher digits contribute nothing.

For a character $\rho$ of $A^\times$ of conductor at most $e/2$, the ratio $W_A(\chi_A\rho)/W_A(\chi_A)$ is $\rho(C_A)^{-1}$. Indeed in the Tate sum with denominator $C_A^{-1}$ average over multiplication by $1+\mathfrak p_A^{e/2}$. Orthogonality restricts the surviving units to $1+\mathfrak p_A^{e/2}$ since the additive conductor ideal on $A$ is $\mathfrak p_A^{-e}$. The character $\rho$ is trivial on those units. Only the denominator factor remains.

By [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) applied to $\Theta-2\mathbf1$ against $\chi$ we have $W(\Theta\otimes\chi)=W(\chi)^2$. Dimension-zero induction and the two ratios give
$$
 \frac{W(X_0\otimes\chi)}{W(\chi)^2}
 =\lambda(C_B)^{-1}\beta(C_M)
 =\eta(\varpi^{-2})^{-1}\lambda(1+w^2)^{-1}
 =-1.
$$
The last sign uses the exact conductor three of $\lambda$ and the binary residue field. Normalizing $X_0$ by either unramified square root of $\eta$ multiplies by one, because the twisted conductor is four for $\psi_0$. This proves the endpoint and the theorem.

## 5. Boundary of the result

The construction covers every rank in this Swan range, including arbitrary powers of two. It does not prove that the entire correspondence is determined by entries of Swan conductor one. A higher-dimensional, higher-Swan test is absent from this table. The direct character calculation handles higher conductors only in test rank one. For larger residue fields see [Dyadic](Dyadic.md), which uses a rank-two input for the mixed-characteristic endpoint.

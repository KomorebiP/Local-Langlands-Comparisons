# The character test of break two

30 December 2026 · Supplemental proof for review

We close the rank-one endpoint on all 8,070 non-scalar unramified line rows of [S8-outer](S8-outer.md). This includes the 7,650 rows of full digit degree eight, where repeated-type replacement gives no descent. We use the matrix coefficient convention of [Standard §2.1](../supplement/Standard.md), geometric reciprocity and an additive character of conductor ideal the maximal ideal.

Write \(F\) for the binary ground field, \(t\) for its prime, \(E/F\) for the unramified extension of degree eight, \(X=\operatorname{Ind}_{E/F}(\xi_d\tau)\) and \(\Pi\) for the indicated type. Let \(D\) be multiplication by \(d\) on \(k_E\) in an integral basis reduced modulo \(t\). This works also when \(d\) lies in a proper subfield. Write \(\omega\) for the common determinant and central character.

**Claim.** For every character \(\eta\) of break two,
\[
 W(X\eta)=W(\Pi\otimes(\eta\circ\det))
  =\omega(t)^2 W(\eta)^8 Q(D)^{-1},
 \qquad Q(Z)=\psi(t^{-1}\operatorname{tr}\widetilde Z)
      \eta(\det(I+t\widetilde Z))^{-1}.
\]
The function \(Q\) is defined on residue matrices \(M_8(\mathbf F_2)\). A tilde denotes any integral lift. The line is taken unitary for the phase calculation. As usual restore unramified variation by the conductor.

## 1. The finite identity

On \(1+t^2z\) one has \(\eta(1+t^2z)=\psi(z)\) by the binary residue field. A change of lift \(\widetilde Z\mapsto\widetilde Z+tB\) therefore contributes \(\psi(\operatorname{tr}B)\) to each of the numerator and denominator of \(Q\). For any residue matrices \(Z,D\), the identity
\[
 I+t(\widetilde D+\widetilde Z)
 \equiv (I+t\widetilde D)(I+t\widetilde Z)(I-t^2\widetilde D\widetilde Z)
                  \pmod{t^3}
\]
gives
\[
 Q(D+Z)=Q(D)Q(Z)(-1)^{\operatorname{tr}(DZ)} .
\]
Thus the sum of \(Q(Z)(-1)^{\operatorname{tr}(DZ)}\) is \(Q(D)^{-1}\) times the sum of \(Q(Z)\). This is valid for arbitrary ramification index of the ground field. In particular no lifts of residue sums are being equated in characteristic zero.

Write \(q\) for the same function in one variable. The coordinate matrices are orthogonal for the trace pairing except for transposed entries and self-paired diagonal entries. On each off-diagonal matrix unit \(Q=1\). Consequently
\[
 \sum_Z Q(Z)=2^{28}\left(\sum_{x\in\mathbf F_2}q(x)\right)^8 .
\]
Each transposed pair contributes \(1+1+1-1=2\). Also \(q(0)=1\) and \(q(1)^2=-1\), so the sum is nonzero.

## 2. The inducing line

On \(k_E\) define \(Q_E(z)=\psi_E(t^{-1}\tilde z)\eta(N_{E/F}(1+t\tilde z))^{-1}\). Its polarization is the absolute trace sign of \(dz\). Using the matrix of multiplication by an integral lift gives exactly \(Q_E(d)=Q(D)\) by the definitions of trace and norm.

In the Tate sum for \(\eta_E=\eta\circ N_{E/F}\) with argument \(t^{-2}\), averaging over \(U_E^2\) selects residue one by the perfect residue trace pairing. After removing the common phase, the remaining sum is over \(1+t\tilde z\) with weights \(Q_E(z)\). The extra line \(\xi_d\tau\) contributes the trace sign of \(dz\) there, and \(\tau(t)^2\) outside. The induction constants cancel in the ratio. The unramified induction of \(\eta_E\) is the direct sum of the eight unramified translates of \(\eta\) by the characters of the cyclic quotient. Their product is quadratic and the shift exponent is two. Hence its root is \(W(\eta)^8\). Since \(\omega(t)=-\tau(t)\), completing the square gives the claimed answer on the arithmetic side.

## 3. The split integral

Choose a unit vector in the type. Its coefficient on \(1+t\widetilde Z\) before twisting is \((-1)^{\operatorname{tr}(DZ)}\). In particular it is one on \(1+t^2 M_8(\mathcal O_F)\). Use the Godement–Jacquet test function supported on this last subgroup, taking the value \(\psi(-\operatorname{tr}B)\) at \(I+t^2B\). The direct twisted integral is positive since the determinant character cancels this phase.

The Fourier transform is supported on
\[
             t^{-2}I+t^{-1}M_8(\mathcal O_F)
                     =t^{-2}(I+t M_8(\mathcal O_F))
\]
by trace duality. On this set it is a positive constant times \(\psi(\operatorname{tr}Y)\) at \(Y=t^{-2}(I+t\widetilde Z)\). All determinant absolute values are constant. The inverse coefficient with the twist contributes
\[
 \omega(t)^2 \eta(t)^{16}
       (-1)^{\operatorname{tr}(DZ)}
       \eta(\det(I+t\widetilde Z))^{-1}.
\]
Thus the remaining phase is that of
\[
 \omega(t)^2\eta(t)^{16}\psi(8t^{-2})\,
 Q(D)^{-1} 2^{28}\left(\sum_x q(x)\right)^8 .
\]
The one-dimensional Tate sum with the same argument has phase \(W(\eta)\) from \(\eta(t)^2\psi(t^{-2})\sum_x q(x)\). This proves the identity. The two levels differ, so the Euler factors are one, the pair Swan is sixteen and the ordinary conductor is twenty-four. These give the full epsilon functions. Together with the other ranges of S8-outer this settles **all rank-one tests** on these rows.

## Scope

The same proof works in any rank with a type having the stated principal-unit character, a Weil induction of an unramified-field line and the matching center. It does not treat a higher-rank test merely because the test has slope two. The unramified-field realization and the local functional equations are analytic inputs. The Lean module [Gauss](lean/BinaryLL/Gauss.lean) covers finite translation of a polarized weight.

## A consequence for higher-rank twists

Using the earlier strict split comparison, this proof extends to \(Y=\eta Y_0\), where \(Y_0\) has rank \(m\le4\) and level \(s<1\). Center \(Y_0\) at the prime. Its determinant is then trivial by binary residue and integrality of character breaks. Move \(\eta\) to the large slot and call the result \(X'\), with corresponding \(\Pi'\). Both have level two. On the arithmetic side \(2s<2\), so [Deligne–Henniart 4.6](https://publications.ias.edu/sites/default/files/Number43.pdf#page=22) applied to \(Y_0-m\) gives \(W(X'\otimes Y_0)=W(X')^m\).

On the split side use the first slot for the smaller row as in [S7-upper §3](../supplement/S7-upper.md), including the repeated-polynomial convention of [S7-reciprocity §3](../supplement/S7-reciprocity.md). For a positive smaller level its monic coefficients satisfy \(v(c_j)\ge1-j\), and the meeting cut is two. The last-column shift is at least \((j-1)2+1-j=j-1\), hence the graph and weak factors compare to the nilpotent reference. At the earlier cut the weak increments transported down from cut two are strict. The forward shift of order \(i\ge1\) is at least \(2i-is>s\). In the reverse translation the shifts are at least \(1+j\), so the strict action has only the linear term at the threshold two, canceled by the monic frame. The smaller center gives one. For a tame smaller row the depth-zero reference gives this same power directly. Consequently the split answer is \(W(\Pi')^m\), identical by the character calculation. The smaller partners must commute with twisting, as in the other supplements. The Swan here is \(16m\), restoring all unramified shifts.

The strict proof ends at \(s=1\). At that point the reverse scalar term may have shift exactly one. A further approach is to remove its center action first, and compare the residual term of shift two with the polar sign from \(Q_E\) on the arithmetic side. That step requires a weak-group calculation and is not used in the count of completed families.

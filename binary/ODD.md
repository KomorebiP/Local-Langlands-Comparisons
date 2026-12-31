# Four probes and two odd inductions at Swan nine in binary rank eight

Komorebi P. · Research draft · 30 December 2026

[Integrated manuscript, 43 pages](output/pdf/Binary-Local-Factors-Swan-Nine-Closure.pdf) · [Short proof, 8 pages](output/pdf/Binary-Local-Factors-Two-Odd-Inductions.pdf) · [Integrated AMS source](supplement/workodd/Complete.tex) · [New Lean module](publication/lean/BinaryLL/Odd.lean)

## Result and dependencies

Theorem 1.1 in the integrated manuscript includes every irreducible test of rank one through four, with no conductor bound, for irreducible octics of Swan nine over local fields with two residue elements. The comparison concerns 256 unramified families and their 2,048 centered members. The sign +1 refers to the quotient after the predicted correction, which can itself be a fourth root of unity.

The local construction uses the standard root, four level-one probes, compact induction, and the established lower correspondence. The proof for Q2 uses the monomial comparison from [Henniart's proof](https://doi.org/10.1007/s002220050012) at the stage described by [Carayol, §§4.3–4.4](https://www.numdam.org/article/SB_1998-1999__41__191_0.pdf#page=20). The same global field is used for every term of a given finite list. No completed rank-eight correspondence is an input. The auxiliary automorphic representations can have rank above eight and rank-eight constituents occur in their supports. The unrestricted global machinery is already strong enough to prove local Langlands by classical methods.

The proof does not supply a completely local derivation of every sign or solve the construction problem for all ranks or all rank-eight conductors. It is a research draft for expert review. The old bound of 9,180 is an upper bound for the earlier direct argument. No file reports 9,180 independent numerical evaluations.

## Where to read

| Integrated paper | Content |
|---|---|
| §§2–5 | Arithmetic, split construction, higher factors and mixed-characteristic transport |
| §6 and §§7.1–7.2 | Direct argument up to sign over Q2 and its original upper bound |
| §7.3 | Additional local proof for the even quartic labels and the obstruction to the same translation argument for odd labels |
| §§8–9 | Imported global comparison and the 35 versus 49 norm argument |
| §10 | Recovery from powers 25 and 49 and calibration of lower partners in one finite list |
| §§11–12 | Identification, an additional injectivity argument and the exact quartic phase |

The [previous guide](NINE.md) records the earlier state of the problem. Its sign status and theorem counts are historical. The old PDF is retained byte for byte. For the short comparison argument alone, use [Odd.tex](supplement/workodd/Odd.tex). The [quartic calculation](supplement/workodd/Translations.tex) is in the integrated version only. The final global proof works independently of that extra calculation.

## Reproduction

Use Python 3.12 with its standard library, Lean and Lake 4.34.1, and Tectonic. From the extracted directory run the integrity check before rebuilding.

~~~text
python -B check_files.py
python -B supplement/workodd/check_odd.py
python -B supplement/worknine/check_nine.py
python -B supplement/workclose/replay.py
python -B publication/verify.py --clean
python -B supplement/worknine/compose.py
python -B supplement/workodd/assemble.py --check
tectonic supplement/workodd/Complete.tex
tectonic supplement/workodd/Odd.tex
~~~

The integrated source is standalone. Omit --check from the assembly command to regenerate it from the earlier source, the short proof and the new quartic section. The script for finite checks evaluates the signed-orbit predictions on all 35 shifts for every possible stabilizer order, performs 8,925 exact phase recoveries, and compares the trace criterion with the norm calculation for all 16 quartic characters over residue degrees 1, 3 and 5.

[Finite check record](publication/evidence/odd.txt) · [Lean build](publication/evidence/build.txt) · [Axiom report](publication/evidence/axioms.txt) · [Formal checksums](publication/evidence/formal.sha256)

The 402 public theorems in 29 Lean modules include 14 new results on signed integer coordinates, orthogonal sums, saturation, rank and cancellation. They take the representation-theoretic identities and orbit data as inputs. Globalization, local factor comparison, Fourier transform, transfer and identification of the actual representations are outside the formal verification.

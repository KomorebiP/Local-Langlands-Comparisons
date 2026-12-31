# What the rank-eight Lean decoder verifies

[Decoder.lean](lean/BinaryLL/Decoder.lean) imports only Std. Check it from this directory with Lean 4.34.1.

```text
cd lean
lake env lean BinaryLL/Decoder.lean
```

All definitions and theorems below are in `BinaryLL.Decoder`. A family is a tuple of natural numbers $(a,b,c,u,v)$, with $a,b,c$ binary, $u,v<8$, $u\bmod2=c$ and $v\bmod4=2a$. Write $U=\zeta_8^u$, $V=\zeta_8^v$. The probe exponents $h_3,h_7,h_{11}$ are also measured in eighth roots. For the optional standard root use $W=\zeta_{64}^w$.

## Exact claims

| Theorems | What is proved |
|---|---|
| `decode_iff`, `rejection_iff`, `encode_injective` | Every natural-number triple is accepted exactly when some valid family produces it. The family is unique. |
| `probes_image`, `probes_injective` | The internal indices $0,\ldots,63$ give exactly the triples passing the range and congruence checks, without duplication. |
| `invariant_equation`, `compatible_iff`, `shift_root`, `root_shift` | The standard exponent satisfies $w\equiv-(a+2b)u-((c+ab)\bmod2)v\pmod8$. Its eight possible lifts correspond bijectively to twists by eighth roots. |
| `decodeCentered_iff`, `centered_injective` | A triple and a standard exponent recover a unique valid family and twist whenever the checks pass. |
| `centered_image`, `centeredData_injective`, `decode_all_512` | The internal indices $0,\ldots,511$ give the entire accepted centered data set, with an explicit inverse. |
| `probe_products`, `of_character`, `standard_character`, `decode_standard` | The polynomial and character formulas imply the decoder formulas and the standard exponent computed from $H(A)$. |

For instance, in Lean after importing the module, the following expressions give the first tuple in the supplied table and reject an incompatible standard root.

```lean
import BinaryLL.Decoder
open BinaryLL.Decoder
#eval decode ⟨0, 2, 6⟩             -- some { a := 1, b := 0, c := 0, u := 0, v := 2 }
#eval decodeCentered ⟨0, 2, 6⟩ 1   -- none
```

## Mathematical inputs

For the character interpretation, `CharacterAt f H` uses additive exponents for the multiplicative character on binary polynomials modulo $T^8$. A polynomial is encoded by its coefficient mask, low bit first. The assumptions are that $H(1)=0$, that exponents lie in $0,\ldots,7$ on units, that the character law holds for multiplication by the generators $1+T^j$, and that the exponents on the generators of degrees $1,3,5$ are
$$
 4(1+a+b+c)-u,\qquad 4a-v,\qquad 4b\pmod8 .
$$
The standard-root comparison also assumes the last exponent $H(1+T^7)=4$. It derives $H(A)$ for $A=1+aT+bT^2+cT^3$ and takes $W^8=\zeta_8^{H(A)}$ as the local input. The base lift uses the least nonnegative exponent of $H(A)$, and twist number $j$ adds $56j$ modulo $64$.

The local character and root identities, their realization by representations, and the association of family names to tuples are outside the formalization. The inverse laws use explicit integer arithmetic independent of the CSV and Python implementations. The internal family order is $u+8b+16\lfloor v/2\rfloor$. Negative integers lie outside the input type.

## Certificate for the published data

From the publication directory, check the translation of the two CSV files, then build the certificate with the pinned Lean release.

```text
python generate_certificate.py --check
cd lean
lake build BinaryLL.Certificate
```

Running [generate_certificate.py](generate_certificate.py) without `--check` regenerates [Certificate.lean](lean/BinaryLL/Certificate.lean). The generator embeds the original fields of [the family table](data/swan-seven.csv) and [the centered table](data/swan-seven-centered.csv), retaining row order. Each family carries the next eight centered rows. The generator checks canonical ASCII and LF formatting, records both SHA-256 digests, and performs no calculation of the mathematical columns. The `--check` option compares the regenerated Lean source with the published source byte for byte. This step connects the files to Lean. Lean itself checks the embedded values.

In `BinaryLL.Certificate`, `counts`, `label_nodup`, `index_coverage` and `index_nodup` verify the sizes, distinct names and complete coverage of the 64 family indices without duplicates. `row_correct` checks the decoder result, invariant, all seven lower columns, the four additional line probes, and each block of eight centered rows against their expected fields. `seven_probes` identifies all seven line columns with evaluations of any character satisfying the stated local inputs. `family_occurs`, `lift_correct` and `lift_occurs` prove that every family occurs, every centered row decodes correctly, and every compatible family and standard root occur together.

The names are identifiers shared by the two tables. Their interpretation as particular inducing representations requires the local arithmetic comparison. The lower columns are checked against the explicit formulas in S7-matrix §1.

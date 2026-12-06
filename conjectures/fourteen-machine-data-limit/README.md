# The fourteen-machine all-to-all comparison data limit

**RESOLVED (claimed here, audited)** for the specific value (L(14)). This is an unrefereed, computer-assisted proof. Priority uncertain.

## Statement

Place weighted data groups on fourteen machines so that every pair shares a machine. Minimize the fraction of total data held by the most heavily loaded machine. The claimed exact minimum is **7/23**.

## Origin and attribution

Hall, Kelly and Tian studied the all-to-all comparison model. Mills studied the equivalent extremal covering parameter. Colin Barker's 2008 layout of 69 items places 21 on each of fourteen machines, attaining 7/23. This entry contributes the lower-bound argument and was prepared with OpenAI Codex. [Hall, Horsley and Stinson (2024)](https://doi.org/10.1007/s10623-024-01418-6) · [La Jolla Coverings Repository, v1.2.1](https://zenodo.org/records/24119701)

## Priority check

On 6 December 2026, the search covered the exact value, the first Mills number, fractional matchings in intersecting hypergraphs on fourteen vertices, and follow-up work on the all-to-all comparison limit. The 2024 paper reports exact values for one through thirteen machines. The search found the attaining construction but did not establish priority for the lower bound.

## Argument and audit

Any placement below 7/23 reduces to at most fourteen positive weighted groups. Its groups copied exactly four times would have to use all fourteen machines. Counting eliminates all but two cases, and an exhaustive search eliminates both. The primary note explains every pruning and symmetry rule. [Proof (PDF)](fourteen-machines.pdf) · [LaTeX source](fourteen-machines.tex)

Two implementations agreed on the exclusion. The standalone verifier uses only integer arithmetic and the Python standard library. It independently checks every pair in Barker's construction. In a boundary test, allowing equality in the deficit bound admitted an eleven-set family using all fourteen machines, as expected at the threshold. External review remains open.

The earlier note gives three exact families of covering numbers and a lower bound for infinitely many machine counts. [Earlier note (PDF)](research-note.pdf) · [LaTeX source](research-note.tex)

## Reproducibility

Run in this folder with Python 3.10 or later.

```console
$ python3 verify_fourteen.py
Upper bound verified: all 2,346 pairs covered, maximum load 21/69.
Five-set pencils after symmetry and deficit checks: 63.
h=12, deficit<9: 96 labeled completions, none uses all 14.
h=13, deficit<5: 0 labeled completions, none uses all 14.

$ python3 verify.py
L(14) >= 3/10
L(15) >= 23/79
L(16) >= 71/251
L(17) >= 73/265
L(18) >= 23/86
L(19) >= 7/27
C(55, 16, 2) = 16; all 1,485 pairs checked
C(69, 19, 2) = 18; all 2,346 pairs checked
C(40, 11, 2) = 18; all 780 pairs checked
```

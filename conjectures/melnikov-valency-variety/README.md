# Melnikov's valency-variety problem

**Status: ALREADY RESOLVED IN LITERATURE. Not counted.**

## Statement
This is the Open Problem Garden wording, after Jensen–Toft, *Graph Coloring Problems* (1995), p. 90; the problem is due to L. S. Melnikov and was mentioned by Vizing (1968) and Zykov (1968).
Let w(G) be the number of distinct degrees in G. Is χ(G) > ⌈⌊w(G)/2⌋ / (|V(G)| − w(G))⌉ for every graph G with at least two vertices?

## Priority
Resolved by **Yang and Zeng, "Melnikov's Valency Variety Problem", arXiv:2610.09649** (Oct 2026). According to the abstract and secondary sources:
* the strict inequality is **false**;
* a sharp non-strict bound holds;
* the counterexample to the strict version has been formalised in Rocq (graph-theory-AI/graph-theory-rocq, PR #47).

## Our independent check (before finding the paper)
* Exhaustive over all graphs with 2 ≤ n ≤ 8 (`mel.py`): the strict inequality holds for every such graph. So any counterexample needs n ≥ 9, which is consistent with Yang–Zeng.
* Equivalent algebraic form: (2χ−1)(n−w) ≥ n−1, or ≥ n when w is even. Antiregular graphs give equality.
* Maximum w for each (n, χ) is listed by `mel2.py`. The clique-number version, with ω in place of χ, also holds for n ≤ 8 (`mel3.py`).

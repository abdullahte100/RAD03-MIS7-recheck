# Independent human review request

**Status: candidate for human peer review; research not closed.** This package has not been submitted or sent to a reviewer.

The scope is a refinement of the MIS-7 analysis in arXiv:1312.6260v1. Please decide whether the following items justify the stated bounded-degree upper bounds and identify any missing premises or counterexamples.

1. Source trace: verify Step 4 admissibility, the definition of a reduced graph, short edges, and the external-decrease lemmas; check that original MIS-6 and MIS-5 premises are correctly cited and inherited.
2. Theorem C: review the component classification (including P4), both K3 and K4 contradictions, the mixed-degree argument, and the existence and polynomial-time selection of an admissible vertex. Verify that only the i=6 recurrence in source (31) changes and that subsequent reductions and transfers remain valid.
3. Equation (28): audit the parity argument and complete coverage of all 325 degree distributions. Distinguish a failed loose inequality from a graph counterexample.
4. Numerical certificates: run the independent verification in README.md and review the rational interval derivations. Confirm each of the 72 main constraints, 125 MIS-6 constraints and both MIS-5 transfer paths. Examine the source discrepancies listed in SOURCE-AUDIT.md.
5. Review the four SMT-LIB queries and cvc5 outputs, especially their relationship to the graph proof. Solver agreement is not an independently checked proof certificate. Historic UNKNOWN cases remain UNKNOWN.
6. Confirm scope: MIS-7 upper bound only, not unrestricted MIS, no MIS-8 claim, no priority or experimental speed claim. Confirm the author name spelling, author approval of the manuscript and the tool-contribution disclosure before forwarding.

The author, not ChatGPT or the tools, is responsible for the claims. No independent human review is represented as completed.

مرشح للتحكيم، بانتظار مراجع بشري

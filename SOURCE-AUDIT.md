# Source trace: arXiv:1312.6260v1
Directly inspected https://arxiv.org/abs/1312.6260 and https://arxiv.org/pdf/1312.6260 (only v1, 21 Dec 2013, 35 PDF pages); printed pages referenced below. The journal article is Information and Computation 255 (2017), 126–146, DOI 10.1016/j.ic.2017.06.001; the equation numbers in this package are the arXiv numbers, not assumed journal numbers.

| Site in MIS-7 source | Disposition |
|---|---|
| Sec. 6.1, p. 14, optimal condition (iii): 22-2k3-k4 | Keep original admissibility and Lemma 8; the new selector requires 23 only when the unique below-7 neighbor has degree 6. |
| Fig. 2 Step 4, p. 14 | Change choice of vertex only; original two child instances remain exactly the same. |
| Sec. 8 Eq. (27), p. 24, middle row 22-2k3-k4 | Inherited for general original optimal vertices; strengthened external bound only for selected case i=6; not a universal assertion about every vertex. |
| Sec. 8 Lemma 14, p. 24 | Retained; original Lemma 4 bound (f+c)*Delta w7 and N* case provide strengthened value once selector condition is met. |
| Sec. 8 Eq. (31), p. 24, i=5 | 22 retained. |
| Sec. 8 Eq. (31), p. 24, i=6 | 23 replaces 22. First branch unchanged. |
| Sec. 8 Eq. (28), p. 24 | Supplement four displayed homogeneous recurrences with all mixed degree distributions satisfying k7<=5, including parity case. |
| Sec. 8 Eq. (33), p. 25 | Four transfer inequalities; no silent removal or new optimization. |
| Sec. 10.2 Lemma 18, p. 31, uses of 22 and original optimal condition | Original proof of existence stays unchanged. Counterargument in Theorem C starts from an original optimal vertex. No blanket replacement of 22. |
| Table 1 p. 9 and Lemma 9 p. 15; Sec. 8 p. 25 after Eq. (33) | 1.19698 is the exact decimal upper bound reported, not 1.1970 (rounded in Theorem 1). |
| Sec. 8 Eq. (24), p. 23 | Displayed equation uses Delta w7. Prose immediately above prints Delta w6; use the weaker Delta w7 as in the displayed equation. This is consistent with monotone increments. |
| Sec. 7 Eq. (10), p. 19 | Printed p=4 for i=6 conflicts with definition counting only three shared vertices; use conservative p=3, consistent with subsequent special case. Shift sigma retained. |
| Eq. (1) p. 10 | Increments defined for i>=3. The literal inequality at i=2 would conflict with w2=0 and positive w3; check as defined, i>=3, and linear extension for high degrees. |
| Sec. 7.5 Eqs. (17),(18), pp. 21–22 | Exact reported MIS5 input 1.17366, .50907, .82427; MIS6 1.18922, .49969, .76163, .92401, 1. |
| Original MIS5 Kyoto TR 2013-003, Lemma 9 and (4), p. 8 | Weighted 1.1737, .5091, .8243, 1. Section 7.11 prints 1.17367, .50906, .82426, 1. Different precision/values; use Lemma 9's more conservative constants; no claim to have reconciled the conference/journal variants. |

Search of the source for (31), 22 Delta w7 and 22-2k3-k4 plus surrounding sections identified the computationally relevant sites above. Other occurrences of 22 (e.g. MIS6 case, or the original existence proof) are not general substitutions. No reference-wide MIS-8 analysis performed. The source proof of original reductions and other unchanged results remains inherited, not independently re-proven. The review package is a mathematical amendment, not the full original solver.

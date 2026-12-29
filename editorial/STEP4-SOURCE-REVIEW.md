# Step 4 source review — author-approved editorial clarification
Source: Xiao and Nagamochi, arXiv:1312.6260v1 (21 December 2013). The directly opened PDF https://arxiv.org/pdf/1312.6260 identifies v1 on the first page. Printed pages correspond to 1-based PDF page numbers; L denotes the continuous line number from the extracted web PDF, not a printed source line number.

## Question 1
No additional binding selection or tie-break condition is stated in the algorithm. Fig. 2, p. 14, L717–718, says to “pick up an optimal degree-θ vertex”. Section 6.1, p. 14, L692–697, defines optimality for MIS-7 by four disjunctive conditions. However, p. 13, L676–683, gives descriptive selection priorities, including “lexicographically small” neighbor-degree vectors and a larger external-decrease bound. The formal step does not specify lexicographic minimization or a further tie-break among eligible vertices. This qualification must not be suppressed.

## Question 2
No extra property of the selected vertex is required by the MIS-7 analysis reviewed. Lemma 8 (p. 14, L702–705) asserts existence; Lemma 18 (pp. 30–31, L1742–1761) supplies the MIS-7 existence argument, not an additional rule to execute. Lemma 14 (p. 24, L1379–1389) uses the definition of optimal vertices, absence of short edges and the N* case; Eqs. (28)–(32) (p. 24, L1391–1406) split by neighbor-degree counts, and the transfer to MIS-6 (p. 25, L1407–1411) adds no requirement for the previously selected vertex. Step 4 uses the same two recursive subinstances.

The author approved the qualified compatibility remark for the manuscript. The clarification distinguishes the formal algorithm from the Section 6.1 motivating priorities; the unreviewed manuscript is now included in the public paper directory.

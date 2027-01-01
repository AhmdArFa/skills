# QAOA Optimization Gate: Angles, Baseline, Shots, or No Claim

Use this skill whenever Ahmed work touches quantum optimization, a QAOA demo, a quantum LinkedIn post, or any claim that a quantum method beats a classical one on scheduling, assignment, routing, or partitioning. It distills Farhi, Goldstone and Gutmann, arXiv:1411.4028, read in full on 2027-01-01 (16 pages), rewritten in our own words. No text copied, nothing installed, no hardware run.

## The method in one paragraph

Encode the objective as a sum of local terms C(z) over bit strings, diagonal in the computational basis. Start from the uniform superposition. Alternate p times: a cost unitary exp(-i gamma_k C), which puts a phase on each string proportional to its objective value, and a mixer exp(-i beta_k B) with B the sum of single qubit X operators, which moves amplitude between strings that differ in one bit. The 2p angles are chosen classically to maximize F_p, the expected objective. Then measure repeatedly and keep the best string sampled. M_p, the best achievable expectation at depth p, never decreases as p grows, and tends to the true optimum as p tends to infinity through the adiabatic connection. That limit can need p growing very large, possibly exponentially in n, so the limit is a statement about the family, not a promise for a shallow circuit.

## What the paper actually proves, and what it does not

- MaxCut on a ring: M_p = n(2p+1)/(2p+2), so the ratio climbs 0.75, 0.833, 0.875 at p = 1, 2, 3, with circuit depth independent of n.
- MaxCut on connected 3-regular graphs at p = 1: expected cut at least 0.6924 times the optimum, worst case. The paper itself says this is not as good as known classical algorithms. At p = 2 on large girth 3-regular graphs the ratio is about 0.7559.
- Fixed p with bounded degree: each edge term in F_p depends only on qubits within distance p, so good angles can be found by classical preprocessing on subgraphs whose size does not grow with n. The same locality means fixed p cannot see global structure, for example bipartiteness versus long odd cycles.
- Concentration: at fixed p and bounded degree the sampled objective concentrates near its mean with standard deviation of order sqrt(m). Good for estimating F_p, bad for hoping a lucky sample far above the mean rescues weak angles.
- The independent set variant keeps the search inside legal strings with a mixer that only connects legal strings. Constrained problems need that design work; a penalty term slapped on the objective is a different algorithm with different failure modes.

None of this proves advantage over strong classical solvers at practical sizes. A ratio bound against the optimum is not a win against a classical heuristic that also runs.

## The gate, before any QAOA claim or demo

1. State the encoding exactly. Variables, objective terms, weights, constraints and how constraints are enforced: penalty with a stated coefficient, or a mixer that stays inside legal strings. An unstated penalty coefficient can quietly change the problem being solved.
2. Run the classical baseline first, on the same instances, and report it beside every quantum number. At minimum a local search with restarts, and the exact optimum by brute force or solver whenever the instance is small enough. If classical finds the optimum instantly, the honest headline is that QAOA is being studied, not that it wins.
3. Report F_p and the approximation ratio F_p over optimum, not only the best sampled string. Best of many shots flatters any method, including random sampling. Also report P(optimum), the probability one measurement returns an optimal string, because that sets the shots needed.
4. Count the full cost: angle optimization evaluations, shots per evaluation, and final sampling shots. In simulation F_p is exact and free; on hardware every F_p estimate costs shots, and the sample mean error falls only like one over sqrt(shots). Budget shots from the measured standard deviation before promising a precision.
5. Treat angles as instance data. Angles optimized on one graph may transfer to a similar graph, which is worth testing, but transfer is a measurement, not an assumption. Report transferred F against re-optimized F.
6. Separate simulator truth from hardware truth. Exact statevector results have no gate noise, no readout error, no connectivity routing. Even a toy readout flip model moves the sampled mean materially, so a simulator ratio never goes in a post as a hardware expectation.
7. Scale honesty: state n, edges, p, and circuit depth, and say plainly that small n results do not extrapolate. Fixed p sees only radius p neighborhoods; if the business problem has global constraints, say what p would need to see them.
8. For Ahmed content specifically: the interesting, true story is the mechanism and the measured climb with p, plus the classical baseline winning at toy size. That is a stronger post than an advantage claim that collapses under one question.

## Measured application, 2027-01-01

Exact statevector simulation in numpy, synthetic graphs only, script and output saved at hidden_files/2027-01-01-qaoa/ in the goal workspace. Angles optimized by differential evolution on exact F_p.

- Ring C8, optimum 8: F = 6.0000, 6.6667, 7.0000 at p = 1, 2, 3, matching the paper formula n(2p+1)/(2p+2) to about 1e-11. P(optimum) rose 0.149, 0.361, 0.538.
- Cube Q3, 3-regular, optimum 12: F = 8.3094, 9.6953, 10.7132, ratios 0.6925, 0.8079, 0.8928. The p = 1 ratio sits essentially on the paper worst case bound 0.6924, a live reminder that the bound is tight, not pessimistic.
- Petersen graph, 3-regular, optimum 12 of 15 edges: F = 10.3868, 11.1053, 11.7236, ratios 0.8656, 0.9254, 0.9770. P(optimum) 0.168, 0.449, 0.844.
- Classical baseline: plain single flip local search with restarts found the exact optimum on all three graphs immediately. At this size classical wins outright, and the gate says so.
- Shots on Petersen p = 2, exact F = 11.1053: sample mean error 0.245 at 100 shots, 0.023 at 1000, 0.003 at 10000. Best sampled string was already optimal at 100 shots because P(optimum) is high, which is exactly why best sampled alone is a flattering metric.
- Toy readout flips on Petersen p = 2 samples: mean sampled cut 11.100 at flip probability 0, 10.815 at 0.02, 10.403 at 0.05. Two percent readout error cost about 0.29 of cut, more than the p = 2 to p = 3 gain would suggest at a glance. Noise is a first order term, not a footnote.
- Angle transfer: cube p = 1 angles applied to Petersen gave F = 10.3868, identical to Petersen own optimized p = 1 angles here, since both are 3-regular and share the same optimal angles in this test. Transfer held in this case and still must be measured per family.

All assertions passed, including the ring formula, the 0.6924 bound on both 3-regular graphs, and monotonicity of F in p on Petersen.

## Apply it to Ahmed work

- Quantum Computing بالعربي page: QAOA posts use the measured climb with p, the tight 0.6924 bound, and the classical baseline, with n and p stated. No advantage wording.
- Scheduling and assignment problems from real work, for example task partitioning across a team or warehouse slotting: formulate as MaxCut or QUBO only as a study exercise, solve the real instance classically, and let the quantum version be the comparison, never the delivery path, until a baseline beating result exists at relevant scale.
- Ten agent team: the researcher agent applies this gate to any quantum vendor or paper claim before it reaches Ahmed, with encoding, baseline, F_p, shots and noise as required fields.
- Tutoring: superposition to entanglement to QAOA is a clean arc. The mixer is where entanglement and interference do the work, and the ring formula gives a result Ahmed can verify by hand at p = 1.

## Limits, stated plainly

This gate evaluates claims and demos. It does not make QAOA the right tool for any current Ahmed deliverable, and the measured test shows the opposite at toy scale. Weighted objectives, higher locality terms and constrained variants each need their own encoding check; the 0.6924 bound is for unweighted MaxCut on 3-regular graphs at p = 1 and does not transfer by analogy. Simulation here was exact and noiseless apart from the toy flip model, which is not a hardware noise model.

## Sources

- Farhi, Goldstone, Gutmann, A Quantum Approximate Optimization Algorithm, arXiv:1411.4028, submitted 14 Nov 2014, read in full 2027-01-01: https://arxiv.org/abs/1411.4028. Method and bounds rewritten in our own words, no text or code copied.

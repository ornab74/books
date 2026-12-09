# NAZA / Contingency Lab II
## Residual Liability Envelopes

*Preserve the cost of every compatible future.*

Theory edition, 9 December 2026.


## 01 / RESEARCH SYNTHESIS — The missing accounting transition

The first Contingency Lab demonstrated evidence-indexed release before a repair had spent resources. Its design contract expressly left intermediate recovery spending outside the release operation. This sequel addresses that boundary. The proposed Residual Liability Envelope (RLE) joins the consumed part of a recovery budget to its remaining obligations, without pretending that a timeout discloses the actual cost.


### The new research claim

A recovery reserve should describe total response expenditure along compatible executions, not an isolated estimate of what remains. When an outcome is uncertain, the cost already paid and the cost still owed are often correlated. Keeping that correlation can admit useful work that independent worst-case accounts would reject, while avoiding refunds that assume an unconfirmed operation never happened.

| Measured reference run | Result |
| --- | --- |
| Finite grid evaluations | 576 |
| Analytical predictions matched | 576 / 576 |
| Accepted / infeasible | 156 / 420 |
| Focused unit tests | 30 passed |
| Selected-policy branch audit | 166 transitions; 40 terminal paths |

The experiment reuses the prior lab’s finite solver and separately implemented witness checker. New code constructs Lark states with cumulative expenditure, explicit acknowledgements, and a physical clock, then maintains a single-cohort ledger against the checked continuation. These are actual local program results, not an analysis of a deployed system.

> Status: proposed architecture, finite deductions, and reproducible synthetic experiments. No independent proof review, physical quantum experiment, novel encryption primitive, or production deployment is claimed.


## 02 / SOURCE AND MODEL — From the Atlas to an uncertain repair

The Contingency Atlas, Chapter 17 (pp. 171–174), treats a timeout as a state of information: it cannot distinguish a noncommitted operation from a committed operation whose reply was lost. Chapter 35 (pp. 351–360) gives Lark’s synthetic archive: eight work units and four scoped approval opportunities, with A costing (2,1) and B costing (3,2). A uses three serial station minutes; B uses four. The book’s original complete-report example starts with a nine-minute deadline.

This sequel deliberately changes the observation and fault contract. At minute one the controller knows A is present, but not whether B is also present. It must attempt A first. The attempt ends at minute four; a truthful acknowledgement may arrive, or the observation may be a timeout. The complete case report and A-status inspection occur afterward. No additional incident or retry failure occurs in this small model.

| Action | Physical time | Counted charge / outcome |
| --- | --- | --- |
| First A attempt | 3 min | Commit: (2,1); abort: declared charge u |
| Complete case report | d minutes | (0,0); reveals A or AB |
| Inspect A | 1 min | (0,0); authoritative status |
| Retry pending A | 3 min | (2,1); completes A |
| Retry already committed A | 1 min | (0,0) only in idempotent mode |
| Repair B | 4 min | (3,2); requires AB report and confirmed A |
| Hold | 0 min | (0,0); only at a goal state |

The worked extension uses deadline 12 and report delay d=1, rather than quietly extending the original promise. Its five-decision horizon includes the first attempt and four remaining macro decisions. Holds merely pad the formal horizon; they do not represent extra physical time. Station availability, authority validity, trustworthy observations, and safe action interiors are assumptions inherited or adapted from the book.

> This model includes A and AB, not the book’s full four-case support. The initial A alarm is taken as a sound observation. Results are conditional on the chosen action semantics.


## 03 / FORMAL MODEL — A conserved response envelope

Let C denote the fixed inventory vector, O the already booked ordinary charge, B the current nonempty support of possible states, and p(s) cumulative response expenditure in state s. Every resource coordinate is consumable and nonnegative. For a policy π that acts only on available observations, let Ω(B,π) be its permitted terminal executions. Let P(ω) be the total response expenditure at the end of execution ω, including all earlier costs.

```text
E(B, π) = sup{ P(ω) : ω ∈ Ω(B, π) }
```

The supremum is taken separately in each resource coordinate; for the finite lab it is a maximum. A cap R is adequate only when it dominates this vector AND the policy satisfies safety, authority and deadline semantics along every compatible execution. The same policy must cover all possible observations. A low numerical bound without a policy witness has no admission meaning.

```text
L(B) = componentwise min{ p(s) : s ∈ B }
```

```text
Booked = O + L(B);    Held = R − L(B)
```

```text
Free = C − O − R
```

L is a conservative lower bound on spend, not necessarily a receipt for the actual spend. It need not identify a single world that simultaneously realizes every minimum. Held includes both already-spent-but-unresolved cost and future liability. It is not all physically unused capacity.

```text
Booked + Held + Free = C
```

For each supported execution, let F(ω) be its additional cost beyond its current state. If the cap is valid, then the following coordinatewise relation holds:

```text
Held ≥ [p(s) − L(B)] + F(ω)
```

Consequently the system can make at most Free available to ordinary work under this fixed envelope. Since true spending may exceed the booked floor, the ledger must not treat Held as a pool that can be allocated again. It is a liability account, not a promise of physically unconsumed resources.


## 04 / THEOREM TARGET — Why the rule preserves capacity


### A conditional finite argument

Assume the true state belongs to the current support, transitions accurately represent all permitted actions and observations, consumed quantities never decrease, the chosen continuation is checked before installation, the selected policy is followed, and the original protected effect and ordinary charge remain fixed. Assume the ledger is a serialized owner of the counted capacity, with no concurrent unmodeled expenditure. These are substantive premises, not conclusions of the arithmetic.

At admission, require O+R ≤ C and a witness for every allowed branch. At an observation step, the successor support is reconstructed from all outcomes compatible with the action and the received observation. Every new state has a predecessor in the old support and no smaller cumulative cost. Therefore the coordinatewise lower bound on spend cannot decrease.

```text
L(B′) ≥ L(B) ⇒ ΔBooked = −ΔHeld ≥ 0
```

The established cap stays unchanged during this transfer. Free is unchanged as well: recognizing a previous expenditure changes its classification, not the inventory available for unrelated activity. Because the policy was checked for every observation, its selected branch remains a witness for the successor support and reduced horizon.


### Release is a different transition

A candidate smaller cap R′ may be installed only if a checked continuation covers the current supported states, inherited deadline, already consumed quantities, and remaining horizon. The revision must match the current ledger state. If R′ ≤ R, then the new free capacity grows by exactly R−R′. The held amount remains nonnegative, because a valid continuation must respect the cap already at its initial states.

```text
ΔFree = R − R′;   L stays fixed during release
```

Induction over the finite transition sequence preserves resource conservation and a checked response witness. The argument does not supply authentic observations, implementation linearizability, rollback resistance, actual deadlines or a mapping from database records to physical effects. Those are required by any larger theorem. The local program checks the stated model, not the truth of its premises.

> Scope of the argument: one cohort, fixed ordinary charge, finite horizon, nonnegative consumable costs, and a sound transition abstraction. It is not a general distributed transaction proof.


## 05 / CORRELATION — Four worlds, one obligation

After a lost reply at minute four, the no-cost-abort profile retains the four worlds below. The remaining costs are totals for successful completion under the declared reliable retry and report interfaces, not estimates derived from a random signal. The B repair cannot proceed until the report says AB and A is confirmed.

| Supported world | Already paid | Additional needed | Total |
| --- | --- | --- | --- |
| A, first A committed | (2,1) | (0,0) | (2,1) |
| A, first A aborted | (0,0) | (2,1) | (2,1) |
| AB, first A committed | (2,1) | (3,2) | (5,3) |
| AB, first A aborted | (0,0) | (5,3) | (5,3) |

```text
max(p + F) = (5,3)  ≤  max(p) + max(F) = (7,4)
```

![Figure 1. Terminal path replay from the checked timeout continuation, no-cost-abort profile.](figures/correlation.png)

The two extra work units and one extra approval in the separated account arise because its maxima can belong to incompatible histories. The comparison is not a reduction in cryptographic strength or an assertion that every deployment can save this capacity. It is a result for this fixed action model. Equality occurs coordinatewise whenever a compatible path simultaneously attains both separate maxima (for a finite nonempty path set).

The implementation computes these quantities by replaying each initial world through the accepted observation tree. It retains origin identity while collecting terminal costs; merely comparing marginal sets of past and future costs would lose the relationship under study.


## 06 / EVIDENCE — Release without refunding expenditure

Use the no-cost-abort model with C=(8,4), O=(3,1), and R=(5,3). Admission leaves no free capacity. The timeout retains all four worlds, so the cap cannot be reduced to (2,1). At minute five, the complete A-only report narrows support to two worlds. A confirmed continuation now requires at most (2,1) total, regardless of which attempt outcome occurred.

| Step | Response floor | Held | Free |
| --- | --- | --- | --- |
| Admission | (0,0) | (5,3) | (0,0) |
| Timeout | (0,0) | (5,3) | (0,0) |
| Complete A-only report | (0,0) | (5,3) | (0,0) |
| Checked cap replacement | (0,0) | (2,1) | (3,2) |
| Receipt: committed | (2,1) | (0,0) | (3,2) |

![Figure 2. Work coordinate of the recorded A-success trace. Booked includes ordinary work; totals remain eight.](figures/ledger.png)

An authoritative receipt at minute six establishes that A was already committed. The counted response floor becomes (2,1), and held becomes zero. Free remains (3,2), exactly as before the receipt. If instead the receipt says the first attempt did not commit, the reserve stays held until the reliable retry completes at minute nine.

> A partial “A detected” alarm retains AB. It is not equivalent to a complete “A only” report. The program rejects the smaller cap under the former support.


## 07 / COSTLY ABORTS — A failed effect may still cost resources

The previous example assumed that a noncommitted first attempt consumes nothing. That assumption is frequently too strong for a research model of preparation. Let u=(1,1) be a charged abort cost: one work unit and one scoped approval opportunity are irreversibly used without completing A. The retry still costs (2,1), and B still costs (3,2).

```text
Rmin = (2,1) + (3,2) + u = (6,4)
```

The original ordinary charge (3,1) would require total capacity (9,5), greater than (8,4). Admission must reject it in this fault profile. The worked costly-abort fixture instead uses O=(2,0). This is a changed admission decision, not an improvement that somehow creates additional capacity.

| Outcome after timeout | Already paid | Worst final response expenditure |
| --- | --- | --- |
| A first attempt committed | (2,1) | (2,1) if A-only |
| A first attempt aborted | (1,1) | (3,2) if A-only |
| AB first attempt committed | (2,1) | (5,3) |
| AB first attempt aborted | (1,1) | (6,4) |

Before the report or receipt, every compatible first-attempt outcome has consumed at least (1,1). The lower bound rises to that quantity even though the exact history is not known. If the report establishes A only, the safe replacement cap is (3,2); the abort receipt then confirms that some preparation cost was sunk. The successful retry raises the total response floor to (3,2). No preparation charge is refunded.


### Failure without cost is not a universal axiom

The cost vector must describe the actual modeled interfaces: a request might reserve a machine, spend an approval, or charge a service even if the protected effect never commits. A terminal noncommitment receipt excludes a later commit of that attempt here; it does not establish zero expenditure. Modeling queued or late commits would require additional states and a cancellation fence.


## 08 / COMPLETION AND SETTLEMENT — Recovery is not exact accounting

In the costly-abort joint trace, a complete AB report arrives at minute five. An idempotent A retry is safe in both supported worlds. In the already committed world it confirms A without counted charge, finishing at minute six. In the aborted world it finishes A at minute eight after paying the second attempt charge. The following B action completes at minutes ten or twelve, respectively.

| Final supported world | Total response spend | Completion time |
| --- | --- | --- |
| A had committed; B completed | (5,3) | 10 min |
| A had aborted; A retry and B completed | (6,4) | 12 min |

```text
L = (5,3), R = (6,4), Held = (1,1)
```

Both worlds satisfy the recovery goal, but the two final costs differ. The modeled confirmation receipt reports successful completion, not the first attempt’s expenditure history. The lab therefore reports recovered_in_model=true and exact_spend=false. With ordinary charge (2,0), booked is (7,3), held is (1,1), and free is (0,0). The last held amount cannot be treated as spare capacity.


### The settlement certificate as a separate obligation

A stronger receipt could identify the authoritative historical charge. If that receipt were part of the verified model, narrowing to the lower-cost world would justify releasing the surplus. Narrowing to the higher-cost world would move it into booked expenditure. Those two updates have different consequences even though both prove the same recovery outcome.

The current lab deliberately does not invent that stronger observation. It has no settlement action capable of acquiring historical charge evidence after this terminal scenario. The accounting uncertainty remains. Future work should specify an authenticated, durable charge receipt and extend the continuation checker without introducing a convenient but unjustified inference.

> Completion is a predicate about the protected goal. Settlement is a predicate about the full resource history. A successful completion receipt need not establish both.


## 09 / TIMING FRONTIER — The price of another observation

The first uncertain attempt begins at minute one and ends at minute four. In the AB case, the complete report consumes d additional minutes, and B requires four serial minutes. A successful first attempt with lost acknowledgement still requires one minute to confirm. If an abort is possible, the worst branch needs a reliable three-minute retry. Without idempotence, confirmation of whether A already committed must precede the retry; inspection consumes one additional minute.

```text
Tmin = 9 + d          (success-only, reply may be lost)
```

```text
Tmin = 11 + d        (abort possible, idempotent retry)
```

```text
Tmin = 12 + d        (abort possible, non-idempotent retry)
```

![Figure 3. Derived earliest worst-case completion for the three modeled timing profiles; all plotted cases were included in the finite grid.](figures/timing.png)

These are lower bounds because the relevant actions are serial, the initial attempt is mandatory, and each needed action has the stated duration. They are attainable using the corresponding checked schedules: obtain the case report and confirm or retry A, then repair B. No extra work units can compensate for a missed physical deadline in this action model.

At d=1 the original nine-minute promise fails even in the success-only profile when acknowledgement can be lost. The 12-minute example allows idempotent retry exactly at the worst-case boundary. An additional inspection in the AB/abort branch can make that policy too late. A more informative observation is not automatically useful if its acquisition destroys timing feasibility.


## 10 / POLICY CERTIFICATES — Check the continuation, not the score

For remaining decision count k, the checker requires every state in support B to be safe. At k=0, every such state must satisfy the goal. Otherwise the policy must choose one common enabled action and provide exactly one continuation for each possible observation. This gives the familiar finite support recursion:

```text
V_0(B) = ∀s ∈ B: safe(s) ∧ goal(s)
```

```text
V_k(B) = safe(B) ∧ ∃a common: ∀o possible, V_(k−1)(B[a,o])
```

The reused solver finds an observation tree; the separately implemented checker reconstructs successor supports instead of trusting the solver’s annotations. Model construction includes the actual cumulative spend and physical time as state data. A state is unsafe if its paid vector exceeds the proposed cap or a non-idempotent duplicate has occurred; completion after the deadline is not a goal.


### Replacement discipline

A proposal carries the new cap, current revision and a complete policy certificate bound to a digest of the exact derived finite game. Installing the proposal checks revision, nonincrease of the cap, and certificate acceptance against the current support and remaining horizon. The selected policy can then be advanced only by one of its possible observation branches. A stale proposal or a replayed revision is rejected without mutating the local ledger.

This is an important difference from treating a high risk score or a model recommendation as authority. The policy can be generated by any method in principle, including an LLM, but it must pass the same fixed checker. The local experiment used deterministic search only. A digest provides model binding for the checker; it is not a digital signature or proof of report authenticity.

> The program rechecks the branch after a modeled step. In a real system, an external effect cannot be rolled back just because the subsequent check fails. Correct effect refinement and atomic or idempotent commitment must be proved separately.


## 11 / COMPUTATIONAL EVIDENCE — A finite grid with an analytic baseline

The grid varies three attempt profiles, two retry semantics, three report delays (0–2) and eight deadlines (8–15). Each combination tests four caps: the derived minimum, one work unit short, one approval short, and one unit surplus in each coordinate.

```text
3 × 2 × 3 × 8 × 4 = 576 verdicts
```

| Prediction / measured result | Count |
| --- | --- |
| Analytic and solver verdicts agree | 576 / 576 |
| Feasible (independently checked witness) | 156 |
| Infeasible in declared finite game | 420 |
| Unresolved due to search budget | 0 |
| Focused regression tests | 30 passed |


### Observation-path audit

The branch audit visits every observation of six selected policies (three attempt profiles, both retry semantics), tightening the cap where a checked replacement permits it.

| Audit quantity | Count |
| --- | --- |
| Checked reductions | 24 |
| Initial models | 6 |
| Observed transitions | 166 |
| Snapshots | 172 |
| Terminal paths | 40 |

The audit checks conservation, nonnegative balances, monotone spend floors, free capacity on reductions and terminal goals. It does not search all possible policies or interleavings. The analytical predictions and checker share the declared action model.

> The earlier lab’s 56 tests also passed on rerun. The sequel packages the reused checker and 30 new tests, not every prior module.


## 12 / ADVERSARIAL REVIEW — What the model rejects

| Proposed shortcut | Why it is invalid under the contract |
| --- | --- |
| Refund the reserve after timeout | A committed branch is still possible and a repair obligation remains. |
| Lower cap to (2,1) after a partial A alarm | AB is supported and requires total (5,3), or more with charged aborts. |
| Treat all noncommitment as free | The costly-abort profile consumes preparation resources. |
| Retry blindly without idempotence | The duplicate branch is unsafe if the first attempt already committed. |
| Inspect before every retry | The extra minute can invalidate the joint continuation at deadline 12. |
| Use a previously accepted replacement after a state change | Revision and exact model binding no longer match. |
| Declare exact spend from completion alone | Both terminal worlds can satisfy recovery while differing in historical cost. |

The tests also reject missing observation branches, a changed cap paired with an old witness, unsupported observations, replayed revisions, overcommitment at admission, and negative or malformed configuration. The stored active policy is returned by copy to prevent accidental mutation through the public property.


### What the model cannot reject

A false report that is nevertheless compatible with one modeled outcome can pass the observation interface. The simulator accepts truth and timeliness as premises; it does not authenticate a remote sender. Nor does it model a second concurrent allocator, a compromised controller, a storage rollback, an incident outside its support, or a station failure. Its graph is a trusted local object. An attacker able to change the model or Python process violates the experimental boundary.

The next system implementation would need an immutable authenticated registry, generation fencing, independently authorized resource accounting, and a refinement argument that includes lost messages and delayed effects. It should preserve an explicit unresolved state rather than turning missing evidence into approval.


## 13 / FUTURE RESEARCH — From a scalar reserve to a frontier

The cap is a vector, and alternative policies can trade work against approval opportunities, time or observation costs. In a richer model, there need not be one coordinatewise smallest feasible vector. A natural extension is the nondominated set of all checked policy envelopes, with a budget and deadline fixed before comparison.

```text
F(B) = ParetoMin { E(B,π) : π is a feasible observable policy }
```

A truthful observation that narrows B without consuming resources or time cannot worsen an existing policy’s worst-case bound: restrict the witness to the remaining branches. This monotonicity need not survive real evidence acquisition, because the support changes together with time, cost, authority and reachable actions. The useful comparison is between executable continuations from the new augmented state, not abstract information sets alone.


### New theorem targets

First, generalize the finite conservation argument to multiple interacting cohorts. Shared reserves may be safe for mutually exclusive obligations, but not when a common incident activates both. The checker must bind joint support and concurrent claims rather than sum local minima that assume incompatible worlds.

Second, design a receipt algebra for irreversible partial expenditures. A receipt should bind operation identity, authority epoch, charge coordinates, causal predecessor, terminal status and freshness. Its validation must specify which delayed commits are excluded. This is a proposed contract, not a new signature primitive.

Third, make the forecast and entropy layers from the Hypersimulator book obey the same accounting rules. A simulated high signal can propose a rotation policy; it cannot establish theft. A physical entropy acquisition process can consume time and resources. Any claim of recovery must preserve the observation, authority and secret-custody assumptions on which it depends.

The next experiment should add a bounded ledger for partial charge receipts with concurrent reservation owners, then compare an explicit model against a transactional reference implementation. Success means a documented refinement or a valid counterexample, not simply a larger number of simulated states.


## 14 / REPRODUCTION — Rebuild the finite laboratory

The source archive includes the standard-library computational core, the new tests, a complete deterministic JSON run, saved accepted and infeasible models, a copy of the earlier finite checker, the editable manuscript and optional report renderer. No access to GitHub, DigitalOcean, an LLM provider or a quantum simulator is required to run the experiment.


### Commands from the extracted directory

```text
python -m unittest discover -s tests -v
```

```text
python -m naza_rle.experiments --out results/experiment.json
```

To check the saved A-only witness, load examples/a_only_model.json and examples/a_only_certificate.json and pass them to naza_rle.game.check_certificate. See README.md for the exact runnable snippet. Every grid case is generated from the finite model factory. The JSON run includes all case parameters, actual and predicted verdicts, and the observation paths used for the correlated bound.


### Source lineage

1. NAZA II: The Contingency Atlas — Preserving the Power to Recover, theory edition, 9 December 2026. Attached 400-page PDF. Chapter 15 (p. 153): reserve before commitment; Chapter 16 (p. 162): protect the aggregate predicate; Chapter 17 (pp. 171–174): uncertain outcomes and liabilities; Chapter 35 (pp. 351–360): Lark model; Chapter 36 (pp. 364, 369): refinement and evidence-release projects.

2. NAZA Contingency Lab, first technical companion and source archive from the preceding project step. DESIGN_CONTRACT.md, README.md, contingency_lab/game.py and docs/model_semantics.md. The prior lab explicitly leaves intermediate response spending unimplemented. Its game.py is copied without modification into this sequel; the original model semantics document is included for reference.

The Residual Liability Envelope terminology, state construction, example extension and sequential accounting layer are newly proposed here. They build on established belief-state and resource-accounting ideas rather than claim priority over all existing research. The book and lab are the direct sources for the concrete model. No external empirical measurements are substituted for them.

> Final boundary: this companion is a local research artifact. It has not been integrated into NAZA, Roadscanner, the PQ OpenSSH fork, or a live key-rotation service.


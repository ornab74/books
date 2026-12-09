# NAZA Contingency Lab

## Executable models and counterexamples

Version 0.1.0 — 9 December 2026

# Reading this companion

This document continues the second 400-page NAZA volume with an executable research instrument. Part I reports completed calculations. Part II gives the definitions, conditional arguments and counterexamples. Part III explains how to run the code and inspect its results. Part IV specifies the finite checker and sequential ledger. Part V records the proposed NAZA integration boundary and internal review. References distinguish established foundations, the prior book and this edition's own run artifacts.

The core question is whether a protected operation retains a feasible response under the uncertainty, observations, resources and time that its model actually declares. The worked extension is evidence-indexed release: reducing a reservation only when a completed check supports the residual obligation under explicit correspondence premises.

The accompanying source archive contains the program, tests, generated JSON models and witnesses, figures and publishing scripts. The combined Markdown retains the complete text and equations. The PDF adds typeset equations, navigation and the four experimental charts. No fixed page target has been imposed on this research companion.

The document reports finite synthetic results. It is not an operational finding about SSH, a new cryptographic primitive, a quantum forecast or an external certification. Those distinctions determine which conclusions the completed computations support.


# Part I. Executed results

## The continuation: evidence-indexed release

The Contingency Atlas asked what a system must preserve today to retain a defensible response tomorrow. This companion makes a narrower extension concrete: the amount reserved may change when new evidence arrives, but a release must carry an accepted continuation for the remaining obligation. The object being protected is still one executable policy under the available information. A numerical confidence label alone does not determine how much backing can be removed. [B2]

This version implements three interacting artifacts. A finite model declares the permitted uncertainty, observations and endpoint. A policy certificate gives an inspectable response tree. A sequential ledger retains an operation's resource liability through uncertainty about its outcome. The worked adapter joins them in one stipulated example and records the correspondence assumptions at the point of release. The proposal is a research composition rule; the source archive makes its finite instances reproducible.

For a history with a fixed inherited deadline, imagine the set of all resource vectors for which some admissible continuation remains feasible. New evidence can change that set because it changes which states remain possible. Evidence can also consume resources and time. The interesting research object is therefore the frontier after evidence acquisition, with every inherited obligation still present. The lab computes small exact examples of that frontier. It does not infer an observation model from a language-model score.

The finite witness pattern draws on the established separation between a producer's supplied evidence and a consumer's validation. Information-dependent later decisions have their own established treatment in adjustable robust optimization. The original proposal here lies in the particular reservation, continuation, and release composition explored in the book and these fixtures; no claim of priority over all related literature is made. [F03, F07]

## Reference run and reproducibility

The reference run used CPython 3.12.16 and the packaged standard-library core. The run date is 9 December 2026. There is no network access or host telemetry in a scenario factory. No runtime benchmark is inferred from one local execution. The result files record deterministic model calculations and their checking outcomes. [R1, R2, V1]

| Evidence | Completed result |
|---|---|
| Finite policy grid | 343 verdicts: 120 accepted and 223 infeasible |
| Accepted grid witnesses | Every accepted witness passed the separately implemented checker |
| Deliberately invalid policy objects | All four rejected |
| Ledger command alphabet | 21 fixed commands |
| Completed ledger depth | 5 commands |
| Distinct ledger states | 1,305, including the initial state |
| Attempted ledger transitions | 11,760 |
| Semantic and interface tests | 56 test methods passed; 0 failures and 0 errors |

The 343 grid count contains 45 inventory cases, 28 diagnostic cases and 270 reserve-grid cases. It does not include the additional named artifact checks or the invalid-policy fixtures. Test methods also contain independent enumerations, including 324 small constant-observation games and 625 reference-machine command words. These counts describe different layers of evidence and should not be added into a single inflated coverage total. [R1, V1]

The ledger exploration is breadth-first over canonical complete snapshots. It retains the sequence counter, clocks, payloads, reserve reductions and cancellation tombstones in its deduplication key. The run expands 560 states, accepts 5,814 commands including no-ops, rejects 5,946 commands, and prunes 4,510 duplicate accepted successors. No counterexample was found within the recorded alphabet and depth; this is a bounded result. [R2]

## Inventory exposes the information constraint

The first model has inventory zero through eight. Each step chooses an addition of zero or three; the environment removes zero, one or two. Underflow and overflow enter an unsafe sink. The terminal goal is inventory four through eight at a fixed decision horizon. With exact initial knowledge, the accepted singleton sets expand from four through eight at horizon zero to zero through eight at horizon four. Every accepted tree is checked independently. [R1]

![Figure 1. Executed singleton acceptance by initial inventory and decision horizon. Teal cells have a checked witness. These statewise results do not grant initial state information to a hidden-support controller.](../figures/inventory.png)

At horizon one, inventory three needs addition three, while inventory six needs addition zero. Both singleton problems are feasible. The hidden support containing both is infeasible because one action must be selected before distinguishing them. A design that combines the two individually successful plans would use unavailable information. This counterexample is small enough to inspect without trusting a large optimization result. [R1]

## Diagnostic value depends on the remaining decision stages

The second family has two hidden repair modes. A matching repair costs two work units, a common repair costs four and a diagnostic costs one. The reliable diagnostic identifies the mode; its alternative version can return an inconclusive report that retains both modes. [R1]

| Information and timing | Minimum initial work budget |
|---|---:|
| Known mode; one decision stage | 2 |
| Hidden mode; one decision stage | 4 |
| Reliable diagnostic; two decision stages | 3 |
| Inconclusive diagnostic possible; two decision stages | 4 |

![Figure 2. Executed minimum budgets for four diagnostic contracts. The reliable report saves one unit when another decision remains. An inconclusive branch removes that saving in this model.](../figures/diagnostic.png)

The three-unit reliable policy spends one unit learning the mode and two repairing it. When an inconclusive report is possible, a diagnostic-first route would need five to cover the common repair afterward. The solver can instead choose the four-unit common repair immediately and use the explicitly modeled goal-preserving hold. The minimum of four is an optimized choice among the finite model's actions; it is not the cost of every diagnostic strategy. [R1]

The example also separates a completed negative result from a computation limit. Its small grids finish under the declared budgets. For arbitrary input, the solver and checker can return `unresolved`; the command-line interface retains that outcome and a distinct exit code. A partially explored search is never reported as a proof of infeasibility.

## Lark: capacity, information and scheduling

Lark starts with eight compute-work units and four scoped approval opportunities. Its ordinary effect consumes three and one, leaving the joint response reserve of five and three. A requires two work units, one approval and three serial station minutes. B requires three work units, two approvals and four station minutes. The complete incident report precedes repair, and completion must occur by minute nine. Resource and station survival, usable approval scopes and safe macro interiors are stipulated. [B2, R1]

| Permitted incident relation | Complete report time | Minimal response reserve |
|---|---:|---|
| Joint A and B possible | 1 | (5, 3) |
| Joint A and B possible | 2 | (5, 3) |
| Joint A and B possible | 3 | None in the grid |
| A and B mutually exclusive | 1, 2 or 3 | (3, 2) |

![Figure 3. Executed reserve grids. Teal squares are feasible; gold stars mark componentwise minimal points. The joint case with the later report has no feasible square because the declared serial schedule cannot meet the deadline.](../figures/reserve_frontiers.png)

The enumerated grid ranges from zero through eight work units and zero through four approvals. For the joint branch, the lack of feasibility at report time three has a direct scheduling explanation: seven station minutes remain necessary, but only six are left. Merely increasing the two consumable coordinates does not shorten those serial macros under this action interface. A different station interface or a safe action before the report would create a different model. [R1]

The code's three-stage horizon counts macro decisions. It also stores the separate physical clock. Zero-time hold pads unused decision stages; it does not simulate physical waiting minute by minute. The endpoint requires completed repairs by the physical deadline. Safety inside each macro and persistence afterward remain refinement premises. Treating this result as a continuously monitored deployment guarantee would overstate what the graph checks.

## The complete report and the partial alarm

After a complete A-only report at minute one, the residual model has only A, two work units, one approval and the original deadline of nine. That model is accepted. The retained response can therefore drop from `(5, 3)` to `(2, 1)` in the stipulated free-observation fixture, releasing `(3, 2)`. [R1, R2]

A partial A-detected alarm keeps both A and AB possible. The attempted two-and-one reserve is infeasible. Retaining five-and-three and receiving the complete report at minute two still permits the joint serial response to finish at nine. The code stores both cases and never calls the release method for the failed partial-alarm candidate. [R1, R2]

This comparison is the central extension. Evidence justifies release only through the resulting feasible continuation. A stronger-looking label, an unlikely joint incident, or a new model digest does not itself exclude AB. The observation's meaning and coverage must be established separately. When evidence collection consumes resources, the remaining allocation must reflect that expenditure; the current ledger records recovery consumption at terminal settlement and needs an extended transition to represent intermediate partial spending.

## The reservation survives an uncertain outcome

The integrated fixture first checks the original policy, prepares one operation identity and commits its ordinary effect. It then models a lost reply, retry and restoration from an intact retained snapshot. The response liability remains `(5, 3)` throughout those events, and the ordinary-effect count stays one. [R2]

| Ledger boundary | Spent | Held | Free |
|---|---|---|---|
| Initial capacity | (0, 0) | (0, 0) | (8, 4) |
| Prepared | (0, 0) | (8, 4) | (0, 0) |
| Committed; lost reply; retry; restart | (3, 1) | (5, 3) | (0, 0) |
| Checked A-only release | (3, 1) | (2, 1) | (3, 2) |
| A repair and terminal settlement | (5, 2) | (0, 0) | (3, 2) |

![Figure 4. Recorded accounting timeline, with the two resource types displayed separately. A lost reply, retry and retained-snapshot restart preserve the liability. Only the checked continuation release frees backing before terminal settlement.](../figures/ledger_timeline.png)

The admission validity `valid_until=0` permits a new ordinary commitment only at clock zero. It is not the recovery deadline. The complete report advances the clock to one, the release occurs there, and A's three-minute macro ends at four. Terminal settlement records two work units and one approval consumed by that response, bringing total spent to five and two. The surviving three and two remain free. [R2]

The negative command fixtures reject preparation and commitment after a terminal cancellation, a new commitment under an old generation, a conflicting payload under an existing identity, and restoration below an externally retained sequence floor. Rejected mutation commands preserve the original state. These checks establish behavior of the local sequential specification; they do not implement durable storage, real credential issuance or an atomic external actuator. [R2]

## Four rejected policy objects

The checker rejects a correct-looking tree bound to the wrong model digest, a premature terminal node, an omitted possible observation branch and a repair choice that assumes the hidden mode is L. The fixtures contain no requests to a remote service. They challenge the finite witness semantics and remain included as local JSON for inspection. [R1]

The separate checker shares validation and budget primitives with the producer, but independently derives observation supports. Disabling the public solver does not prevent the checker from checking a hand-authored policy. This reduces one kind of circular verification without establishing complete implementation independence. The prose induction in Part II is conditional on the rules being faithfully implemented; tests and internal review support that implementation claim without constituting a mechanically verified proof. [V1]

## What a stronger next result would require

The next useful theorem would connect an actual resource owner, report-validation interface and effect executor to the finite support model. Each implementation transition would need to preserve a relation to the abstract state, including resources, time, pending obligations and available observations. A release boundary would have to use a current checked continuation while excluding intervening expenditure or context change. Existing work on concurrent object correctness and specification composition explains why such a connection requires its own argument. [I03, I06]

The current version supplies a fixed synthetic adapter with those premises visible in an evidence record. A general adapter must establish them from its own inputs. A more expressive next ledger would record intermediate response expenditure rather than treating all consumption as a terminal event. A future planner comparison could keep the checker fixed while changing candidate generation, including an LLM. Those experiments remain future work.

For the earlier cryptographic motivation, the immediate relevance is architectural: a policy change or key-maintenance proposal can require current evidence and an accepted response contract before consuming reserved capacity. This lab supplies no stronger-than-standard cryptographic primitive, entropy estimate or evidence of a real SSH leak. Its completed contribution is a reproducible finite research instrument for the book's reservation-and-recovery idea.


# Part II. The conditional argument

## 1. The research question this laboratory can answer

The Contingency Atlas proposed reserving the support for one admissible response policy before an irreversible effect creates a protected liability. Its concluding research agenda identified three tractable next steps: a finite policy checker, a precise reservation service, and a release rule that preserves inherited obligations after new evidence arrives. [B2] Contingency Lab develops those steps as small executable models. The useful question is whether their assumptions and conclusions agree closely enough to support a concrete conditional argument.

The central object is a commitment with a future obligation. An ordinary operation spends resources now; one of several permitted incidents may subsequently require a response. A valid policy must use the observations that actually arrive, respect the resources and actions actually available, and meet the obligation at the declared terminal time. Reserving enough for a separately selected plan in every hidden world does not establish that such a policy exists.

The lab separates three kinds of evidence. A policy certificate is a finite witness that can be checked against a model. A ledger trace demonstrates how an operation identity and its reservation change under specified commands. An experiment records what a particular execution of the software found. None can silently replace another. In particular, an accepted certificate does not prove a real sensor truthful, and a balanced ledger does not prove a recovery goal reachable.

This companion gives the semantics, conditional arguments, counterexamples, and interpretation rules that connect those artifacts. Its numerical examples are derived synthetic cases, not measured performance results. Experimental tables belong to the accompanying run record and should retain their exact model identities and execution conditions. The laboratory is a continuation of the book's research program, with a narrower implemented boundary and more inspectable obligations.

## 2. A finite contract with an explicit endpoint

Write a finite model as

$$
M=(S,A,T,K,G,B_0,H).
$$

Here, $S$ is a finite state set; $A(x)$ lists the actions enabled at state $x$; and $T(x,a)$ is a nonempty set of successor and observation pairs $(x',y)$ for every enabled action. The sets $K$ and $G$ contain safe and terminal-goal states. The initial support $B_0$ is nonempty. The integer horizon $H\geq0$ fixes the number of remaining transitions. The required property is

$$
x_t\in K\quad(0\leq t\leq H),\qquad x_H\in G.
$$

A state identifier is a label. Its name, descriptive metadata, or apparent meaning does not automatically impose resource conservation or a timing rule. Those requirements must be represented by enabled actions, transitions, and the safe and goal predicates. A state called `recovered` is insufficient if the model marks it unsafe or permits a later transition that loses the terminal goal.

The JSON schema requires a transition dictionary for every state. That dictionary may contain no enabled action: deadlock is a legitimate modeled possibility. An enabled action, however, must have at least one successor and observation pair. Otherwise a universal claim over its successors could become vacuously true. Observations are nonempty strings; a missing report is represented by a substantive label such as `no_report`, with its compatible successors retained.

The augmented state must contain everything that changes permitted continuations. Examples include remaining resources, the incident combination, elapsed time, completed repairs, and an outstanding approval condition. If two histories with the same encoded state have different future disturbance allowances, the encoding has discarded information needed for the theorem. The finite analysis is exact for its graph; the adequacy of that graph remains a separate modeling claim.

At $H=0$, acceptance requires every initially possible state to be both safe and a goal. No action or future observation remains available to repair a failure of that condition.

## 3. One action for every indistinguishable history

At a decision time, the controller has an available observation and action history $h_t$. A nonanticipative policy chooses $a_t=\pi_t(h_t)$. Two executions with the same available history must receive the same action, even when their hidden states differ. This distinction between decisions made before and after information becomes available also appears in adjustable robust optimization. [F03] The lab implements it directly through supports and observation branches.

For a nonempty support $B$, the common executable actions are

$$
A(B)=\bigcap_{x\in B}A(x).
$$

After choosing $a\in A(B)$, the possible observations are

$$
O(B,a)=\{y:\exists x\in B,\exists x'\text{ with }(x',y)\in T(x,a)\}.
$$

The support following a particular possible observation is

$$
\Phi(B,a,y)=\{x':\exists x\in B\text{ with }(x',y)\in T(x,a)\}.
$$

Each observation in $O(B,a)$ therefore has a nonempty successor support. The union over compatible predecessors is essential. Selecting one convenient predecessor would replace uncertainty with an unsupported state estimate.

A certificate node selects one action first, then supplies a child for every possible observation. The child can select a different action after the report arrives. It cannot branch on a hidden state identifier that no observation revealed. Exact branch coverage also excludes invented reports: adding a branch called `certainly_safe` does not make that report available.

The support is a set of joint states, not independent intervals for each coordinate. It can preserve the fact that exactly one resource pool is empty or that an incident budget has already been consumed. Correlations disappear only if the model deliberately approximates them away. When an approximation adds possible executions, rejection may become conservative; when it removes a real execution, acceptance can become unsound for the intended system.

This is a centralized observation model. If two participants privately see different reports, a single combined support controller needs a justified communication interface. The local program does not establish that interface merely by storing both reports in one process.

## 4. Why the terminal horizon cannot drift

The goal must hold at the fixed terminal horizon, not merely at some earlier point along an execution. These properties coincide only under additional premises, such as an available action that safely preserves the goal through every remaining step. The model does not make goal states absorbing automatically.

Consider a safe state that is a goal now but has only a transition to a non-goal state. It satisfies a horizon-zero obligation. It fails the corresponding horizon-one obligation. Stopping the checker immediately upon reaching that state would prove the wrong property. Conversely, explicitly adding a safe goal-preserving `hold` action can make an early repair useful for a later fixed deadline. That action is a modeled capability, not a convention supplied by the word “goal.”

A physical deadline can be represented by stages of known duration or by clock values in the state. The relationship must be stated. Nine transitions do not mean nine minutes unless the scenario assigns that meaning. Different-duration repairs may be expanded into intermediate states or encoded using an explicit clock; either representation must preserve the observations available during their execution.

Rechecking at time $t$ must retain the original deadline $T$. If each transition represents one minute, the residual horizon is $T-t$, after charging any evidence collection, policy installation, or waiting that has already occurred. Giving every replacement policy a fresh nine-minute window would allow the same liability to be postponed repeatedly.

The terminal condition also limits what success establishes. Finishing one declared restoration by minute nine does not prove an ability to recover from another incident at minute ten. Recurring recovery needs a new invariant or renewal argument, adequate replenishment, and a model of subsequent incident arrivals. The book distinguishes those premises from repeated finite successes. [B2] This lab deliberately preserves the finite claim so that a successful run has an unambiguous endpoint.

## 5. What a certificate binds and what it leaves open

A policy certificate names its schema, model digest, sorted initial support, horizon, and policy tree. The checker reconstructs reachable supports from the model. It does not accept a producer's assertion that a branch is safe or that a hidden state has been excluded. At a nonterminal node it derives the actual observation set and compares it with the supplied branch keys.

The digest identifies canonical model data: changing a transition, a goal flag, or included metadata changes the object to which the witness refers. This is useful for catching accidental substitution and stale artifacts. A digest is not a signature, authorization credential, sensor attestation, or proof that the supplied model represents the current environment. Even an authentic signature would leave those semantic questions open.

Separating a supplied witness from consumer-side checking follows an established pattern exemplified by proof-carrying code. [F07] The lab's witness is an observation-based policy tree for a particular finite contract. It does not inherit a theorem about another proof language, runtime, or safety policy simply because both designs use the word “certificate.”

Three conclusions should remain distinct. The certificate may satisfy the finite checking rules. The rules may correctly imply the finite modeled property. The actual controlled process may refine that model while maintaining the reservations used in the argument. The following soundness argument addresses the second conclusion, conditional on the first; the ledger and release discussion identify some premises needed for the third.

This separation is also practical. A malformed certificate should yield a useful rejection reason or branch. An exhausted checking budget should yield `unresolved`. Neither result should be converted into permission by substituting a favorable solver summary, an old digest, or an unexplained boolean. Approval requires a completed check of the artifact being used.

## 6. Conditional finite-policy soundness

**Proposition.** Suppose the model satisfies the finite schema and the checker faithfully implements the following rules. It accepts a nonempty support only when all its states are safe; at positive remaining horizon it requires a common executable action and exact observation coverage; it recursively checks every derived successor support; and at horizon zero it accepts only a terminal node whose support consists entirely of goal states. Then an accepted certificate defines a nonanticipative policy that satisfies the modeled safety and terminal-goal contract for every permitted execution from $B_0$.

The proposition is about the stated checking rules. Establishing that the Python implementation realizes those rules requires code inspection, meaningful tests, or a further verification argument. A prose induction should not be presented as a machine-checked proof of arbitrary program behavior.

**Argument.** Induct on the remaining horizon $k$. For $k=0$, acceptance requires a terminal node and $B\subseteq K\cap G$. Every possible current state therefore meets both predicates at the required endpoint.

For $k>0$, acceptance supplies one action $a\in A(B)$. It is executable for every current state compatible with the history. Consider any permitted actual successor pair $(x',y)\in T(x,a)$ with $x\in B$. By construction, $y\in O(B,a)$ and $x'\in\Phi(B,a,y)$. Exact coverage provides a checked child for that observation. The induction hypothesis gives safety and terminal-goal satisfaction for every continuation represented by that child. The parent support is safe, so the prefix and the checked suffix together satisfy the property.

The reasoning applies to every permitted pair and every initial state. A policy node is selected by the available history, and its action is common to its whole support. Therefore the construction does not grant access to the hidden state. The quantifier order is

$$
\exists\pi\;\forall x_0\in B_0\;\forall\text{ permitted continuations under }\pi,
$$

not a separately chosen policy for each continuation.

Nonempty transitions matter twice: a selected action cannot avoid obligations by having no outcomes, and each checked observation branch represents a possible event. An observation outside the modeled set has no covered child. Encountering one is evidence that the execution no longer satisfies the theorem's premises; it is not a branch on which the theorem grants arbitrary behavior.

Finally, the proof says nothing about likelihood. Every listed continuation is covered, whether described informally as common or rare. A probabilistic exception would require a different property and an explicit probability model.

## 7. Search failure, infeasibility, and a finite recursion

For the declared finite language, define $W_k(B)$ to mean that a winning policy exists with $k$ transitions remaining. The recursion is

$$
W_0(B)\iff B\ne\varnothing\text{ and }B\subseteq K\cap G,
$$

$$
W_k(B)\iff B\ne\varnothing,\ B\subseteq K,\ \exists a\in A(B):
\forall y\in O(B,a),\ W_{k-1}(\Phi(B,a,y)).
$$

With a sufficient state encoding, finite actions, finite observations, and fixed $H$, exhaustive evaluation decides this recursion. There are finitely many supports and remaining-horizon pairs. A winning choice at each reachable pair can be expanded into a certificate tree; conversely, an accepted tree witnesses the corresponding recursive choices.

The mathematical finiteness does not guarantee that a chosen computation budget is sufficient. A node limit can interrupt the search before all alternatives have been settled. The result is then `unresolved`, even if the unexamined remainder happens to contain no solution. The same distinction applies to a checker that cannot finish traversing a large supplied tree.

`Infeasible` is therefore a bounded-model conclusion reached by complete evaluation, not a synonym for “no policy was found quickly.” It refers to the actions, transitions, observations, and horizon that were actually supplied. Adding an available diagnostic, enlarging a resource budget, or changing a deadline can change the answer because it changes the problem.

Memoization can share repeated subproblems during synthesis without making a history-dependent controller omniscient. The key is that equal supports and remaining horizons must have equal continuation semantics. If a model omits an incident counter or an authority condition, apparent equality of supports may conceal unequal obligations. Faster evaluation cannot repair that missing state information.

## 8. Two small examples that expose information mistakes

The inventory family uses states $x\in\{0,\ldots,8\}$, actions $u\in\{0,3\}$, and disturbances $w\in\{0,1,2\}$, with successor $x+u-w$. Values outside the permitted range enter an unsafe sink. For a one-step terminal goal of inventory four through eight, a selected action must satisfy

$$
6\leq x+u\leq8.
$$

The lower bound accounts for disturbance two; the upper bound accounts for disturbance zero. A fully observed initial state $x=3$ can choose $u=3$, while $x=6$ can choose $u=0$. Yet the hidden support $\{3,6\}$ has no winning common action at that horizon. Action zero fails the goal from three; action three can overflow from six. Collecting the two statewise plans does not produce an executable policy for the hidden support.

The repair family exposes the value and timing of a diagnostic. There are two hidden modes, L and R. A correctly matched repair costs two resource units; a common repair works in either mode and costs four. A diagnostic costs one. If it yields an exact report and a second decision stage remains, a three-unit budget can support diagnostic followed by the matching repair. Its advantage comes from the observation preceding the mode-dependent choice.

If the diagnostic can instead return an inconclusive report compatible with both modes, that branch still needs a common continuation. The prescribed diagnostic-then-common-repair route costs five. A four-unit direct common repair may therefore be preferable, provided the scenario supplies whatever hold behavior is needed to maintain the goal until the terminal horizon.

These are semantic calculations, not measurements of solver speed. They identify what a faithful scenario should distinguish. A diagnostic arriving at the terminal time cannot justify an earlier repair choice. A diagnostic branch with an empty compatible support must be rejected as inconsistent. A state name revealing L or R to the model author does not reveal it to the controller unless the transition observations actually do so.

## 9. Lark separates work, authority, and station time

The Lark case begins with capacity $(8,4)$ in two consumable resource types: compute-work units and approval opportunities. An ordinary effect costs $(3,1)$. Incident A requires $(2,1)$, incident B requires $(3,2)$, and the permitted joint incident requires their additive total $(5,3)$. Reserving that joint response alongside the ordinary cost fits the original capacity exactly. These are stipulated scenario quantities inherited from the book. [B2]

The station schedule is a separate constraint. A occupies one restoration station for three minutes; B occupies it for four. The incident combination is fixed at minute zero, and a complete report identifies none, A, B, or both by the specified report time. If the report arrives at minute one and the required actions and approvals are available then, the common policy can wait for it and, in the joint branch, run A from minute one to four and B from four to eight. The deadline is minute nine.

Five compute-work units do not mean five station minutes. Combining these units into one budget would conceal a scheduling failure. Likewise, three approval opportunities must be usable for the required scopes: one for A and two for B, with issuance and validity compatible with the chosen starts. Counting arbitrary credentials does not establish that premise.

The reserve must remain usable under the very incidents it covers. The example assumes surviving access to the station, compute allocation, approval route, and retained source information. An incident that removes the station changes supply as well as demand and needs a different model.

Moving the complete report to minute three leaves only six minutes before the deadline; the declared seven-minute serial response cannot fit. A report at minute two permits completion at nine but leaves no slack. These statements assume repairs cannot start before the report under the declared action interface. A different interface permitting a safe preparatory action would require its own analysis.

The implemented builder uses a fixed horizon of macro decisions and a separate physical clock. Its terminal predicate requires completed repairs with that clock no later than the deadline. A zero-duration `hold` preserves the state through unused macro decisions. This checks completion by the physical deadline; safety inside repair macros and persistence through any remaining physical time require the declared refinement and survival premises. It does not inspect every intervening minute.

## 10. A partial alarm can preserve the full joint liability

Suppose the initial incident support is $\{\varnothing,A,B,AB\}$ and an alarm says only “A detected.” If the observation relation permits that alarm in both A and AB, the posterior support is $\{A,AB\}$. It does not become $\{A\}$ merely because A is the only incident named in the message.

Before either repair has been performed, the surviving AB branch still requires $(5,3)$. Under the declared response interface, retaining the initial joint reservation is necessary. An unconditional refund of B's $(3,2)$ would leave only $(2,1)$ and destroy feasibility in a still-permitted world. A probability estimate that makes AB unlikely would not change this universal-support conclusion while AB remains possible.

A complete, reliable A-only report has different semantics. If it excludes B and the model permits no new incident during the remaining window, a checked A continuation can use $(2,1)$. Starting from the unchanged response backing $(5,3)$, it can support release of $(3,2)$, subject to the timing and resource premises developed below. The release follows from a smaller feasible continuation, not from the English wording of an alarm.

There is another legitimate reduction after actual work. If A has already been repaired and $(2,1)$ has been consumed, a partial A alarm can leave a residual support in which either nothing remains or B remains. Backing $(3,2)$ can then be appropriate. This is not the earlier erroneous refund: the ledger has recorded expenditure on A, and the residual model records A's completion. The initial joint liability has been partly discharged.

That last example specifies required accounting for a possible extension. The current ledger records recovery expenditure at terminal settlement. Its reserve-reduction operation does not record partial repair consumption, so it cannot implement this example merely by reducing a number.

A negative report also requires a specified meaning. “No A” can exclude AB only if the observation model makes false negatives impossible for that report in the relevant time window. If sensing can miss A, the old states remain compatible. If no state is compatible with a reported observation, the correct result is model inconsistency. Empty support cannot be used as evidence that every liability disappeared.

## 11. Evidence acquisition is itself a state transition

An evidence update changes more than a label on the uncertainty set. Let the current augmented state include time, unspent resources, inherited obligations, and the available observation history. Acquiring a report may consume resources, advance time, disclose information, or remove an action that had to start earlier. The new continuation must begin after those effects have occurred.

Consider a joint response that needs all five remaining compute-work units. A diagnostic that consumes one of those units leaves four. If its inconclusive branch still permits AB and requires five units, executing that diagnostic from the original reservation destroys the guarantee. The controller needed a policy that funded the diagnostic and every possible ensuing response before choosing it. Calling the consumed unit an “information cost” does not make it available for restoration afterward.

Even a free, perfectly informative report can arrive too late. In Lark, learning AB at minute three does not fit seven minutes of serial work before minute nine. Shrinking uncertainty cannot restore elapsed time. A recheck with a fresh nine-minute horizon would conceal this failure by silently changing the inherited deadline.

For a fixed policy, fixed resources, and unchanged continuation semantics, restriction from a nonempty support $B$ to a nonempty subset $B'$ preserves feasibility: every execution from $B'$ was already covered. [B2] That elementary restriction argument does not establish that the same policy works after resources are removed. It also does not apply automatically to a model revision that adds previously omitted incidents or changes which actions are enabled.

The useful evidence record therefore identifies both the report and its consequence: which executions remain compatible, which resources were consumed, what time has elapsed, which obligations remain, and which policy can now discharge them. A release interface should consume that post-evidence statement. Treating evidence as a free deletion from a list of scenarios is justified only when its acquisition truly has no other relevant effect.

The packaged Lark release comparison uses evidence with zero resource cost while retaining its elapsed time. A costly acquisition would need an explicit expenditure transition, previously accounted common-prefix cost, or a separately funded modeled operation. Releasing held resources is not a substitute for recording their consumption.

## 12. A continuation-preserving release theorem shape

The following conditional proposition identifies the bridge a release implementation must preserve. It is a target composition rule for the lab's components, rather than a claim that a standalone ledger verifies every premise.

**Proposition.** Consider a safe execution prefix of a protected operation with original terminal deadline $T$. At a release boundary after evidence acquisition, let $r$ be its currently held response vector, after all acquisition expenditure has been accounted for. Choose $r'\leq r$ componentwise. Suppose:

1. A validated residual model has nonempty initial support covering every current state compatible with the available history. Every permitted future execution maps into that model, preserving safety and goal meanings and the same observable decision opportunities.
2. The residual horizon and its physical-time interpretation retain the original deadline $T$, and the goal includes every undischarged inherited obligation. Its initial resources and actions reflect the actual post-evidence state and the proposed backing $r'$.
3. A completed certificate check accepts a continuation policy for that residual model. Its actions are authorized, executable, and available before their required starts.
4. The release atomically replaces this operation's held backing $r$ by $r'$ in the resource-owner specification, bound to the checked context. No intervening expenditure, expiry, model change, or conflicting release invalidates that context.
5. Future use of released resources respects the retained allocation and every other dependency assumed by the continuation, including station availability, information access, and the modeled authority interface.

Then releasing $\Delta=r-r'$ preserves the declared finite recovery guarantee for the operation, conditional on those correspondence and enforcement premises.

**Argument.** Take any permitted future execution after release. Premise one gives a covered initial state and modeled continuation. Premises two and three allow application of the finite-policy soundness argument at the correct residual horizon. It supplies safety through the remaining window and the inherited goal at $T$. Premises four and five ensure that the resources and interfaces on which this argument relies remain available when the policy uses them. The safe prefix and safe continuation therefore satisfy the original bounded obligation.

The accounting part is simpler but weaker. Replacing $r$ by a nonnegative $r'\leq r$ cannot increase total held resources. It preserves the capacity invariant even if the continuation theorem is false. Consequently, a successful balance check alone cannot justify release.

The rule does not require the new witness to be a literal subtree of the old one. A different policy can be installed if the full residual check and state correspondence hold. It does require a policy for all surviving executions, not a different inaccessible policy for each hidden world. The distinction remains essential after learning.

## 13. The ledger proves an accounting statement

The resource-owner specification maintains a fixed capacity vector $C$, cumulative spent vector $S$, and held vectors $H_i$ for outstanding operations. Its central conservation condition is

$$
S+\sum_i H_i\leq C
$$

componentwise, with all quantities nonnegative integers. The two coordinates represent consumable compute work and approval opportunities. They do not represent station occupancy or the semantic suitability of a credential; those dependencies belong to the model and its interface assumptions.

Preparing an operation with ordinary cost $o$ and response reserve $r$ holds $o+r$ if enough capacity remains. Committing the protected effect transfers $o$ from held to spent, leaving $r$ held for the committed liability. This transfer does not create new capacity. Settling a completed response with declared use $u\leq r$ transfers $u$ to spent and frees only $r-u$.

Settlement is an explicit trusted boundary: the ledger can check the declared use against the reservation, but it cannot infer from an integer vector that a physical recovery goal was reached. The same distinction applies to its reserve-reduction operation. A trusted continuation-validation input can authorize an accounting update; the boolean or digest supplied at that interface is not itself a proof of the policy theorem.

The ledger implements sequential atomic transitions. This supplies a concrete specification against which a future concurrent implementation could be compared. Linearizability concerns whether concurrent operations can be understood as taking effect at points consistent with a legal sequential history; it is a further correctness question, not a property obtained merely by writing a sequential model. [I03]

No actual database, network participant, or external actuator is committed by the local ledger. Its ordinary-effect counter models one effect under one identity. Connecting that transition to an external irreversible event requires an appropriate effect interface and a refinement argument. Correct accounting and correct policy checking become jointly useful only when their resource quantities and operation identities refer to the same protected activity.

## 14. Identity, uncertain outcomes, and modeled restart

An operation identity binds the effect, policy context, ordinary cost, and reserve used for that request. Retrying the same identity must return or preserve its existing outcome, rather than creating another ordinary effect. Reusing the identity with a conflicting payload must be rejected. Distinct identities can still describe semantically similar requests; preventing that duplication is an additional application rule if the intended guarantee requires it.

A timeout reports an observer's uncertainty or lack of response. It does not establish noncommitment. The held resources must remain while a delayed commitment is still permitted, and a committed response reserve must survive retries and timeouts. Otherwise a requester could reuse the backing while the original liability remained live.

Cancellation needs a terminal noncommitment decision. A canceled identity must be unable to commit later, including on delayed delivery of an earlier request. Releasing a prepared allocation is then justified by the exclusion of that effect, not simply by the absence of a current acknowledgment. A committed effect requires settlement or a separately justified continuation change; it cannot be made nonexistent by renaming its state.

Freshness rules apply at commitment. Advancing the generation, model revision, or clock can invalidate a stale prepared request. They do not retroactively prove that every already committed response survives arbitrary withdrawal of its authority or resources. If revocation is a permitted incident, its consequences must appear in the continuation model or in an explicit surviving authorization interface.

The ledger's `valid_until` is an inclusive deadline for a new ordinary commitment. It is distinct from the response's recovery deadline. The model and its binding must retain the latter; accepting a timely ordinary commitment does not by itself establish enough remaining recovery time.

A snapshot and restore exercise is a modeled restart. Preserving balances and operation records across that transition can be tested. It does not implement durable storage, authenticate a snapshot, or establish resistance to rollback. An older snapshot can satisfy local balance invariants while forgetting a later effect; excluding that history requires a trusted restart premise or an actual persistence protocol.

These distinctions are instances of a broader composition problem: each component relies on environmental behavior supplied partly by the others. Established work on composing specifications explains why compatible assumptions require a real argument. [I06] The lab makes that argument's proposed boundary visible instead of hiding it inside a generic claim of reliability.

## 15. Comparisons and negative results worth preserving

A useful experiment changes one declared feature and retains a clear comparison. Full versus hidden observation tests the cost of unavailable state distinctions. Exact versus inconclusive diagnostics tests branch coverage. Earlier versus later report arrival tests timing under the same incident content. Complete A-only versus partial A-detected evidence tests whether a release rule preserves joint liability. Fixed reservation versus checked continuation release tests resources freed while retaining the same inherited obligation.

The recorded outcomes should include accepted, infeasible, and unresolved cases separately. A policy that completes checking after its decision deadline is not an operationally usable replacement, even if its tree is mathematically valid. Report construction time, solving work, checking work, and any installation assumptions separately before making an end-to-end latency claim. The current deterministic search does not constitute an experiment with LLM candidate generation.

Several negative results prevent misleading interpretations. First, learning which resources are needed does not create them. If AB needs five work units and only four remain, a correct label or new digest cannot repair the deficit. Additional time helps only when the model includes replenishment, a different timed response, or another justified source of capacity.

Second, separate coordinate minima may not form a feasible reservation. If the only two policies require $(2,4)$ and $(4,2)$, neither their coordinatewise minimum $(2,2)$ nor their midpoint $(3,3)$ supports either policy. A resource frontier must preserve a witness for each joint point. Random selection between these two infeasible choices does not make the midpoint usable under a universal guarantee.

Third, identical actions before a report arrives do not prove the report has no reserve value. Later branch-specific continuations can justify a smaller initial backing. A sufficient no-improvement argument would show that every report-dependent feasible policy has a report-independent feasible replacement using no greater initial reserve under the same dynamics, timing, and goal. [B2]

Finally, bounded trace exploration can fail to find an invariant violation without proving that none exists at greater depth or under an expanded command alphabet. Its report should identify the actual depth, explored count, deduplication rule, commands, and invariants. A counterexample is informative; its absence is informative only within those stated bounds.

## 16. Limits and the next defensible claim

The laboratory represents finite synthetic uncertainty as an explicit transition graph. Its universal guarantee is conditional on that graph containing every relevant execution and assigning the right safety and goal predicates. It does not estimate how often an omitted event occurs, learn a physical sensor model, or establish that a deployment belongs to the modeled class. A future statistical model-construction method would need its own coverage event and a compatible argument for adaptive policy selection.

The reservation specification is sequential and in memory. Its snapshots model selected restart behavior; its generations model selected freshness checks. It does not provide distributed consensus, production cryptography, real authority issuance, or an atomic connection to a physical effect. Quantum observations and hypothetical future oracles from the book are outside the implemented scenario families. They cannot be invoked to explain a result produced by the classical finite solver.

Even inside the finite boundary, source inspection and tests support different claims from a mechanically verified implementation proof. The conditional induction above identifies what the checker must do. Focused tests should challenge the quantifier order, fixed endpoint, malformed observation coverage, stale certificate binding, and resource-preserving identity transitions. Repeating the implementation's own calculation without an independent expected result offers weaker evidence than a small counterexample whose correct answer follows directly from the semantics.

The next stronger result would connect the accepted policy, current ledger allocation, and executable response through an explicit relation. It should explain how each allowed implementation event preserves a corresponding abstract state or support, when a report may narrow that support, and why released resources cannot invalidate the retained continuation. A prototype demonstrating only the individual components would remain valuable, but the composition claim would still be open.

A defensible report can therefore make several narrow statements: a particular finite certificate was accepted; a complete finite search found no policy in its declared language; a bounded ledger exploration checked specified invariants without finding a counterexample; or a validated post-evidence continuation required less backing under unchanged inherited obligations. Actual run records must determine which statements hold for each instance. The research advance lies in making those claims concrete enough to reproduce, challenge, and strengthen without changing what the protected commitment promises.


# Part III. Run and inspect the laboratory

## Getting started

**Executable models and counterexamples for Contingency Escrow.** Research companion to *NAZA II: The Contingency Atlas — Preserving the Power to Recover*, theory edition 9 December 2026.

Version 0.1.0 implements a finite observation-based policy solver, a separately implemented policy-certificate checker, a sequential reservation ledger, and reproducible synthetic experiments. Its core uses Python 3.11 or later and the standard library only. The program reads local JSON and writes local results; model action labels are never executed against a host or service.

## Run the complete experiment

Unpack the source archive and open its `contingency-lab` directory. No package installation is needed to run from this directory:

```sh
python -m contingency_lab run --out outputs
python -m unittest discover -s tests -v
```

The completed reference run gives 343 policy-grid verdicts, rejects four deliberately invalid local certificate fixtures, and completes the ledger exploration to depth five. That exploration has 21 commands, 1,305 distinct states and 11,760 attempted transitions. It finds no invariant violation within that declared command model and depth. Its JSON report records the complete alphabet and all bounds.

## Inspect a policy independently

```sh
python -m contingency_lab example lark examples/lark.json
python -m contingency_lab solve examples/lark.json --out examples/solution.json --certificate examples/policy.json
python -m contingency_lab check examples/lark.json examples/policy.json
```

`check` does not invoke the solver. The certificate binds the exact model, sorted initial support and fixed horizon, then supplies one action followed by every possible observation branch. The checker derives successor supports directly from the model.

Exit codes are 0 for accepted/completed, 1 for infeasible/rejected/counterexample, 2 for invalid input, and 3 for unresolved computation. Invalid argument syntax also returns 2 through the command parser. Exhausting a budget does not establish infeasibility. An optional `--certificate` path is written only after an accepted solve; callers must inspect the result status and avoid treating an older file at that path as a fresh result.

## What the experiments establish

| Comparison | Result in the declared synthetic model |
|---|---|
| One-stage known repair mode | Minimum work budget 2 |
| One-stage hidden repair mode | Minimum work budget 4 |
| Reliable diagnostic, two stages | Minimum work budget 3 |
| Possibly inconclusive diagnostic, two stages | Minimum work budget 4 |
| Joint A/B incidents, report at minute 1 or 2 | Minimum response reserve `(5, 3)` |
| Joint A/B incidents, report at minute 3 | No feasible reserve in the enumerated grid; seven serial repair minutes cannot fit before minute 9 |
| Mutually exclusive A/B incidents | Minimum response reserve `(3, 2)` |
| Complete A-only report before any response spending | Checked continuation can retain `(2, 1)` and release `(3, 2)` |
| Partial A-detected report, with AB still possible | The same attempted release is infeasible |

The two Lark coordinates are compute-work units and scoped approval opportunities. They are not station minutes. Lark uses a separate physical clock and macro repair actions; safe macro interiors and persistence through the remaining physical window are explicit external premises. A zero-time `hold` pads the fixed macro-decision horizon.

## Files to read

- `docs/research_companion.md`: equations, conditional arguments and counterexamples.
- `docs/model_semantics.md`: exact finite-model and certificate contract, budgets and API.
- `docs/ledger_semantics.md`: reservations, identity, release, settlement and modeled restart.
- `docs/naza_integration.md`: the proposed boundary with the existing NAZA project.
- `docs/review_findings.md`: internal review scope and remaining refinement obligations.
- `outputs/policy_results.json`: grid results and deliberately invalid certificate verdicts.
- `outputs/ledger_results.json`: worked commitment/release timeline and rejected command cases.
- `outputs/ledger_exploration.json`: bounded exploration alphabet, counts and invariants.
- `outputs/models`, `outputs/certificates`, `outputs/solutions`: inspectable model/witness artifacts.

## Implemented boundary

This is a finite synthetic research model. The solver establishes feasibility only for the transitions and observations supplied. The ledger owns balances in a sequential in-memory specification. `reduce_reserve` records a trusted external continuation assertion; it does not itself prove report truth or model correspondence. `settle` requires an explicit terminal-discharge premise. Intermediate recovery spending is not represented by `reduce_reserve` and would need an additional expenditure transition.

The integrated A-only fixture checks its residual policy before releasing resources and writes its assumptions to an evidence record. It assumes a truthful complete report, no new incident, no unrecorded consumption, surviving dependencies, and the original physical deadline. The partial A alarm retains AB and never invokes release. These examples do not establish a general implementation-to-model refinement theorem.

Snapshots are JSON representations of state. They do not implement durable storage or authentication. Retained sequence, generation, model-revision and clock floors can reject a stale snapshot only under the stated external retention premise. The code has no concurrent or distributed resource owner and no external effect actuator.

No new cryptographic primitive, physical entropy source, quantum prediction, SSH transport, key rotation service, or production authorization system is provided. The proposed use of an LLM is candidate-plan generation behind the same completed checker; no LLM comparison was run in this version.

## Rebuild the report

The computational core has no third-party dependencies. Document rendering is separate and uses Matplotlib, NumPy, Pillow, ReportLab and PyMuPDF. The reference build uses Noto Serif/Sans fonts when installed and falls back to local fonts documented by the renderer.

```sh
python scripts/build_report.py
```

The script uses the existing experiment outputs. Rerun the experiment first after changing any model or algorithm. It produces the editable combined Markdown, the PDF and figures in `deliverables`. `scripts/verify_report.py` renders pages for visual review and records structural checks. Rebuilding PDFs on another system can change byte hashes because rendering-library and font versions affect the file.

## Attribution and provenance

The companion distinguishes new proposed composition rules from established robust optimization, proof-carrying code, linearizability and specification-composition foundations. References and exact source URLs are in `docs/references.json`. The implementation and manuscript were generated and internally reviewed during this conversation. That process is not independent external peer review or a mechanically verified proof.


# Part IV. Exact implementation contracts



## Finite game and policy-certificate semantics

This module is a local research implementation of the book's finite support-policy problem. It searches a declared finite model and checks a supplied response tree. It does not observe an archive, execute the model's action labels, reserve physical resources, or establish that the model covers a deployment. Action and observation strings are data; no expression evaluation or external execution is provided.

The implementation is Python 3.11+ standard library only. Its public functions are in `contingency_lab/game.py`; semantic tests are in `tests/test_game.py`.

### Model contract

The top-level dictionary has exactly these required fields, with optional `metadata`:

| Field | Meaning |
|---|---|
| `schema` | Exactly `naza.finite.v1`. |
| `name` | A nonempty bounded string identifying the example. |
| `states` | State IDs mapped to boolean `safe` and `goal` fields, with optional state `metadata`. |
| `initial` | A nonempty list of distinct, existing state IDs. |
| `horizon` | A nonnegative integer number of remaining decisions. Booleans are not integers for this field. |
| `transitions` | Exactly one action dictionary for every state. Each enabled action maps to a nonempty list of successor/observation pairs. |

Each transition pair has exactly `next` and `observation`. Its successor exists in `states`, and its observation is a nonempty string. A missing message is represented explicitly, for example by `no_report`. An empty action dictionary is valid: it means no action is enabled in that state. An empty outcome list is invalid and cannot create vacuous success.

The pair relation is the complete represented uncertainty. For example, one action can permit both `{"next": "l", "observation": "unknown"}` and `{"next": "r", "observation": "unknown"}`. The controller receives the same report in both worlds and must retain both successor possibilities. If a real successor or observation was omitted from this relation, the checker cannot discover that omission from the JSON alone.

Metadata is bounded JSON data included in the digest. It is not interpreted as a formula, resource cost, clock bound, authority rule, or additional transition. These restrictions must be represented in states and transitions when they are part of the property being checked. State IDs can encode resource balances, incident monitors, authority generations, remaining time, and persistent uncertainty. Such augmentation is the model author's responsibility.

### Timing and quantifiers

At each stage, the controller knows a nonempty support `B`: the states compatible with its available history. It selects one action enabled in **every** state in `B`. The environment then selects a permitted successor/observation pair. After receiving observation `y`, the controller's next support is the union of every compatible successor from every state in `B` under the selected action.

The same action is chosen before that observation. Different observations can justify different later actions. A policy cannot branch on hidden state or on a report that has not arrived.

The accepted property is:

> There exists one observation-adapted policy such that, for every initial state in the supplied support and every permitted execution under that policy, all states from time zero through the fixed horizon are safe and every state at the terminal horizon satisfies `goal`.

This is a fixed-terminal-time property. A goal visited earlier does not discharge it automatically. Goal states are not implicitly absorbing; a model needing continued safe residence supplies appropriate hold transitions. At horizon zero, acceptance requires every initial state to be both safe and a goal, and the policy is exactly `{"terminal": true}`. A state can be marked both unsafe and goal; the safety check still rejects its reachability.

The decision horizon is not automatically a wall-clock deadline. A model with three actions does not prove three-minute recovery. Durations, delay branches, and deadline monitors must be encoded in the finite states/transitions if the example's terminal claim refers to physical time.

### Public API and results

`validate_model(model) -> None` validates the schema, references, JSON compatibility, and input bounds. It raises `ValueError` on an invalid or unsupported model.

`model_digest(model) -> str` first validates the model, then returns the hexadecimal SHA-256 digest of:

```python
json.dumps(model, sort_keys=True, separators=(",", ":"),
           ensure_ascii=True, allow_nan=False).encode("ascii")
```

Dictionary insertion order does not affect this encoding. List order remains part of the digest, including the model's original initial-list order and transition-list order. Top-level and state metadata also participate. The digest is an integrity identifier, not a signature, current-state observation, or assurance about physical truth.

`solve(model, *, max_nodes=100000) -> dict` returns one of:

- `accepted`: includes `certificate` and `stats`.
- `infeasible`: includes `stats` and an explanation. The complete bounded search established no policy for the supplied finite model and fixed horizon.
- `unresolved`: includes `stats` and an explanation naming an exhausted node, work, or witness-output budget. This is not an infeasibility result. It can occur after a policy has been found if its required public tree exceeds the output budget.

`check_certificate(model, certificate, *, max_nodes=100000) -> dict` returns:

- `accepted`, with a reason and statistics, after checking the entire supplied tree.
- `rejected`, with a reason, statistics, an observation/action path, the independently derived support at that point, and the remaining horizon. Additional fields identify missing or invented observations, an unsafe/non-goal state, or a state where the action is disabled when relevant.
- `unresolved`, with a reason and statistics, if validation cannot finish within its computation budget.

Invalid model or `max_nodes` inputs raise `ValueError` for both search and checking. A malformed certificate is a rejected witness, rather than an exception or an unsuccessful solver run. A computationally expensive malformed witness can be unresolved before its eventual defect is reached. Zero is a valid node budget and permits an unresolved result without traversing a policy.

All callers must keep the model unchanged during each call. This module supplies no concurrent snapshot or transaction semantics for caller-owned mutable dictionaries.

### Exact certificate shape

The certificate has exactly these fields:

```json
{
  "schema": "naza.policy.v1",
  "model_digest": "the complete model digest",
  "initial": ["sorted", "state IDs"],
  "horizon": 2,
  "policy": {
    "action": "diagnose",
    "branches": {
      "a possible report": {
        "action": "repair",
        "branches": {
          "done": {"terminal": true}
        }
      }
    }
  }
}
```

The illustration is a shape example, not a certificate for an unspecified model. The initial list is the exact sorted model support. A nonterminal node contains only `action` and `branches`; a terminal node contains only boolean `terminal: true`. Branch keys cover **exactly** the observations derived from the model at that node. Omitting an unfavorable branch and inventing a distinguishing report are both rejected.

No supported-state annotation is accepted from the witness. The checker derives supports itself. Unknown node fields are rejected, so a purported `support`, `proof_passed`, or hidden-state selector cannot change what it checks. Cyclic Python policy objects are rejected. Acyclic shared subobjects can be visited more than once, as they would be expanded by ordinary JSON serialization; each occurrence consumes checking budget.

### Solver and checker separation

The solver memoizes decisions by `(remaining_horizon, sorted_support)`. It inspects all supported states for safety. At zero horizon it checks all goals. Otherwise, it intersects enabled action names, considers common actions in sorted order, and constructs successor supports grouped by observation. An action wins only when every possible observation has a winning continuation. Failure of one branch rejects that action; the solver may then try another common action.

An `infeasible` result requires completion of that search, including all applicable common actions. The policy is selected deterministically. The algorithm does not optimize resource consumption or compare expected utilities: these quantities matter only through the supplied model and goal unless a future objective is explicitly added.

The checker is a separate tree traversal. It does not call `solve`, reuse the search recurrence, consult solver memo tables, or call a shared successor-grouping helper. It independently verifies common action enablement and independently builds the observation-to-successor union from the transition pairs. Only schema/digest validation and generic budget primitives are shared.

The conditional soundness argument is induction on remaining horizon. At zero, terminal checks establish safety and the goal for the complete derived support. At a nonterminal node, the selected action is enabled throughout that support, every permitted report is represented, and every compatible actual successor lies in the corresponding derived child support. The induction applies to each child. This establishes the finite-model property; transferring it to a system additionally requires sound model coverage, observation integrity, execution of the policy, and appropriate effect/resource enforcement.

### Explicit limits

Validation has its own bounded input envelope, separate from search/check counters:

| Quantity | Maximum |
|---|---:|
| States | 20,000 |
| Enabled actions per state | 256 |
| Total successor/observation pairs | 250,000 |
| Horizon | 128 |
| Model name, state ID, action ID, observation ID length | 1,024 characters |
| JSON nesting depth, root at depth zero | 64 |
| JSON traversal items | 1,500,000 |
| Canonical model encoding | 64 MiB |
| Magnitude of a JSON integer | 4,096 bits |
| Requested `max_nodes` | 1,000,000 |

Only exact built-in dictionaries, lists, and JSON scalar types are accepted as model data. NaN, infinity, nonstring object keys, non-JSON values, cycles, and excessive input size/depth are invalid. Repeated acyclic container references are counted repeatedly, matching JSON expansion. Metadata cannot bypass these bounds.

The default `max_nodes=100000` permits at most 100,000 distinct game-node expansions during search. A separately enforced use of the same bound limits the **expanded certificate tree** to 100,000 node occurrences. The checker limits its own tree visits to `max_nodes`; it does not deduplicate repeated witness branches and silently undercount their work.

Both operations also enforce `max_work_units = 128 * max_nodes`. Work counters charge state inspections, action/transition processing, and related support/policy operations. Search charges cache accesses and conservatively charges certificate materialization. These are deterministic algorithmic accounting units, not wall-clock seconds or a promise about process memory supplied by the operating system. Bounded model validation and canonical encoding occur before these counters.

Search first measures the cached policy graph's fully expanded tree size, counting repeated branches repeatedly and saturating counts above the limits. It then checks the remaining work budget before materializing the tree. A binary observation tree can therefore produce `unresolved` without allocating millions of nodes, even if its memoized winning graph contains only a few states.

Accepted solver certificates have bounded tree size and are charged conservatively for at least the independent checker's policy work. Consequently, with an unchanged model, a solver-accepted witness fits the checker's same or larger node/work budget. Search can require more budget than checking because it also explores losing actions, performs memo bookkeeping, and constructs the witness. This is a budget-accounting property of these implementations, not a claim that search is complete under a small budget.

Statistics expose `nodes`, `max_nodes`, `work_units`, `max_work_units`, model state/pair counts, horizon, and `budget_exhausted`. Solver statistics also include cache hits, action evaluations, processed transition pairs, expanded certificate nodes, and whether a winning policy was found before a possible output-budget refusal. The checker reports its own processed transition-pair count.

### Verification scope

The test suite includes the book's nine-inventory-state example across five horizons, the hidden initial support `{3,6}`, exact versus ambiguous diagnostics, fixed-time goals that cease to hold, unsafe intermediate/terminal states, duplicate transition pairs, malformed headers and nodes, invented/missing observations, and explicit false-clairvoyance witnesses.

An independent oracle enumerates complete action sequences and concrete traces for 81 small constant-observation transition tables at four horizons: 324 finite cases. Under constant observations, those sequences enumerate the available deterministic policies. This oracle does not use the solver recurrence or certificate helpers to decide feasibility.

Budget tests distinguish zero/insufficient search from infeasibility, exhaust work within a single large support, and prevent exponential certificate serialization. A checker test disables the public solver and verifies a hand-authored policy. These tests are finite execution evidence and regression checks; they are not a mechanized general proof or an operational certification.

Run the owned tests from the project directory with:

```sh
python -m unittest discover -s tests -p 'test_game.py' -v
```


## Sequential ledger semantics

### Scope and assumptions

This module is a deterministic, in-memory specification of **one sequential resource owner**. Each public mutation is one complete atomic model transition. It performs no network request, invokes no external effect, and implements no production storage, cryptography, consensus, distributed locking, or authentication.

The two integer coordinates are consumable compute-work units and approval opportunities. They are not interchangeable. Their physical availability, approval scopes, policy feasibility, observation integrity, and recovery deadlines belong to the enclosing model and checker. An opaque effect identifier, policy identifier, evidence identifier, or digest does not establish any of those premises.

The owner retains every operation record and terminal cancellation tombstone. A modeled restart uses an intact, complete, externally accepted checkpoint and replaces the previous owner. Running two restored copies as independently spendable owners is outside this specification. A snapshot is not a transferable allocation of new rights.

The specification has three explicit external inputs:

1. At preparation, the enclosing wrapper is responsible for the admitted effect and response policy's semantics. The ledger binds their identifiers and reserves the supplied quantities; it does not invoke the policy checker.
2. Settlement requires a literal true discharge premise and an authoritative amount of recovery resources used. The ledger checks that the amount fits its retained backing; it does not prove that a physical repair finished.
3. Reserve reduction requires a literal true externally validated continuation premise, named evidence and policy/model identities, and exact current owner context. The ledger verifies accounting and context, not the mathematical witness or the observation that allegedly excludes a branch.

These premises remain visible in the API and checkpoint. They are assumptions supplied by a trusted enclosing component, not capabilities that a Boolean creates.

### State and invariant

For fixed capacity C, spent amount S, outstanding held amount H, and free amount F, every accepted transition preserves, componentwise:

    S + H + F = C, with S, H, F nonnegative.

Capacity never replenishes in this version. Spent resources never decrease. A record contributes to held resources according to its state:

| State | Ordinary effect count | Held resources |
|---|---:|---|
| prepared | 0 | ordinary cost plus response reserve |
| committed | 1 | current response reserve |
| settled | 1 | zero |
| canceled | 0 | zero |

The spent total must equal ordinary costs for all committed or settled identities, plus recorded recovery usage for settled identities. The implementation separately stores the total and reconstructs it from retained records during invariant checking. Thus a mismatched total, duplicated effect count, or unbacked settlement is rejected during checkpoint restoration.

Every operation identity has at most one ordinary effect. A canceled identity permanently excludes future preparation and commitment within the retained owner history. Existing committed or settled results remain readable after clock, generation, or model changes: reading an old outcome is not a new effect.

The transition counter called sequence increases once for every actual state change. Idempotent lookups and timeouts do not increase it. This counter supports an optional retained restoration floor; it is not a signature, authenticated log position, or consensus certificate.

### Public API

All operation results are detached JSON-compatible dictionaries. Resources exposed as properties are immutable two-integer tuples. Commands reject invalid inputs or inapplicable transitions with LedgerError, without changing state. Integer fields reject booleans and floating-point values; resource vectors must have exactly two nonnegative coordinates.

#### Construction and inspection

~~~python
Ledger(
    capacity=(8, 4),
    generation=17,
    model_digest="fixture",
    *,
    model_revision=0,
    clock=0,
)
~~~

Read-only properties: capacity, spent, held, free, generation, model_digest, model_revision, clock, sequence, and total_effects.

The methods summary(), get_operation(operation_id), snapshot(), and assert_invariants() provide structured inspection. get_operation returns the immutable original payload, current lifecycle state, times, effect count, continuation reductions, current held resources, current response reserve, and active policy identity. It reports the authoritative **model state**, not the knowledge available to a real remote requester.

#### Preparation and commitment

~~~python
prepare(
    operation_id,
    *,
    effect_id,
    policy_id,
    ordinary_cost,
    response_reserve,
    expected_generation,
    expected_model_digest,
    valid_until,
    expected_model_revision=None,
)
commit(operation_id)
~~~

Preparation binds the complete immutable payload and holds ordinary cost plus response reserve. The current generation, model digest, model revision, clock, and free inventory must permit admission. The validity deadline is **inclusive**: a new ordinary commitment is permitted when clock is at most valid_until.

This deadline concerns the ordinary commitment only. It is not the response policy's recovery deadline. The enclosing checker must model the remaining response time, including observation and reconciliation delays.

The default expected_model_revision binds the owner's current revision. A caller replaying an earlier preparation after a model change must retain that original explicit revision. Prefer retry(operation_id) to reconstructing a historical payload.

An identical preparation for an existing prepared, committed, or settled identity returns its existing record and allocates nothing more. A conflicting payload is rejected. A canceled identity cannot be prepared again, even when its original request was never received before cancellation.

Commitment revalidates the bound generation, digest, revision, and deadline. It moves the ordinary cost from held resources into spent resources and leaves the response liability held. Repeated commitment of an already committed or settled identity returns the existing result without a new effect or charge. This historical lookup does not require the old generation or deadline still to authorize fresh work.

#### Timeout, cancellation, and retry

~~~python
timeout(operation_id)
cancel(operation_id)
retry(operation_id)
~~~

A timeout performs **no state change and no refund**. It models the accounting consequence of a late or missing reply, not a failure detector or proof that nothing happened. Unknown identities raise LedgerError rather than manufacturing a favorable outcome.

Cancellation is terminal and may precede the first preparation. For a prepared operation it releases the complete provisional hold and installs a tombstone. For a never-seen identity it installs an unbound tombstone that rejects a later delayed preparation. Repeated cancellation is idempotent.

A committed or settled operation cannot be canceled. A current absence query is not represented as terminal cancellation: cancel explicitly models the stronger owner decision that excludes subsequent commitment under the identity.

Retry uses the same identity. A prepared operation attempts current commitment; a committed or settled operation returns its existing result; a canceled operation returns its terminal cancellation record. Retrying cannot create a second ordinary effect. No operation permits renaming an unresolved request to recover its old allowance.

#### Terminal recovery settlement

~~~python
settle(
    operation_id,
    used_resources,
    *,
    obligation_discharged,
)
~~~

Only an unsettled committed obligation can be settled. The caller must pass literal True for obligation_discharged, asserting that the declared obligation is terminally discharged. The used vector must fit the current response reserve.

Settlement adds used resources to spent resources and releases the unused remainder. Repeating an identical settlement is idempotent. A conflicting used amount is rejected.

For the Lark values, preparation holds (8,4). Ordinary commitment changes this to spent (3,1), held (5,3), free (0,0). Settling an A-only response with usage (2,1) gives spent (5,2), held (0,0), free (3,2). A joint response using (5,3) leaves spent (8,4) and no free capacity.

**No partial response expenditure transition exists in this version.** Recovery usage is recorded at terminal settlement. While response work is in progress, its entire potential charge remains held. This is conservative accounting only while that hold remains intact.

A reduction must not reinterpret already consumed but unrecorded response work as free capacity. The current release demonstration uses a free complete observation and reduces the reserve before response spending. A costly diagnostic or partial repair needs an explicitly accounted funded operation, suitable prepaid common-prefix cost semantics, or a future expenditure transition before release. Its elapsed time and cost must also remain in the residual policy model. reduce_reserve is never a substitute for that expenditure accounting.

#### Continuation-preserving reduction

~~~python
reduce_reserve(
    operation_id,
    new_reserve,
    *,
    continuation_policy_id,
    continuation_model_digest,
    validation_evidence_id,
    externally_validated,
    expected_generation,
    expected_model_digest,
    expected_clock,
    expected_model_revision=None,
)
~~~

Reduction applies only to a committed, unsettled obligation. It requires literal True for externally_validated and exact equality with the owner's current generation, model digest, model revision, and clock. Each resource coordinate must be no larger than its current reserve.

The current owner model digest is a service-context binding. The continuation_model_digest is the identity of the independently checked residual model; the two need not be the same string. The original preparation payload is retained, while the active policy and reduction history record the successor.

The wrapper must check a continuation for the actual residual support, prior actions, outstanding liabilities, remaining resources, observation timing, and current authority. Complete A-only evidence may justify a smaller reserve; a partial A-detected alarm does not itself exclude B or the joint incident. This distinction is outside the ledger's Boolean interface and must be enforced by the wrapper.

An identical replay of the latest reduction evidence at the same context is idempotent. Reusing an evidence identity for a different or superseded reduction is rejected. A reduction can keep the same amount while changing its validated policy, but cannot enlarge a reserve.

For a free A-only observation before repair, reducing (5,3) to (2,1) releases (3,2). Spent remains (3,1): no repair has been recorded. Later settlement using (2,1) moves those resources to spent and retains the same free balance (3,2).

#### Clock, authority, and model changes

~~~python
advance_clock(to)
advance_generation(to)
advance_model(model_digest, *, revision)
~~~

Clock and generation cannot move backward. Repeating their current value is a no-op. A changed model digest requires a strictly later revision; repeating the same revision and digest is a no-op.

These transitions never refund an expired, stale, or committed liability. A generation or model change prevents a stale **new ordinary commitment**. It does not prove that every previously committed recovery policy remains feasible after revocation or a changed model.

An enclosing controller must reassess those obligations and may provide a newly validated continuation under the current context. The ledger retains the original liability until a valid modeled transition releases or settles it. Settlement after a generation change still requires the external discharge premise; the accounting API does not claim that the old approval path survived.

### Checkpoints and modeled restart

~~~python
checkpoint = owner.snapshot()
replacement = Ledger.restore(
    checkpoint,
    min_clock=owner.clock,
    min_generation=owner.generation,
    min_model_revision=owner.model_revision,
    min_sequence=owner.sequence,
)
~~~

Snapshots use schema naza.ledger.snapshot.v1 and contain capacity, current context, sequence, spent total, all operation records, all reductions, and all tombstones. A JSON serialization/deserialization round trip is supported. Returned structures are detached; modifying one does not mutate the live owner.

Restoration validates the schema, types, identity uniqueness, lifecycle consistency, transition times, reserve-reduction chains, effect counts, reconstructed spending, and capacity invariant. Optional retained floors reject a checkpoint below a known clock, generation, model revision, or sequence.

These checks have limits. A structurally coherent old checkpoint can be accepted when no retained floor is supplied. A coherently forged or incomplete checkpoint can omit history while satisfying arithmetic. A counter does not authenticate the history or distinguish forks at the same value. The restart result therefore assumes that the supplied checkpoint is the complete accepted retained state, and that independently retained floors are trustworthy.

The implementation has no filesystem persistence path, crash-atomic write protocol, cryptographic checkpoint authentication, or distributed recovery protocol. The source book's durable implementation obligations remain future work. Copying a checkpoint and operating both copies independently is expressly outside the one-owner model.

### Bounded command exploration

explore_ledger(max_depth=5) performs breadth-first exploration with canonical complete-snapshot deduplication. The initial synthetic owner has capacity (4,2), generation 17, model digest fixture, revision 0, and clock 0.

The 21-command alphabet contains two preparations, a conflicting A preparation, commitment/timeout/cancellation/retry/settlement for A and B, validated and unvalidated A reserve reductions, clocks 1 and 3, generation 18, model revision 1, current-checkpoint restart, and attempted restoration of the initial checkpoint with current retained floors.

Preparation A costs (1,0) with reserve (2,1). Preparation B costs (1,1) with reserve (1,0). All preparation commands bind generation 17, fixture revision 0, and inclusive validity deadline 2. Settlement uses (1,1) for A or (1,0) for B. The validated reduction retains (1,1) for A under an explicitly trusted external premise bound to the current context.

The returned report lists the actual command descriptors and bindings, requested/completed depth, reached state depth, explored and expanded states, attempted/accepted/rejected transitions, duplicate successors pruned, invariants, resource limits, and any counterexample. Reached depth is the greatest minimum depth among retained distinct states, including queued successors. Expanded states count only completed command-alphabet expansions. It does not report command words as though each had been separately enumerated.

Depth counts commands, including rejections and no-op calls. Deduplication examines each complete state at its shortest reached depth; repeating a rejected command or no-op does not alter future behavior under this fixed deterministic alphabet. Sequence, timestamps, payloads, effects, reductions, and tombstones remain part of the state key.

The supported depth range is 0 through 6. The run also has ceilings of 100,000 unique states and 1,000,000 attempted transitions. Budget exhaustion returns unresolved, not a claim that the requested bound was completely checked. A counterexample result reports the command prefix and failing property.

#### Executed default-depth result

The implementation was run at depth 5 after the semantic tests passed:

| Measure | Observed result |
|---|---:|
| Completed command depth | 5 |
| Commands in alphabet | 21 |
| Distinct explored states, including initial | 1,305 |
| Expanded states | 560 |
| Attempted state-command transitions | 11,760 |
| Accepted commands, including no-ops | 5,814 |
| Rejected commands | 5,946 |
| Accepted duplicate-state successors pruned | 4,510 |
| Counterexamples found | 0 |

New states at minimum depths 0–5 were 1, 9, 43, 143, 364, and 745. The expanded-state count is the sum through depth 4; multiplying 560 by 21 gives 11,760 attempted transitions. The run did not exhaust a budget.

One observed local execution took approximately 0.624 seconds. This is a report of that run, not a hardware-independent performance claim or a deployment benchmark.

The explored properties include conservation, nonnegative balances, spending/effect correspondence, at-most-once ordinary effects, permanent tombstones, unchanged state after rejected commands, retained state across timeout/restart, and monotone spent amounts. The search does not establish policy feasibility, source truth, external evidence validity, or correctness for every possible parameter or unbounded trace.

### Semantic tests

The standard-library unittest suite contains 23 tests. It checks the Lark resource calculation, competing reservations, conflicting payloads, inclusive deadlines, timeout retention, cancellation before delayed preparation, stale generation/model commitment, monotone context, explicit discharge, overspending rejection, continuation release, modeled restart, retained rollback floors, malformed snapshots, and input types. Forced state and transition budget exhaustion must report unresolved, retain honest reached-state counts, and never manufacture a counterexample or completion claim.

One test independently specifies a small four-state transition table and compares the owner against every length-four word over five commands: 625 words and their prefixes. That test is separate from the ledger's exploration implementation and intentionally excludes settlement, model changes, and reductions; the other tests cover those semantics.

The suite can be run from the project directory with:

~~~text
python -m unittest discover -s tests -p test_ledger.py -v
~~~

The tests and bounded exploration support the stated finite sequential result. They are neither a proof of production durability nor evidence that a physical system meets the imported recovery-policy premises.


# Part V. Integration and internal review



## Proposed integration with NAZA

The repository inspected for context is [ornab74/naza](https://github.com/ornab74/naza). The read-only review covered its README and dependency file on 9 December 2026. This note describes an integration boundary, not an implementation audit or a pushed repository change.

### Reviewed source records

| Source | Reviewed blob SHA |
|---|---|
| `README.md` | `99ecbab60689b1c458a4c866bf3a3d5bda0ee34c` |
| `requirements.txt` | `1221eecb8670768d6dd6576916757784e1c568dd` |

The README describes LLM risk labels, host telemetry mapped to RGB values, optional simulated quantum features and encrypted local artifacts. Its requirements list includes an LLM runtime, an HTTP client, a database interface, a cryptography package, host telemetry and PennyLane. These are statements about the reviewed repository documents; this lab did not audit those implementations or validate their security claims. [G1, G2]

### A candidate boundary

A NAZA event can request a new contingency assessment. The adapter must convert that request into a declared finite model with a nonempty support, available actions, explicit observations, safe states and an unchanged inherited deadline. Telemetry or an LLM label is evidence to be assessed under a stated observation model; it is not automatically permission to discard a possible incident.

A plan producer can then propose a policy tree. The completed checker decides whether that exact tree satisfies the finite contract. Its inputs are the frozen model and witness. `accepted`, `rejected` and `unresolved` remain separate outcomes. The producer could later be an LLM or another search method, but changing the producer cannot bypass the checker or substitute for evidence about the environment.

The resource owner receives a current, bound reservation request only after the relevant checks finish. A production adapter would also have to demonstrate model correspondence, binding to the actual effect, current authority scope, reservation survival, and appropriate ordering with any concurrent change. The packaged fixture demonstrates the control flow and accounting for a synthetic A-only case under explicit correspondence, authority, and survival premises.

The same boundary applies to a future key-maintenance workflow. A simulated risk score could request review or planning; it does not establish that a key was stolen, produce secret entropy, or justify destructive replacement on its own. Key material and transport algorithms would remain in an appropriate cryptographic implementation. This companion supplies no SSH modifications or key-handling code.

### Why the core remains separate

The finite core depends only on Python's standard library, so its witnesses and arithmetic can be examined without the optional model or simulation stack. JSON action labels are inert data. This separation also makes the provenance of a result visible: a deterministic finite calculation has a model digest and a checker result; a telemetry interpretation has its own evidence assumptions; a ledger transition has its own resource-owner semantics.

An eventual repository contribution could place the package under a dedicated research directory and add an explicit adapter at that boundary. Such a contribution should preserve the current CLI as a reproducible baseline, retain the synthetic fixtures as semantic regression cases, and document any new external assumptions. No repository branch, commit, pull request or deployment was created by this companion work.


## Targeted internal review of Contingency Lab

Reviewed 9 December 2026 by the research-companion author. This is an internal semantic review with focused local checks, not external certification, an implementation proof, or a deployment assessment.

### Scope and conclusion

Read `DESIGN_CONTRACT.md`, `game.py`, `ledger.py`, `scenarios.py`, `experiments.py`, `ledger_experiments.py`, `__main__.py`, and `io.py`, and checked the companion's definitions and conditional arguments against their declared behavior. No other author's source files were edited.

**No unresolved substantive defect was identified within the declared finite, sequential, synthetic scope.** Three documentation clarifications were incorporated in the companion. The integration is a fixed demonstration with explicit premises, not a general service that validates arbitrary evidence-to-model correspondence.

### Clarifications incorporated

**Macro time and decision horizon.** `lark_model` has a fixed macro-decision horizon and a separate physical clock. Reports and repairs advance that clock; `hold` does not. Its terminal predicate checks completion no later than the physical deadline. Macro-interior safety and persistence after early completion remain external premises. Companion §9 was corrected to describe this actual boundary rather than imply inspection of every physical minute.

**Release and expenditure.** `reduce_reserve` frees held resources without increasing spent. `settle` records recovery usage at terminal discharge. Costly evidence or a partial repair cannot therefore be represented solely by reserve reduction. Companion §§10–11 and §13 now distinguish these cases and state the need for an expenditure transition, previously accounted common-prefix cost, or separately funded modeled operation. The ledger author agreed to document and test this boundary. The present integration uses free evidence and no unrecorded recovery spending before release.

**Admission and recovery deadlines.** `valid_until` is an inclusive deadline for a new ordinary commitment. It is not the response's recovery deadline. Companion §14 now states the distinction. A historical retry of an already committed operation returns its existing outcome instead of creating a new commitment.

### Game and scenario review

The solver intersects enabled actions across the whole support and unions compatible successors for each observation. Its memoization key includes remaining horizon and sorted support. The independent checker reconstructs supports, checks exact observation coverage and common actions, checks safety at every visited support, and checks the goal only at horizon zero. Model validation enforces nonempty initial support and nonempty enabled-action outcome lists. The implementation does not make goals implicitly absorbing.

The checker does not call the solver. They share schema validation, encoding, and budget primitives; those shared components are not claimed to be independent implementations. Exhaustion returns `unresolved`, including when an already found policy cannot be expanded into the public witness within the output budget. A digest binds complete model data without establishing authenticity or model truth.

The inventory, diagnostic, and Lark examples agree with their independent arithmetic. In particular, hidden inventory support `{3,6}` has no common one-step action even though both singleton states are feasible. An inconclusive diagnostic retains its cost and unresolved modes. The four-unit direct common repair differs from the five-unit prescribed diagnostic-then-common route.

The partial-A Lark examples correctly retain `{A,AB}` and allow a later complete report at minute two. Backing `(2,1)` cannot cover AB; backing `(5,3)` can complete the seven-minute serial response at minute nine. Scoped approval issuance, surviving resources, and macro refinement are explicit assumptions. `experiments._checked_solution` independently checks each accepted witness before recording it.

### Ledger review

Prepare holds ordinary cost plus response reserve. Commit moves ordinary cost to spent. Timeout leaves state unchanged; retry retains operation identity. Terminal cancellation excludes later commitment, and settlement frees only unused backing. Conflicting payloads under an existing identity are rejected. Generation, revision, and clock checks guard new commitments; they do not establish survival of old recovery rights under arbitrary revocation.

Reserve reduction and settlement explicitly trust continuation-validation and discharge inputs, respectively. Their booleans and identifiers are not policy or evidence proofs. Snapshot validation checks record consistency and optional acceptance floors; it does not authenticate checkpoints or establish completeness, freshness, or absence of forks. The restart claim is therefore conditional on an intact accepted checkpoint.

The bounded explorer declares its depth, command alphabet, counts, deduplication, invariants, and limits. Complete-state deduplication is appropriate for its deterministic command model. This review did not rerun the full exploration or treat its finite result as an implementation proof.

### Integration and CLI review

`run_ledger_experiments` establishes the original policy by solving and independently checking the joint Lark model. Capacity `(8,4)`, ordinary cost `(3,1)`, and response reserve `(5,3)` agree. Commitment is anchored at owner clock zero with `valid_until=0`, preventing drift between this fixture's commitment origin and the model's physical clock.

The report advances the owner clock to one. The residual model starts at one, contains only the stipulated complete A-only case, uses proposed backing `(2,1)`, and retains deadline nine. Its certificate is independently checked before release. The evidence record includes operation identity, owner context, old/new reserves, both deadlines, residual digest, and policy identity. It explicitly states report truth, fixed incidents, no preceding unrecorded consumption, free evidence, surviving dependencies, macro-interior safety, and persistence through the deadline.

No ledger mutation occurs between the completed residual check and the reduction call; writing local artifacts does not change the owner state. The release leaves held `(2,1)` and frees `(3,2)`. The script advances to minute four for A's three-minute repair and settles with explicit trusted discharge. Its partial-AB comparison is infeasible and never calls release.

These are inspectable fixture correspondences, not a generic evidence validator. Hardcoded evidence fields agree with the controlled sequence; a future reusable adapter would need to derive or validate them against arbitrary current operation state. The current module and output scope make that limitation explicit.

The CLI exposes model generation, solve, check, bounded ledger exploration, and reproduction of the fixed experiments. It exposes no generic evidence-trusting release endpoint. Accepted, infeasible/rejected, unresolved, and invalid-input outcomes have distinct exit statuses. JSON loading rejects duplicate keys and nonfinite constants. A solve command produces a witness; a check command performs its separate verification.

### Focused checks actually executed

Ran eight small policy instances with independently expected verdicts covering singleton versus hidden inventory, exact versus inconclusive diagnostics, partial-A backing, and late joint reports. Accepted witnesses also passed the checker. A separate two-state model accepted a current goal at horizon zero, rejected it at horizon one when its only transition lost the goal, and returned `unresolved` with zero budget.

Focused ledger checks covered timeout/retry preservation, current-checkpoint restore, historical retry after admission expiry, idempotent settlement, terminal cancellation before delayed commitment, stale-generation rejection without refund, and a free-evidence A-only reduction backed by an accepted finite continuation. That reduction left spent unchanged. No additional integration experiments were needed after static review resolved the correspondence questions.

### Limits retained

The conditional soundness induction concerns the stated checking rules, not a machine-verified Python implementation. Physical model adequacy, sensor truth, authority custody, station survival, macro safety, checkpoint provenance, and actual discharge remain explicit premises. The ledger is sequential and in memory; no distributed or physical-effect refinement is established. Costly evidence and intermediate recovery spending require further modeled accounting. These limits are consistent across the companion and reviewed code and are not unresolved claims of implemented functionality.

### Final editorial check against saved results

Read the generated companion's Part I, the root README, and `docs/naza_integration.md` against `outputs/policy_results.json`, `ledger_results.json`, `verification.json`, and the continuation evidence record. The saved verification lists 56 test methods (25 game, 23 ledger, 8 CLI), with zero failures, errors, or skips. The policy results contain 35 accepted inventory cases, 15 diagnostic cases, and 70 Lark-grid cases: 120 accepted and 223 infeasible out of 343. All four invalid policy fixtures were rejected. Ledger depth five, 21 commands, 1,305 states, and 11,760 attempts agree, including the component count identities.

Part I and README preserve the bounded scope, macro-time interpretation, free-evidence release, original deadline, and report/survival/discharge premises. The editor clarified that the integrated fixture demonstrates control flow and accounting under these assumptions. No overstated novelty claim was found. This editorial pass added no experiments or external repository audit.


# References and provenance

**[B2] NAZA research project, developed in this conversation. NAZA II: The Contingency Atlas — Preserving the Power to Recover (2026).** Source artifact: `NAZA_II_Contingency_Atlas_400_Pages.pdf`. Prior 400-page theory volume. The lab implements finite research cases inspired by its agenda; the volume is not an independent validation of this software.

**[F03] Aharon Ben-Tal, Alexander Goryashko, Elana Guslitzer, and Arkadi Nemirovski. Adjustable Robust Solutions of Uncertain Linear Programs (2004).** [Primary source](https://www2.isye.gatech.edu/~nemirovs/MP_Elana_2004.pdf). Author-hosted primary paper distinguishing decisions fixed before uncertainty resolves from adjustable later decisions.

**[F07] George C. Necula. Proof-Carrying Code (1997).** [Primary source](https://doi.org/10.1145/263699.263712). [Readable paper copy](https://personal.utdallas.edu/~hamlen/Papers/necula97proofcarrying.pdf). Original POPL paper separating supplied evidence from consumer validation against a defined safety policy. The contingency certificate is a different proposed artifact.

**[I03] Maurice P. Herlihy and Jeannette M. Wing. Linearizability: A Correctness Condition for Concurrent Objects (1990).** [Primary source](https://www.cs.columbia.edu/~wing/publications/HerlihyWing90.pdf). Primary correctness condition for concurrent object histories. Durability and correspondence to external physical effects require additional modeling.

**[I06] Martín Abadi and Leslie Lamport. Composing Specifications (1993).** [Primary source](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/12/Composing-Specifications.pdf). Primary treatment of modular specifications and subtle environment assumptions. Used as prior foundation; this book does not reproduce or claim its own complete general composition theorem.

**[G1] ornab74/naza repository. README.md, reviewed 9 December 2026.** [Primary source](https://github.com/ornab74/naza/blob/main/README.md).

**[G2] ornab74/naza repository. requirements.txt, reviewed 9 December 2026.** [Primary source](https://github.com/ornab74/naza/blob/main/requirements.txt).

**[R1] Contingency Lab reference run. Policy grid and certificate results (2026).** Source artifact: `outputs/policy_results.json`. 343 finite-grid verdicts; separately checked accepted witnesses and four invalid certificate fixtures.

**[R2] Contingency Lab reference run. Reservation timeline and bounded command exploration (2026).** Source artifact: `outputs/ledger_results.json; outputs/ledger_exploration.json`. Sequential synthetic accounting evidence; bounded by the recorded depth and command alphabet.

**[V1] Contingency Lab local validation. Executed semantic and interface test record (2026).** Source artifact: `outputs/verification.json; outputs/test_run.txt`. Internal finite execution evidence, not an external audit.

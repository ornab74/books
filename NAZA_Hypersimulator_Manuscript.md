# NAZA: The Hypersimulator Book

Entropy, Authority, Recovery

Theory edition, 9 December 2026

The PDF edition is 400 pages. This editable manuscript preserves the complete authored text; pagination in other readers may differ.


![NAZA: The Hypersimulator Book — cover](generated_images/exec-f9743580-0d1c-4ec7-94b9-38610fa38408.png)

## NAZA: The Hypersimulator Book

Status: THEORY EDITION

**Entropy, Authority, Recovery**

Research edition dated 9 December 2026. Prepared with ChatGPT from the NAZA research conversation, its completed 22-agent theory loop, and subsequent original chapter development.

This book asks how a secure system can account for private randomness, restrict the effects of an authenticated request, and regain protection after a stated compromise. Its proposed architecture connects those questions rather than assigning an unsupported strength score to the whole system.

Established cryptographic and physical results are attributed to primary sources. Worked examples are synthetic deductions under stated assumptions. New integrations remain proposals, conjectures, or theorem targets. The phrase **ASSUMED-IMPOSSIBLE** identifies the separate future-oracle extension; it is not a claim about an available device.

A reported concern about leakage motivated the research. No incident measurements, endpoint inspection, or diagnostic evidence establishing a cause were supplied for this book. Nothing in the illustrations should be read as an observation of a particular server or a demonstrated quantum capability.

The PDF edition contains 400 pages, including this cover and front matter. The editable manuscript contains the same authored text; another application may paginate it differently. The cover and concept plates are artistic interpretations. Exact mathematical illustrations use ordinary plotting methods.

The original 22 agents supplied structured internal critique using related model systems. That process is documented in Appendix F. It does not constitute external peer review, a completed formal proof, independent experimental replication, or a certification of the proposed architecture.

## Preface: make ambition testable

Status: EDITORIAL

The ambition behind NAZA begins with a reasonable desire: a communication system should remain dependable even when an assumption becomes doubtful. The difficult step is to turn that desire into statements that another person can examine. A larger key, a richer palette, a more elaborate randomizer, and a more capable language model each change something. The question is what property they change, under which assumptions, and at what cost.

This book develops three organizing ideas. First, private entropy is a resource that depends on what an adversary may know. Second, authority is a resource that should remain bounded when instructions are copied, delegated, delayed, or retried. Third, recovery is a system event whose meaning reaches the resource that commits an effect. Those ideas connect cryptography to the state machines and institutions that use it.

The treatment is deliberately constructive. A claim is followed by its premises; a proposal is followed by a counterexample that could defeat it; a promising observation is followed by a comparison that could show the added complexity was unnecessary. Ambition survives this discipline because a precise failure teaches more than a reassuring slogan.

Some branches are close to ordinary software research. Others require characterized physical sources, quantum information, or a deliberately impossible oracle. Their boundaries remain visible. A hypothetical capability can be studied coherently without being reported as a physical discovery.

Readers are invited to change the proposals, but to keep the experiments honest. If a new design needs fewer assumptions, name the ones it removes. If it improves a metric, hold the relevant budget and adversary fixed. If it requires a stronger premise, preserve that premise in the result. The lasting contribution sought here is a language for connecting uncertainty, permission, and time.

## Routes through the book

Status: READING GUIDE

The chapters can be read in order, but several routes serve different questions. Each chapter consists of ten compact sections that develop a continuous argument. The boundaries make a particular definition, calculation, or counterexample easy to locate; they are not interchangeable summary cards.

**For the system designer**, begin with Chapters 1 and 2, then read Chapters 13 through 19 and Chapter 24. This route follows a request from its claimed authority through interpretation, replication, effect commitment, and recovery. Return to Chapters 4 through 6 whenever the protocol relies on an encrypted or authenticated object.

**For the entropy researcher**, read Chapters 3 and 7 through 12. Appendix B supplies additional calculations. Pay special attention to which state an entropy certificate describes, what information is public, and whether source selection or stopping changes that state.

**For the researcher using language models**, read Chapters 25 through 30. A generator can suggest a design, but the contract defining success must remain outside its control. The hypothetical oracle chapter is a separate counterfactual model and can be skipped without weakening the ordinary forecasting discussion.

**For the experimentalist**, read Chapters 31 through 36 and Appendix E. A useful experiment declares its observer, exposure schedule, costs, and baseline before interpreting a favorable result. Synthetic numerical examples in this book establish arithmetic, not empirical calibration.

The mathematical prerequisites are elementary probability, sets, and functions for most chapters. Quantum chapters introduce their state and measurement assumptions as needed. Readers may first follow the plain-language argument and then revisit the displayed equations. A symbol is meaningful only with the surrounding experiment. The references at the end support the established ingredients; the open targets remain the book's proposed research agenda.

## Contents

Foundations and the beginning of entropy theory

1. **Security claims and evidence** — PDF page 11. State a property, its premises, and the evidence that could challenge it.

2. **Threat models and trust boundaries** — PDF page 21. Separate the observer, exposures, trust boundaries, and protected cohort.

3. **Probability, entropy, and adversarial knowledge** — PDF page 31. Distinguish probability, guessing, uncertainty, and selection.

4. **Authenticated encryption and message structure** — PDF page 41. Bind messages with authentication, nonce rules, and exact parsing.

5. **Post-quantum primitives and hybrid composition** — PDF page 51. Separate key establishment, signatures, and robust composition.

6. **Identities, transcripts, and negotiation** — PDF page 61. Bind roles, identities, parameters, and negotiation into one transcript.

7. **Entropy sources and admission models** — PDF page 71. Describe sources before assigning them an entropy budget.

8. **Quantum side information** — PDF page 81. Make the adversary's quantum side information explicit.

9. **Extraction with finite security budgets** — PDF page 91. Translate a justified lower bound into a finite release length.

## Contents

Entropy decisions and bounded authority

10. **Correlation, selection, and stopping** — PDF page 101. Account for correlation, admission, and adaptive stopping.

11. **The entropy admission ledger** — PDF page 111. Record certificates, dependencies, and consumed entropy credits.

12. **Decoherence and controlled physical sources** — PDF page 121. Compare local noise with secrecy against an accessible environment.

13. **Security palettes and semantic labels** — PDF page 131. Give the palette stable meanings independent of display color.

14. **Information flow and declassification** — PDF page 141. Track information flow and explicit release authority.

15. **Capabilities and delegated authority** — PDF page 151. Constrain delegation without replenishing a parent's rights.

16. **Encrypted booklet structure** — PDF page 161. Connect complete encrypted framing to well-defined action slots.

17. **Conserved budgets and typed effects** — PDF page 171. Conserve costs and permissions across descendants and replicas.

18. **Replicas, crashes, and committed effects** — PDF page 181. Resolve retries, crashes, and the external effect boundary.

## Contents

Recovery and constrained intelligence

19. **State exposure and sustained recovery** — PDF page 191. Define sustained protection after a specified exposure.

20. **Sparse post-quantum ratchet scheduling** — PDF page 201. Relate ratchet progress to delivery, message size, and time.

21. **Daily rotation and renewal theory** — PDF page 211. Calculate what daily random retirement does under a stated sampling law.

22. **Decision control under uncertain compromise** — PDF page 221. Choose among authorized interventions using an explicit loss.

23. **Threshold custody and proactive refresh** — PDF page 231. Separate secret sharing, approval quorums, and corruption windows.

24. **Witnesses, consensus, and retirement** — PDF page 241. Connect witnessed decisions to enforced retirement.

25. **LLM-guided protocol discovery** — PDF page 251. Generate candidate protocols inside a bounded grammar.

26. **Frozen contracts and proof obligations** — PDF page 261. Freeze the experiment and separate three proof layers.

27. **Evidence provenance and model uncertainty** — PDF page 271. Preserve evidence origin, uncertainty, and model limitations.

## Contents

Forecasting, quantum extensions, and evaluation

28. **Risk forecasts and causal interventions** — PDF page 281. Specify a forecast's event, horizon, intervention, and calibration.

29. **The hypothetical future oracle** — PDF page 291. Define the added axiom behind action-indexed future casting.

30. **Information value and adversarial signals** — PDF page 301. Measure information value and challenge untrusted signals.

31. **Metadata leakage and traffic shaping** — PDF page 311. Budget observable timing, lengths, direction, and activity.

32. **Unopened keys and certified deletion** — PDF page 321. Study cancellation before a future key is opened.

33. **Composition and shared failure dependencies** — PDF page 331. Expose common dependencies that multiple primitives cannot remove.

34. **Experiments that can falsify a claim** — PDF page 341. Build matched experiments and meaningful falsifiers.

35. **A worked NAZA system model** — PDF page 351. Follow one synthetic NAZA system across its proof obligations.

36. **The research frontier** — PDF page 361. Prioritize open questions by their assumptions and possible benefit.

## How claims and symbols are labeled

Status: NOTATION GUIDE

The book uses claim labels to prevent a reader from carrying a statement into the wrong world.

**ESTABLISHED** identifies a cited result or familiar mathematical foundation within its stated scope. It does not endorse every proposed use of that result.

**DERIVED** identifies a deduction from assumptions written in the surrounding example. A correct calculation can still describe a model that is unsuitable for a particular deployment.

**PROPOSED** identifies a design or contract awaiting its complete argument. **CONJECTURE** identifies a particular proposition awaiting proof or disconfirmation. **MIXED** means the section explicitly combines established ingredients and proposed integration.

**ASSUMED-IMPOSSIBLE** identifies the future-oracle extension. Its unavailable access is granted only within a counterfactual model. An idealized cryptographic function used in a symbolic model is instead a modeling abstraction; these categories should not be confused.

Evidence provenance is a separate axis. A record may be measured, imported, simulated, derived, assumed-impossible, or unknown. Authentication can preserve its origin and integrity without establishing that its contents are true.

Unless a section says otherwise, logarithms in entropy expressions have base two, probabilities are dimensionless, and entropy is measured in bits. Time, energy, bytes, and action counts carry their own units. A budget vector is compared component by component.

The letter E often names adversary side information; an expectation is written with its operator and brackets. A secret epoch is scoped to a session and direction. Credential generations, authority-roster versions, and receipt positions are separate coordinates.

A numbered citation such as [S01] links to a primary source. It supports the nearby established ingredient. It does not convert a proposed composition into a theorem.

## The visual language of NAZA

Status: CONCEPT ART

![NAZA theoretical security architecture concept](generated_images/exec-60803887-acb3-45dc-a25b-5bb94aba4e0c.png)

The central glass booklets represent bounded instructions. Their enclosure suggests the context that gives those instructions meaning. The particle filter represents entropy admission, while successive gates represent the conditions required for sustained recovery.

The separate orb is labeled hypothetical because the future-oracle branch depends on an added axiom. Its placement is an editorial distinction, not a measured separation between physical devices.

Color provides continuity across the book's illustrations. It is an alias for a semantic category, not a new source of secret uncertainty. A correct palette preserves permissions when its display colors change.

These images are artistic interpretations of the research. The equations, explicit models, and worked examples carry the technical claims. The cover extends the same cyan, violet, and coral palette into a portrait composition.

# Chapter 01: Security claims and evidence

<!-- PAGE 1 -->
## Begin with the property to preserve
Status: PROPOSED

A security design becomes understandable when it names the property that must survive a particular failure. “Protect the connection” is an intention. “Prevent a retired credential from authorizing a new transfer after the retirement boundary” is a property that can be challenged. It identifies an object, an event, and a boundary in time.

NAZA begins with three resources that behave differently. Entropy supports uncertainty about keys. Authority determines which effects a participant may request. Recovery describes how protection can resume after a specified exposure. A larger number in one resource does not automatically compensate for a missing condition in another. A secret key can authorize an excessively broad action, and a narrow permission can travel through a compromised endpoint.

The book therefore treats innovation as the construction of precise relationships among resources. A booklet connects authenticated content to bounded actions. An entropy certificate connects an admitted source model to a release budget. A recovery contract connects fresh key lineage to enforcement at the resource that commits an effect.

These relationships are proposed research objects. Their attraction is that a failure can be expressed clearly enough to study. A duplicated effect, an unsupported entropy credit, or an accepted retired generation is more informative than a vague impression that an architecture is insufficiently advanced.

The opening question for every chapter is consequently practical and mathematical: what should an observer be unable to learn, what should a participant be unable to cause, or what event should eventually become possible? The answer determines the model. It also determines which evidence could change our judgment.

<!-- PAGE 2 -->
## A claim has five coordinates
Status: DERIVED

Represent a security claim by a tuple containing a system, an adversary, a protected property, assumptions, and a time horizon. Omitting a coordinate leaves room for two people to discuss different propositions while believing they agree.

For example, “the next key is secret” could mean secrecy against a passive network observer, secrecy after a previous traffic-key disclosure, or secrecy while the endpoint remains controlled. These are distinct experiments. A mechanism that meets the first may not even address the third.

A compact notation is

$$
\mathcal{C}=(\Pi,\mathcal{A},\Phi,\mathcal{H},h).
$$

Here $\Pi$ names the system, $\mathcal{A}$ the adversary interface, $\Phi$ the property, $\mathcal{H}$ the premises, and $h$ the horizon. This notation is an organizational proposal, not an additional cryptographic primitive.

The premise set should include ordinary operational assumptions. If a theorem assumes erased state cannot be recovered, retained backups belong in the model. If a retirement rule relies on a resource checking a generation number, an alternate resource path belongs in the model. If recovery requires a response, a permanent partition belongs in the availability discussion.

This structure also improves disagreement. One reviewer may accept the mathematics but reject the assumption that two administrative domains are independent. Another may accept the trust arrangement but identify an undefined effect boundary. They have challenged different coordinates.

A useful research record preserves the version of every coordinate. Changing an adversary interface or a protected cohort changes the claim even if the algorithm name remains identical. The record lets a later reviewer compare precisely what was strengthened, weakened, or left outside scope. This prevents a successful result in a narrow experiment from silently becoming a universal promise.

<!-- PAGE 3 -->
## Separate status from provenance
Status: PROPOSED

The book uses claim status to describe the kind of statement being made. An established result has support in the cited literature. A derived result follows from premises stated here. A proposed design is a candidate construction. A conjecture is a claim awaiting proof or disconfirmation. The hypothetical oracle receives the stronger label ASSUMED-IMPOSSIBLE because its special access is granted only within a counterfactual model.

Observation provenance answers a different question: where did an input come from? A value may be measured, imported, simulated, derived, or unknown. These categories cannot be arranged into a simple ladder of truth. A measured value may come from a faulty sensor. An imported document may be accurate. A simulated value may be exactly correct for a model that poorly describes the intended environment.

Consider a signed report stating that a source produced 256 private bits. The signature can establish which enrolled signer issued the record and whether the signed bytes changed. It does not establish the source model, estimator soundness, or absence of an adversary-held copy. The cryptographic and factual claims need separate support.

The proposed NAZA record therefore stores both fields. A calculated exposure time can be DERIVED from SIMULATED inputs. A controller decision can be PROPOSED and depend on an ASSUMED-IMPOSSIBLE oracle. The dependency must survive into the decision record.

This discipline supports ambitious speculation. It permits exploration of an extraordinary axiom without presenting the resulting calculation as a physical measurement. It also protects ordinary results from being dismissed merely because a neighboring chapter explores a speculative branch. Clear provenance lets the reader follow the actual chain of support.

<!-- PAGE 4 -->
## Choose the observer before the metric
Status: MIXED

Confidentiality is always relative to an observer's view. A network observer may see lengths and timing while lacking plaintext. A recipient may see authorized content while lacking another compartment's records. An administrator may see memory or backups unavailable to either network party. These views lead to different questions.

Suppose two possible activities produce traffic transcripts $Y_0$ and $Y_1$. A confidentiality experiment might ask how well an adversary distinguishes them. If packet count differs, payload encryption alone does not make the entire transcripts indistinguishable. The observation map must say whether packet count is included or intentionally permitted as leakage.

Likewise, authority is judged through effects. If an object requests a storage operation, the meaningful event may be the committed write rather than receipt of the request. A protocol trace ending at message acceptance could miss a later duplicate effect. Chapters 17 and 18 develop this distinction.

Formal tools require a model containing the events and behaviors relevant to the property. Their guarantees remain conditional on that model and on the tool's supported reasoning framework. [S19] A missing observation can make a claim appear stronger without changing the actual system.

A useful design exercise lists everything the observer may acquire: public transcript, message sizes, timing, identities, selected old state, and specified physical side information. It then states which differences the claim permits. This list should be short enough to audit and complete enough to matter.

The metric follows that choice. Distinguishing advantage, guessing probability, information leakage, violation frequency, and recovery latency measure different outcomes. Their units and experiments must remain visible whenever results are compared.

<!-- PAGE 5 -->
## Evidence should address the weakest link
Status: PROPOSED

A design may possess several kinds of evidence: a primitive theorem, a symbolic protocol argument, implementation tests, source characterization, and operational observations. The collection is valuable only when the pieces connect to the claim.

Imagine a booklet service with a well-studied encryption primitive and successful round-trip tests. Neither result addresses whether two replicas can spend the same authorization. The weakest link for the at-most-once claim is the relationship between durable consumption state and the external effect. More encryption benchmarks would not resolve that gap.

Conversely, a reliable transaction ledger does not establish that its incoming key material is private. Evidence about database behavior and evidence about entropy answer different questions. A system argument identifies where each kind is needed.

A proposed evidence map gives every premise an owner and a support type. A mathematical premise may be imported from a theorem. A physical premise may require characterization. An implementation premise may require refinement or targeted testing. An organizational premise may require examination of actual administrative dependencies.

The map should include unsupported premises explicitly. “Unknown” is a useful state because it prevents a decorative diagram or signed declaration from quietly filling a factual gap. The same map can guide research effort: work first on a premise whose failure would defeat an otherwise attractive claim.

Evidence also has a scope and an age. A test of one revision does not automatically describe another. A measurement under one environmental range does not establish behavior outside it. Versioned evidence turns the architecture into something that can be revised without losing the reason earlier conclusions were reached.

<!-- PAGE 6 -->
## What zero observed failures means
Status: DERIVED

A simple numerical example shows why successful trials and security proofs have different meanings. Assume a fixed procedure has an independent failure probability $p$ on each trial. If $n$ trials show no failures, then the probability of that observation is

$$
\Pr(\text{zero failures})=(1-p)^n.
$$

Under this particular independent Bernoulli model, a one-sided upper value obtained by setting the expression to $\alpha$ is

$$
p_{\mathrm{upper}}=1-\alpha^{1/n}.
$$

For $n=1000$ and $\alpha=0.05$, the value is approximately 0.00299. Thus, zero failures in one thousand independent trials is compatible with a probability around three failures per thousand at this confidence boundary. It does not establish a cryptographic error near $2^{-128}$.

This calculation is not an assessment of NAZA. It is a synthetic example demonstrating the scale of evidence. Its independence assumption is essential. Repeating nearly identical trials with shared state, reusing a small scenario set, or tuning the design after seeing results changes the analysis.

The calculation also addresses one event definition. If the trial counts failed decryptions, it says nothing directly about unauthorized effects. If it counts detected incidents, undetected incidents require an observation model. Careful mathematics cannot repair an incorrectly chosen event.

The practical consequence is to match evidence to the claim. Tests can reveal counterexamples, characterize performance, and check implementation behavior. A universal security statement needs the corresponding argument over the permitted adversary and executions. Experimental success can support engineering judgment without being presented as an unearned probability bound.

<!-- PAGE 7 -->
## Proofs travel with their assumptions
Status: MIXED

A theorem is portable when the receiving design satisfies the theorem's interfaces and premises. Similar names are insufficient. Replacing an algorithm, changing an encoding, or adding an adversarial input can alter the experiment that the theorem covers.

Hybrid key-establishment research makes this especially clear. Different constructions and adversary models support different guarantees. The security of a component and the security of the authenticated exchange that uses it are related through specific arguments. [S07] Chapter 5 develops this boundary without assuming that arbitrary combinations inherit the best property of every part.

The proposed practice is to attach an assumption manifest to each imported result. The manifest names the exact construction, its input distributions, freshness conditions, adversary capabilities, and error convention. It also names the point in the larger system at which the result is used.

This allows a reviewer to ask a precise composition question. Does the output supplied to the next component have the distribution or computational guarantee that component requires? Is extra side information revealed between the two steps? Does the next component reuse state that the earlier result assumed was single-use?

A proof target can be expressed before the proof exists. That is useful research work because it exposes missing definitions. It becomes misleading only when a target is described as already established.

The book therefore uses modest mathematical language deliberately. A derivation may be exact under an artificial model. A proposed architecture may be promising while lacking an end-to-end theorem. Naming that gap makes it possible to work on the actual argument rather than merely increasing the apparent complexity of the design.

<!-- PAGE 8 -->
## A color-changing counterexample
Status: DERIVED

Consider a proposed security surface with three displayed colors. A blue object permits observation, an amber object permits a bounded maintenance action, and a violet object represents a custody request. Suppose the implementation decides authority by reading the current display color.

Now change the visual theme so that blue and amber are exchanged for accessibility. The same object gains a different permission even though its issuer, recipient, and signed content remain unchanged. The problem is not that the new color is weak. The problem is that presentation has become an uncontrolled authority source.

A stronger model keeps a semantic descriptor separate from its rendering. Let $D$ denote the authenticated descriptor and $\rho$ a substitution of display colors. The intended invariance is

$$
\operatorname{Authority}(\rho(D))=\operatorname{Authority}(D).
$$

This equation is a proposed requirement whose counterexample is easy to explain. It says that repainting the presentation must not alter the rights attached to the object. The exact parsing and authentication of $D$ remain additional obligations.

The example illustrates a broader method. Start with an appealing visual or architectural idea, identify the property it is supposed to support, then construct a small execution that could violate it. The counterexample often reveals which part needs a formal definition.

A color palette can still be valuable. It can improve understanding, make scope visible, and help a user notice a mismatch. Those are interface benefits. Cryptographic strength, authority, and human comprehension deserve separate claims so that success in one category does not conceal failure in another.

<!-- PAGE 9 -->
## Compare designs without inventing a strength score
Status: PROPOSED

Suppose one candidate reduces wire traffic but increases recovery delay. Another narrows authority but requires additional online witnesses. A third offers a useful quantum cancellation function while requiring hardware absent from the ordinary system. There is no natural unit in which all three changes become one number called security strength.

A proposed comparison uses a vector:

$$
J=(\epsilon_{\mathrm{conf}},v_{\mathrm{auth}},L_{\mathrm{meta}},T_{\mathrm{rec}},C).
$$

The entries represent a confidentiality bound, authority-violation measure, metadata leakage, recovery time, and resource cost. Each entry still needs its own experiment and units. Undefined values remain undefined; they should not be replaced by optimistic zeros.

A candidate dominates another only when it is no worse on every chosen dimension and better on at least one, under matched premises. Otherwise, the comparison exposes a tradeoff. This is useful because it forces the designer to say which service requirements justify the sacrifice.

For example, rejecting work during a partition may preserve a freshness rule while reducing availability. Describing the outcome as a universal improvement would hide the cost. Recording both dimensions lets a reader decide whether the tradeoff matches the intended use.

The same discipline applies to speculative branches. A result conditioned on an impossible oracle belongs to a different assumption set from an ordinary physical simulation. The oracle branch can reveal the value of additional information, but it cannot occupy the physical branch's performance frontier without carrying its extra premise.

Research progress becomes the movement of well-defined boundaries, not the accumulation of impressive terminology.

<!-- PAGE 10 -->
## Exercise: repair an ambitious claim
Status: DERIVED

Consider the statement: “A daily quantum randomizer predicts stolen keys, automatically replaces them, and makes every later command safe.” Identify at least four propositions hidden inside this sentence before proposing a better version.

The prediction proposition concerns information about a future or current event. The replacement proposition concerns a state transition. The secrecy proposition concerns the adversary's knowledge of new material. The command-safety proposition concerns authorization and effects. None follows merely from the existence of the others.

A repaired theoretical statement could be: “Within a specified simulator, a controller observes an intervention-indexed risk signal. It may request actions already allowed by policy. Under healthy endpoints, fresh authenticated key establishment, bounded delivery, and complete effect fencing, the proposed recovery theorem would exclude retired generations from a declared cohort after completion.”

This version remains ambitious. It also identifies what must be proved and what has been assumed. The signal is a simulator input rather than evidence of actual theft. Freshness depends on a stated exposure experiment. Retirement is enforced where effects commit.

For a numerical exercise, suppose the controller's signal is replaced by an independent fair coin while every other mechanism remains unchanged. Which guarantees should survive? Authorization boundaries, budget conservation, and entropy requirements should survive because their premises must not depend on the signal being insightful. Decision quality may deteriorate, since unnecessary actions or missed opportunities may increase cost.

That separation is the answer the architecture should make possible. An uncertain predictor may influence a permitted choice, but it should not redefine what choices are permissible. Chapter 2 now develops the adversary and trust boundaries needed to state such claims carefully.



# Chapter 02: Threat models and trust boundaries

<!-- PAGE 1 -->
## Describe the system before describing the adversary
Status: PROPOSED

A threat model begins with the objects that make the system useful. For NAZA, those objects include source blocks, extracted keys, identity credentials, session state, authority grants, encrypted booklets, witness records, and committed application effects. Treating every object as “data” obscures which property matters.

A source block is valuable because it may contain private uncertainty. A credential is valuable because other parties recognize its authority. A booklet combines protected instructions with a bounded grant. A receipt records an assertion about an event. Losing one object can therefore have consequences that differ from losing another.

The proposed system map names actors by function: a source collector, a key-establishment endpoint, an issuer, a recipient, a witness, and an effect service. One machine may perform several functions, but the logical separation reveals shared dependencies. If all functions use the same administrator account, drawing them as six boxes does not create six independent trust domains.

For each object, record who creates it, who can read it, who can change it, and who relies on it. Also record where it persists: volatile memory, durable state, backup, or a public transcript. Retention often determines whether an old exposure remains relevant after a nominal transition.

The result should be a description of ordinary operation that is detailed enough to identify boundaries. Only then can the adversary be given capabilities against those boundaries. Starting with an all-powerful or vaguely “advanced” adversary usually produces either an impossible objective or a claim whose exclusions are hidden.

The following pages build a model that can vary deliberately rather than drift between incompatible assumptions.

<!-- PAGE 2 -->
## Network control and endpoint knowledge
Status: MIXED

A network adversary may observe, delay, reorder, duplicate, or replace messages within the chosen model. Those capabilities concern communication. Endpoint knowledge concerns internal state. Combining them requires explicit rules about what state is exposed and when.

For example, a passive observer that records ciphertexts has a different view from an actor that learns a traffic key. An actor that learns one traffic key has a different view from one that learns the root state from which later keys are derived. An actor that retains execution control may observe fresh secrets as they are generated.

A secure-channel architecture separates transport protection, authentication, and the application connection. The SSH architecture is a useful established example of layered responsibilities, although this book does not infer any deployed configuration from the protocol name. [S28] A conceptual NAZA layer must similarly state where it begins and ends.

The proposed model gives network control and internal exposure separate interfaces. This allows a theorem to tolerate message reordering while excluding persistent endpoint compromise, or to study recovery after a bounded snapshot while allowing active network interference. Such combinations are meaningful when written clearly.

A further distinction concerns physical side information. A model of entropy extraction might grant access to a quantum environment without granting ordinary software execution on the collector. Conversely, a software compromise may reveal a complete classical sample without requiring any quantum capability.

These capabilities should be chosen because they represent the intended question. They should not be weakened only because a candidate design fails. Revising the model can be legitimate, but the resulting claim must receive a new description and a separate comparison.

<!-- PAGE 3 -->
## Name the exposed state precisely
Status: PROPOSED

A key-exposure record should identify the secret's role, scope, and lifetime. “The key leaked” does not specify whether the record concerns a message key, a session root, an identity credential, a custody share, or the source material from which several keys were derived.

Message-key exposure may affect one ciphertext or a defined set of ciphertexts. Root-state exposure may affect a chain of descendants. Identity-key exposure may let a party appear authentic even after fresh confidentiality material is introduced. A custody-share exposure must be interpreted alongside the sharing threshold and the time over which other shares can be accumulated.

The proposed exposure object is

$$
X=(\text{kind},\text{scope},t_{\mathrm{start}},t_{\mathrm{end}},\text{retention}).
$$

The final field records whether the adversary retains copied information after active access ends. Ending access does not erase knowledge already acquired. Recovery arguments must work with that retained view.

Scope includes session and direction where appropriate. A sending key and a receiving key may have different lineage. A retained skipped-message key may remain usable after a fresh sendable epoch appears. Chapters 19 and 20 examine these temporal distinctions.

For a synthetic example, suppose a snapshot exposes the current sending chain but not the recipient's identity anchor. A later independently authenticated contribution might support a recovery argument under the selected ratchet theorem. If the identity anchor was also exposed, the same transition requires additional trust repair. The labels prevent these cases from being silently merged.

The value of this taxonomy is not bureaucratic detail. It identifies the smallest claim that could plausibly survive a particular failure, and it tells an evaluator which new material actually changes the adversary's knowledge.

<!-- PAGE 4 -->
## Keep secrecy and authority graphs separate
Status: DERIVED

Draw a graph whose edges describe derivation: a source block contributes to an extracted key, that key initializes a root, and the root produces message keys. This is a secrecy dependency graph. Exposing an ancestor may affect descendants according to the construction.

Now draw a different graph whose edges describe delegation: an issuer grants a recipient permission, the recipient narrows the grant, and a service accepts an authorized action. This is an authority graph. Knowledge of a secret may permit using an authority edge, but the two graphs are not identical.

Consider a booklet key that decrypts three records. Possessing the key reveals their content. It should not automatically authorize every action described in those records. The application must separately recognize an issuer, scope, budget, and current policy. Conversely, an authority token may permit an action without revealing every secret stored by the service.

The separation exposes useful design choices. A compartment may have broad read confidentiality but narrow effect authority. Another may reveal only a small aggregate while permitting a tightly scoped maintenance operation. A single “security level” cannot fully describe either arrangement.

A proposed combined claim should name how the graphs interact. For example, an effect may require both successful authentication under a particular lineage and a valid path of attenuated grants. Neither condition replaces the other.

A counterexample follows immediately: the system decrypts an authentic booklet and executes every embedded instruction without checking its grant. Content authenticity succeeds while authority confinement fails. The failure belongs to the graph connection, not necessarily to the encryption primitive. This distinction becomes central when the palette is given formal semantics in Chapter 13.

<!-- PAGE 5 -->
## Administrative boundaries count as dependencies
Status: PROPOSED

A diagram often places important functions in separate boxes: entropy collection, key custody, witness service, and application enforcement. The boxes show logical responsibilities. Whether they also reduce correlated failure depends on administration, recovery, software supply, and physical placement.

Suppose three custody services use different virtual machines but the same account can replace their software and restore their backups. The account is a shared control path. If the intended claim relies on three independent compromises, the diagram has omitted a decisive dependency.

The proposed review records administrative edges alongside cryptographic edges. An edge may mean that one identity can modify a service, enroll a key, recover a device, change a policy, or read retained state. These edges can matter even when no ordinary data message flows along them.

This does not imply that every component must have a different operator. Separation has cost, and some claims tolerate shared administration. The purpose is to align the architecture with the guarantee being discussed. A design can intentionally trust one administrator, but it should not count that administrator several times when estimating resilience.

Recovery pathways deserve particular attention. A carefully separated normal path may converge on one emergency credential. A witness that survives application rollback may still share the same backup restoration authority. A source collector may be physically separate while exporting all raw samples to one diagnostics system.

The research task is to find minimal sets of failures sufficient to invalidate a property. These sets are not security-bit estimates. They are structured counterexamples to assumed independence, and they guide the more detailed composition analysis in Chapter 33.

<!-- PAGE 6 -->
## Give the adversary explicit interfaces
Status: MIXED

A cryptographic experiment becomes auditable when each adversary capability is an interface with a defined response. An exposure interface returns specified state. A message interface delivers a chosen value. A challenge interface tests a protected secret or transcript. A corruption interface may change future behavior as well as reveal current information.

The distinction between learning and controlling is especially important. A snapshot can reveal a state while leaving subsequent honest computation intact. Persistent control can alter computation and observe fresh values. A recovery theorem for the first interface does not automatically cover the second.

Quantum-capable adversary models also distinguish local computation from access to interfaces in superposition. Published hybrid key-establishment research explicitly studies such differences. [S07] A statement that an adversary “has a quantum computer” is not a complete interface specification.

For the entropy chapters, the adversary's measurement on the specified side information is unrestricted. This is an information-theoretic setting. For computational primitives, the model ordinarily imposes an appropriate resource bound. The book keeps these choices separate instead of silently weakening entropy claims to match a computational adversary.

A useful proposed interface table includes the operation, its allowed timing, its returned data, and its effect on freshness. For instance, revealing a challenge message key may make that challenge ineligible, while revealing an earlier unrelated key may be permitted. The exact eligibility rule is part of the claim.

The goal is not to construct a complicated game for its own sake. It is to make two reviewers agree on which executions the theorem must cover. Once the interface is fixed, a counterexample can be evaluated against an actual rule rather than an intuition.

<!-- PAGE 7 -->
## A synthetic exposure timeline
Status: DERIVED

Consider an imaginary session with four events. At time zero, two healthy endpoints establish a secret. At time one, a snapshot reveals the sender's current root. At time two, the sender advances its state using only a public constant. At time three, an independently authenticated fresh contribution becomes available under a suitable protocol.

The event at time two changes the stored bytes but does not, by itself, introduce information unknown to the snapshot holder. If the update is a known deterministic function of the exposed root and public input, the adversary can compute the same update.

Write the update as

$$
R_{t+1}=f(R_t,P_t).
$$

If both arguments are in the adversary's view, the output is computable from that view. The statement concerns knowledge, not whether the output looks statistically irregular.

The event at time three is different because the model supplies a new secret contribution. Whether it establishes recovery depends on authentication, combination, exposure rules, and when the application begins using the resulting keys. Fresh input is a necessary ingredient in many recovery stories, but its mere presence is not an end-to-end proof. [S09]

Now add a delayed message protected by a previously exposed key. Its arrival after time three does not make its original encryption private again. The application must state whether it belongs to the protected recovered cohort and whether it may authorize a new effect.

This timeline demonstrates why a single epoch counter is an inadequate explanation. Generation, installation, sendability, acceptance, and effect commitment are separate events. A theory that names them can ask exactly which transition establishes the property it needs.

<!-- PAGE 8 -->
## Correlation changes failure arithmetic
Status: DERIVED

Suppose two components have failure events $F_1$ and $F_2$, each with probability 0.01 in a synthetic model. If independence is justified, the probability that both fail is 0.0001. If they always fail together, the probability is 0.01. The marginal numbers are identical in both models.

The relevant identity is

$$
\Pr(F_1\cap F_2)=\Pr(F_1)\Pr(F_2\mid F_1).
$$

Multiplication by the second marginal is justified only when the conditional probability equals that marginal. Different algorithm names, machine identifiers, or colors do not establish this equality.

A general bound using only the marginals is

$$
\Pr(F_1\cap F_2)\leq\min\{\Pr(F_1),\Pr(F_2)\}.
$$

This upper bound can be much less optimistic than an independence calculation. It also does not tell us how likely an endpoint or policy failure is. Those may be separate paths to the same system outcome.

For a fault tree with an endpoint event $E$ and a two-component failure path, the system event could be $E\cup(F_1\cap F_2)$. Its probability requires the relationship between $E$ and the other events. The tree is useful even when probabilities are unavailable because it identifies structural dependencies.

The proposed evaluation should therefore distinguish a topology claim from a probability claim. “These two contributions rely on different mathematical assumptions” is not the same statement as “their real-world failures are independent.” A source of shared randomness, implementation defect, administrator, or recovery mechanism may couple their outcomes.

Careful probability prevents architectural diversity from being translated into an unjustified numerical guarantee.

<!-- PAGE 9 -->
## Time horizons and availability premises
Status: MIXED

A safety claim states that an unacceptable event does not occur in the permitted executions. An availability claim states that useful progress occurs under specified conditions. Blocking every request can satisfy some safety properties while failing the purpose of the service.

For recovery, a horizon is essential. “Eventually” may be appropriate under eventual communication assumptions, but it does not supply a deadline. A finite bound requires explicit limits on the components that must finish: repair, key establishment, witness agreement, installation, and enforcement.

Suppose a synthetic sequential recovery process has deterministic bounds of two, three, and five seconds for three required stages. Their sum gives a conservative ten-second bound. If one stage has no finite bound, replacing it with an average from unrelated trials does not restore a universal deadline.

Probabilistic component bounds require their conditioning to be stated. A bound that holds under every relevant prior history can support a union-bound argument. An unconditional average may not support the same composition after an adversary steers the process into a difficult state.

Partitions expose an important tension. A disconnected resource cannot always know whether another part of the system has issued a new retirement event while also guaranteeing successful responses to every request. Consistency and availability claims need the appropriate network model. [S15]

This is why NAZA treats refusal, delayed completion, and successful recovery as distinct outcomes. A conservative refusal can preserve a freshness rule. It should be recorded as an availability cost, not disguised as completed recovery. The threat model must allow the reader to see both what remains protected and what service has temporarily stopped.

<!-- PAGE 10 -->
## Exercise: audit three trust arrangements
Status: DERIVED

Imagine three proposed custody arrangements. In arrangement A, three services run on separate machines under one administrator. In arrangement B, three administrators control separate services, but one recovery credential can replace all their keys. In arrangement C, administration and recovery are separated, but all services receive their random seed from one exposed source.

Which arrangement supports a claim of three independent secret contributions? None supports that claim merely from the stated facts. A shares operational control. B converges during recovery. C shares the source of the supposed uncertainty. Further evidence could change the assessment, but the diagram alone is insufficient.

Now suppose the intended property is narrower: any maintenance action must carry approvals from two distinct enrolled identities, and the service verifies both signatures. A, B, or C might implement that syntactic rule. Whether the two identities represent independent decision-making remains a separate organizational premise.

This distinction is the exercise's central answer. A verified quorum of names and a quorum of independent authorities are different claims. Both can be useful, but they need different evidence.

As a second question, add a network partition and require every resource to accept valid maintenance requests immediately while rejecting any credential retired elsewhere a moment earlier. Identify the missing premise. The resource needs some mechanism or timing assumption that supplies current retirement knowledge. Without it, the universal combination of requirements is not justified.

A repaired model could permit blocking, use a stated lease discipline, or limit the freshness claim. Each choice changes service behavior. The designer should select it because it fits the objective, then carry the selected assumption into every later theorem and evaluation.



# Chapter 03: Probability, entropy, and adversarial knowledge

<!-- PAGE 1 -->
## Probability describes a specified experiment
Status: ESTABLISHED

A probability belongs to an experiment, not to an object in isolation. A key may be random when generated, fixed after generation, and uncertain to an observer who lacks it. The phrase “the probability of the key” is incomplete until the sampling process and observer are named.

For a discrete random variable $X$, write $p(x)=\Pr(X=x)$. The probabilities sum to one across its possible values. An event is a set of outcomes, and its probability is the sum assigned to those outcomes. These simple definitions support the more specialized security quantities used later.

A synthetic example makes the distinction concrete. Suppose a source chooses one of sixteen values uniformly. Before seeing anything, an observer's best single guess succeeds with probability $1/16$. If a public message reveals which half contains the value, the observer now chooses among eight possibilities and succeeds with probability $1/8$. The source did not change; the observer's information did.

This is the reason security models carry a side-information variable. It may include public messages, retained state, a physical environment, or an adversary's own choices. Conditional uncertainty concerns what remains after those resources are available.

Different experiments also sample time differently. A value measured once per epoch and a value measured at an independently chosen calendar time need not have the same distribution. Chapter 21 uses this distinction to derive residual exposure.

The discipline throughout this book is to state what is sampled, what is conditioned on, and which event is counted. A correct formula applied to the wrong experiment can be more misleading than a visibly rough estimate.

<!-- PAGE 2 -->
## The chain rule explains dependence
Status: DERIVED

For events $A$ and $B$ with $\Pr(B)>0$,

$$
\Pr(A\mid B)=\frac{\Pr(A\cap B)}{\Pr(B)}.
$$

Rearranging gives the chain rule $\Pr(A\cap B)=\Pr(A\mid B)\Pr(B)$. Independence is the special case in which learning $B$ leaves the probability of $A$ unchanged.

Consider two binary source interfaces. Each returns a fair bit. If they are independent, their pair has four equally likely values. If the second always copies the first, only two pairs occur. Looking at each interface separately cannot distinguish these models because both marginal histograms are balanced.

A useful general factorization is

$$
\Pr(X_1=x_1,\ldots,X_n=x_n) = \prod_{i=1}^{n}\Pr(X_i=x_i\mid X_{<i}=x_{<i}).
$$

The expression records dependence through the conditional terms. Replacing every term with an unconditional marginal is an additional assumption, not an algebraic simplification available in every source.

This matters when an entropy collector combines devices, sampling channels, or time windows. Shared physical events, copied diagnostics, or a retained internal state can create dependence. The relevant question is how much new uncertainty each observation contributes after the earlier observations and adversary knowledge are included.

A model need not assume independence to be useful. It can instead state a bounded-memory process, a conditional transition law, or a theorem that handles an appropriate sequential dependence structure. What matters is that the claimed total uncertainty follows from that model.

The chain rule is thus a diagnostic tool. Whenever a design adds per-source entropy estimates, ask which conditional statement justifies treating those credits as new.

The answer may differ across operating conditions. Two collectors that are independent during normal sampling may become coupled during initialization or recovery, when they inherit the same retained state.

<!-- PAGE 3 -->
## Shannon entropy and guessing entropy answer different questions
Status: MIXED

Shannon entropy averages the information associated with outcomes:

$$
H(X)=-\sum_x p(x)\log_2 p(x).
$$

It is useful for many coding and information questions. A single-guess security question instead focuses on the most likely outcome. For a classical variable without side information,

$$
H_{\min}(X)=-\log_2\max_x p(x).
$$

The second quantity is min-entropy. Its operational connection to guessing extends to quantum side information, as discussed in Chapter 8. [S01]

For a biased coin with probability 0.9 of one outcome, Shannon entropy is about 0.469 bits, while min-entropy is about 0.152 bits. The latter reflects the adversary's 90% success on its best guess. Neither number is a defective version of the other; they answer different questions.

Now consider eight values. One has probability one half, and the remaining seven share the other half equally. Min-entropy is exactly one bit because the best guess succeeds half the time. Shannon entropy is

$$
H(X)=1+\frac{1}{2}\log_2 7\approx2.404.
$$

An eight-value alphabet therefore does not imply three private bits, and a substantial Shannon entropy does not imply that every outcome is difficult to guess.

For key extraction, the chosen theorem determines which entropy notion is required. Substituting a convenient entropy estimate because it has familiar units can invalidate the premise. The proposed entropy ledger consequently stores the definition, conditioning information, and smoothing convention alongside a number. A bare entry saying “2.4 bits” lacks the information needed to authorize a cryptographic release.

Units alone do not resolve this ambiguity. Every entropy quantity is measured in bits here, yet the corresponding operational tasks and mathematical assumptions remain different.

<!-- PAGE 4 -->
## Conditional guessing averages the right quantities
Status: DERIVED

When side information $E$ is classical, the optimal guessing probability is

$$
p_{\mathrm{guess}}(X\mid E) = \sum_e p(e)\max_x p(x\mid e).
$$

The observer first sees $e$, then chooses the best guess for that branch. The conditional min-entropy is the negative logarithm of this whole probability. It is generally not the average of the branch min-entropies.

Take a uniform bit $X$. With probability $q$, a record reveals the bit exactly; otherwise it reports only that no revelation occurred. The best success probability is

$$
p_{\mathrm{guess}}(X\mid E) = q+\frac{1-q}{2}.
$$

For $q=0.2$, the result is 0.6 and the conditional min-entropy is approximately 0.737 bits. Averaging the branch entropies would give 0.8 bits, which is a different quantity.

This example is useful because an operational report often mixes easy and difficult cases. A rare branch with substantial disclosure may matter more to guessing than an average-of-scores presentation suggests. The definition determines how branches combine.

A second distinction concerns conditioning on success. If an admission procedure accepts only certain cases, the key claim may concern the normalized accepted distribution rather than the original mixture. The acceptance event then belongs in the conditioning information. A separate abort-weighted criterion can be useful, but it must be identified explicitly.

The proposed research records therefore retain both the branch probabilities and the conditional claims. This prevents an apparently excellent aggregate score from being interpreted as an equally strong guarantee for every accepted result. Chapter 9 applies the distinction to variable output lengths.

<!-- PAGE 5 -->
## Deterministic transformations cannot manufacture private uncertainty
Status: DERIVED

Let a public deterministic function transform $X$ into $Y=f(X)$. An observer who guesses $X$ correctly can compute $Y$. Therefore the best success probability for guessing $Y$ is at least the success probability achieved by guessing the full input and applying the function.

The corresponding inequality is

$$
H_{\min}(Y\mid E)\leq H_{\min}(X\mid E).
$$

If the transformation is one-to-one on the relevant support and publicly invertible there, the two guessing problems carry equivalent information. If it merges several inputs, guessing the output may become easier.

This explains why a long representation is not automatically a rich entropy source. A short random seed can be expanded into a large, irregular-looking string. The string can be computationally useful, but an information-theoretic observer that guesses the seed can reproduce it. Deterministic random-bit generators and key-derivation functions address computational goals under their specified constructions. [S32, S26]

An LLM transformation follows the same accounting principle. If its output depends on a source block, public context, and sampling coins, then those inputs jointly bound the private uncertainty available to the output. Any private contribution from the sampling coins belongs to their own source account.

This does not make transformations pointless. Extraction can convert a suitable imperfect source into fewer nearly uniform bits. Formatting can improve interfaces. A cryptographic generator can provide efficient computational pseudorandomness. Each operation has a useful role when its claim is stated correctly.

The mistake is to count visible complexity, output length, or semantic novelty as additional physical entropy. The ledger proposed in Chapter 11 instead follows the uncertainty through every transformation and records what guarantee the output actually possesses.

<!-- PAGE 6 -->
## Independence gives an additive example
Status: DERIVED

Suppose twenty bits are independent and each equals its most likely value with probability 0.9. The most likely twenty-bit string has probability $0.9^{20}$. Its min-entropy is

$$
H_{\min}(X_1\ldots X_{20}) = -20\log_2 0.9 \approx3.040.
$$

Now change the experiment. Draw one biased bit once and repeat it twenty times. Every marginal remains the same, but the most likely entire string has probability 0.9. The total min-entropy is only about 0.152 bits.

The difference is not visible in the twenty separate bias estimates. It appears in the joint law. This is a small, exact counterexample to adding marginal entropy without an independence or conditional argument.

A third model could introduce partial dependence: the first bit is drawn once, and later bits sometimes copy it and sometimes receive fresh independent input. Calculating the joint guessing probability now requires the transition model. A single average correlation coefficient would not automatically provide the required bound.

The lesson is constructive. Instead of asking whether two sources “look different,” ask what conditional uncertainty remains after one source, the public transcript, and adversary knowledge are given. A well-supported lower bound on that remaining uncertainty can justify additional credit.

For sequential quantum sources, the corresponding reasoning is more subtle. Entropy-accumulation research supplies theorems for specified sequential conditions rather than a universal permission to add arbitrary local estimates. [S40] The NAZA proposal must match such conditions before importing a result. Chapter 10 treats this matching as an explicit proof obligation.

An empirical check can help reveal dependence, but failing to find it does not establish its absence against every adversary. Certification needs the declared model and its evidence.

<!-- PAGE 7 -->
## Smoothing changes the question carefully
Status: MIXED

An unsmoothed min-entropy statement directly constrains the optimal guessing probability of the specified state. Smooth min-entropy instead permits comparison with nearby states under a declared distance convention. This can produce useful finite-resource guarantees while allocating a small error to exceptional behavior.

The smoothing parameter is not a decorative confidence percentage. Its meaning depends on the distance and normalization conventions in the theorem. A rare disclosed branch can have a large effect on the actual guessing probability even when a nearby state has much greater min-entropy.

For that reason, the implication “smooth min-entropy is at least $k$, therefore actual guessing probability is at most $2^{-k}$” is not generally the statement to use. The extraction theorem translates the smooth premise into a final distance bound with the smoothing contribution included. [S03]

A simple conceptual example has a dominant branch that contains substantial uncertainty and a rare branch that reveals a value. Removing or modifying the rare branch changes the state slightly, but it also changes the best guessing strategy. The relevant final security budget must account for that difference.

This distinction shapes falsification. An experiment cannot refute a smooth certificate merely by finding actual guessing probability above the unsmoothed threshold. It must violate the stated smooth bound or the resulting complete output guarantee under the model.

The book's final-review process specifically corrected this ambiguity. The correction illustrates why precise definitions matter even when the displayed extraction formula is correct. A sound formula can be paired with an incorrect verbal interpretation. Both the mathematics and the language need to preserve the same experiment.

<!-- PAGE 8 -->
## Statistical confidence is another layer
Status: PROPOSED

An entropy theorem may assume that a source has a certain property. A statistical procedure may estimate whether observed data support that property. These are separate layers with separate errors.

Suppose a source model contains an unknown bias parameter. A confidence interval concerns the estimator's coverage under its sampling assumptions. An entropy lower bound derived from that interval concerns uncertainty under the chosen source and side-information model. An extractor then adds its own distance bound. None of these steps should disappear into one unexplained “confidence score.”

The proposed admission record distinguishes a model error, an estimation failure event, and an extraction error. The model may fail because its independence or environmental-access assumptions are wrong. The estimator may fail even when the model is correct. The extractor guarantee may be exact conditional on a premise that was not actually established.

Adaptive observation introduces another distinction. A confidence statement designed for one fixed sample size is not automatically valid if the procedure examines the data repeatedly and stops when it likes the result. Time-uniform confidence sequences address specified sequential estimation problems. [S39] Applying them to private entropy still requires a bridge from the estimated quantity to the relevant conditional entropy.

A well-designed research experiment reports these layers separately. It states the source family, the sampling rule, the accepted outputs, and the security budget. Sensitivity analysis can then ask how the result changes if correlation or observation error is larger than expected.

This layered account is more informative than a single percentage because it identifies which assumption a new measurement or theorem would need to strengthen.

<!-- PAGE 9 -->
## Combining error events without assuming independence
Status: DERIVED

If a system has failure events $F_1,\ldots,F_m$, the union bound states

$$
\Pr\left(\bigcup_{i=1}^{m}F_i\right) \leq \sum_{i=1}^{m}\Pr(F_i).
$$

No independence assumption is needed. The bound can be loose, but it remains useful when each event probability has been established in the same relevant experiment.

For a synthetic example, suppose three explicitly defined failure events have probabilities at most $10^{-6}$, $2\times10^{-6}$, and $10^{-7}$. Their union is at most $3.1\times10^{-6}$. This arithmetic says nothing about omitted events, such as a source-model violation that was never bounded.

Cryptographic advantages require additional care. An advantage is often a difference between probabilities in two experiments, not simply a failure event in one experiment. Combining advantages can be justified by a hybrid argument or another reduction, but writing a sum does not supply that argument.

Similarly, a recovery-time bound conditioned on a difficult history must be compatible with the history generated by previous stages. An unconditional marginal statement may not support the desired composed guarantee.

The proposed book-wide rule is therefore to attach every error term to its experiment and conditioning. A number should enter a total only through a stated logical step. This prevents the appearance of precision from outrunning the actual proof.

The same rule applies to benefits. One cannot multiply small failure probabilities merely because components have different names, or add key lengths because several keys appear in a diagram. Probability and entropy arithmetic follow models, not visual abundance.

A transparent calculation should therefore show both included terms and unbounded premises. The latter are limitations of the argument, not numerical errors that can be rounded away.

<!-- PAGE 10 -->
## Exercise: count uncertainty after disclosure
Status: DERIVED

A source chooses a uniform four-bit string $X$. Before release, it publishes the parity of all four bits. How much min-entropy remains against an observer who sees only that parity?

Each parity value is consistent with eight equally likely strings. The best guess succeeds with probability $1/8$, so the conditional min-entropy is three bits. The public message has removed one bit of uncertainty in this particular experiment.

Now suppose the source publishes the entire string on one out of four independently selected trials and otherwise publishes only parity. The observer knows which case occurred. Its guessing probability is

$$
p_{\mathrm{guess}} = \frac{1}{4}+\frac{3}{4}\cdot\frac{1}{8} = \frac{11}{32}.
$$

The resulting conditional min-entropy is approximately 1.541 bits. Averaging zero bits for the revealed branch and three bits for the other branch would give 2.25, which is not the conditional min-entropy defined through guessing.

Finally, suppose a collector accepts only the parity-only branch. On the normalized accepted distribution, three bits remain. Acceptance occurs with probability three quarters. A claim about accepted outputs and an abort-weighted claim can now be formulated, but they are different statements and should be reported separately.

This exercise connects the chapter's main distinctions: public transcript, conditional guessing, branch selection, and the difference between averaging scores and averaging success probabilities. It also explains why an entropy ledger cannot store only the original source alphabet or raw output length.

Chapter 4 turns to authenticated encryption. There, the relevant key premise is supplied to a computational construction, and the protocol acquires additional obligations about nonces, framing, context, and acceptance.



# Chapter 04: Authenticated encryption and message structure

<!-- PAGE 1 -->
## The authenticated-encryption interface
Status: ESTABLISHED

Authenticated encryption with associated data takes a secret key, a nonce, a plaintext, and associated data. It produces a ciphertext containing the protected representation and the information needed to check authenticity. Decryption either returns a plaintext or reports failure under the specified interface. [S25]

A compact notation is

$$
C=\operatorname{Enc}(K,N,M,A).
$$

Here $K$ is the key, $N$ the nonce, $M$ the message, and $A$ the associated data. The notation does not establish a security theorem by itself. The chosen construction supplies requirements on lengths, nonces, key generation, invocation limits, and adversary behavior.

The associated-data input allows a protocol to authenticate context without encrypting that context through this operation. A recipient may need a version, direction, or message index to interpret the ciphertext. Binding those fields can prevent an authentic object from being silently reinterpreted in another context.

However, a valid tag does not decide whether an action is permitted. It establishes a cryptographic relationship among the supplied inputs under the construction's assumptions. The application must still check identity, authority, freshness, and semantic validity.

For NAZA, authenticated encryption is therefore a building block in a larger acceptance rule. It protects the booklet representation and binds relevant context. It does not supply the complete meaning of the booklet or the durable record of whether an action has already been consumed.

This chapter develops the obligations surrounding that interface. The aim is to preserve the primitive's premises while connecting its output to a precisely defined message, session, and application event.

<!-- PAGE 2 -->
## Associated data must have an unambiguous meaning
Status: PROPOSED

Suppose a protocol authenticates the text formed by joining two fields. The pair “ab” and “c” produces the same concatenated bytes as “a” and “bc” unless boundaries are represented. Authenticating ambiguous bytes cannot establish which semantic pair was intended.

The proposed context encoding is injective over valid objects. That means distinct valid tuples produce distinct encodings. Length prefixes, fixed-width fields, or another canonical scheme can supply this property when their complete parsing rules are defined.

A booklet context might include the protocol version, algorithm suite, namespace, issuer, recipient, session, direction, epoch, and action identity. The selected list depends on which substitutions would change the intended meaning. Each field must have one defined representation.

Associated data need not be public in every surrounding architecture, but this encryption operation does not conceal it merely because it authenticates it. Sensitive provenance or a low-entropy fact should not be exposed through a public field without considering that disclosure. A hash of a small predictable set of values can also reveal which value was used through comparison.

Context binding is useful because it connects bytes to semantics. It remains distinct from policy evaluation. An authentic context declaring “maintenance” does not establish that the issuer may perform maintenance on every resource.

A good design review therefore asks two questions: can the same authenticated bytes be interpreted differently, and can a correctly interpreted object request an effect outside its grant? The first concerns encoding and binding. The second concerns authority. Chapters 6 and 13 pursue the two questions separately before connecting them again.

<!-- PAGE 3 -->
## A conservative nonce profile
Status: MIXED

For the nonce-based booklet profile considered here, impose a conservative operational invariant: each actual encryption invocation uses a key–nonce pair that has not been used by another invocation. This requirement covers concurrent processes, directions, sessions, epochs, replicas, and recovery after a crash.

GCM specifies crucial requirements concerning initialization values and keys, including a probabilistic uniqueness requirement and construction-specific limits. [S24] The absolute per-invocation rule above is the deliberately conservative NAZA profile; it should not be mistaken for a verbatim statement of every authenticated-encryption standard.

A message index can help allocate nonces, but an index is only useful within its key scope. Two replicas starting at index zero under the same key have not established uniqueness. A new epoch label in associated data also does not change the key–nonce pair.

The conceptual allocator must therefore define ownership and durability. A range may belong to one sender, or each independently used context may obtain a separately derived key under an appropriate construction. Any such choice needs a complete argument about collisions, state reuse, and rollback.

Retransmission is a separate operation. Sending stored ciphertext again does not require a second encryption invocation. If the system instead recomputes encryption after losing track of allocation state, it must preserve the chosen invariant. When it cannot establish whether a pair was consumed, abandoning the context and establishing a fresh one is the conservative response.

This is a state-management obligation connected to cryptography. The ciphertext can appear perfectly well formed while the generation process has already violated the premise on which its guarantee depends.

<!-- PAGE 4 -->
## A numerical nonce-collision model
Status: DERIVED

A synthetic calculation illustrates why nonce generation rules require a budget. Suppose a key is used for $n$ invocations and each nonce is sampled independently and uniformly from $b$ bits. Any particular pair of invocations collides with probability $2^{-b}$.

There are $n(n-1)/2$ pairs. A union bound gives

$$
\Pr(\text{any collision}) \leq \frac{n(n-1)}{2^{b+1}}.
$$

For $b=96$ and $n=2^{20}$, the bound is slightly below $2^{-57}$. This is an arithmetic result under independent uniform sampling, not a claim that an actual generator satisfies those premises.

The calculation also does not replace the selected encryption scheme's complete usage limits. Message lengths, authentication tags, total processed blocks, and other construction-specific conditions may contribute separate restrictions. A nonce-collision estimate is one part of a profile.

Deterministic allocation changes the model. A durable counter within an exclusively owned key scope can make uniqueness an invariant until its range is exhausted. Its difficulty is then preserving state across concurrency and recovery rather than estimating random collisions.

These approaches have different failure dependencies. Random allocation depends on the generator and its independence assumptions. Counter allocation depends on exclusive ownership and durable progress. A design can combine techniques, but it must state what each technique contributes.

The broader lesson is that a long nonce field is not a complete explanation. The field's generation process, invocation count, key scope, and restoration behavior determine whether the mathematical premise describes the actual sequence of operations.

The collision model should also identify when a key's invocation count resets. A renamed session does not reset that count if the underlying key continues to serve the same allocation domain.

<!-- PAGE 5 -->
## Correctness and authenticity are distinct checks
Status: MIXED

Correctness asks whether honest decryption recovers the intended plaintext when the required inputs are supplied. Authenticity asks whether an adversary can cause acceptance of an object outside the permitted cryptographic experiment. A successful round-trip test addresses an instance of the first question, not a universal answer to the second.

A protocol must also define what happens after failure. The conceptual recipient should avoid treating a partially parsed or unauthenticated prefix as an authorized instruction. The application state transition should occur only after the required checks for that object have completed.

Failure does not diagnose its own cause. It may indicate corruption, mismatched context, an incorrect key, an unsupported version, or an invalid object. An external error message should be designed for its declared observation model rather than assumed harmless. This book does not provide an attack procedure; it treats visible failure behavior as part of the transcript that a confidentiality argument may need to cover.

Consider a synthetic service that logs the first decrypted field before checking the full object. Even if the encryption library eventually rejects the object, the log may have created an application effect that the acceptance model omitted. The discrepancy is between the modeled boundary and the implementation's behavior.

The proposed rule is to define an admission event with exact prerequisites and then connect subsequent effects to that event. Correct parsing, cryptographic verification, and policy evaluation should have recognizable places in the trace.

This keeps an attractive primitive-level property from being stretched into a claim about behavior that occurs before or outside the primitive's acceptance boundary.

<!-- PAGE 6 -->
## Chunking creates a completeness obligation
Status: PROPOSED

Large booklets may be divided into chunks for storage or transport. Each chunk can be authenticated while the overall object remains incomplete. The receiver must therefore distinguish valid membership from complete assembly.

Let a preliminary descriptor $D$ name the booklet, total length, chunk count, and parsing version. Encrypt each indexed chunk with context that binds $D$ and its index. Then commit to the resulting indexed ciphertexts in a final manifest. A signature over the manifest can authenticate the complete intended object.

The ordering matters. If the root commitment depends on the final ciphertexts, placing that same root inside the inputs needed to create those ciphertexts creates a circular definition. The preliminary descriptor and final commitment separate these stages.

A recipient verifies that every required index occurs exactly once, the aggregate lengths match, each chunk authenticates, and the assembled object parses under the declared schema. It does not execute a valid prefix merely because that prefix carries correct tags.

For an imaginary three-chunk booklet, receiving chunks zero and two proves neither that chunk one is empty nor that it is unnecessary. The descriptor decides what completeness means. If chunk one contains a restriction or an action boundary, omitting it changes the semantics.

The proposed framing contract consequently binds completeness to admission. Streaming may still be possible, but any streaming execution rule needs its own semantics and proof. It cannot inherit the all-or-nothing booklet guarantee while allowing effects before complete acceptance.

Chunking is an engineering choice that creates additional structure. Its value comes from a precise assembly and authorization contract, not from making the ciphertext physically larger.

<!-- PAGE 7 -->
## An authentic message can still be stale
Status: MIXED

A ciphertext can be authentic under its original context and nevertheless be unacceptable now. Its grant may be spent, its credential generation retired, or its policy version superseded. These are freshness and lifecycle questions.

Authenticated encryption does not generally maintain the receiver's application history. HPKE similarly places important ordering, replay, and application responsibilities outside the primitive interface. [S06] A larger protocol must decide how duplicate or delayed objects are treated.

One possible rule assigns every action slot a stable identity and stores durable consumption state. A duplicate ciphertext then refers to the same slot. Giving a retransmission a fresh transport wrapper should not create a new action allowance.

Time-based validity has its own assumptions. A signed expiry is meaningful only with a defined clock model and interpretation of boundaries. An epoch-based rule needs a reliable statement of the relevant generation. Neither a timestamp nor an increasing number proves that all resources have installed the corresponding policy.

The proposed acceptance predicate therefore contains several terms:

$$
\mathrm{Accept} = \mathrm{AuthOK}\wedge\mathrm{PolicyOK}\wedge\mathrm{FreshOK}.
$$

This expression names categories of obligations rather than proving them. Each term needs an operational definition that survives concurrency and failure.

A useful counterexample is an old but valid booklet accepted after its parent budget was exhausted. The cryptographic authentication can be correct while the application rule is wrong. Correctly diagnosing that failure prevents unnecessary invention of a new cipher when the missing mechanism is durable authority accounting.

Chapters 17, 18, and 24 carry this distinction to the actual point where effects commit.

<!-- PAGE 8 -->
## Derive keys for roles with explicit domains
Status: MIXED

A system may need separate keys for sending, receiving, storage, or a particular booklet. Key derivation can turn established secret material into role-specific outputs under a specified construction. HKDF is an established extract-and-expand construction, and NIST provides guidance for key derivation in key-establishment settings. [S26, S33]

The proposed context for a derived key includes its role and scope. A conceptual expression is

$$
K_c=\operatorname{KDF}(S,\operatorname{Encode}(c)).
$$

The secret input is $S$, and $c$ is a canonical context. The expression is not a new KDF specification. It denotes the use of an approved construction with the exact input treatment and security argument that construction requires.

Domain labels help prevent an output intended for one purpose from being confused with another. They should identify both semantic role and relevant protocol version. Two distinct meanings must not accidentally use the same encoded label.

Derivation does not create new physical entropy credits. If a source supplied one block of private uncertainty, deriving many keys from it does not mean the source produced independent fresh physical events. Computational security can support many derived outputs under appropriate assumptions, but the entropy ledger must retain their common ancestry.

That ancestry also matters after exposure. Learning a derivation root may affect many descendants. Learning one appropriately separated child key may have a narrower consequence, depending on the construction and exposure model.

The proposed architecture records both facts: the useful computational separation of roles and the shared dependency on their root. This enables a recovery plan to replace the right ancestor rather than merely rename a compromised descendant.

<!-- PAGE 9 -->
## Encryption ends at an interface boundary
Status: PROPOSED

A ciphertext travels through a system that includes buffers, parsers, logs, queues, caches, and effect services. The encryption theorem does not automatically describe every component that touches plaintext before encryption or after decryption.

For NAZA, this boundary should be explicit. An authorized plaintext may be available to a recipient that legitimately acts on it. The claim can constrain the recipient's permitted effects and information flow, but ordinary encryption cannot make already disclosed plaintext unknown to that recipient.

Metadata may also remain visible. Message length, traffic timing, selected algorithm, or recipient identity can convey information even when payload confidentiality holds. Chapter 31 defines a separate leakage question for those observables.

A proposed interface contract lists what leaves the encryption boundary: authenticated plaintext, authenticated context, a failure result, and any declared metadata. It then specifies which later component may consume each item. Sensitive context should not migrate into a public log simply because it arrived as associated data or as a convenient diagnostic string.

The same contract should state which preprocessing changes the plaintext. Compression, normalization, and schema translation can alter lengths and semantics. Their behavior belongs to the surrounding model. An exact encoding at one layer is insufficient if another layer silently interprets the result differently.

This perspective keeps the architecture focused. Authenticated encryption is a powerful, well-defined mechanism. The research opportunity is to connect it to constrained authority and lifecycle enforcement while preserving its premises. Expanding the claims of the primitive itself is less useful than proving the behavior of the complete boundary around it.

<!-- PAGE 10 -->
## Exercise: a restored sender
Status: DERIVED

An imaginary sender encrypts booklet chunks under one key and a counter-based nonce allocation rule. It durably stores a snapshot at counter 40, later encrypts several chunks, and then restores that snapshot after a crash. A designer proposes adding a new display color to the associated data before resuming from counter 40.

Does this restore the chosen nonce invariant? No. The same key and nonce values may be used in new encryption invocations. Changing associated data or presentation does not change that pair. The conservative profile requires allocation state that cannot repeat, a separately established fresh key context, or another justified construction with its own guarantee.

Now suppose the sender retains the previously produced ciphertext and merely sends those bytes again. This is retransmission, not a new encryption invocation. The receiver must still handle replay at the application layer, but the generation event has not been repeated.

A second question concerns an authentic three-chunk booklet. The receiver obtains two chunks and sees that both tags verify. May it execute the first action before the third chunk arrives? Under the proposed complete-booklet contract, it may not. Membership and authenticity of the received pieces do not establish completeness or the final action semantics.

Finally, suppose the full booklet passes all checks but the grant is already spent. Cryptographic validity remains true while application acceptance should be false. The right correction is to enforce the consumption rule at the defined boundary.

These examples show how several independent conditions can fail around a sound primitive. The next chapter examines another composition boundary: the relationship between post-quantum primitives, hybrid constructions, and authenticated protocols.



# Chapter 05: Post-quantum primitives and hybrid composition

<!-- PAGE 1 -->
## Separate the jobs performed by primitives
Status: ESTABLISHED

A key-encapsulation mechanism helps two parties establish shared secret material. A digital signature authenticates a signed statement under an enrolled verification key. Authenticated encryption protects a message and associated context under a shared key. These are different jobs, even when one protocol uses all three.

NIST FIPS 203 specifies ML-KEM, with parameter sets named ML-KEM-512, ML-KEM-768, and ML-KEM-1024. FIPS 204 specifies ML-DSA, while FIPS 205 specifies the stateless hash-based signature scheme SLH-DSA. [S21, S22, S23] The standards identify concrete constructions and parameters; their names should not be used as interchangeable labels for every mechanism in the same family.

The NAZA research question is how to connect these jobs while retaining their assumptions. A secret established by a KEM still needs a binding to the intended peer and protocol. A valid signature still needs an interpretation under local policy. An authenticated ciphertext still needs replay and lifecycle rules.

Increasing one parameter does not solve every system problem. A stronger key-establishment assumption does not repair an overly broad authority grant. A larger signature does not establish that a witness statement is current. A longer ciphertext does not prevent an endpoint from copying plaintext.

This division of responsibilities creates useful freedom. The architecture can evolve its custody policy, booklet semantics, or recovery contract while keeping a well-defined primitive boundary. Conversely, a primitive can be replaced only after the surrounding protocol has accounted for the new construction's requirements.

The chapter develops this composition problem as a research discipline. It does not propose an unreviewed arithmetic modification and declare it superior to established cryptography.

<!-- PAGE 2 -->
## Quantum capability is a model choice
Status: MIXED

Quantum algorithms change the complexity of particular computational problems. Shor's work gives polynomial-time quantum algorithms for factoring and discrete logarithms, while Grover's search result provides a quadratic query improvement for an unstructured search setting. [S35, S36] These results do not imply one universal speedup for every task or an ability to read arbitrary future events.

For protocol analysis, the adversary model must say when quantum computation is available and how the adversary interacts with interfaces. Local quantum processing of recorded classical data is different from making superposition queries to a modeled oracle.

This distinction matters when importing a proof. A result for classical queries to an idealized function may not automatically cover quantum queries. Conversely, a standard-model result against a specified quantum adversary should not be described as requiring a random oracle merely because the subject is post-quantum cryptography. Hybrid research explicitly distinguishes such models. [S07]

The proposed manifest for a primitive therefore records both its mathematical assumption and its adversary interface. It also records whether security is intended during the session, after the session, or after a future increase in computational capability.

A useful mental exercise is to separate computational power from observation. An extremely capable adversary cannot infer a secret excluded by an information-theoretic model without some source of information. An ordinary adversary that obtains a plaintext copy need not solve the underlying cryptographic problem.

For NAZA, the goal is a claim matched to a declared exposure model. “Quantum resistant” is a valuable category, but it does not remove the need to specify authentication, retained state, public leakage, and the exact experiment being protected.

<!-- PAGE 3 -->
## What a robust combination tries to preserve
Status: MIXED

A hybrid construction combines contributions so that a useful security property can survive failure of one component under stated conditions. The word “hybrid” describes an intention; a robust-combiner theorem establishes whether a particular construction achieves it.

A conceptual exchange may obtain secrets $S_1$ and $S_2$ from two mechanisms and feed them into a combiner. The important questions include whether the adversary can influence either input, whether the inputs are correlated, what auxiliary information is available, and which ciphertexts or identities must be bound.

Published work studies concrete KEM combiners and authenticated key-exchange constructions under distinguished quantum adversary models. [S07] NAZA should select an exact result whose conditions match the proposed use, then identify the additional protocol obligations surrounding it.

A proof target might have the shape

$$
\operatorname{Adv}_{\mathrm{system}} \leq \min_i B_i+\epsilon_{\mathrm{composition}}.
$$

Here $B_i$ denotes a reduction bound associated with a surviving component. The expression is only a target until the games, reductions, losses, and composition term are defined. It is not a theorem that arbitrary concatenation satisfies this inequality.

A robust combination also does not guarantee administrative independence. Both components may use the same random source, library process, or identity enrollment path. If one shared failure exposes all necessary secrets, the intended diversity may not help against that failure.

The proposed architecture therefore keeps two records: the theorem dependency of the cryptographic combination and the operational dependency of its implementation and custody. The records answer different questions, and both are needed before describing the system as resilient to a component's failure.

<!-- PAGE 4 -->
## A uniform-input counterexample
Status: DERIVED

Let $S_1$ be a uniformly random string of length $\lambda$, and set $S_2=S_1$. Each component is marginally uniform. Yet their exclusive-or is fixed:

$$
S_1\oplus S_2=0^\lambda.
$$

The example is deliberately simple. It demonstrates that good-looking marginal inputs do not establish the security of a combination. Their relationship matters.

If instead $S_1$ is uniform and independent of an arbitrary $S_2$, then the exclusive-or is uniform when viewed without additional information that destroys that premise. The same algebraic operation therefore has different consequences under different joint models.

This does not specify a secure KEM combiner. An active protocol must also account for adversarial ciphertexts, validation, chosen inputs, authentication, and the complete transcript. A toy uniformity calculation is a useful local fact, not a replacement for the relevant security game.

Now consider a purported improvement that repeatedly transforms the two inputs before combining them. If every transformation is public and deterministic, it cannot repair the absence of a justified joint premise merely by becoming complicated. It may change the construction, but the new construction requires a new argument.

The counterexample suggests a practical research method. Before analyzing computational hardness, inspect extreme allowed correlations: identical inputs, shared seeds, predictable contributions, or one contribution selected after another becomes known. If the theorem excludes a case, the implementation must establish that exclusion.

This approach can eliminate an attractive but unsupported design early. It also helps identify what genuine diversity would mean: a property of the joint experiment and its control paths, not a count of algorithm names.

<!-- PAGE 5 -->
## Key establishment still needs peer agreement
Status: PROPOSED

Two parties can obtain equal secret bytes while disagreeing about who participated, what protocol was negotiated, or which session those bytes belong to. A useful secure-channel claim must bind the key to the intended identities and context.

The proposed session record includes the roles, enrolled peer identities, offered suites, selected suite, public contributions, session identifier, and relevant policy version. Authentication should cover the canonical representation of the required transcript. Key confirmation, when part of the selected construction, should refer to that same context.

This creates several distinct claims. Agreement on a key is one. Agreement on the peer and transcript is another. Authorization to use that authenticated channel for a particular effect is a third. The application should not collapse them into a single Boolean called “secure.”

Consider a synthetic service that accepts a channel established with a legitimate credential but assigns it the privileges of a different local account. The cryptographic exchange may have worked as specified while the account binding failed. The flaw belongs at the identity-to-policy boundary.

A proposed authenticated key-exchange theorem must consequently define sessions and their matching relation. It must also state which key or credential disclosures preserve freshness. If the identity credential is stolen, a new confidentiality contribution alone may not repair the identity claim.

The research opportunity is to make these dependencies explicit enough for later composition with booklets. A booklet should inherit the authenticated context it actually received, then apply its own narrower authority checks. Chapter 6 develops canonical transcripts and enrollment so that this inheritance has a precise meaning.

<!-- PAGE 6 -->
## Multiple signatures need one verification policy
Status: PROPOSED

A design may require several enrolled signatures on a statement. The intended benefit is that a surviving required authentication path can still prevent an unauthorized statement from being accepted under the appropriate model. The verification policy must be explicit.

An AND policy requires every specified signature. An OR policy accepts any permitted signature. These policies have different resilience and availability properties. Quietly falling back from AND to OR after a verification failure changes the claim.

The signed content must also be the same semantic statement. If one signature covers the action while another covers only a loosely related identifier, their combination may not establish joint approval of the complete request. Canonical context, identity enrollment, and policy version belong in the definition.

This book does not present a generic threshold version of ML-DSA by combining ordinary signatures or dividing a key. Independent signatures and threshold cryptography are different constructions. Chapter 23 treats custody and approval thresholds separately.

A small example illustrates the operational cost. Suppose a policy requires three signatures and one authority is unavailable. The policy can preserve its safety rule by refusing the request, but successful availability has decreased. A documented emergency policy may exist, yet it must be treated as a different authorization path with its own assumptions.

The proposed research record therefore includes the verification formula, the eligible roster, the lifetime of credentials, and the treatment of changes. Counting signatures is insufficient when old stolen keys remain usable or when one administrator controls all signers. Cryptographic authenticity and independent approval remain related but distinct claims.

<!-- PAGE 7 -->
## Algorithm agility needs bounded choices
Status: PROPOSED

An adaptable system needs a way to change algorithms, parameters, and formats. Unrestricted negotiation, however, can make the actual security claim depend on an unexpected choice. The useful research question is how to permit evolution while preserving a precise set of acceptable states.

The proposed suite manifest names the exact algorithms, versions, parameter sets, encodings, key roles, and mandatory verification steps. It also names which combinations are allowed. A list of individually approved primitives does not establish that every possible combination is supported.

Both offers and the selected result should be bound into the authenticated transcript where the chosen protocol requires it. This lets the parties agree on what was proposed and what was used. Local policy still decides whether the result is acceptable for the intended operation.

A synthetic example has two allowed suites: one for short-lived observations and one for high-consequence custody. An authentic negotiation of the observation suite does not authorize the custody action. The operation's policy must constrain the acceptable suite and context.

Version changes also affect parsing. A field that has one meaning in a newer schema must not be interpreted under an older schema merely because the bytes authenticate. Unknown mandatory fields should have a defined rejection rule rather than disappear silently.

Agility therefore resembles controlled language evolution. New words and rules can be introduced, but participants must agree on the grammar and on which sentences carry authority. The architecture gains flexibility when those boundaries are explicit, and it loses clarity when every compatibility fallback is treated as equivalent security.

<!-- PAGE 8 -->
## A hypothetical reduction budget
Status: DERIVED

Suppose, purely for illustration, that a future composition theorem supplies two alternative reduction bounds for surviving components: $B_1=10^{-9}$ and $B_2=4\times10^{-8}$. Suppose the same theorem bounds its remaining terms by $3\times10^{-10}$ in the declared experiment.

If the theorem genuinely permits taking the better surviving bound, the arithmetic is

$$
\epsilon_{\mathrm{total}} \leq 10^{-9}+3\times10^{-10} = 1.3\times10^{-9}.
$$

These numbers are invented inputs to a worked calculation. They are not measurements or security estimates for ML-KEM, ML-DSA, or NAZA.

The useful point is what the calculation requires. The reduction bounds must use compatible resource limits and advantage conventions. The component identified as surviving must meet the theorem's premise. The remaining terms must cover the relevant authentication and transcript obligations. A missing endpoint assumption cannot be inserted as zero merely because it lacks a numerical estimate.

If only the second component's premise is supported, the first value is unavailable. If the theorem supplies a maximum rather than a minimum, or a multiplicative loss, the arithmetic changes. The exact theorem determines the expression.

This is why a security dashboard should distinguish a supplied bound from an unproved target and an unknown premise. Numerical formatting can make all three look equally authoritative.

A mature research comparison would publish the complete reduction budget, its assumptions, and its unresolved dependencies. That record is more useful than a single impressive number because it tells a reviewer precisely which improvement would strengthen the conclusion.

The comparison should also retain the adversary's allowed running time and query count. A bound obtained for a smaller resource budget is not automatically valid for a larger one.

<!-- PAGE 9 -->
## Confidentiality has a lifetime
Status: PROPOSED

A secret may need protection beyond the duration of the session that carried it. A design question can therefore include an adversary who records a transcript now and gains additional computational capability later. This is a model of changing resources over time, not a claim about a particular current adversary.

The relevant horizon depends on the information. A short-lived operational value may lose significance quickly. A long-lived confidential record may remain sensitive after the session credentials have been retired. Key rotation affects future use of credentials; it does not automatically change the protection of every previously recorded ciphertext.

The proposed lifecycle map records which construction protects each stored or transmitted object and for how long the claim is intended to hold. It also distinguishes the exposure of long-term authentication keys from the later recovery of historical session secrets.

Forward secrecy, post-compromise recovery, and long-term computational assumptions answer related but different questions. A system should not use one term as a substitute for all three. Chapters 19 and 20 define the relevant exposure and recovery cohorts.

For research planning, this map helps prioritize dependencies. A primitive used only for a replaceable short-lived operation may have a different migration urgency from one whose failure reveals a durable archive. The comparison requires actual requirements, not merely a ranking of algorithm names.

The book's theoretical architecture consequently treats cryptographic selection as one part of a broader temporal contract. It asks what was protected, against which resources, during which interval, and after which exposures. Those coordinates make future changes assessable without rewriting the meaning of past claims.

<!-- PAGE 10 -->
## Exercise: identify the missing composition argument
Status: DERIVED

A proposed channel uses two key-establishment mechanisms and combines their outputs through an unpublished function. It authenticates the result with one credential and then accepts any booklet sent through the channel. The designer argues that two mechanisms and a large parameter set make every command more secure.

List the missing arguments. First, the unpublished combiner needs a theorem for its actual input and adversary model. Second, the key must be bound to the intended peer and transcript. Third, the authentication credential must meet the exposure assumptions. Fourth, the channel's authenticity does not establish the authority of every booklet action.

Now suppose the combiner is replaced by an exact published construction with a matching proof. Which gaps disappear? The supported primitive-combination gap may be resolved. Identity binding, enrollment, application authorization, replay, and effect commitment still require their own arguments.

A further variation requires two signatures but accepts one when the other signer is offline. The fallback implements a different policy. It may be a deliberate availability choice, but it cannot be described as preserving the original requirement that both authorities approve.

The exercise's answer is a sequence of claim boundaries rather than a recommendation to accumulate more algorithms. The design becomes stronger when each boundary has a justified rule and the rules compose.

For an original research project, the next useful artifact would be an assumption manifest and a precise theorem target. It should show which established result covers each primitive, which protocol properties remain to prove, and which operational premises require evidence. Chapter 6 supplies the identity and transcript vocabulary needed to write that target.



# Chapter 06: Identities, transcripts, and negotiation

<!-- PAGE 1 -->
## A name is a reference to a principal
Status: PROPOSED

A protocol exchanges keys and messages that people interpret through identities: a service, organization, device, or account. The link between key and intended principal is part of the security architecture.

A public key alone is a verification object. It becomes an identity reference when a trusted enrollment process associates it with a principal and a permitted role. The same key may be recognized differently by different local policies. A globally unique-looking identifier does not settle those policies.

The proposed NAZA identity record includes the principal, credential generation, allowed roles, enrollment authority, validity conditions, and revocation interpretation. The record should distinguish a human-readable display name from the canonical identifier used in authenticated messages.

This separation helps avoid a subtle mistake: treating successful cryptographic verification as agreement about an application's account. A signature can verify under one enrolled key while the application accidentally assigns the permissions of another principal. The cryptographic and semantic mappings must be connected deliberately.

Existing secure-channel architectures separate authentication and application connection responsibilities. SSH provides a concrete layered framework for understanding that distinction, without implying anything about the configuration of a particular deployment. [S28, S30]

The research objective is a chain that a reviewer can follow: this credential belongs to this enrolled principal, this session authenticates that principal under this context, and this action is permitted by this narrower grant. Every link has a defined rule and a corresponding failure case.

The chapter develops the transcript and negotiation structure needed to preserve that chain as algorithms, sessions, and credentials evolve.

<!-- PAGE 2 -->
## Enrollment is the beginning of authentication
Status: PROPOSED

Authentication cannot establish an identity from no trusted starting point. A verifier needs some rule for recognizing credentials, whether it is a pinned key, an enrolled authority, an independently verified record, or another explicitly trusted mechanism.

The proposed enrollment process is modeled as a state transition that associates a canonical principal with a credential generation and role. It has its own authorization conditions. A valid signature from a newly introduced key cannot authorize that key's enrollment merely by referring to itself.

Replacement requires similar care. If an old identity credential is known to be compromised, using only that credential to approve its successor does not establish a fresh identity path against the holder of the stolen credential. Recovery needs an uncompromised trust anchor or independent reverification under the chosen model.

This is a structural observation, not a prescription for a particular organization. The appropriate trust arrangement depends on the environment and consequence of mistaken enrollment. The theoretical model must say what it assumes.

A synthetic example has an application principal called “collector-west” with credential generation seven. A replacement record should name both the principal and the new generation, specify the accepted enrollment authority, and define how old generations become unusable. Merely changing the display name or uploading a new public key leaves the authority transition underspecified.

The model should also address rollback. Restoring an old enrollment database can resurrect retired credentials unless some trusted state or external witness prevents that interpretation. Authentication therefore has a history as well as a cryptographic check.

Chapters 23 and 24 later connect enrollment to custody and witnessed retirement. Here, its role is to provide the stable meaning that a session transcript must bind.

<!-- PAGE 3 -->
## Canonical encoding makes tuples interpretable
Status: DERIVED

Consider the tuple containing the strings “a” and “bc.” Simple concatenation produces “abc.” The tuple containing “ab” and “c” produces the same result. A signature on the concatenation cannot distinguish the intended tuple.

A length-delimited representation can distinguish them. One conceptual encoding records the first field's byte length, its bytes, then the second field's byte length and bytes. The parser must have a unique rule for reading the lengths and for rejecting malformed or excessive values.

The required property is injectivity over valid semantic objects:

$$
x\ne y\Longrightarrow \operatorname{Encode}(x)\ne\operatorname{Encode}(y).
$$

This is a property of the encoder and schema. Hashing the encoded bytes adds a separate collision-resistance assumption; a finite digest is not mathematically injective over arbitrary messages.

Canonicalization also concerns equivalent representations. A protocol must decide whether different encodings of the same logical value are accepted, normalized, or rejected. If one component normalizes a name while another authenticates its raw bytes, the system can disagree about what was signed.

The proposed descriptor therefore specifies field types, order, lengths, version, permitted values, and normalization rules. Text lengths should have a defined unit, such as bytes in the chosen encoding. Integer widths and signedness should not depend on a local programming language's defaults.

This is not cosmetic formatting. It establishes the language in which cryptographic statements are made. The more meaningful the statement, the more important it is that every verifier parse the same sentence. Booklet authority and witness passports both rely on this foundation.

<!-- PAGE 4 -->
## Bind roles, directions, and sessions
Status: PROPOSED

An identical byte string can have different meanings in different roles. A value sent by an initiator may not be interchangeable with one sent by a responder. A sending key may not be interchangeable with a receiving key. An epoch number may be meaningful only inside one session and direction.

The proposed authenticated context therefore includes explicit role and scope labels. A conceptual tuple is

$$
c=(v,s,d,r_A,r_B,g_A,g_B,e).
$$

Here $v$ is protocol version, $s$ session identifier, $d$ direction, $r_A$ and $r_B$ the participant roles, $g_A$ and $g_B$ their credential generations, and $e$ the relevant secret epoch. A real profile would define which fields belong in each authenticated object.

The notation prevents a common conceptual shortcut: calling every counter “the epoch.” Credential generations, ratchet epochs, roster versions, and witness positions describe different progress. Equal integers in those coordinates do not imply equal states.

For an imaginary pair of sessions, both may legitimately have secret epoch four. Their keys and permissions remain distinct because the session and direction differ. A receiver should not infer interchangeability from the shared number.

Labels provide domain separation only when the selected construction uses them in a justified way. Writing a label in a log does not bind it to the key or message. The relevant transcript, derivation context, or authenticated data must actually include its canonical representation.

The research goal is a consistent scope carried from establishment through booklet admission and effect commitment. If the scope changes at an interface, the change must be an explicit authorized transition rather than an accidental reinterpretation.

<!-- PAGE 5 -->
## The transcript records what the parties agreed
Status: MIXED

A protocol transcript is the ordered information relevant to the session's meaning. It can include identities, offers, selected algorithms, public contributions, challenges, policy references, and confirmations. The exact set depends on the protocol's proof.

TLS 1.3 illustrates the established use of transcript information in its authenticated handshake and key schedule. [S27] NAZA's theoretical lesson is not to imitate selected fields casually, but to define which agreement property its own transcript must support.

A proposed transcript commitment has the form

$$
T=H(\operatorname{Encode}(\text{session messages and context})).
$$

The hash construction, domain separation, encoding, and supported collision-resistance claim are part of the profile. A transcript digest is a compact commitment under those assumptions, not a substitute for a schema.

Ordering also matters. A protocol cannot authenticate a value that has not yet been defined without a deliberate staged construction. Booklet framing uses a preliminary descriptor before chunk encryption and a final commitment afterward. Key establishment similarly needs a clear dependency order among contributions, selections, and confirmations.

A synthetic negotiation offers suites A and B and selects B. Authenticating only the final letter “B” may leave the parties without an authenticated record of the full negotiation context. Whether that omission is safe depends on the protocol's stated agreement and fallback rules.

The proposed review asks every participant what it believes happened at acceptance: who participated, what was offered, what was chosen, and which context the key belongs to. The theorem target should make those beliefs agree where the application relies on agreement.

<!-- PAGE 6 -->
## Confirmation and authorization answer different questions
Status: PROPOSED

Key confirmation provides evidence, under a specified construction, that another participant possesses the relevant key material. Authentication connects a statement to an enrolled identity. Authorization decides whether that identity may cause a particular effect. These concepts can interact without becoming interchangeable.

Suppose two parties complete a confirmation exchange for a fresh session. The result can support agreement about possession of session material. It does not automatically give either party permission to read every compartment or execute every maintenance action.

Likewise, a signature on an enrollment record may authenticate a long-term identity without proving that a newly established session key is correctly shared. The protocol's sequence must supply the relevant evidence at the right point.

The proposed acceptance record therefore separates session acceptance from action admission. A session may be accepted for communication while an individual booklet is rejected because its grant is expired, its budget is spent, or its purpose is outside local policy.

This separation can improve failure handling. A malformed application request need not be interpreted as evidence that the cryptographic session is invalid. Conversely, an authenticated application identity should not make a failed cryptographic check acceptable.

A useful theorem target states exactly what each acceptance event implies. Session acceptance might imply peer agreement under a freshness definition. Booklet admission might imply complete authenticated content and valid authority. Effect commitment might imply current generation and a unique consumed slot.

Those implications are the interfaces through which proofs can compose. Without them, a successful earlier check becomes a vague justification for later behavior. With them, each layer can be strengthened or revised while preserving the obligations expected by the next layer.

<!-- PAGE 7 -->
## Resumption and migration preserve only stated context
Status: PROPOSED

A system may wish to resume communication or move to a new node without repeating every step of initial establishment. Such transitions can be useful, but their security depends on which state and trust relationships survive.

The proposed model treats resumption as a distinct protocol, with explicit inputs and exposure rules. A retained token or state object has a scope, lifetime, and authority. Restoring it is not automatically equivalent to a fresh exchange with newly verified identities.

Migration adds another boundary. The new node may receive secret state, a new credential, or only a restricted capability. Each choice creates different knowledge and recovery consequences. Copying a root state to a replacement node can preserve operation while also preserving the exposure history of that root.

For a synthetic example, an old node's identity credential is suspected to be exposed, but its application data must remain available. The recovery model should separate data transfer from credential enrollment and from fresh key establishment. One successful operation does not prove the other two.

The transition record should bind the old and new contexts, the approving authority, the intended resource scope, and the retirement rule. If the old node can still commit effects after the transition, the system has not achieved a strict retirement boundary merely because the new node works.

This page deliberately does not prescribe deployment commands or a bespoke migration protocol. It defines the questions a theory must answer before a convenience mechanism inherits a security claim. Chapter 19 returns to the distinction between restored service and sustained protection after compromise.

<!-- PAGE 8 -->
## Authentic history is not the newest history
Status: MIXED

A signed checkpoint may be authentic and internally consistent while being older than another valid checkpoint. A verifier that receives only the older record cannot infer that no later retirement or policy change occurred.

Append-only log structures can establish specified consistency relationships between checkpoints. Certificate Transparency provides an established example of such commitments and proofs. [S14] The ability to relate two histories does not, by itself, reveal the newest state to a disconnected observer.

The proposed NAZA passport consequently distinguishes historical evidence from current authorization. A historical receipt can support an audit claim about a past event. A current effect may require a fresh authorization operation tied to the relevant resource and generation.

Adding a new nonce around a cached checkpoint does not make the checkpoint current. The responder must perform the operation that the freshness claim requires. If that operation is linearizable, the theorem should identify its linearization point and what may happen afterward.

There is also a race between authorization and effect commitment. A request authorized before retirement may complete later. Strict prevention of post-retirement effects requires enforcement at commitment, or a different explicitly defined lease contract.

These distinctions are easy to blur because all the objects can carry valid signatures. Their authenticity says who endorsed the bytes. Their temporal meaning comes from the surrounding protocol and state.

The research contribution would be a coherent contract connecting enrolled identities, transcript-bound sessions, current policy, and effect fences. It would make clear which statement is historical, which is current at a defined instant, and which remains enforceable when an action finally commits.

<!-- PAGE 9 -->
## A worked context ledger
Status: DERIVED

Consider an imaginary observation service. Its principal is Collector-West, credential generation seven. It establishes session 42 with an archive service, using one agreed suite. Its outgoing direction has secret epoch three. A booklet requests two observations under grant 19, whose parent budget permits five observations.

The context record distinguishes all these identifiers. The number seven describes identity credentials; three describes secret lineage within one direction; nineteen identifies authority. None should be substituted for another because their numerical values happen to be small integers.

Suppose the booklet's first action commits and reserves the second. The grant's state might record one spent unit and one reserved unit, leaving three unallocated units. A retransmitted ciphertext still names the same action slots and does not create five additional units.

Now the archive retires credential generation seven and enrolls generation eight through its trusted process. Session 42 remains a historical object. Whether it may continue to deliver archival data is a policy question, but it should not automatically authorize new protected effects under generation eight.

A fresh session using generation eight must carry its own context. Rewrapping an old instruction under current authority may authorize a new action if policy explicitly allows it. That does not restore secrecy to a ciphertext whose old key was exposed.

The numerical example is intentionally small so that the distinctions remain visible. A real system may encode identifiers differently, but the invariant is semantic: each coordinate has one role, and every transition states which coordinates change. This provides the vocabulary for the complete worked NAZA model in Chapter 35.

<!-- PAGE 10 -->
## Exercise: verify the meaning, not only the signature
Status: DERIVED

A recipient receives a correctly signed booklet naming a familiar principal. The booklet uses an old credential generation, a session identifier from another namespace, and a policy digest that is authentic but no longer current. Which checks can still succeed, and why should acceptance remain unresolved?

The signature may establish that the signed bytes correspond to a recognized historical key. It does not establish that the generation is currently allowed, that the session belongs to the intended namespace, or that the referenced policy authorizes the proposed effect now. Those are separate predicates.

A repaired acceptance rule binds and verifies the canonical context, resolves the enrolled principal and generation, checks namespace and direction, evaluates the current applicable authority, and enforces the relevant freshness rule. The exact rule must state whether historical delivery is allowed and whether that delivery may cause new effects.

For a second question, suppose a replacement key signs a statement claiming to be the successor of a compromised key. Is the successor thereby authenticated? Not without an accepted enrollment path. A self-assertion from the new key does not establish the identity association, and approval solely from a compromised old key may fail the intended recovery model.

The exercise's answer is to trace the source of authority for every interpretation. Which trusted record binds this key to this principal? Which transcript binds this session to that record? Which grant permits this effect? Which state says the generation remains usable?

The next part of the book turns from identity meaning to source uncertainty. Its entropy certificates require the same discipline: an authentic record of a claim must still be supported by the model and evidence that make the claim true.



# Chapter 07: Entropy sources and admission models

<!-- PAGE 1 -->
## A source is a process with an observer
Status: PROPOSED

An entropy source is not adequately described by a device name or an output port. The relevant object is a process: how a physical or logical event is sampled, transformed, stored, tested, and exposed to an observer.

For NAZA, a source model should identify the raw variable, its collection interval, the transformation into digital samples, and the side information assigned to the adversary. It should also identify the operating conditions under which the model is intended to hold.

A source may produce a high rate of changing values while offering little private uncertainty. A counter can change rapidly. A public random broadcast can be unpredictable before reception but completely known afterward. A private physical event may offer uncertainty even when its digitized output is biased. These examples distinguish variation, unpredictability at one time, and secrecy relative to an observer.

The proposed admission process accepts a block only when a justified certificate covers the block's actual collection and disclosure history. The certificate is a statement under a model, not a magical attribute attached to hardware.

NIST SP 800-90B provides design and validation requirements for entropy sources used in random-bit generation. [S02] The NAZA research layer adds explicit accounting for the adversary side information and for how multiple source claims are composed.

This chapter develops that accounting before discussing extraction. An extractor can use a valid entropy premise; it cannot establish that an unexplained source satisfies the premise. The main research work is often in describing the process honestly enough that the mathematical guarantee applies to the collected data.

<!-- PAGE 2 -->
## Private noise and observable noise
Status: DERIVED

Suppose a collector measures a fluctuating physical quantity and records a bit. The quantity's visible irregularity does not tell us whether the adversary has a correlated observation. A second sensor, a copied diagnostic stream, or an environmental record can change the conditional uncertainty.

The distinction can be expressed through two models. In the first, the output bit is uniform and independent of the adversary's information. Its guessing probability is one half. In the second, the bit is equally uniform but copied into the adversary's record. Its guessing probability is one.

Both models produce the same output histogram. Any test that inspects only the local sequence and ignores the copied record sees the same marginal distribution. The security difference is entirely in the joint state.

A proposed source certificate must therefore name the observer's access. “The enclosure is private” is an operational premise. “The relevant environment is inaccessible” is a physical premise. “The diagnostics stream is not retained outside the collector” is a data-handling premise. Each can require evidence.

The model can be conservative by granting more side information than the expected adversary possesses. A valid bound under the larger view may imply a useful bound under a smaller view. But making the view smaller merely to obtain an attractive entropy number weakens the claim.

This is a productive place for research. Better characterization may support a less pessimistic environmental model. The improvement should be credited to the new evidence and argument, not to a change in the visual appearance or complexity of the output.

<!-- PAGE 3 -->
## Sampling and digitization are part of the construction
Status: PROPOSED

A physical quantity becomes a digital block through sampling times, thresholds, precision, and preprocessing. These choices determine the variable whose entropy is analyzed. A model of the underlying physical process does not automatically describe every digitization rule.

For example, sampling too frequently relative to a process's memory can produce strongly dependent observations. Increasing the number of recorded samples may increase storage faster than private uncertainty. A finer digitizer can add bits to each sample without making all those bits unpredictable.

The proposed record therefore preserves the sampling schedule, conversion rule, calibration state, and preprocessing version. It identifies whether discarded samples or diagnostic measurements are public. If a preprocessing stage selects particular outputs, that selection belongs in the conditioning transcript.

A deterministic transformation may be useful for removing format bias or compressing data, but it does not create new uncertainty beyond its inputs. The chapter's question is how much remains after the complete transformation and disclosure process, not how many bytes are emitted.

Consider an imaginary collector that samples one event through two thresholds and reports two bits. The thresholds may produce related outputs from the same event. Crediting two independent events would be incorrect without an additional joint argument.

The source model should also distinguish sample identifiers from event identifiers. Several records can refer to the same physical event, especially after buffering, retrying, or restoring state. An admission ledger needs enough provenance to recognize that relationship.

This approach turns digitization from an undocumented implementation detail into an explicit part of the theoretical construction. It allows a change in sampling policy to be evaluated as a change in assumptions rather than an unexplained performance improvement.

<!-- PAGE 4 -->
## Decide what the characterization assumes
Status: MIXED

A source model can rely on detailed knowledge of hardware and its environment, or it can seek guarantees under a more abstract interface. Each approach has assumptions and costs. A claim should state those assumptions directly instead of using “quantum” or “physical” as a substitute.

Detailed characterization may describe a particular state preparation, measurement channel, and accessible environment. It can support exact calculations within that model. Its limitation is that departures from the characterized conditions require new analysis.

More general quantum security results can tolerate specified kinds of device uncertainty, but their premises are not automatically satisfied by every source with a quantum component. Uncertainty relations and entropy-accumulation theorems are examples of tools whose complete conditions matter. [S34, S40]

The proposed NAZA model card should identify which components are trusted to follow a description and which are treated adversarially. It should also state the origin of any independent choices used for testing. If a source can predict the test choices, the intended sampling argument may fail.

This does not require every project to pursue the strongest conceivable model. A carefully justified characterized-device claim may be useful. The important point is to avoid presenting a narrow model as a broader guarantee.

A productive comparison holds the desired output criterion fixed and asks what additional assumptions, hardware, testing cost, and seed resources each source model requires. The result can reveal where a more sophisticated device is actually valuable.

The research frontier is a tradeoff among trust, resource cost, and certified output. A more elaborate apparatus is an improvement only when it strengthens a defined part of that tradeoff.

<!-- PAGE 5 -->
## Health tests detect specified departures
Status: MIXED

A health test monitors for behavior inconsistent with an accepted source model. It can be valuable because some failures are easier to detect during operation than to predict from initial characterization. NIST SP 800-90B treats health testing as part of entropy-source requirements. [S02]

A passing test is nevertheless a statement about the test and its detection capabilities. It is not a universal proof that the adversary lacks side information. The copied-uniform-source example from page two can pass local statistical checks while offering no private uncertainty to the holder of the copy.

The proposed design separates three events: a test result, admission of a block, and release of an extracted key. A test result becomes evidence used by the admission rule. The admission rule must connect that evidence to the entropy premise. The extractor then operates under the admitted premise.

Failure handling also matters. A detected anomaly may trigger rejection, quarantine, or a new characterization requirement. Continuing to release the same amount of key material while merely coloring the source red would not enforce a changed entropy assumption.

A synthetic example uses a collector whose model requires a bounded bias and limited dependence. A test designed only to notice a constant output cannot establish those stronger conditions. It may detect one catastrophic failure mode while leaving gradual drift or hidden correlation unresolved.

The useful research question is which departures a test can rule out, at what false-alarm and missed-detection cost, under the stated sampling law. This makes health testing a specific evidence-producing mechanism rather than a ceremonial gate through which every output receives the same certificate.

<!-- PAGE 6 -->
## A simple source-bound calculation
Status: DERIVED

Assume a synthetic classical source produces one hundred independent bits. Suppose a valid model certificate establishes that each bit's most likely value has probability at most 0.6, and the adversary has no additional correlated information beyond the certificate's declared view.

The probability of the most likely full string is at most $0.6^{100}$. Therefore

$$
H_{\min}(X)\geq-100\log_2 0.6\approx73.697.
$$

The output contains one hundred bits of representation, but this certificate supplies approximately 73.7 bits of min-entropy. An extractor's output budget must account for its desired error as well as this bound.

Now remove independence. If all one hundred positions repeat a single bit with the same bias, the min-entropy is only about 0.737 bits. The marginal bound has survived while the block guarantee has changed dramatically.

Finally, suppose a diagnostics record reveals ten particular independent bits in the first model. The remaining ninety bits satisfy the corresponding calculation, giving approximately 66.327 bits under the stated assumptions. If the revealed information is a different function of the block, the analysis should use that actual disclosure rather than automatically subtracting ten.

The example is not a method for certifying a real device. It starts from an assumed valid certificate to show how a release budget depends on its premises. Estimating the bias, establishing independence, and accounting for quantum side information are separate tasks.

A useful admission record preserves those tasks as dependencies. The final number is meaningful only together with the argument that makes the source fit the model.

<!-- PAGE 7 -->
## Admission changes the distribution
Status: DERIVED

A collector may reject blocks that fail a test or choose the best-looking block among several candidates. The output of that selection process is not generally distributed like an unselected source block.

Suppose a toy source produces a public label and a hidden string. Blocks with one label happen to have less private uncertainty, but the admission rule prefers that label because it has a favorable performance score. The selected output can have lower conditional entropy even when the unselected mixture had an attractive average.

The admission event must therefore appear in the security statement. If $A$ indicates acceptance and $T$ records public tests and selection, the relevant premise may be

$$
k\leq H_{\min}^{\varepsilon}(X\mid E,T,A=1).
$$

For variable output lengths, the published length can require further conditioning. Chapter 9 states that branch explicitly.

An extractor seed also interacts with selection. Drawing a seed first and then choosing a source block based on its output under that seed can violate the independence premise of a seeded extractor. A conservative process fixes selection, stopping, admission, and output length before drawing the independent uniform seed.

The proposed model treats every selection decision as part of the source construction. Its record includes rejected alternatives and the information revealed by the decision where the theorem requires that information.

This may seem less convenient than reporting one favorable block score. It is also what makes the claim about the actual released key rather than about a different experiment that the system did not run. Chapter 10 develops adaptive stopping in greater detail.

<!-- PAGE 8 -->
## Freshness is a policy, not an entropy-decay law
Status: PROPOSED

A collected block can become operationally unsuitable over time even if no mathematical theorem says its entropy decays at a fixed rate. The reasons may include increased exposure opportunity, stale characterization, retained diagnostics, or a policy requiring recent material.

The proposed ledger therefore records collection age separately from conditional entropy. A maximum-age rule is an admission policy. It should not be described as evidence that private entropy automatically decreases exponentially with elapsed time.

If new information is disclosed, the entropy claim may need to change because the adversary's view has changed. That is a concrete conditioning event. If the physical source's operating conditions drift, future blocks may no longer satisfy the old model. That is a model-validity issue. Neither is captured by a universal clock formula without further assumptions.

A synthetic example has two stored blocks collected at the same time. One remains confined to a trusted environment, while the other is copied into a public diagnostic record. Their ages are equal; their secrecy differs. Conversely, a very recent block from an uncharacterized failed source may be less useful than an older properly protected block.

The purpose of an age ceiling is to manage uncertainty and exposure under a declared operational policy. It can be conservative and useful even when it is not an entropy theorem.

This separation makes policy changes more honest. Tightening the permitted age can reduce certain risks or force fresh collection. It cannot retroactively certify a source, erase previously disclosed information, or add entropy credit to a forecast-driven decision.

<!-- PAGE 9 -->
## An admission certificate should be reviewable
Status: PROPOSED

A proposed certificate should let a reviewer reconstruct why a particular block was admitted. It needs enough information to connect the raw event, the observer model, the selected theorem, and the release rule.

The essential content includes the block's identity and collection interval, the source-model version, the adversary view, the public transcript dependencies, the claimed entropy notion and lower bound, the smoothing and estimation budgets, and the stopping rule. It also records the intended output length and extractor-seed requirements.

The certificate need not expose sensitive raw data publicly. Authentication can protect a private record, while a public reference identifies the version used. A digest proves neither truth nor secrecy by itself; its role is to bind a record under the selected cryptographic assumptions.

A proposed admission predicate is

$$
\mathrm{Admit}(X)= \mathrm{ModelOK}\wedge\mathrm{EvidenceOK}\wedge\mathrm{BudgetOK}.
$$

Each term requires a precise interpretation. “ModelOK” cannot mean only that a model identifier exists. It means the conditions required for the selected argument have been established to the declared degree. “BudgetOK” includes all relevant error and resource allocations.

The certificate is useful even when it ends in rejection. A rejected block can reveal which premise failed and whether new evidence or a different model could change the outcome. That is more informative than a single unexplained randomizer score.

The theorem target is soundness of admission: whenever the procedure releases material, the stated conditional or abort-weighted output guarantee holds under the complete declared model. Chapter 11 develops the durable accounting needed when many such certificates interact.

<!-- PAGE 10 -->
## Exercise: three interfaces, one physical event
Status: DERIVED

An imaginary device exposes three interfaces. Interface A returns a raw sample. Interface B returns the same sample encoded in a different color palette. Interface C asks an LLM to describe the sample and emits a longer string. A dashboard adds the three reported entropy estimates.

What is wrong with that accounting? All three outputs may depend on the same underlying event. Public deterministic transformations cannot create additional private uncertainty. If the LLM uses private sampling coins, any contribution from those coins belongs to their source and joint model; it is not created by the description's sophistication.

Suppose the original sample has a justified unsmoothed conditional min-entropy of 80 bits. Without an additional independent contribution or a stronger joint argument, the three interfaces do not establish 240 private bits. The ledger should recognize their shared ancestry.

Now add a fourth interface whose output comes from a distinct device. Is its entropy automatically additive? No. Distinct hardware can share an environment, seed, administrator, or diagnostics path. The certificate needs the relevant joint or conditional premise.

A repaired proposal assigns event identifiers, records transformations, groups correlated sources, and admits a combined block only under a justified joint certificate. The system may still choose the representation most convenient for transport or analysis. Representation and entropy accounting have different purposes.

As a final question, would encrypting the dashboard's totals make them correct? It would protect or authenticate the record under a suitable construction, but it would not supply the missing statistical or physical argument. This distinction leads directly to quantum side information: secrecy depends on the observer's actual resources, not merely on the appearance of the local output.



# Chapter 08: Quantum side information

<!-- PAGE 1 -->
## The adversary may hold a state, not a list
Status: ESTABLISHED

Classical side information can be represented as a record that an observer reads. Quantum side information is represented by a quantum state on which the observer can choose a measurement. The choice of measurement may depend on public information learned later.

For a classical variable $X$ correlated with a quantum system $E$, a common representation is

$$
\rho_{XE}=\sum_x p_x |x\rangle\langle x|\otimes\rho_E^x.
$$

The classical value $x$ occurs with probability $p_x$, and the adversary receives the corresponding state $\rho_E^x$. The local distribution of $X$ does not determine how distinguishable those states are.

The operational conditional min-entropy is connected to the best probability of guessing the classical value from the quantum system. [S01] This is the appropriate connection for the classical keys studied in the entropy chapters.

The distinction changes the observer model. A source cannot simply assume that an adversary measured immediately in the same basis as the honest device. If the model permits storage, the adversary may retain a state and choose a later measurement after learning relevant context.

This chapter introduces only the quantum information needed to state the source claim. It does not attempt to derive a complete physical device model from an output histogram. The density operator describes a mathematical state under assumptions; evidence is needed to connect it to an apparatus.

The proposed NAZA record should therefore identify which quantum systems or environmental fragments the adversary is granted, what public information becomes available, and which measurements the security definition permits. Those choices determine the guessing problem.

<!-- PAGE 2 -->
## Guessing is an optimization over measurements
Status: ESTABLISHED

For the classical–quantum state on the preceding page, an adversary selects a measurement whose outcomes are interpreted as guesses of $x$. Its success probability depends on both the prior probabilities and the conditional states.

The optimal value is

$$
p_{\mathrm{guess}}(X\mid E) = \max_{\{M_x\}}\sum_x p_x\operatorname{Tr}(M_x\rho_E^x).
$$

The measurement operators satisfy the mathematical conditions of a valid measurement. The conditional min-entropy is then

$$
H_{\min}(X\mid E)=-\log_2 p_{\mathrm{guess}}(X\mid E).
$$

This expression concerns unrestricted measurements on the specified side information. It is not weakened by silently requiring the observer to use the honest device's measurement or a particular software procedure.

If the conditional states are identical, they provide no information distinguishing the values beyond the prior distribution. If they are perfectly distinguishable, the observer may identify the value exactly. Intermediate cases depend on the state geometry.

For a classical output, the guessing probability lies between the best prior guess and one. The resulting unsmoothed conditional min-entropy is nonnegative. Other quantum conditional-entropy settings can have different properties; the book does not transfer those properties to a classical key without checking the definition.

The practical interpretation is direct: the source's private uncertainty depends on what the adversary could infer from its whole allowed state, not on whether one convenient measurement produces a confusing result. A failed classifier or an unsuccessful chosen measurement gives evidence about that procedure. It does not establish an upper bound on the optimum over all allowed measurements.

The measurement operators are positive and sum to the identity on the accessible system. These conditions make the outcome probabilities valid and ensure that the optimization describes a physically permitted measurement rather than an arbitrary rule assigning favorable answers.

<!-- PAGE 3 -->
## The same local randomness can have different secrecy
Status: DERIVED

Consider a classical bit obtained by measuring a qubit in the computational basis. One model supplies the qubit in an equal mixture of the two basis states while granting the adversary no correlated system. Another model supplies one half of a maximally entangled pair and grants the other half to the adversary.

The local measurement distribution is uniform in both cases. In the first model, the adversary's best guess succeeds with probability one half. In the second, an appropriate measurement of the retained partner reveals the computational-basis result exactly.

The local density operator can therefore be the same while the conditional min-entropy differs. The first model has one private bit relative to the stated observer. The second has zero for that measurement.

This is an exact conceptual counterexample to treating local mixedness as secret entropy. It does not say that every physical source has an adversary holding a purification. It says that a local state alone is insufficient to decide the joint-state question.

A source characterization must therefore justify the relationship between the device and its environment. A conservative analysis may grant a full purification. A less conservative analysis may grant only an accessible fragment, but that restriction needs a physical or operational premise.

The same reasoning applies to classical diagnostics. A perfectly random local output can become fully predictable to an observer with a copy. Quantum notation broadens the possible side information; it does not remove the ordinary problem of disclosure.

Chapter 12 uses a specific dephasing model to show how environmental information can increase while local entropy increases as well.

<!-- PAGE 4 -->
## A binary-state calculation
Status: DERIVED

For two equally likely quantum states, optimal binary discrimination can be written in terms of their trace-norm distance. For two pure states with overlap magnitude $r$, the success probability becomes

$$
p_{\mathrm{guess}} = \frac{1+\sqrt{1-r^2}}{2}.
$$

This is a calculation for the specified equal-prior, pure-state setting. It should not be applied unchanged to arbitrary mixtures or unequal priors.

Take $r=0.8$. Then $\sqrt{1-r^2}=0.6$, so the best guessing probability is 0.8. The associated classical-output min-entropy is

$$
H_{\min}=-\log_2 0.8\approx0.322.
$$

When $r=1$, the states are identical and the success probability is one half. When $r=0$, the states are orthogonal and can be distinguished perfectly. The formula interpolates between those limits.

The example explains why an environmental record need not contain an ordinary readable bit to reduce secrecy. Partially distinguishable states can already increase the observer's guessing probability. A source model that counts only directly copied classical values may miss that possibility.

It also suggests a precise research task: characterize the conditional states or establish a conservative bound on their distinguishability, then translate that result into the entropy quantity required by extraction.

This remains distinct from measuring a single device's visible noise. The overlap parameter belongs to a joint-state model. A fitted decay or contrast value can support it only through an argument connecting the observation to the adversary's accessible states. Without that bridge, inserting the parameter into the formula creates a calculation, not a certificate.

If the prior probabilities change, the observer can benefit from their imbalance even before measuring. The equal-prior assumption is therefore a substantive part of this worked example.

<!-- PAGE 5 -->
## Complementary measurements constrain predictions
Status: MIXED

Quantum uncertainty relations connect predictions for incompatible measurements. In a suitable tripartite setting, smooth entropies can express a tradeoff between predicting one measurement from an adversary's system and predicting the complementary measurement from another system. [S34]

For ideal complementary measurements on $n$ qubits, a representative form is

$$
H_{\min}^{\varepsilon}(Z^n\mid E) + H_{\max}^{\varepsilon}(X^n\mid B) \geq n.
$$

The exact theorem specifies the state, measurement overlap, smoothing conventions, and conditioning systems. The displayed relation is not permission to substitute arbitrary empirical error rates without a sampling argument.

The variables refer to alternative measurement choices in a consistent underlying model. They do not mean that the same qubits have been measured simultaneously in both incompatible bases and yielded two ordinary data sets with no disturbance.

A source protocol may use some systems for testing and others for key generation. The relationship between the test sample and the retained systems needs its own conditions. Independent choices, finite-sample effects, losses, and postselection can all affect the final bound.

The proposed NAZA research direction is to use such relations only through a complete certificate. The certificate would identify the theorem, the measurement model, the sampling process, and every public disclosure before converting a tested quantity into private entropy.

This page illustrates a recurring principle: a deep physical relation can support a practical guarantee, but the bridge includes statistical and protocol reasoning. The physical theorem, the observed data, and the admission decision are different layers that must be connected explicitly.

<!-- PAGE 6 -->
## Public information may change the best later measurement
Status: PROPOSED

An adversary that retains quantum side information may wait for public context before choosing a measurement. The entropy claim should therefore include the complete transcript relevant to the released key.

Examples of public context include source-selection results, test outcomes, measurement-basis information, error-correction data, output length, and the extractor seed. Which fields appear depends on the proposed protocol. The theorem must state how each is handled.

A conservative conceptual schedule fixes the collected block and admission decision before drawing an independent extractor seed. The seed may then be public when the extractor theorem supports a strong output guarantee. Public availability does not remove the independence requirement.

This distinction is easy to miss because “public” and “independent” describe different properties. A value can be publicly known and independently sampled. Another value can be secret yet strongly correlated with the source. The security argument needs the property it actually uses.

The proposed transcript record is therefore not merely an audit convenience. It defines part of the conditioning system in the entropy premise. Omitting a public field from the mathematical view can overstate secrecy even when the implementation logs that field accurately.

Research should also consider the timing of disclosures. A source may be secure before a test announcement and less private afterward. A claim about the extracted key must cover the information available at the point where that key is used, including allowed later disclosures specified by the experiment.

The goal is a statement about an adversary's entire permitted strategy, not only the strategy that would be convenient for the defender to analyze.

<!-- PAGE 7 -->
## Physical access must be represented by an actual system
Status: PROPOSED

“Environmental access” can mean many things: the entire purifying environment, a particular subsystem, a noisy observation, or a classical summary. These choices lead to different conditional states and different guessing problems.

The proposed model should name the accessible system rather than attach a percentage to a vague notion of access. If the adversary receives only a fragment, the analysis uses the states of that fragment after tracing out inaccessible components. The resulting discrimination problem may be easier or harder than a guessed scalar approximation suggests.

A physical coupling model can help construct those states. However, the model also needs initial conditions and assumptions about which degrees of freedom are controlled or observed. A dephasing rate alone does not specify all of that information.

For a synthetic research study, one can compare three explicit cases: no accessible environment, a defined fragment, and the full purification. These cases can reveal sensitivity to the access assumption. They do not establish which case describes an actual deployment without supporting evidence.

The same study should account for classical routes that might dominate the physical question. A raw-sample log sent to an untrusted service can reveal more than a weak environmental channel. A sophisticated quantum calculation should not distract from a fully disclosed classical copy.

The proposed admission record consequently combines a physical-access model with ordinary data provenance. Both determine the adversary's view. This combination is one reason the architecture treats entropy as a conditional resource rather than as a property printed on a device label.

<!-- PAGE 8 -->
## Information-theoretic and computational claims can coexist
Status: MIXED

An extractor theorem can bound the distance of an output key from an ideal uniform key against unrestricted measurements on specified quantum side information. An encryption scheme can then use that key under a computational security assumption. These claims operate at different levels.

A computational adversary is restricted by a resource model. An information-theoretic distance statement is not established merely by testing every efficient procedure the evaluator happened to implement. Conversely, an information-theoretic key premise does not make all later encryption information-theoretic.

The proposed composition should name the bridge. If a real key is close to an ideal key in the required joint state, a downstream experiment may be compared with the ideal-key experiment through an appropriate argument. The resulting bound must account for the distance and the downstream construction's own security terms.

This is a proof obligation, not a universal rule that arbitrary error numbers can simply be added. The joint state, allowed operations, and exposure interfaces must match. Chapter 33 returns to these composition questions.

A useful numerical illustration starts with an assumed key-distance budget of $10^{-12}$ and a separate computational bound of $10^{-9}$. If a valid reduction yields their sum, the resulting arithmetic is $1.001\times10^{-9}$. The statement is conditional on that reduction; it is not a measured assurance level.

The architecture benefits from keeping both layers. The entropy analysis explains what key material is supplied. The cryptographic analysis explains what the system can do with it against the specified computational adversary. Neither layer should be inflated to stand in for the other.

<!-- PAGE 9 -->
## A research experiment for environmental information
Status: PROPOSED

A useful theoretical experiment begins with a small state family whose discrimination problem can be solved exactly. It specifies the preparation, the measurement producing the classical output, the environment given to the adversary, and all public information.

The study can then vary one assumption at a time. For example, it may vary the overlap of two environment states while keeping the local output distribution uniform. The calculated guessing probability changes even though the local histogram does not. This isolates the role of side information.

A second branch can restrict environmental access through an explicitly defined channel. The calculation should use the resulting conditional states, not an arbitrary rule that private entropy equals some percentage of local entropy. A third branch can add a classical disclosure and show how the combined view changes the result.

The proposed outputs are exact guessing probabilities where feasible, conservative entropy bounds elsewhere, and a record of unresolved approximation error. Simulations can help explore a state family, but finite numerical examples do not establish a general theorem beyond that family.

The experiment should also include a null case in which the conditional states are identical and a full-disclosure case in which they are perfectly distinguishable. These limiting cases check that the calculation has the intended operational meaning.

No such hardware experiment is claimed here. The proposal is a mathematical and modeling workflow that could identify which source assumptions are doing the work. Its value is the ability to falsify an entropy claim through an explicit allowed observer, rather than through an aesthetic judgment about how random the output appears.

<!-- PAGE 10 -->
## Exercise: compare two observers
Status: DERIVED

A source emits a uniform classical bit. Observer A receives the same fixed quantum state regardless of the bit. Observer B receives one of two equally likely pure states whose overlap magnitude is 0.6. What are their best guessing probabilities?

Observer A receives no distinguishing information, so its success probability is one half and the bit has one unit of min-entropy relative to that view. For observer B,

$$
p_{\mathrm{guess}} = \frac{1+\sqrt{1-0.6^2}}{2} = 0.9.
$$

The corresponding min-entropy is approximately 0.152 bits. The same local bit distribution therefore supports very different secrecy statements.

Now suppose a public flag reveals the bit on a small fraction of trials. The final claim must include that flag and its disclosed content in the observer's view. One cannot keep the earlier entropy number unchanged merely because the quantum subsystem has not changed.

A further question asks whether a failed numerical classifier against observer B proves that its success probability is one half. It does not. The formula concerns the optimal allowed measurement, while the classifier represents one procedure. A successful procedure can establish a lower bound on guessing success; failure of a chosen procedure does not establish the required upper bound.

The exercise's answer gives the next chapter its starting point. Extraction requires a justified bound on the actual conditional source state, including public context and accepted-branch conditions. Once that premise is available, the theorem can translate it into a release length and a complete error budget. The physical and statistical work needed to justify the premise remains visible.



# Chapter 09: Extraction with finite security budgets

<!-- PAGE 1 -->
## The output must be uniform relative to the observer
Status: ESTABLISHED

Randomness extraction aims to turn a source with a justified entropy bound into a shorter output that is close to uniform relative to the observer's information. The desired statement concerns the joint state of the output and that information.

A locally balanced output is insufficient. The ideal comparison keeps the observer's actual marginal state while replacing the key by an independent uniform key. This expresses both uniformity and independence in one criterion.

For a key $K$, public seed $D$, transcript $T$, and adversary system $E$, write

$$
\Delta=\frac{1}{2}\Vert\rho_{KDET}-\tau_K\otimes\rho_{DET}\Vert_1.
$$

Here $\tau_K$ denotes the uniform key state. The trace norm supplies the distinguishability metric. The exact normalization and smoothing conventions must match the theorem used.

Quantum leftover-hashing results establish suitable guarantees for independently seeded universal hashing under a conditional entropy premise. [S03] The theorem does not determine whether an actual source satisfies that premise. Chapters 7, 8, and 10 supply the model and admission obligations needed before extraction.

This distinction makes the release decision precise. The system chooses an output length and an error budget, then checks whether the admitted entropy certificate supports them. If the certificate is insufficient, producing a longer string does not make the guarantee true.

The proposed NAZA extractor boundary therefore accepts more than raw bytes. It accepts a block identity, a model-qualified entropy certificate, a complete transcript dependency, a permitted output length, and a seed whose independence is justified. Its output record preserves those dependencies for later composition.

<!-- PAGE 2 -->
## Universal hashing is a family, not one magic function
Status: ESTABLISHED

A two-universal family contains functions selected by a random seed. For two distinct possible inputs, the probability over the family that they collide is bounded by the reciprocal of the output-space size.

For an $\ell$-bit output, the defining condition is

$$
\Pr_D[h_D(x)=h_D(x')]\leq2^{-\ell} \quad\text{for }x\ne x'.
$$

This is a property of the family and its seed distribution. It is not a claim that one fixed function is collision-free, nor does it mean that arbitrary inputs chosen after seeing the seed satisfy an extractor theorem.

The family can be selected without knowing the exact source distribution, provided the relevant entropy and independence premises hold. This is one reason seeded extraction is useful: a certificate can supply a lower bound rather than a complete probability table.

A public seed can be compatible with the desired output guarantee. The ideal comparison includes that seed in the observer's information. Publicness and independence are different conditions, however. A seed that is known may still be independent; a hidden seed may still be correlated with the source.

The proposed profile should identify the exact family, its input and output lengths, the seed-generation rule, and its implementation semantics. A familiar hash-function name is not a substitute for checking the theorem's construction.

The research challenge lies in fitting the entire data path to those premises. Selection, stopping, rejection, and prior disclosures can all change the source presented to the family. The extractor's algebra can remain unchanged while the surrounding procedure invalidates the input claim.

<!-- PAGE 3 -->
## Read every term in the bound
Status: MIXED

Suppose a normalized admitted source state satisfies

$$
k\leq H_{\min}^{\varepsilon}(X\mid E,T).
$$

With an independent uniform seed and an appropriate two-universal family producing $\ell$ bits, a conservative actual-marginal formulation is

$$
\Delta\leq2\varepsilon+\frac{1}{2}\,2^{(\ell-k)/2}.
$$

The smoothing term and extraction term have different origins. The first accounts for the smooth-entropy premise. The second depends on the gap between credited entropy and output length. Source-certification failures require their own treatment.

The expression shows why extraction usually leaves a margin. If $\ell=k$, the extraction term is one half, which is far too large for a strong secret-key claim. A larger entropy gap makes the bound smaller exponentially.

The conditional state matters as much as the arithmetic. If $T$ omits a public disclosure or selection outcome, the supplied $k$ may describe the wrong state. If the seed depends on the chosen block, the theorem's independence premise may fail. If the key length is selected adaptively, that published length may need to appear in the conditioning.

The bound also explains why smooth min-entropy should not be interpreted as a direct upper bound of $2^{-k}$ on the actual guessing probability. The output guarantee includes the smoothing contribution explicitly.

For research reporting, write the premise, the chosen length, the resulting distance bound, and the separate certification assumptions together. This makes it possible to check both the calculation and the statement to which the calculation applies. A small number without its conditioning system is not an adequate release certificate.

<!-- PAGE 4 -->
## A conservative release budget
Status: DERIVED

Choose an extraction allowance $\eta$ with $0<\eta<1$. A convenient conservative rule is

$$
\ell\leq k-2\log_2(1/\eta).
$$

Substituting this inequality into the extraction term gives at most $\eta/2$. The complete displayed bound is then at most $2\varepsilon+\eta/2$, before any separate certification contribution is included.

For a synthetic block with $k=512$, zero smoothing for illustration, and $\ell=256$, the entropy gap is 256 bits. The resulting term is

$$
\frac{1}{2}\,2^{-128}=2^{-129}.
$$

This is a worked calculation under a supplied premise. It does not certify a physical source or assign that assurance level to the full NAZA system.

A second example uses $k=384$ and $\eta=2^{-64}$. The conservative rule permits at most 256 output bits. With zero smoothing, the bound is at most $2^{-65}$. If smoothing or certification errors are larger, they can dominate the final budget even though the extraction term is small.

Output lengths are integers. A release rule should round downward and reject positive-length release when the available budget is insufficient. It should not round a negative allowance into a nominal key by silently weakening the target.

The proposed ledger records the chosen convention. A different theorem or tighter inversion may permit a different length, but the record must show the argument rather than merely selecting the largest attractive number. This makes release decisions reproducible and exposes which assumption limits useful yield.

The lower bound may itself depend on operating conditions. A release policy should use the supported bound for the actual admitted block, rather than an average over more favorable conditions observed elsewhere.

<!-- PAGE 5 -->
## Seed timing protects the premise
Status: DERIVED

A simple counterexample shows why the source must not be selected to fit a known seed. Imagine a family of linear maps from $n$ bits to $\ell$ bits. After seeing a selected map, a procedure chooses its input uniformly from that map's kernel.

The input can still have many possible values. Yet every chosen input maps to zero. A large conditional input alphabet has not produced a uniform output because the source-selection procedure depends on the seed.

This is a mathematical counterexample to an omitted independence assumption, not a proposed cryptographic construction. It demonstrates why entropy and independence must both be present in the theorem's input contract.

The conservative NAZA schedule fixes source selection, collection stopping, admission, and public output length before drawing the independent uniform extractor seed. If a different schedule is desired, it needs a theorem covering that dependence.

Seed reuse also needs a specific argument. Strong extraction can allow useful public-seed behavior, but that does not justify arbitrary reuse across adaptively selected correlated sources. The relevant joint state and prior outputs must be included.

Seed cost should be accounted for accurately. A public seed is not automatically a consumed secret of equal length, and a reuse theorem may change the accounting. On the other hand, obtaining the required independent randomness has a real source and process. Replacing ideal seed generation with computational pseudorandomness changes the type of claim and requires its own justification.

The proposed certificate therefore records both when the seed was chosen and which independence or reuse argument applies. The order of events is part of the mathematics.

<!-- PAGE 6 -->
## Accepted branches and public lengths
Status: PROPOSED

Let $A$ indicate admission, and let $L_K$ be the published output length. A variable-length construction can require a separate entropy premise on every normalized accepted branch with positive probability:

$$
k_\ell\leq H_{\min}^{\varepsilon_\ell} (X\mid E,T,A=1,L_K=\ell).
$$

The extractor theorem then bounds a branch error $\Delta_\ell$. The ideal key is uniform conditional on its published length; it is not required to hide a length the protocol intentionally reveals.

An alternative research goal is abort-weighted:

$$
\Pr(A=1)\sum_\ell \Pr(L_K=\ell\mid A=1)\Delta_\ell \leq\eta_{\mathrm{ext}}.
$$

This criterion weights output error by how often the corresponding output occurs. It does not promise the same conditional error for every rare accepted branch.

For example, if acceptance occurs with probability 0.001 and there is one positive output length, a weighted budget of $10^{-6}$ is compatible with a conditional error of 0.001. Reporting only the weighted number as though it applied to every accepted key would exaggerate the claim.

The proposed report therefore presents acceptance probability, length distribution, conditional bounds, and the aggregate criterion together. A system that always aborts can satisfy a weighted secrecy condition vacuously while providing no useful key material. Yield and functionality must be evaluated separately.

This distinction becomes important when adaptive admission seeks efficiency. A policy can improve its apparent average by discarding difficult cases. Whether that is useful depends on its accepted-key guarantee, rejection cost, and the application requirement. The mathematics should expose that tradeoff rather than hide it.

Zero-length output is treated as an abort or an explicitly defined empty release. It should not be counted as a useful key merely to improve a success statistic.

<!-- PAGE 7 -->
## Certification error belongs in the same experiment
Status: PROPOSED

Suppose a source-certification procedure has a failure event. To combine that error with extraction, specify where its probability is measured. A failure probability over all attempted blocks differs from a failure probability conditioned on admission.

If, on the normalized accepted state, the certificate is wrong with probability at most $\delta$, and the good branch has an output-distance bound $\epsilon_{\mathrm{good}}$, a suitable mixture argument can give a bound no larger than $\delta+\epsilon_{\mathrm{good}}$. The construction and ideal comparison must support that argument.

The important phrase is “on the normalized accepted state.” If a procedure accepts almost exclusively when certification fails, an unconditional small failure probability may be amplified dramatically by conditioning. A global guarantee cannot be relabeled as an accepted-branch guarantee without analysis.

The proposed release record separates at least three quantities: certification error, smoothing error, and extractor error. It also records whether each is conditional or abort-weighted. Model uncertainty remains a further premise rather than an invented numerical contribution.

A synthetic budget might allocate $10^{-10}$ to certification and $10^{-12}$ to the supported extraction comparison. If the mixture argument applies, the combined arithmetic is $1.01\times10^{-10}$. That number says nothing about an unmodeled correlated source or a public disclosure omitted from the certificate.

This layered budget helps target research. Improving the extractor margin has little effect when certification dominates. Better source evidence may be more valuable than a longer seed or a more elaborate output transformation. The architecture should make that limiting term visible.

The certification argument must also survive the histories produced by the controller. A guarantee valid only before adaptive selection may require a different conditional error after that selection occurs.

<!-- PAGE 8 -->
## Repeated extraction requires a joint argument
Status: DERIVED

A conservative ledger may mark an entropy credit as consumed after release. This is an accounting policy, not a theorem that raw data can never support more than one useful output.

For example, a truly uniform 256-bit string independent of the observer can be divided into two 128-bit halves. The halves are jointly uniform under that premise. A ledger could authorize both through one joint allocation of the original 256-bit resource.

A different procedure applies the same deterministic extraction to the same block twice and labels the results as two independent keys. Each marginal output might be uniform, yet the pair can be identical. Marginal uniformity does not establish joint independence.

The relevant ideal comparison therefore concerns the entire output tuple and the observer's allowed disclosures. If later exposure of one key should leave another protected, that exposure belongs in the claim. A theorem about one unrevealed key does not automatically provide that stronger property.

A proposed multiple-release rule can rely on a joint-output theorem or a justified residual-entropy argument after earlier outputs and disclosures are included. It should not simply reset the source counter because a new booklet identifier or output label was created.

This is where the entropy ledger resembles authority accounting. A representation may be copied many times, but the resource claim must follow its ancestry. Additional useful release can be justified through mathematics, not through duplication of records.

Chapter 11 develops a durable ledger that permits such justified allocations while conservatively refusing unsupported double credit. The goal is sound accounting, with room for stronger theorems to improve efficiency.

<!-- PAGE 9 -->
## State the admission theorem
Status: PROPOSED

The central entropy theorem target is sound release. For every source and adversary allowed by the model, the material released by the procedure should meet its declared conditional or abort-weighted distance criterion.

This target requires a chain of premises: a joint source model, valid evidence, complete public transcript, correct handling of selection and stopping, appropriate seed independence, and the exact extractor construction. Implementation correctness must connect the actual operation to that mathematical procedure.

Only after those obligations are fixed should the research optimize yield. Otherwise a candidate can appear more efficient by weakening the certificate, hiding rejection costs, or changing the meaning of the reported error.

A useful objective is certified output per unit resource under a fixed soundness target. Resources may include collection time, energy, testing effort, seed generation, and discarded samples. Different objectives can produce different optimal policies.

The proposed experiment compares adaptive admission against the best fixed schedule under matched premises. It should report the distribution of output lengths and delays, not only one average. A policy that occasionally produces a long key but frequently blocks the application may have a different practical value from one with steady output.

A falsifier is an allowed source state that violates the claimed smooth-entropy premise or produces output beyond the complete declared distance budget. A failed classifier is not such a proof of soundness, and a high visual randomness score is not a substitute for the certificate.

This formulation makes the innovation measurable. The question is how much useful certified material can be released while preserving an unchanged, explicit guarantee.

Resource comparisons should count the randomness used for testing and basis choices under the chosen model. Hidden consumption can otherwise make an adaptive schedule appear more productive than its matched baseline.

<!-- PAGE 10 -->
## Exercise: allocate an extraction margin
Status: DERIVED

Assume a normalized admitted block has a justified smooth-min-entropy lower bound of 400 bits, with smoothing parameter $2^{-90}$. Choose the conservative extraction allowance $\eta=2^{-60}$. What output length does the rule on page four permit?

The entropy margin is 120 bits, so the permitted length is at most 280 bits. The displayed extractor bound is

$$
\Delta\leq2^{-89}+2^{-61}.
$$

Now suppose an additional certification failure probability of $2^{-70}$ is valid on the same accepted experiment and a suitable mixture argument applies. The resulting bound is at most $2^{-70}+2^{-89}+2^{-61}$, which is below $2^{-60}$.

These numbers are assumed inputs, not device measurements. The calculation checks the release arithmetic once the premises have been supplied.

What happens if the system instead outputs 320 bits? The extraction term becomes $2^{-41}$, so the earlier target is no longer supported by this bound. A longer textual representation, a color transformation, or a more complicated deterministic postprocessing step does not restore the missing margin.

Finally, suppose the seed was chosen before an adaptive procedure selected the block based on that seed. May the same arithmetic be used? Not without a theorem covering the resulting dependence. The numerical inequality cannot repair an invalid input contract.

The exercise illustrates the whole chapter: define the state, preserve the seed premise, include every error contribution, then compute the output length. Chapter 10 studies the selection and stopping rules that make this sequence difficult in an adaptive system.



# Chapter 10: Correlation, selection, and stopping

<!-- PAGE 1 -->
## The controller becomes part of the source
Status: PROPOSED

An adaptive collector does more than observe a source. It chooses when to sample, which channels to use, when to stop, and which block to release. Those decisions help determine the distribution of the released material.

The source model must therefore include the controller. A theorem about a block collected at a fixed time does not automatically describe a block selected after inspecting several candidates. The selection rule may depend on information correlated with the adversary's view.

This is not an argument against adaptation. Adaptation can conserve energy, respond to drift, or reduce delay. The research question is whether those benefits can be obtained under a certificate that remains valid for the actual procedure.

The proposed model represents a history containing observations, tests, prior disclosures, and decisions. At each step, the controller chooses an action permitted by its policy. The final release is a function of that history and of any fresh randomness the procedure uses.

The public portion of the history belongs in the conditioning transcript. Private controller state can still affect source selection and must be represented where the theorem requires it. Calling a decision “internal” does not make its statistical effects disappear.

A successful admission proof should cover the complete path from initial collection to final selection. It should say whether its guarantee is unconditional, conditional on acceptance, or weighted by acceptance. Chapter 9 showed why those outcomes differ.

The following pages build small counterexamples and repairs. Their purpose is to expose exactly where ordinary statistical reasoning needs a sequential or joint argument before it can support a private-key claim.

<!-- PAGE 2 -->
## Memory can hide behind balanced marginals
Status: DERIVED

Imagine a source that begins by drawing a fair bit and then repeats it for one thousand samples. Every sample position has a balanced marginal distribution across repeated experiments. The whole block contains only one bit of uncertainty.

A second source draws one thousand independent fair bits. Its marginal distribution at every position is identical to the first source, but its joint distribution contains one thousand bits of min-entropy in the no-side-information model.

This example shows why source memory matters. Observing a balanced frequency over many separate positions does not establish that the positions contribute independent resources. A collector can encounter the same problem when channels share state or when repeated reads return a buffered event.

A more realistic theoretical model might specify a transition process. Conditional distributions then describe what new uncertainty appears after the earlier history is known. The task is to bound the uncertainty of the full output under the permitted dependence, not to assume dependence away.

The proposed ledger records a correlation family or event ancestry. Two interfaces reading the same buffer should remain linked even if their output formats differ. Restarting a process should not create a new physical-event credit when it restores the same retained state.

A useful test can reveal some forms of memory, but no finite set of convenient tests proves independence against every allowed process. The certificate needs an explicit model class and evidence supporting membership in that class.

This distinction allows research to be ambitious without becoming vague: improve the model of dependence or the theorem that tolerates it, then measure the resulting increase in certified yield.

<!-- PAGE 3 -->
## Conditioning can amplify a difficult branch
Status: DERIVED

Consider a purely classical source and side-information model. Let $A$ be an acceptance event of probability $q>0$. The best guessing probability on the normalized accepted branch satisfies a general bound

$$
p_{\mathrm{guess}}(X\mid E,A=1) \leq \frac{p_{\mathrm{guess}}(X\mid E)}{q}.
$$

One way to see the bound is to write the accepted joint probabilities before normalization. For each side-information value, the largest accepted probability is no larger than the largest original probability. Summing and dividing by $q$ gives the result.

Taking negative logarithms yields

$$
H_{\min}(X\mid E,A=1) \geq H_{\min}(X\mid E)+\log_2 q.
$$

If $q=2^{-20}$, the generic lower bound can lose twenty bits. The bound may be loose, but it shows why rare acceptance deserves explicit accounting.

This derivation assumes the stated classical variables and event. A quantum procedure with additional measurements, disclosures, or state changes needs the corresponding selected-state argument. The equation should not be transferred by analogy to an unspecified physical operation.

The result also does not repair an incomplete transcript. If the admission process publishes additional information, that information belongs in the conditioning before the final bound is claimed.

For NAZA, the practical rule is to preserve acceptance probability and branch semantics alongside entropy credit. A source can look strong before selection while the released subset is difficult. Reporting only the preselection quantity can conceal exactly the cases that the application will receive.

When acceptance is extremely rare, the lower bound may become uninformative. That is a limitation of the generic argument, not permission to substitute the original entropy value.

<!-- PAGE 4 -->
## Repeated fixed-time tests change the event
Status: DERIVED

Suppose a synthetic test has a false-positive probability of 0.01 under its null model. Run one hundred independent versions and accept the first positive result. The chance of seeing at least one positive is

$$
1-(1-0.01)^{100}\approx0.634.
$$

The individual test's one-percent error has not remained the error of the selection procedure. The procedure asks a different question: whether any of many opportunities produces the desired outcome.

The independence assumption makes this numerical example exact. Overlapping tests on shared data can have a different dependence structure, so the same formula should not be applied automatically. The general problem remains: the final stopping and selection event needs its own analysis.

A collector that repeatedly evaluates an entropy score and stops when it crosses a threshold is performing such a sequential procedure. A fixed-time confidence interval may have been valid for a predetermined sample size while failing to provide the desired guarantee at the chosen stopping time.

A repair can use a theorem valid for the stopping rule, a properly allocated family of error probabilities, or a time-uniform method under its own assumptions. The repair should be part of the specification before observing the favorable outcome.

This is not merely a statistical technicality. The key release depends on the selected result. If the certificate describes an experiment that would have stopped at another time, the extractor receives an unsupported premise.

The proposed research therefore compares adaptive collectors only after both their source model and their stopping guarantee are fixed.

<!-- PAGE 5 -->
## A simple time-uniform construction
Status: DERIVED

Suppose each fixed-time interval $C_t$ covers a parameter $\theta$ except with probability at most $\delta_t$ under the same model. Choose positive error allocations whose sum is at most $\delta$.

The union bound gives

$$
\Pr(\exists t:\theta\notin C_t)\leq\sum_t\delta_t\leq\delta.
$$

One convenient allocation is

$$
\delta_t=\frac{\delta}{t(t+1)}.
$$

The series sums to $\delta$ because $1/[t(t+1)]=1/t-1/(t+1)$. Thus the probability that every interval covers simultaneously is at least $1-\delta$.

This construction can be conservative, and more refined confidence-sequence methods exist for specified sequential problems. [S39] Its value here is transparency: it shows how a guarantee over many possible stopping times differs from repeatedly reusing one fixed error allowance.

If $\tau$ is a chosen finite stopping time, the bad event at $\tau$ is contained in the event that some interval fails. The resulting statement bounds the probability of a bad stopped result in the overall experiment.

It does not automatically bound the failure probability conditioned on a rare acceptance event by the same $\delta$. Conditioning can amplify the probability, as the preceding pages showed. A claim about accepted keys must preserve that distinction.

Finally, a parameter interval is not yet a private-entropy certificate. The source model must connect the covered parameter to conditional entropy, including adversary information. Time-uniform statistics can solve one part of admission while leaving the physical and cryptographic bridge to be established separately.

The construction also leaves a design choice: allocating smaller errors to later times typically widens their intervals. Statistical validity and useful stopping performance must be evaluated together.

<!-- PAGE 6 -->
## A selection index is information
Status: DERIVED

Suppose a procedure collects several candidates and publishes which one it selected. The selected index can reveal information about the observations that drove the choice. Its effect belongs in the transcript.

For a classical variable $X$ and a public value $J$ taking at most $m$ possibilities, a general leakage bound can limit the loss of min-entropy by $\log_2 m$ under the corresponding classical conditioning model. But the variable in the bound matters.

If $X$ denotes the entire candidate vector, conditioning on $J$ concerns that vector. It does not automatically establish the same bound for the single selected block $X_J$. Selection changes both the disclosed information and the object being protected.

A synthetic example chooses the candidate with the most predictable visible feature. Even a short index can concentrate release on a weak subpopulation. Treating the cost as only the length of the index can miss that distributional change.

The proposed certificate therefore names the actual released variable. It includes the selection rule and all information used to choose it. If a theorem analyzes a vector and then a projection, the projection's guarantee must be derived explicitly.

This issue also appears in dashboards. A color indicating which source passed, a retry count, or a public rejection reason can become side information. Hiding a field in a graphical element does not remove its informational content.

A careful architecture can still expose useful operational information. It simply includes that disclosure in the claim and chooses a release budget that remains justified afterward.

The complete selection transcript may contain more than the final index. Public scores and rejection reasons can reveal additional distinctions even when the winning index has a short encoding.

<!-- PAGE 7 -->
## Adaptation should optimize a fixed objective
Status: PROPOSED

An adaptive policy can choose collection actions to improve a declared objective, such as certified private bits per joule under a fixed secrecy target. The objective should remain fixed while candidates are compared.

The policy's state may include operating conditions, admitted history, remaining resource budget, and uncertainty about source parameters. Its actions may include sampling another block, switching an allowed source, performing a test, releasing a justified length, or aborting.

The permissible actions are constrained by the admission contract. A policy cannot increase yield by ignoring a failed premise or by spending the same source credit twice. A forecast about future risk may change which allowed action is preferable, but it cannot manufacture an entropy certificate.

A useful synthetic comparison uses the same source family, environment access, security error, seed accounting, and resource prices for every policy. The adaptive policy competes with the best fixed schedule, not with an intentionally weak baseline.

The study should report more than an average yield. Long delays, frequent rejection, and rare high-output bursts can affect an application differently. Distributional results reveal whether the policy improves dependable service or merely produces a few impressive runs.

Model uncertainty also matters. A policy optimized for one drift pattern may perform poorly under another. Sensitivity analysis should vary the parameters and correlations that the certificate permits.

The proposed innovation is therefore a constrained control problem with a preserved soundness target. The control layer searches for efficiency inside that target. It does not redefine the security criterion whenever a more permissive rule produces a better score.

<!-- PAGE 8 -->
## Preserve a separation between design and evaluation
Status: PROPOSED

A research team can overfit a source policy to the examples used during development. Each revision may remove a known failure while exploiting an unexamined feature of the same small scenario set. The final score then measures familiarity with the examples as much as general behavior.

The proposed evaluation separates design cases, regression cases, and held-out cases. A counterexample discovered during development becomes a regression case. Once a held-out case is inspected and used to revise the policy, it joins the known set rather than retaining its earlier status.

This separation does not produce a cryptographic proof. It improves empirical comparisons and makes the source of apparent progress clearer. A theorem must still cover every source and adversary allowed by its model.

Predeclared metrics also help. The study should define accepted-key secrecy, abort-weighted secrecy, yield, delay, energy, and rejection cost before choosing a favorable reporting slice. If a policy changes output lengths, report their distribution.

A synthetic experiment can include duplicated sources, drift, delayed diagnostics, seed-dependent selection, and rare accepted branches. These cases test whether the proposed certificate responds to specific violations. They should remain abstract model cases rather than procedures against third-party systems.

The study should record why a case is allowed or excluded. Finding a failure in an excluded world may motivate a broader model, but it does not by itself refute a theorem with narrower premises. Finding a failure while all premises hold is more decisive.

This approach keeps evaluation useful for discovery while preserving the distinction between sampled evidence and a universal guarantee.

<!-- PAGE 9 -->
## Sequential entropy theorems require model matching
Status: MIXED

Independent sampling is convenient, but many useful sources have memory. Entropy-accumulation research develops ways to relate a sequential process to a global entropy statement under specified conditions. [S40] The existence of such a theorem is a research opportunity, not a blanket justification for adding local scores.

A proposed application should identify the sequence of channels or rounds, the classical observations produced in each round, the relevant quantum side information, and the dependence conditions required by the theorem. It should then state the tradeoff function or local bound and the finite-size correction in the theorem's own convention.

These ingredients must describe the actual adaptive procedure. If the controller changes the source, discards rounds, or reveals a selection statistic, the proof must account for those operations. A theorem for a fixed sequence cannot be imported merely because the resulting diagram also has boxes labeled “round.”

The most useful research artifact is a mapping from each theorem premise to a property of the proposed collector. Some premises may be justified by construction; others may need physical characterization or a stronger assumption. Missing mappings should remain visible.

This approach can support genuine innovation. A new controller or certificate may make an existing theorem applicable to a useful source family. A new theorem may weaken an unrealistic condition. Both are more substantial contributions than relabeling marginal estimates as accumulated entropy.

The book does not claim such an end-to-end result for NAZA. It identifies the proof gap and the information an eventual result would need to provide before the ledger could safely authorize the claimed release.

<!-- PAGE 10 -->
## Exercise: distinguish global and accepted error
Status: DERIVED

A sequential estimator uses fixed-time intervals with error allocation $\delta_t=\delta/[t(t+1)]$, where $\delta=0.05$. It stops when a declared rule accepts a block. What does the union-bound construction establish?

It establishes that the probability of any interval failure over the whole sequence is at most 0.05, assuming every fixed-time interval has its stated coverage under the same model. Therefore the probability of a bad accepted result is also at most 0.05 in the overall experiment.

Suppose acceptance occurs with probability 0.1. Does the construction alone show that only five percent of accepted results are bad? No. Dividing the global bad-acceptance bound by the acceptance probability permits a conditional upper bound as large as 0.5. A sharper accepted-branch claim needs additional analysis or a tighter global allocation.

Now suppose the controller chooses the extractor seed before observing candidates and selects a block because its extracted output has a preferred pattern. Does time-uniform estimation solve that problem? No. The estimator's coverage and the extractor's seed-independence requirement are different premises.

A repaired procedure could fix collection, selection, stopping, admission, and output length before obtaining the independent extractor seed. It would still need a certificate for the normalized accepted state or a clearly reported abort-weighted guarantee.

The exercise shows how several correct local arguments can fail to compose if their experiments differ. The next chapter introduces an entropy ledger designed to preserve these distinctions across blocks, transformations, and release decisions. The ledger is useful only when its records faithfully carry the mathematical conditions that justified each credit.



# Chapter 11: The entropy admission ledger

<!-- PAGE 1 -->
## Make every credit traceable
Status: PROPOSED

The entropy admission ledger is a proposed coordination mechanism for claims about source material. It does not generate entropy and does not prove a physical model merely by storing it. Its purpose is to prevent a justified claim from losing its conditions as material moves through a system.

A ledger entry identifies a raw event or block, the transformations applied to it, the observer model, the certificate, the public transcript, and the permitted release profile. It also records which reservations or outputs depend on the entry.

The design responds to a practical composition problem. A source team may report a bound, a protocol team may select a length, and a service may derive several keys. If the handoffs retain only the number of output bytes, the assumptions supporting the bound can disappear.

The proposed record makes those handoffs explicit. A release request refers to a certificate version and an intended use. The admission rule checks that the model, transcript, seed timing, output length, and error allocation remain compatible. A successful check creates a durable release record.

This is a conservative accounting design. It can support a stronger theorem when one becomes available, but it should not assume that every transformation adds credit or that every new identifier represents a new event.

The ledger's main benefit is reviewability. It lets a reader answer where a key's claimed private uncertainty came from, which evidence supported it, what was disclosed before release, and whether the same underlying claim was reused elsewhere. Those answers connect the entropy theory to the wider NAZA lifecycle.

<!-- PAGE 2 -->
## A record needs semantics, not just fields
Status: PROPOSED

A useful entry contains more than a timestamp and an entropy number. Its identifier must distinguish the underlying event from a copied representation. Its model identifier must resolve to stated conditions. Its lower bound must name the entropy notion, side information, and smoothing convention.

The entry should also record the public transcript dependencies, admission event, selected output length, certification error, and extractor-seed requirements. For an adaptive source, the stopping and selection rules are part of the record.

A conceptual certificate can be written as

$$
\mathcal{R}=(i,M,T,k,\varepsilon,\delta,\mathcal{U},\mathcal{D}).
$$

Here $i$ identifies the source object, $M$ the model, $T$ the relevant transcript, $k$ the bound, $\varepsilon$ the smoothing allocation, $\delta$ the certification allocation, $\mathcal{U}$ the permitted uses, and $\mathcal{D}$ the dependencies. The notation compresses a specification rather than replacing one.

The permitted-use field is especially important. A certificate for one fixed-length extraction may not authorize arbitrary repeated outputs. A bound on an unconditional source may not authorize a rare accepted branch. A classical-side-information model may not support the stated quantum observer.

Records can be authenticated to preserve origin and integrity. That protection does not establish that the model is true or the certificate sound. The ledger therefore stores support references and unresolved premises alongside the signed assertion.

This makes an entry a reviewable statement. Its meaning survives transfer between components because the receiving component can check the exact profile it relies on. A bare number would force the receiver to reconstruct assumptions that may never have been stated.

<!-- PAGE 3 -->
## Correlation families prevent duplicate credit
Status: PROPOSED

Several records can describe the same uncertainty. A raw sample, its compressed representation, its colorized visualization, and an LLM summary may all descend from one event. The ledger should preserve that ancestry.

The proposed dependency graph distinguishes new-source edges from transformation edges. A new-source edge requires a supported joint or conditional contribution. A transformation edge preserves a relationship to existing material and does not automatically create credit.

Correlation families are conservative groups of entries that cannot safely be treated as independent without further evidence. A family may include channels sharing a physical event, devices sharing a seed, or blocks connected through retained source memory.

The family is not a claim that every pair is perfectly correlated. It is a warning that their credits need a joint argument. Better evidence may split a family or justify a conditional bound, but the change should be documented as a new certificate.

A synthetic example has two collectors that receive different encodings of the same 128-bit block. The graph has one source event and two transformation branches. Issuing separate certificates of 128 bits for each branch does not establish 256 independent private bits.

A second example has two genuinely distinct events but a public record linking their values through a deterministic relation. The events may be physically separate while the relevant outputs are still dependent. The graph must include the disclosed relation.

This model helps the architecture distinguish visible multiplicity from useful uncertainty. It also gives reviewers a precise falsifier: if a supposedly independent allocation can be traced to the same credited event without a valid joint theorem, the accounting claim has failed.

<!-- PAGE 4 -->
## Reserve a release profile, not an imaginary remainder
Status: DERIVED

Suppose a block has a justified bound of 512 bits and a chosen extraction allowance of $2^{-64}$ with zero smoothing for illustration. The conservative rule from Chapter 9 permits a fixed joint output of at most 384 bits.

A proposed allocation can generate that one supported 384-bit output and divide it into three 128-bit role keys under the joint guarantee. The ledger records one extraction event and three descendants. It does not claim that three unrelated source events occurred.

Now suppose the procedure generates only a 256-bit output. It would be incorrect to infer automatically that the numerical difference between 512 and 256 is a fresh independent source credit waiting to be spent. The extraction margin is part of the security argument, and any further release needs a residual or joint-output theorem.

The proposed reservation therefore names a complete profile: source, theorem, output tuple, length, error allocation, seed treatment, and allowed exposures. The accounting unit is the supported release, not a fungible pile of unexplained “entropy coins.”

This distinction prevents a common arithmetic error. A security margin is not necessarily an independently reusable remainder. The certificate's inequality describes the output guarantee, not a physical consumption process with a universal conservation law.

A stronger theorem may permit more flexible allocation. The ledger should be able to record that theorem and its conditions. Until then, conservative single-use crediting is a defensible policy that favors soundness over maximum yield.

The research problem is to improve useful allocation while preserving a precise joint secrecy statement for every released descendant.

<!-- PAGE 5 -->
## Concurrency requires a durable decision boundary
Status: PROPOSED

Two services may request material from the same admitted block at nearly the same time. If both read an unreserved entry and independently authorize release, the ledger can violate its own conservative allocation policy even when each local calculation is correct.

The proposed state transition must therefore have a defined atomic boundary. A request reserves a particular release profile, and competing requests observe that reservation before allocating the same credit. The durable record identifies which request owns the reservation.

Crash recovery complicates the transition. If extraction occurred but the acknowledgment was lost, repeating the operation under a new identity may create an unsupported second release. If the ledger marks the profile consumed before the output becomes available, it may lose useful work while preserving safety.

These are the same broad transaction tensions encountered with command effects, but the entropy semantics differ. The ledger must know whether a repeated operation returns the same already-authorized output, creates a new output, or changes the observer's view. Each case has different proof obligations.

The conservative design retains ambiguous reservations until a justified recovery rule resolves them. It does not assume that silence means no release occurred. A durable output identity can make retransmission refer to the same authorized result.

This is a proposed systems invariant, not a proof of the source certificate. Correct ledger behavior can prevent duplicate allocation while the underlying source model remains wrong. The architecture needs both layers: sound admission and faithful enforcement of the admitted use.

Chapter 18 examines analogous issues where the consumed resource is authority and the resulting event is an external application effect.

<!-- PAGE 6 -->
## Rollback resistance preserves accounting history
Status: PROPOSED

An entropy ledger that can be restored to an earlier snapshot may forget that a source credit was already released. The same record can then appear available again even though the adversary or recipient retains the earlier output.

The proposed recovery model therefore treats ledger history as part of the protected state. A monotonic reference or an external witness can help detect that a restored state is older than an accepted commitment, under the selected storage and witness assumptions.

The witness does not prove that the source had the claimed entropy. It provides evidence about an accounting history. A signed receipt saying “release completed” is an accountable assertion; it does not erase copies or establish physical secrecy.

The record should distinguish several coordinates: source-event identity, certificate version, reservation identity, release sequence, and witness position. Resetting one coordinate must not silently reset all the others.

A synthetic example restores a collector's data and its local ledger from before a release. An independent witness still records the later release sequence. The recovered collector can detect the mismatch and refuse to treat the old credit as unused. If both collector and witness share one rollback domain, that protection may disappear.

This illustrates why the administrative dependency graph matters even for entropy accounting. Several named services can share one restoration authority or backup path.

The research target is a history-preservation claim under explicit corruption and storage assumptions. It should state which rollbacks are detected, which records remain trustworthy, and how ambiguous state affects availability. It should not claim universal protection merely because the ledger uses hashes or signatures.

<!-- PAGE 7 -->
## New disclosures can change future permissions
Status: PROPOSED

An entropy certificate is conditioned on an observer model and transcript. If additional information is disclosed, future use of the source or its descendants may need a new argument.

A disclosed raw block is an obvious example. A less obvious case is a diagnostic value correlated with several outputs, a retained source state, or an exposed derivation root. The significance depends on which keys and uses the certificate was intended to protect.

The ledger should therefore record disclosure events as changes to the relevant dependency graph. It can prevent future allocations that relied on an obsolete view. It cannot retroactively make an already exposed key secret.

The policy response may distinguish past guarantees from future use. A historical theorem may have covered secrecy until a specified disclosure. A new release after that disclosure requires a different premise. A recovery procedure may obtain fresh material and establish new lineage rather than pretending the old source credit has healed.

Age rules fit here as operational constraints. A maximum collection age may trigger rejection or recollection. It should remain separate from a mathematical claim that entropy decays at a universal rate.

The proposed ledger can also retain uncertainty. If a possible disclosure is unresolved, policy may conservatively suspend related uses. The record should identify this as a decision under uncertainty, not as evidence that disclosure definitely occurred.

This design makes the architecture responsive without turning every alarm into a factual conclusion. It preserves the difference between a risk signal, a confirmed state change, and a theorem premise, while allowing each to affect authorized future actions in a defined way.

<!-- PAGE 8 -->
## Measure useful yield without hiding cost
Status: PROPOSED

A ledger introduces storage, verification, coordination, and possible waiting. Those costs should be measured alongside any improvement in accounting soundness. An elaborate record system is not automatically an efficient one.

A proposed yield measure divides useful certified output by a declared resource, such as elapsed time or energy. The numerator excludes rejected material and unsupported credits. The denominator includes collection, testing, coordination, and the seed resources required by the model.

Suppose two synthetic policies each collect one thousand raw bits per second. Policy A releases 200 certified bits per second after its complete accounting. Policy B advertises 400 bits but omits a required test and double-counts a transformed copy. The advertised rates do not form a valid comparison because only one numerator has the stated meaning.

Now suppose both policies meet the same certificate and secrecy criterion, but one adds enough coordination delay to block the application frequently. Mean yield alone still misses the service effect. Report delay distributions, rejection rates, and availability cost.

The proposed comparison should include a simpler baseline with the same soundness target. The ledger's benefit may be prevention of duplicate claims rather than a higher raw rate. Those are different outcomes and should be reported separately.

A research hypothesis could state that explicit ancestry and reservation semantics reduce unsupported releases in a declared model family while maintaining a specified throughput floor. The test would compare matched policies and search for counterexamples to the invariants.

This turns the ledger from a decorative audit feature into a candidate mechanism with measurable benefits, costs, and failure conditions.

<!-- PAGE 9 -->
## The ledger's theorem target
Status: PROPOSED

The proposed theorem connects admission records to released outputs. Under sound source certificates, correct implementation of the selected extractor profiles, complete transcript accounting, and durable allocation semantics, every release should correspond to an authorized profile whose joint secrecy guarantee includes that output.

The target has two parts. **Semantic soundness** says the profile's mathematical premises match the actual release procedure. **Accounting safety** says the ledger does not authorize incompatible uses of the same credit.

A conceptual trace property is

$$
\mathrm{Release}(y) \Longrightarrow \exists r:\mathrm{Admitted}(r)\wedge\mathrm{AuthorizedUse}(y,r).
$$

Existence alone is insufficient if several incompatible releases can point to the same record. The profile must specify the allowed joint output set or conservative consumption rule, and the ledger must preserve it across concurrency and recovery.

The proof should also identify what the record does not establish. A signature on a certificate does not validate the physical model. A witness receipt does not prove erasure. An authenticated controller decision does not create a fresh independent seed. Those are separate premises or obligations.

A useful falsifier is an allowed execution in which a released output lacks a compatible admitted profile, or two releases exceed the joint use authorized by their certificate. Another is a source model satisfying every declared premise whose output violates the promised secrecy criterion.

The research value lies in joining these two kinds of reasoning without confusing them. Cryptographic and statistical claims supply the resource; durable systems semantics preserve the authorized use. A complete NAZA argument needs both.

<!-- PAGE 10 -->
## Exercise: audit a forked ledger
Status: DERIVED

A collector admits one block for a single fixed extraction. It then copies its ledger state to two workers. Each worker sees the profile as unused, chooses a different output label, and releases a key. Both records carry valid signatures.

Has the conservative allocation policy been preserved? No. The labels and signatures do not create a joint extraction theorem or a shared consumption decision. The system has authorized two uses where its certificate permitted one.

A repaired design could provide one durable reservation, return the same already-authorized output on retry, or adopt a stronger joint profile with a proof covering both releases. The repair depends on the intended semantics; renaming the outputs is insufficient.

Now suppose the collector had instead admitted a fixed 256-bit uniform output tuple and the workers received disjoint 128-bit portions under that one profile. Could that be legitimate? Yes, if the joint guarantee and exposure model cover the division. The ledger should record one authorized tuple and its descendants rather than two independent source credits.

Finally, imagine the raw block is later copied into a public diagnostics archive. What can the ledger do? It can update the disclosure history and restrict future uses that relied on the old view. It cannot erase the public copy or restore secrecy to information already learned.

The exercise demonstrates why the ledger's state is a record of justified claims rather than a physical reservoir. Good accounting prevents unsupported use, while fresh secrecy ultimately depends on the underlying source, observer model, and construction. Chapter 12 returns to those physical assumptions through a controlled decoherence example.



# Chapter 12: Decoherence and controlled physical sources

<!-- PAGE 1 -->
## Ask what the environment learns
Status: MIXED

Decoherence describes the loss of certain observable quantum coherences through interaction with an environment. The environment can also carry information about the system. That relationship is central to established decoherence theory. [S16]

For a security source, the relevant question is not merely how mixed the local state becomes. It is how much uncertainty remains about the eventual classical output for an observer with the allowed environment and public transcript.

This chapter studies one small model in detail. A qubit begins in a known pure superposition, undergoes pure dephasing, and is later measured in the computational basis. The adversary receives the full purifying environment. These assumptions make the guessing problem tractable and produce a useful counterexample to the idea that more visible noise always means more private randomness.

The model is deliberately narrow. It does not establish that every physical source leaks its full environment, and it does not claim that one fitted noise parameter completely characterizes a device. Its purpose is to show how a physical evolution and an observer model combine into a conditional-entropy calculation.

The proposed NAZA research direction then asks whether controlled preparation, measurement schedules, and source admission can improve certified output under a complete physical model. The objective is a useful resource measure such as private bits per joule, with testing and stopping costs included.

This keeps the physical ambition connected to an auditable claim. A sophisticated apparatus is valuable when it supplies a better-supported source, a useful quantum functionality, or a stronger guarantee under stated conditions. Its appearance alone cannot establish any of those properties.

<!-- PAGE 2 -->
## A pure-dephasing generator
Status: DERIVED

Consider the Markovian model

$$
\dot\rho=-\frac{i}{\hbar}[H,\rho]+\frac{\gamma}{2}(Z\rho Z-\rho),
$$

with Hamiltonian $H=\hbar\omega Z/2$ and rate $\gamma\geq0$. The rate has units of inverse time; $\omega$ is an angular frequency. This is a particular generator within the general framework of quantum dynamical semigroups. [S37]

The diagonal entries in the computational basis remain unchanged. For the off-diagonal entry, the equation reduces to

$$
\dot\rho_{01}=-(\gamma+i\omega)\rho_{01}.
$$

Solving the scalar differential equation gives

$$
\rho_{01}(t)=e^{-(\gamma+i\omega)t}\rho_{01}(0).
$$

The factor $e^{-\gamma t}$ reduces coherence magnitude, while the Hamiltonian term rotates its phase. Because the Hamiltonian is diagonal in the chosen measurement basis, it does not change the probabilities of the later computational-basis outcomes.

The result is exact for this stated model. It is not a universal law for every noisy device. A different coupling, non-Markovian behavior, or different initial state can require a different equation.

This explicit specification is useful because every term has a physical interpretation and a unit. It prevents an undefined “decoherence strength” from being inserted into a security formula without a model.

The next step is to connect the local evolution to environmental states. The local equation describes the qubit's reduced state; the adversary's guessing probability requires the joint-state assumptions that explain which information is available outside the qubit.

The product $\gamma t$ is dimensionless. If the rate is uncertain, a source claim should propagate that uncertainty through the permitted model range instead of treating a fitted central value as exact.

<!-- PAGE 3 -->
## A dilation exposes the conditional states
Status: DERIVED

Let the initial qubit be $|+\rangle$, an equal superposition of computational-basis states. A pure dephasing interaction can be represented by correlating each basis state with an environment state.

Write the transformation conceptually as

$$
|j\rangle\longmapsto|j\rangle|e_j\rangle.
$$

For the stated model, the magnitude of the environment-state overlap is

$$
r=|\langle e_0|e_1\rangle|=e^{-\gamma t}.
$$

After the qubit is measured in the computational basis, the two outcomes are equally likely. The environment is left in the corresponding conditional state. Giving the adversary the full environment therefore creates the binary discrimination problem introduced in Chapter 8.

The optimal guessing probability is

$$
p_{\mathrm{guess}}(Z\mid E) = \frac{1+\sqrt{1-r^2}}{2}.
$$

The conditional min-entropy is the negative base-two logarithm of this quantity. When the environment states are identical, they reveal no information about the outcome. When they become orthogonal, the observer can distinguish the outcome perfectly.

This calculation explains why environmental access is not an optional footnote. The same local measurement can remain uniformly distributed while its result becomes increasingly predictable to the environment holder.

The phase produced by the diagonal Hamiltonian does not change the overlap magnitude relevant to this equal-prior discrimination formula. The magnitude $r$ is therefore sufficient within this particular pure-state model.

The dilation also makes the security question operational: the observer chooses a measurement on the conditional environment state after the output basis is known. The honest qubit's local histogram alone cannot describe that choice.

<!-- PAGE 4 -->
## Local entropy and private entropy move apart
Status: DERIVED

The reduced qubit has eigenvalues $(1+r)/2$ and $(1-r)/2$. Its von Neumann entropy is therefore the binary entropy

$$
S(\rho)=h_2\left(\frac{1+r}{2}\right).
$$

Meanwhile, the private min-entropy of the later classical outcome is

$$
H_{\min}(Z\mid E) = -\log_2\left(\frac{1+\sqrt{1-r^2}}{2}\right).
$$

As $\gamma t$ increases, $r$ decreases. Local mixedness rises toward one bit, while private min-entropy against the full environment falls toward zero.

The checked analytical values illustrate the contrast:

| Dimensionless time | Local entropy | Private min-entropy |
|---:|---:|---:|
| 0 | 0.000000 | 1.000000 |
| 0.5 | 0.715349 | 0.155968 |
| 1 | 0.900046 | 0.051494 |
| 2 | 0.986747 | 0.006652 |

The entries are measured in bits and are deductions from the model, not observations of hardware. Rounding explains their displayed precision.

At the starting point, the qubit is pure, so its local von Neumann entropy is zero. Yet its computational-basis measurement gives one private random bit under the stated environment assumption. At long times, the qubit is locally maximally mixed, but the environment can reveal the outcome.

There is no contradiction. Local state entropy and conditional guessing entropy answer different questions. The example provides a decisive test of any proposal that treats them as interchangeable.

For NAZA, the useful control objective must therefore refer to certified conditional entropy of released outputs, not simply to the amount of local mixedness or visible fluctuation produced by a device.

<!-- PAGE 5 -->
## Restricting access changes the problem
Status: DERIVED

The full-environment model can be conservative. If the adversary receives only a specified fragment or a noisy transformation of the environment, its guessing problem uses the resulting conditional states.

A different accessible environment, mixed initial condition, or observation channel needs its own conditional states. The equation is a precise result for the chosen experiment, not a generic conversion from any noise measurement into a secrecy estimate.

Discarding information cannot improve the best guessing probability beyond what was possible with the larger system. Any measurement on the restricted output can be viewed as a permitted procedure applied to the larger input. The larger observer can therefore do at least as well.

This gives the direction of a comparison:

$$
p_{\mathrm{guess}}(Z\mid E_{\mathrm{fragment}}) \leq p_{\mathrm{guess}}(Z\mid E_{\mathrm{full}}).
$$

The associated min-entropy inequality reverses direction. However, the amount of improvement is not determined by a phrase such as “half the environment is accessible.” The accessible subsystem and its conditional states must be defined.

A small fragment might contain nearly all relevant distinguishing information, or a large fragment might contain little. Physical size and information content are different quantities.

The proposed experiment can compare explicit channels from the full environment to the accessible record. Each channel yields a new state-discrimination calculation. This produces a sensitivity analysis with a clear mathematical meaning.

The restriction also needs evidence if it is used in an operational claim. A model can assume an inaccessible subsystem, but the apparatus and environment must justify that assumption to the intended degree. An undiscovered classical copy could overwhelm the benefit of a carefully restricted quantum fragment.

The research aim is to understand which physical boundaries actually support private uncertainty and which merely create an appealing visual separation in a device diagram.

<!-- PAGE 6 -->
## Controlled noise is not automatically a secrecy resource
Status: PROPOSED

A designer may deliberately add noise, vary a measurement schedule, or couple a source to another system. Each intervention changes a physical process. Whether it improves secrecy depends on the resulting joint state and the observer model.

The dephasing example shows one intervention that increases local mixedness while helping the environment predict the chosen output. Other models may behave differently. The correct response is to calculate the relevant conditional quantity, not to declare all noise either beneficial or harmful.

A proposed control study should identify the preparation, coupling, measurement, accessible environment, and public control transcript. If control choices are revealed, that revelation belongs in the side information. If choices require private randomness, its source and cost belong in the accounting.

The study also needs a baseline. Comparing an adaptive device with a poorly tuned fixed setting can exaggerate the value of control. A fair comparison uses the best fixed setting within the same allowed hardware, soundness target, and resource budget.

The result may be a tradeoff. A faster schedule might produce more raw outputs but lower certified uncertainty per output. A more conservative setting might reject fewer blocks but consume more energy. The useful metric depends on the application.

The proposed innovation is a controller whose optimization is constrained by a sound admission certificate. The controller can search for useful operating regions, while the certificate determines which outputs may be credited. This division lets physical exploration proceed without allowing a favorable score to rewrite the security premise.

Changing controls can also create dependence across successive trials. A controller that remembers earlier observations needs a joint source argument, even when each isolated setting has a familiar single-qubit description.

<!-- PAGE 7 -->
## Optimize certified bits per resource
Status: PROPOSED

Let a policy $\pi$ choose permitted source controls and measurement schedules. Let $\ell_\pi$ be the number of useful certified output bits and $W_\pi$ the energy consumed in a declared trial. A possible research objective is

$$
\max_{\pi}\frac{\mathbb{E}[\ell_\pi]}{\mathbb{E}[W_\pi]}, \qquad \mathbb{E}[W_\pi]>0.
$$

The ratio of expectations is one specific metric. It is not generally the same as the expectation of a per-trial ratio. The study should state which quantity matches the intended service.

The numerator must use a fixed secrecy criterion. Rejected output does not count as useful material, and unsupported entropy credits do not enter the total. The denominator includes preparation, measurement, testing, control, and other costs declared relevant to the comparison.

Seed and basis-choice resources need accurate treatment. A public seed may have different accounting from a consumed private choice, and a reuse theorem may change the required budget. The model should not silently treat all required randomness as free.

A second objective could constrain a latency tail or a minimum sustained yield. Without such constraints, a policy that waits indefinitely for an unusually favorable event might look attractive on one narrow ratio while failing the application.

The proposed evaluation searches for a Pareto frontier among certified yield, energy, delay, and trust assumptions. It should report how the frontier changes when environmental access or source drift is varied.

No optimization result is claimed here. The contribution is a well-posed target that turns “advanced entropy hardware” into a comparison that can be supported or refuted under explicit models.

The comparison should distinguish capital hardware assumptions from per-trial operating cost. A source with excellent energy yield may still require a trust arrangement or physical capability unavailable to the intended system.

<!-- PAGE 8 -->
## A four-branch experiment
Status: PROPOSED

A proposed study can separate four branches without changing the underlying security criterion.

The null branch uses a fixed admission and control schedule chosen as a strong baseline. It establishes what the available source model can support without adaptive intelligence.

The physical branch allows a specified adaptive controller, characterized drift, and declared environmental access. Its outputs remain governed by ordinary physics and the same entropy-admission requirements.

The oracle branch supplies additional intervention-specific information stipulated by the hypothetical future model developed in Chapter 29. It keeps hardware, permitted actions, and costs otherwise matched. Any benefit is conditional on the extra axiom.

The adversarial branch varies allowed correlations, disclosure paths, seed-dependent selection, rare acceptance, and source-model departures. It searches for cases in which a claimed guarantee fails while its stated premises still hold.

These branches answer different questions. Success in the oracle branch does not validate physical future access. A failure caused by violating a source premise may reveal an operational risk but is not a counterexample to a theorem that explicitly excludes that world. A failure with every premise satisfied is more decisive.

The study should report acceptance probabilities, output lengths, conditional and weighted errors, resource use, and sensitivity to modeling choices. Exact small-state calculations can verify parts of the analysis. Finite numerical trials cannot establish a general cryptographic bound by themselves.

This design gives the ambitious branch a legitimate place while preserving a clean comparison with ordinary mechanisms. The result is a research program whose assumptions remain visible in every plotted advantage.

An ablation removes one proposed feature while preserving the comparison's other conditions. It can reveal whether an apparent gain comes from adaptation, a changed assumption, or a hidden increase in resources.

<!-- PAGE 9 -->
## Decoherence does not supply a future oracle
Status: PROPOSED

The physical model in this chapter evolves a specified quantum state and describes information available to a specified observer. It contains no mechanism that returns otherwise unavailable future theft events or counterfactual outcomes.

The book's future-oracle branch is therefore introduced separately as an ASSUMED-IMPOSSIBLE extension. Its purpose is to explore what a controller could do with intervention-indexed information if that information were granted. It is not derived from the dephasing equation.

This separation is useful for scientific reasoning. One can ask whether perfect additional information would materially improve a policy before investigating ordinary estimators that approximate parts of it. If even perfect information adds little under the allowed actions and costs, a complicated forecasting mechanism may not be valuable.

The ordinary physical branch still offers substantial research questions. Can a better joint-state model support a stronger entropy bound? Can adaptive collection improve certified yield under a valid stopping theorem? Can quantum information support a carefully scoped unopened-key cancellation function? Chapter 32 examines the last question through existing certified-deletion research.

Each question has a different success criterion. Better source characterization needs physical and statistical evidence. Better control needs matched comparisons under preserved soundness. A new lifecycle composition needs a theorem covering its auxiliary information and release order.

The proposed architecture benefits from this separation because it can develop useful ordinary components while keeping speculative assumptions explicit. It allows imagination to guide questions without turning a simulator's output into a factual claim about a real server or a proof that the underlying physical capability exists.

<!-- PAGE 10 -->
## Exercise: interpret a measured contrast
Status: DERIVED

Suppose a toy model supplies an environment-state overlap magnitude of $r=0.8$, with all the equal-prior pure-state assumptions used in this chapter. Compute the private min-entropy and the local entropy.

The optimal guessing probability is $(1+0.6)/2=0.8$, so private min-entropy is approximately 0.322 bits. The local eigenvalues are 0.9 and 0.1, giving local entropy approximately 0.469 bits.

If the same overlap is attributed to the pure-dephasing law, the dimensionless time is

$$
\gamma t=-\ln 0.8\approx0.223144.
$$

The calculation is conditional on that law and its initial-state assumptions. A measured contrast value from an unspecified device does not automatically justify every step.

Now a designer says that only half the environment is accessible and therefore halves the adversary's information. Is that a valid inference? No. The accessible subsystem and its conditional states must be specified. A small part can carry most of the distinguishing information, and “half” has no universal informational meaning.

Finally, the designer increases local noise until the measured output looks maximally mixed. Has the source necessarily improved? Not under this model: greater dephasing can reduce private uncertainty against the full environment. Another model requires another calculation.

The exercise completes the foundation developed across the first twelve chapters. A useful source claim names a process, an observer, a transcript, an entropy criterion, and a justified release rule. The next part of the book applies the same discipline to authority: which actions are permitted, how permissions can be narrowed, and how copied objects can remain bounded.



# Chapter 13: Security palettes and semantic labels

<!-- PAGE 1 -->
## A surface that explains its authority
Status: PROPOSED

A useful security surface helps a person understand what an object may do. In the NAZA proposal, color gives that explanation a visible form. A cyan panel might represent permission to read a telemetry collection; a violet panel might represent a narrowly defined maintenance action. The permission itself is a structured statement checked by the receiving system. Its appearance is a presentation of that statement.

This distinction matters because visual complexity is inexpensive. A gradient can contain millions of displayed colors while carrying only one operational category. Counting those colors as cryptographic possibilities would confuse a display encoding with uncertainty about a secret. The proposal instead asks whether the surface can make authority easier to inspect and harder to misinterpret.

Consider the fictional Aster service. It stores measurements, prepares reports, and maintains a small set of scheduled jobs. An operator needs to distinguish a report-reading object from an object that may change a schedule. Both objects can be encrypted. Encryption does not answer whether either action is authorized. The palette displays the answer supplied by a separate policy.

The chapter develops this design as a semantic interface. It introduces context descriptors, separates permissions from information-flow restrictions, and makes appearance changes testable. Information-flow lattices provide one established mathematical foundation, but the particular palette compiler and its integration with booklets are proposed here. [S04]

The resulting question is concrete: can a person and a trusted checker interpret the same object consistently? A successful design should improve inspection without making color perception part of the security boundary. Text labels, object identity, and machine-readable descriptors remain available when a display is monochrome, inaccessible, or absent.

<!-- PAGE 2 -->
## Describe the context before drawing it
Status: PROPOSED

A palette descriptor should identify the scope in which a permission is meaningful. A short color name cannot express this scope reliably. The same word, such as maintenance, can mean different actions for different tenants, services, and policy versions. A descriptor makes those dependencies explicit.

One proposed context is

$$
c=(u,r,p,v,s,d,e),
$$

where $u$ identifies the tenant, $r$ the protected resource, $p$ the purpose, $v$ the policy version, $s$ the session, $d$ the direction, and $e$ the secret epoch. A schema version determines how these fields are encoded and interpreted. Credential generation and witness position may also be needed; Chapter 24 treats those additional coordinates.

The descriptor does not prove that its own statements are true. A sender can place any resource name in an unauthenticated object. The receiver must verify the object, resolve its issuer, and interpret the descriptor through locally accepted policy. Authenticity and authorization therefore remain separate checks.

For Aster, a report reader might name tenant Aster, resource daily-summary, purpose inspection, and policy version seven. An object naming the same resource under tenant Boreal describes a different authority even if both interfaces display cyan. Resource identifiers should be unambiguous within their namespace rather than human-readable strings interpreted through undocumented aliases.

Scope should also survive forwarding. If a gateway forwards an authenticated object into a different session, it must establish the relation between the old and new contexts. Simply changing the visible panel or attaching a new session label is insufficient.

A compact descriptor is preferable to an enormous self-description when both express the same verified meaning. The design objective is complete, canonical scope, not maximal metadata. Public fields should be chosen carefully because they may disclose information even while the payload remains encrypted.

<!-- PAGE 3 -->
## Keep permission and confidentiality separate
Status: MIXED

Authority answers which effects an object may request. Confidentiality answers which information may reach which observers. These questions often interact, but they require different mathematical structures. Denning's lattice model concerns permitted information flows between security classes. It does not make every authorization problem an instance of the same order. [S04]

Let $P$ be a set of scoped effects. A delegated permission set is narrower when it contains fewer effects:

$$
P_1\preceq P_2 \quad\Longleftrightarrow\quad P_1\subseteq P_2.
$$

For confidentiality labels, write $\ell_1\sqsubseteq\ell_2$ when information at the first label may flow to a destination at the second. Combining information from two sources generally requires their least permitted common destination, often represented by a join.

Aster illustrates the difference. An analyst may have permission to run a summary operation. The operation reads a confidential measurement and a public calibration table. The analyst's authority to invoke the operation does not automatically authorize publication of every intermediate result. The result's information-flow classification depends on what it reveals and on any explicitly permitted release.

The two orders can disagree without contradiction. A tightly restricted action may read highly confidential data. A broad collection of harmless formatting actions may operate entirely on public data. A single numerical color rank cannot represent both dimensions faithfully.

The palette should therefore expose separate fields or facets. One facet identifies permitted effects; another identifies information-flow restrictions. A third can describe evidence provenance. Combining them into one color may be convenient visually, but the underlying descriptor must retain the distinctions.

This separation prevents a dangerous inference: source trust does not automatically confer privilege. Evidence and authority are different resources. Chapter 27 examines how evidence can support a decision without becoming a permission grant.

<!-- PAGE 4 -->
## Make appearance irrelevant to enforcement
Status: DERIVED

Suppose two interfaces receive the same authenticated object, but one uses a dark theme and the other a high-contrast theme. If the interfaces produce different authorization decisions solely because their colors differ, the display has entered the security mechanism in an uncontrolled way.

The proposed invariance condition is

$$
\operatorname{Sem}(\rho(D),x)=\operatorname{Sem}(D,x).
$$

Here $D$ contains semantic descriptors, $x$ contains canonical inputs and the execution schedule, and $\rho$ changes only display assignments. The function $\operatorname{Sem}$ returns authorization decisions and protected effect traces, not pixels. The equality is a design target under identical operational inputs.

This is stronger than requiring the same label text. A theme might change focus order, hide a warning, or make a control unavailable. Such changes can alter human choices even if the machine's permission checker is unchanged. The formal equality therefore applies first to machine interpretation. Human-factor evaluation is a separate experiment with different outcomes.

For a simple synthetic test, create three permission categories and all six permutations of their displayed colors. Feed the same canonical request to each rendering. The machine's accepted effect set should be identical in every case. This finite test is not a proof for all interface behavior, but it can expose an accidental dependency on a presentation code.

A second test removes colors entirely. If the system can still identify the resource, purpose, issuer, expiry, and permitted actions, the semantics are not confined to hue. Shapes and text can provide redundant presentation channels.

This requirement gives the gradient artwork a precise role. It communicates boundaries and categories while leaving the actual decision to a verified descriptor. The beautiful surface becomes an explanation of authority rather than an additional cryptographic assumption.

<!-- PAGE 5 -->
## Bind meaning into the authenticated object
Status: PROPOSED

A descriptor that exists only beside a ciphertext can be separated from it. The receiving system may then interpret an authentic payload under the wrong resource, purpose, or policy. The proposal binds the context to the cryptographic object using a canonical authenticated encoding.

For a message with payload $M$, key $K$, nonce $N$, and associated data $A$, the abstract operation is

$$
C=\operatorname{Enc}(K,N,M,A).
$$

Authenticated encryption interfaces distinguish protected plaintext from associated data that is authenticated without necessarily being encrypted. [S25] The proposed associated data includes a domain identifier, schema version, relevant context, object identity, and a commitment to the parent grant.

Canonical encoding means that one semantic object has one accepted byte representation within the selected schema. Lengths, field boundaries, missing fields, and duplicate fields must be defined. A receiver should not resolve ambiguity by selecting whichever interpretation is convenient for the application.

Authentication does not make associated data secret. An observer may learn a resource name or infer a sensitive fact from a small set of possible policy digests. When confidentiality matters, the protected object should carry the detailed descriptor inside encryption, with only the minimum routing context exposed outside.

The construction also needs a nonce allocation rule. Putting an epoch or resource identifier into associated data does not make repeated key-nonce use safe. Chapter 16 states the operational uniqueness condition across sessions, replicas, and crashes.

The proposed binding is therefore a conjunction of responsibilities. Encoding establishes a single interpretation. Cryptography protects that interpretation against undetected modification under its assumptions. Local policy determines whether the interpretation grants an effect. An interface then presents the verified meaning. None of these steps can silently replace the next.

<!-- PAGE 6 -->
## Policy changes need explicit transitions
Status: PROPOSED

Policies evolve. A resource is renamed, a new action is added, or a formerly acceptable release is restricted. An object authenticated under an older policy does not explain by itself whether the receiver should honor the old meaning, reinterpret it, or reject it.

A policy version should identify immutable semantics. If version seven changes its meaning after objects have been issued, the same authenticated bytes can authorize different effects at different times without any visible version transition. That makes both auditing and theorem statements difficult.

One conservative rule requires an object to name a locally accepted version and then applies the intersection of its grant with current restrictions:

$$
P_{\mathrm{effective}}=P_{\mathrm{grant}}\cap P_{\mathrm{current}}.
$$

This rule preserves attenuation when current policy becomes narrower. It does not automatically solve schema migration. A new schema may represent resource scopes or costs differently, so a verified translation needs an explicit relation between old and new meanings.

For Aster, suppose version seven permits reading ten named report collections, while version eight removes two. An old grant may still identify all ten, but current enforcement allows only the remaining eight. If a translation maps an old collection name to a broader wildcard, the translation has expanded authority even though the grant's signature remains valid.

A useful transition record identifies the old policy, new policy, allowed translation, activation boundary, and treatment of in-flight work. The treatment of work authorized before activation must be deliberate. Chapter 24 distinguishes rejection at effect commitment from weaker lease-based completion rules.

The research target is semantic continuity: every accepted migration either preserves or narrows the relevant authority, except where a separately authorized operation grants additional rights. A policy digest records which semantics were selected; it does not prove that the migration relation is sound.

<!-- PAGE 7 -->
## Show uncertainty without converting it into power
Status: PROPOSED

A security interface often displays evidence from sources with different reliability. A local measurement, an imported report, a simulation, and a conjecture can all be useful. They should not be presented as interchangeable observations.

NAZA therefore treats provenance as part of the explanation attached to a decision. A record may identify an input as measured, imported, simulated, derived, assumed-impossible, or unknown. These labels describe how the input entered the analysis. They do not supply a total ordering from false to true. A measured sensor can be faulty; a carefully derived mathematical conclusion can be exact within its premises.

Suppose a model predicts that rotating a credential will reduce expected loss. The prediction can support a request for a rotation already allowed by policy. It cannot create permission to control a new resource. This gives a useful separation:

$$
a\in\mathcal A_{\mathrm{authorized}}
$$

is checked independently of the evidence used to choose $a$. A high confidence score changes the choice among allowed actions only when the policy explicitly permits that use.

The display can expose provenance through a separate annotation. For instance, a simulation badge can accompany a predicted risk value while the authority panel continues to identify a fixed action set. A person can then distinguish disagreement about evidence from disagreement about permission.

This separation is especially important for the hypothetical oracle of Chapter 29. Granting a counterfactual model extra information does not grant its controller extra authority. The same principle applies when the signal is an ordinary statistical forecast.

The design should also preserve unknown states. Missing evidence is not evidence of health, and a failed sensor is not a low risk score. A visible unknown state can trigger a defined restricted mode without pretending that the system has learned something it has not.

<!-- PAGE 8 -->
## Work through a finite permission palette
Status: DERIVED

Consider a synthetic universe of four effects: read the current report, read archived reports, propose a schedule, and activate a schedule. Let the parent grant contain the first three effects. A delegate requests the first and third. Current local policy permits only the first two.

The sets are

$$
P_g=\{r_c,r_a,p_s\},\qquad P_d=\{r_c,p_s\}.
$$

The effective set is

$$
P_d\cap P_{\mathrm{local}}=\{r_c\}.
$$

Only reading the current report is allowed. The delegate's authority is a subset of the parent's, but current policy narrows it further. No color assignment changes this calculation.

Now attach separate budgets: at most twelve report reads and two schedule proposals. Because the current effective set excludes schedule proposals, the unused proposal budget cannot be converted into extra reads unless an explicit conversion rule has been authorized. Different resources have different units. Treating all costs as one scalar would hide that policy choice.

Suppose the delegate spends three report reads and reserves four more for a pending booklet. Its remaining unreserved read budget is five. The panel can show spent, reserved, and available quantities separately. Showing only spent would make the remaining capacity appear larger than it is.

The example demonstrates why a palette needs both a permission set and a budget structure. Permission determines whether an effect category is available. Budget determines how much of an available category can be consumed. Neither alone expresses the full grant.

It also supplies a small audit exercise. Enumerate every effect in the finite universe and independently compute the parent, delegate, current, and effective membership bits. If the interface displays any different effective membership, the defect lies in semantic presentation or interpretation, not in the underlying set algebra.

<!-- PAGE 9 -->
## A valid tag under the wrong interpretation
Status: DERIVED

Imagine that an object contains an authenticated action identifier and an unauthenticated display category. A gateway sees the category maintenance and routes the object to a privileged interpreter. The action identifier means request-preview in the ordinary interpreter but commit-change in the privileged one.

The payload's tag can verify successfully. No ciphertext modification is required for the mismatch. The problem is that authenticated bytes do not identify one complete interpretation. The display category has become an authority-bearing selector without being included in the accepted context.

The repair is not to use a more elaborate color. The object must bind the interpreter, schema, resource scope, and relevant policy. The receiver must resolve those bindings through locally accepted semantics. If two interpreters use the same identifier differently, their domains must remain distinct.

This is an abstract counterexample, not a claim about a particular product. Its purpose is to separate cryptographic integrity from semantic integrity. The former protects selected bytes under an algorithm's assumptions. The latter requires those bytes to determine the intended meaning at every enforcement point.

A proposed refinement property connects the two. If the receiver accepts an encoded descriptor, its decoded effects must be contained in the effects the issuer intended under the named policy. That statement depends on encoder and decoder agreement, version handling, and resource resolution.

Testing can vary one context field at a time while holding the payload fixed. A changed tenant, purpose, schema, or interpreter must produce either a correctly rebound object through an authorized process or rejection. Silent reinterpretation is the behavior to exclude.

Chapter 16 extends this concern to complete booklets. There, agreement is required not only on one action but also on chunk boundaries, action ordering, aggregate limits, and the identity of the parent grant.

<!-- PAGE 10 -->
## Exercise: preserve meaning across two interfaces
Status: PROPOSED

Aster has a desktop interface and a command-line interface. Both receive the same authenticated grant: read current reports for tenant Aster, with a budget of six reads, under policy version eight. The desktop uses a blue gradient; the command-line interface displays plain text. Current policy permits only four named collections. Two reads have been spent and one is reserved.

**Question.** What information must both interfaces agree on, what may differ, and how many additional unreserved reads are available? Would changing the desktop panel to violet alter the result?

**Answer.** Both interfaces must agree on the tenant, the four currently allowed collections, the permitted effect, policy and schema interpretation, grant lineage, and consumption state. Presentation can differ, including hue, typography, and layout. The unreserved remainder is three reads: six minus two spent minus one reserved. Violet changes no right or budget.

The reserved read still matters even if its booklet has not completed. Releasing that reservation requires a defined durable cancellation or failure rule. If the action may already have committed, local uncertainty cannot justify restoring the allowance. Chapter 18 examines this crash boundary.

The exercise suggests a useful proof target for the palette compiler. For every well-formed canonical object, every approved renderer should present an explanation consistent with the machine's effective authority. A second target requires the checker to reject effects outside that authority.

Neither target follows merely from attractive rendering. The compiler's action semantics, the policy resolver, and the effect monitor form the relevant trusted path. A research prototype would need positive examples, counterexamples, and tests of ambiguity before any broader claim.

The surface supports inspection, while explicit descriptors and durable enforcement determine permitted effects. The next chapter examines where information may flow after an authorized read.



# Chapter 14: Information flow and declassification

<!-- PAGE 1 -->
## Reading is only the beginning of disclosure
Status: MIXED

Permission to read a value does not answer where that value may later travel. A program may legitimately read a measurement, derive a summary, and then send the summary to a destination that was never permitted to receive the underlying information. Information-flow reasoning examines that path through computation.

A security class describes a constraint on possible destinations. In a lattice model, classes have an order expressing permitted flow and operations for combining classifications. This established framework supplies a language for reasoning about indirect disclosure as well as direct access. [S04] NAZA proposes to connect such constraints to the palette descriptors and bounded action semantics of Chapter 13.

The fictional Aster service provides a running example. Raw measurements belong to a restricted collection. Some aggregate reports are intended for wider circulation. A report generator needs access to raw measurements, but its ability to read them does not make every generated output public. The output requires a defined release rule.

An encryption layer can protect the report while it travels. It does not determine whether the chosen recipient is appropriate. Likewise, a valid signature establishes the source of an output under its authentication assumptions; it does not prove that the output discloses only permitted information.

This chapter develops a small model rather than a universal confidentiality system. It defines labels, dependencies, observations, and release authority. The useful result is an explicit proof obligation: changes to information outside an observer's allowed view should not change that observer's observations, except through declared release and leakage.

The exception is essential. A real service intentionally communicates some information. A meaningful theorem identifies that information precisely rather than promising that all outputs remain independent of all inputs.

<!-- PAGE 2 -->
## Build a small lattice from compartments
Status: DERIVED

Let the available compartments be operations, finance, and research. Represent a confidentiality label by a subset of these compartments. A destination cleared for a larger set can receive information carrying a smaller set. In this toy model,

$$
\ell_1\sqsubseteq\ell_2 \quad\Longleftrightarrow\quad \ell_1\subseteq\ell_2.
$$

The empty set represents information without compartment restrictions. Combining values requires the union of their labels:

$$
\ell_1\sqcup\ell_2=\ell_1\cup\ell_2.
$$

The greatest lower bound is intersection. These operations satisfy the usual subset-order properties because they are ordinary set operations. The model is useful for illustrating the algebra, not for assuming that every organizational policy is a simple powerset.

Suppose a job combines an operations measurement with a research calibration note. The result receives the label containing both operations and research. A destination cleared only for operations cannot receive it under this rule. The fact that most of the output numerically resembles the measurement does not remove the calibration note's possible influence.

Tenant isolation adds another dimension. A set containing research for tenant Aster should not be confused with research for tenant Boreal. One representation uses tenant-qualified compartment identifiers. Another uses a product of policy structures. Whichever representation is chosen, cross-tenant release must be explicit.

The lattice operations describe permitted destinations, not the quality or truth of information. A false statement can be highly confidential. A public theorem can be extremely reliable. Keeping these dimensions separate prevents an evidence ranking from silently becoming a disclosure policy.

The finite powerset also supports exhaustive tests. With three compartments there are eight labels. Every proposed flow can be checked against the eight-by-eight order relation, giving a small reference model for validating a more complex policy compiler.

<!-- PAGE 3 -->
## Track dependencies through computation
Status: PROPOSED

An output's confidentiality depends on which inputs can influence it. For a simple deterministic expression that combines values labeled $\ell_1$ through $\ell_m$, a conservative output label is their join:

$$
\ell_{\mathrm{out}}=\bigsqcup_{i=1}^{m}\ell_i.
$$

The rule deliberately overapproximates dependencies. A more precise analysis might establish that an input cancels algebraically or cannot affect a particular output. Such precision needs a sound argument; a convenient annotation is not enough.

For example, Aster computes a temperature adjustment from a restricted sensor value and a public constant. The output retains the sensor's restriction. Multiplying by zero would remove the mathematical dependency in an exact arithmetic model, but a real implementation could still expose an exception, timing difference, or resource access related to the input. The observation model determines whether those channels matter.

A proposed typed action therefore declares both its ordinary result and its effects. Reading a restricted file, emitting a log, selecting a destination, and returning an error can all create observations. A checker that considers only the returned value may miss the actual disclosure path.

Dependencies also cross storage boundaries. If a process writes a derived value to a cache, the cache entry needs a compatible classification and access policy. Reconstructing the value later does not erase the history of its inputs.

The research challenge is compositional precision. A sound but extremely conservative rule can prevent useful reporting. An aggressive rule can miss dependencies. The intended comparison measures how many legitimate programs the checker admits while retaining a fixed confidentiality target.

Chapter 17 connects this analysis to action budgets. A program can satisfy a permission bound and still violate an information-flow restriction, so a certificate must state both properties rather than using one as a proxy for the other.

<!-- PAGE 4 -->
## Branches can disclose without copying
Status: DERIVED

An implicit flow occurs when a secret affects control decisions rather than appearing directly in the output. Consider a program that returns the public word warm when a restricted measurement exceeds a threshold and cool otherwise. The returned words contain no copied digits from the measurement, yet they disclose a predicate of it.

A conservative analysis gives the branch context a label derived from its condition. Outputs produced inside the branch then inherit that influence. If the condition has label $\ell_c$ and the explicit output expression has label $\ell_x$, one proposed rule is

$$
\ell_{\mathrm{result}}=\ell_c\sqcup\ell_x.
$$

This rule exposes a common mistake: treating a fixed string as public merely because its literal characters were written by the programmer. The choice of which fixed string appears can carry information.

The same issue applies to whether a message exists. Aster might emit a harmless acknowledgment only when a restricted test succeeds. An observer learns the test outcome by watching for the acknowledgment. Suppressing the payload does not suppress this observation.

Control flow can also affect termination. If one secret value leads to a quick response and another to no response, an observer with an adequate timing model can distinguish them. A termination-insensitive theorem may intentionally ignore that distinction, but it must say so. The omission is a modeling choice with operational consequences.

The example does not imply that every secret-dependent branch is forbidden. A defined release policy may authorize publication of the threshold predicate. In that case the system should name the predicate and its permitted audience.

A useful test asks two questions separately: what computation is authorized, and what observation may it release? Treating the second question explicitly makes a bounded disclosure possible without pretending that the branch reveals nothing.

<!-- PAGE 5 -->
## Declassification is a scoped release operation
Status: PROPOSED

A useful service must sometimes publish information derived from restricted inputs. Declassification names a controlled relaxation of a confidentiality restriction. It should identify what information may be released, to whom, for what purpose, and under which conditions.

For Aster, a policy might permit publication of a daily range category while withholding individual measurements. The release operation is not a generic instruction to mark arbitrary output public. It is a registered transformation with a defined input scope, output schema, audience, and permitted frequency.

A proposed authorization predicate is

$$
\operatorname{ReleaseOK}(g,f,u,t),
$$

where $g$ is the release grant, $f$ the transformation, $u$ the audience, and $t$ the relevant time or version context. The predicate must be evaluated by the receiving enforcement path, not merely asserted by the program producing the output.

A release budget may limit how often a transformation runs, but a count alone does not establish privacy. Two slightly different aggregate queries can reveal more than one repeated query. The released information depends on the joint transcript and the available background knowledge.

Consequently, release authority should be narrow enough to support a meaningful analysis. Fixing a collection, reporting period, aggregation rule, and output categories makes the target more tractable than allowing arbitrary expressions over the same records.

The policy must also address errors. An error message revealing that a restricted record exists can disclose information even when the intended aggregate is never returned. Failure outputs are part of the release contract.

This design preserves accountability. An output can carry evidence that a particular release rule was invoked under a particular grant. That evidence establishes an attributable policy action. Its cryptographic authentication does not independently prove that the transformation was implemented correctly or that the release policy was wise.

<!-- PAGE 6 -->
## State the observer before claiming secrecy
Status: PROPOSED

A confidentiality claim requires an observation function. Let $x$ and $x'$ be two system states that agree on everything an observer may know. Write this relation as $x\sim_L x'$, where $L$ identifies the observer's allowed view.

A deterministic noninterference target has the form

$$
x\sim_L x' \Longrightarrow \operatorname{Obs}_L(x)=\operatorname{Obs}_L(x').
$$

The executions compared by this statement need matching public inputs and a defined treatment of scheduling. If the observer controls message delivery, that control belongs in the model rather than outside the theorem.

Randomized systems require distributions of observations. Computational confidentiality compares the ability of an allowed adversary to distinguish those distributions. Statistical confidentiality bounds an appropriate distance without restricting computation. The selected notion must match the construction and the claimed resource assumptions.

Aster's observation function might include returned reports, error categories, message lengths, and delivery times. It might exclude internal processor activity if the observer cannot access it. That exclusion is a premise about access, not a consequence of encryption.

Permitted release also changes the comparison. Two states may be considered equivalent only when they have the same approved release value. The observer may learn that value while remaining unable to distinguish other differences. This formulation is often more useful than requiring all restricted states to look identical.

The proposed palette compiler would generate a declared observation contract alongside the action's permissions. The security analysis could then ask whether the compiled action respects that contract.

A falsifier is a pair of allowed executions, equivalent under the specified public and released information, whose observable behavior differs beyond the permitted bound. Finding no difference in a finite test collection is useful evidence about those tests, not a general noninterference proof.

<!-- PAGE 7 -->
## Time, length, and storage are part of the interface
Status: MIXED

An application can enforce a careful value-level policy while revealing activity through its traffic. A fixed-size encrypted response still reveals whether a response was sent. A queue may reveal which class of work is being processed through delays. A cache may reveal prior activity through whether a request completes quickly.

Research systems addressing traffic analysis explicitly model some of these observations and the mechanisms used to obscure them. Loopix is one example with a specified anonymity setting and traffic design. [S20] NAZA's proposed metadata budget in Chapter 31 is a different integration and needs its own observer model.

For the current chapter, the important point is methodological. The phrase no unauthorized information flow has no stable meaning until the observations are enumerated. Including every conceivable physical channel may make the model impossible to analyze. Excluding a channel merely because it is inconvenient may make the result operationally weak.

A reasonable process begins with the protected decision. If the goal is to hide whether a sensitive maintenance action occurred from a network observer, timing and activity belong in scope. If the goal is to prevent one tenant's report bytes from reaching another tenant's authenticated application session, a narrower observation model may answer the question.

Storage creates similar boundaries. Deleting a label while retaining a derived value does not remove its dependency. Copying a value into a differently classified cache needs an allowed flow or a release operation.

The interface contract should therefore list both included and excluded observations. Exclusions can become research tasks rather than being disguised as guarantees.

This explicit boundary also helps compose chapters. Booklet completeness governs which actions can start. Effect budgets govern what those actions can consume. Information-flow policy governs what the resulting observations may reveal. Each property has a different role in the combined system.

<!-- PAGE 8 -->
## An aggregate can reveal an individual value
Status: DERIVED

Consider three synthetic measurements with values 8, 11, and 14. Aster publishes their sum, 33. It later publishes the sum of the first two, 19. Anyone receiving both outputs can subtract them and recover the third value:

$$
33-19=14.
$$

Each output is an aggregate, yet their combination reveals an individual measurement exactly. The example requires no cryptographic failure. It follows from the relationship between two authorized releases.

Suppose the palette labels every aggregate as public automatically. That rule is too coarse for a policy intended to conceal individual measurements. The disclosure depends on which aggregates are released together, their overlap, and the observer's background knowledge.

A narrower policy could authorize only a fixed daily transformation, a fixed collection, and a defined transcript of releases. Another policy could intentionally permit the individual value. The correct choice depends on the intended disclosure, but it must be represented honestly.

An action-count budget also needs interpretation. Limiting the service to two queries does not prevent this example. A budget of one can still reveal an individual value if the observer already knows all other inputs. Counts may bound resource consumption without proving a privacy guarantee.

The proposed research model therefore treats declassification as a relation between input states and allowed output transcripts. If two states differ only in a value meant to remain hidden, the release relation should specify which differences the observer is allowed to distinguish.

This small arithmetic counterexample is useful because it isolates semantics from encryption. Encrypting both sums to the same authorized recipient preserves their confidentiality from outsiders, but the recipient can still perform the subtraction.

The lesson for a palette is to display the actual release contract. A badge saying aggregate is descriptive. It is not a theorem that the transcript preserves individual secrecy.

<!-- PAGE 9 -->
## Compose flow checks with effect checks
Status: PROPOSED

A registered action can be described by three components: the values it returns, the effects it may cause, and the observations those values and effects create. A proposed typing judgment records these components together while keeping their meanings distinct.

For action $A$, write a compact judgment

$$
\Gamma;g\vdash A:(\tau,E,Q,\ell).
$$

Here $\Gamma$ is the type environment, $g$ the grant, $\tau$ the return type, $E$ an effect bound, $Q$ a resource-cost bound, and $\ell$ a confidentiality label or more detailed release contract. The notation is a proposed specification language, not an implemented type system.

An authorization obligation requires $E$ to remain inside the grant and current policy. A budget obligation requires actual consumption to remain within a sound bound or durable reservation. A confidentiality obligation constrains the observations produced by the action.

These obligations can fail independently. A read action may consume only its allotted resources but send a restricted value to an unauthorized sink. A perfectly confidential computation may exceed its authorized access budget. A valid release may use a retired credential.

The combined theorem should therefore preserve each premise explicitly. It should not define a single successful check and then assume that the check covers every property. The compiler, policy resolver, resource meter, and output monitor each need a refinement argument connecting their decisions to real behavior.

For Aster, a summary action could return a coarse public category, read at most one fixed collection, and consume one release allowance. Its certificate would identify the exact transformation and observation model. A later modification to return diagnostic details would require a new analysis even if the action name stayed unchanged.

This discipline supports useful change review. A developer can ask which component of the judgment changed and which obligation must be revisited, rather than treating every change as either harmless or a complete redesign.

<!-- PAGE 10 -->
## Exercise: hashing can disclose
Status: DERIVED

A process may read a restricted identifier and is allowed to return a public success flag. A proposed modification returns a cryptographic hash of the identifier instead. The author argues that the hash is unreadable, so it should receive a public label.

**Question.** Does hashing alone justify the label change? What additional facts would a meaningful release argument require?

**Answer.** Hashing is a deterministic transformation and can preserve useful information about its input. If the identifier comes from a small known set, an observer can compare candidate hashes. Even when exact recovery is difficult, equality across outputs may reveal that two events concern the same identifier. The output's information-flow label cannot be lowered solely because its representation looks opaque.

A release argument must specify the identifier distribution, the observer's knowledge, the desired confidentiality property, the output transcript, and the precise transformation. It may also need a secret key, randomized mechanism, or different output design. Those choices have separate cryptographic or statistical assumptions; this exercise does not prescribe one.

The success flag already releases a predicate. A correct comparison asks whether the proposed hash reveals information beyond the permitted success outcome. Two executions with the same allowed outcome but different restricted identifiers supply the starting point for a distinguishing test.

The exercise also illustrates why provenance is not permission. A trusted process can honestly report the hash it computed and still violate the intended flow policy. Authentication of the report does not establish that the release was authorized.

A useful research target for the palette compiler is to reject unapproved lowering of labels while admitting registered release operations with explicit contracts. The challenge is to make those contracts precise enough for reasoning without making every useful computation impossible.

Chapter 15 examines delegation of narrower authority while preserving the parent grant's limits.



# Chapter 15: Capabilities and delegated authority

<!-- PAGE 1 -->
## Give an actor a bounded ability
Status: MIXED

A capability represents an ability to act on a resource within a defined scope. In the NAZA model, the holder presents an authenticated grant whose meaning is checked by the receiving resource. The grant may permit a small set of effects, constrain their parameters, and limit their cumulative cost.

Delegation lets a holder pass a narrower ability onward. Existing systems such as macaroons demonstrate the use of contextual restrictions in decentralized authorization. [S05] The booklet architecture proposed here adds conserved resource budgets, action-slot identities, and explicit lifecycle rules. Those additions require their own security argument.

The fictional Aster service uses a parent grant to authorize report preparation. The grant might permit reading a named collection and submitting one report for review. A worker receives only the permissions needed for its assigned task. The worker does not need the parent's authority to change schedules or delegate unrelated work.

This arrangement makes authority an explicit object rather than an ambient property of a process. It can improve reasoning because a proof can ask what each operation carries and what the resource checks. It does not eliminate the need to trust the enforcement path.

A grant has several dimensions: issuer, recipient or holder condition, resource, effect set, constraints, validity context, budget, and lineage. Narrowing only one dimension may leave excessive authority in another. A read-only grant covering every tenant can be broader than a more varied grant confined to one harmless resource.

The chapter develops attenuation as a mathematical relation between grants. It then examines holder binding, revocation, budget splitting, and delegation chains. The central target is simple to state: every effect authorized through a descendant grant remains within an authorized ancestor and current local policy.

<!-- PAGE 2 -->
## Represent a grant as a predicate
Status: PROPOSED

Lists of action names are useful, but they are often too coarse. A grant that permits read must also identify which objects, what purpose, which recipient conditions, and how much access. A general model represents a grant by a predicate on proposed effects and their context.

Let $x$ identify an effect request and $z$ its execution context. A grant $g$ denotes the set

$$
\llbracket g\rrbracket=\{(x,z):\operatorname{Allows}(g,x,z)\}.
$$

The interpretation brackets emphasize that a signed encoding and its meaning are different objects. A verifier first establishes the encoding's authenticity, then applies the locally accepted interpretation.

A child grant $g'$ attenuates $g$ when

$$
\llbracket g'\rrbracket\subseteq\llbracket g\rrbracket.
$$

This definition covers restrictions that are awkward to express as action subsets. A child can reduce an allowed time interval, narrow a tenant namespace, require a particular recipient, or restrict an input range.

For Aster, a parent may allow summaries over any daily collection in a month. A child can restrict the dates to one week and require a fixed summary operation. Merely renaming the action does not show attenuation; the interpreter must understand the child action's effects.

Some restrictions depend on mutable state, such as remaining budget or current policy. The meaning of the grant therefore includes a reference to the relevant state machine and its consistency assumptions. A static signature does not freeze the world.

This predicate model is intentionally general. To make verification practical, the proposed implementation language would admit only a restricted family of decidable constraints with registered semantics. A general-purpose expression supplied by an untrusted holder could make verification ambiguous, expensive, or unrelated to the intended policy.

The mathematical relation guides the design. The selected constraint language and its checker must still establish that the relation holds.

<!-- PAGE 3 -->
## Derive monotonic delegation
Status: DERIVED

Suppose every delegation edge satisfies the attenuation relation. A chain begins with grant $g_0$ and continues through $g_1,\ldots,g_m$. For each index,

$$
\llbracket g_{i+1}\rrbracket\subseteq\llbracket g_i\rrbracket.
$$

By transitivity of set inclusion,

$$
\llbracket g_m\rrbracket\subseteq\llbracket g_0\rrbracket.
$$

This elementary derivation establishes monotonicity for the abstract interpretation. It does not establish that an actual protocol authenticates every edge, resolves every identifier correctly, or conserves a shared budget.

The proof exposes the required structure. If a child introduces a condition interpreted by a different policy engine, the edge relation may no longer hold. If an omitted field defaults to all resources at one hop, the child's meaning may expand. If a revoked ancestor is ignored, a mathematically narrower child may still be operationally invalid.

For finite effect sets, attenuation can be checked by enumeration. Larger constraint languages need logical implication. For example, a child restriction requiring dates from day five through day seven implies a parent restriction allowing day one through day ten. A restriction on an unrelated timestamp does not.

A useful checker reports the reason for attenuation in terms of fields and semantics. It can state that the child narrows resource scope, preserves recipient binding, and reduces the permitted interval. Such an explanation is more inspectable than a bare Boolean result.

The proposed research theorem would connect this abstract proof to accepted effects. Under authentic lineage, sound interpretation, current-policy checks, and complete mediation, each committed descendant effect belongs to the root grant's allowed set.

A counterexample must preserve those premises. Finding that a forged grant bypasses a verifier identifies a missing authentication premise or implementation defect; finding expansion despite a sound claimed attenuation check directly challenges the interpretation or proof.

<!-- PAGE 4 -->
## Decide who may hold the grant
Status: PROPOSED

A grant can be modeled as a bearer object, where possession is enough to present it, or as an object requiring evidence from a designated holder. These are different authority models. The choice affects what follows from copying or theft.

For a holder-bound grant, the protected request can bind the grant identifier, the requested effect, and a fresh context to a holder authentication step. The resource checks that the holder condition is satisfied in the relevant session. The exact mechanism needs its own authentication assumptions and transcript binding.

Aster might give a report worker a grant valid only for that worker identity and one service namespace. Copying the grant to another process would not satisfy the holder condition. If the worker's authentication credential is also stolen, that protection may no longer apply. The model should state both exposures rather than describing the grant as simply uncopyable.

Bearer grants can still be useful when transferability is intended. Their risk is different: anyone who obtains an accepted copy may exercise the represented authority, subject to the remaining constraints. Encrypting the grant during transport does not remove that meaning after an authorized endpoint receives it.

A grant's recipient field also differs from its output audience. One actor may be permitted to compute a result while being forbidden to release it to a third party. Chapter 14's information-flow rules remain necessary.

The proposed palette should make these distinctions visible. A panel can identify the authorized holder and the permitted output destination separately. A broad word such as owner should not conceal both roles.

The research target is possession-sensitive authority under an explicit exposure model. It should identify which combination of copied objects and stolen credentials permits an adversary to act, and which authenticated context prevents unrelated sessions from reusing the same proof.

<!-- PAGE 5 -->
## Split a budget without duplicating it
Status: DERIVED

Suppose a parent grant has an allowance of twelve report reads. It delegates four to worker one and five to worker two. If these allocations are disjoint reservations, the parent retains three unreserved reads:

$$
12-4-5=3.
$$

The arithmetic is simple. The difficult requirement is that every replica agrees which reservations exist and that delegated allowances cannot also be spent at the parent.

A valid conservation equation is

$$
S_g+\sum_{r\in F_g}R_r\le Q_g,
$$

where $S_g$ is spent cost, $R_r$ an outstanding disjoint reservation, and $Q_g$ the original allowance. The frontier $F_g$ excludes double counting of an ancestor reservation and all of its descendants. A child subdivision rearranges a reservation; it does not create a second allowance beside it.

If worker one spends two reads and reserves one for a subworker, its remaining unreserved allowance is one. The parent's accounting still recognizes a total allocation of four to that branch. The internal breakdown becomes two spent, one reserved, and one available within the branch.

A naive token design can violate this rule. It may sign two child objects, each saying budget twelve, while leaving the parent budget unchanged. Each object looks locally valid, but their joint interpretation grants more than the original allowance.

The proposed model distinguishes a signed maximum from a globally conserved allocation. A signature can authenticate the number twelve; it cannot ensure that other signed objects do not claim the same twelve units.

Chapter 17 develops the ledger and typing requirements. For now, the key insight is that attenuation of action categories is insufficient when quantities can be consumed. Delegation must preserve both the set of allowed effects and the accounting relation among every outstanding branch.

<!-- PAGE 6 -->
## Revocation changes future admissibility
Status: PROPOSED

A grant may need to stop authorizing new work before its nominal expiry. Revocation introduces a changing condition into what might otherwise look like a static object. A receiver must decide which revocation state it knows and when that knowledge applies.

One model requires current online authorization before a protected effect commits. Another permits a previously authorized lease to remain useful until a specified deadline. Both can be coherent, but they provide different guarantees.

For Aster, a report-reading grant might be revoked at receipt position 81 in a witness service. A resource acting on an older checkpoint cannot infer from the signature alone that position 81 does not exist. Authentic historical state is not necessarily current state. Chapter 24 examines the consensus and freshness requirements behind this distinction.

Expiry creates related assumptions. A time condition needs a clock interpretation, an error allowance, and a rule for uncertain time. A local timestamp that can move backward may revive a grant unless additional state prevents it. Logical epochs can avoid some clock dependence, but they still need an authenticated progression and rollback resistance.

Delegated grants require ancestor treatment. If revoking a parent is intended to revoke all descendants, the verifier must retain or recover the relevant lineage and check its status. An otherwise valid child cannot be evaluated in isolation.

The proposed theorem should state the boundary precisely. It might prohibit authorizations after a revocation point, or prohibit effect commitments after a retirement fence. Those statements are different when work can remain in flight.

A useful research exercise is to draw the authorization, revocation, and commitment events on one timeline. Every allowed ordering should have an explicit outcome. This exposes ambiguous promises such as immediate revocation before those promises are translated into system behavior.

<!-- PAGE 7 -->
## Keep authority from becoming ambient
Status: PROPOSED

A process can receive a narrow grant and still possess unrelated authority through its environment. It may have a broad service credential, a writable shared directory, or access to an administrative channel. In that situation, proving that the grant is narrow does not establish that the process's actual effects are narrow.

The proposed execution model therefore requires complete mediation for the protected effect class. Every protected effect must pass through the checker that evaluates the relevant grant and current policy. Effects outside that class must be listed as exclusions or brought into the model.

For Aster, a booklet executor might be permitted to request a report through one registered service. If the same executor can directly change the report database using an ambient credential, a theorem about booklet permissions does not cover that path. The missing condition is architectural, not an encryption parameter.

This concern also applies to helper components. A narrow request sent to a powerful service can produce a broad effect if the helper interprets the request using its own authority without preserving the caller's constraints. The proposed context binding carries both the requested operation and the authority under which it should be performed.

A useful formulation separates the actor's technical ability from the permission represented by a particular grant. The security theorem concerns the effects the system actually mediates, not merely what the user interface displays.

The research target is an effect refinement relation: every protected external effect corresponds to a registered action admitted under a checked grant. Chapter 18 connects that relation to crashes and duplicate execution.

Testing this boundary should inventory all effect paths. It should include failure handlers, background tasks, retries, and diagnostic outputs. A path that acts without the expected context can invalidate the confinement claim even when the ordinary success path is carefully checked.

<!-- PAGE 8 -->
## Counterexample: the child with a broader namespace
Status: DERIVED

A parent grant permits reading reports whose canonical identifiers begin with the tenant-qualified namespace Aster/reports/. A child grant uses the shorter display name reports and relies on a gateway to resolve it. The gateway's current default tenant is Boreal.

The child's action name is still read, and its budget is smaller than the parent's. Nevertheless, its interpreted resource set is not a subset of the parent's. The apparent attenuation considered the action and quantity while ignoring namespace resolution.

This counterexample illustrates why the interpretation relation must cover complete effects. An effect includes its resource, audience, parameters, and context. Comparing only a few visible fields can establish a misleading partial result.

The repair is to preserve canonical resource identity through delegation. If aliases are supported, their resolution must be authenticated or performed under an explicit local rule whose relation to the parent's namespace is checked. A human-readable label can accompany the canonical identity without replacing it.

A similar defect can arise during schema migration. An old field named collection may identify one exact collection, while a new field with the same spelling denotes a collection family. Reusing a signature across interpretations changes the authority even when the bytes look familiar.

The proposed checker should therefore reject delegation edges whose meaning it cannot establish. Unknown semantics are not evidence of narrowing. This rule can reduce availability for unusual grants, so the language should be designed to express common restrictions clearly.

A finite model can make the defect visible. Enumerate two tenants, three resources each, and two action types. Compute the parent and child effect sets after actual resolution. The subset test fails immediately.

The example supplies a useful regression family: rename aliases, change defaults, vary schema versions, and verify that canonical authority remains unchanged or the object is rejected.

<!-- PAGE 9 -->
## Authenticate a chain without trusting its story
Status: PROPOSED

A delegation record tells a story: one authority issued a grant, another narrowed it, and a later actor exercised the result. Cryptographic authentication can protect the records that constitute this story, but the verifier still needs to establish that the story is complete and relevant.

A proposed verification path begins with a locally accepted root authority. It checks every delegation edge, its permitted issuer, its holder conditions, its interpretation, and the inherited restrictions. It then applies current local policy and the relevant consumption state.

A chain that starts from an unknown root is not made acceptable by having many valid signatures. Likewise, a long chain is not necessarily safer than a short one. Each extra interpreter, migration rule, and authority creates another dependency that the proof must address.

The verifier should also distinguish a missing edge from a deliberately omitted optional annotation. If a child claims a parent budget but the parent reservation cannot be established, the quantity cannot be treated as available merely because the child's signature is valid.

Caching can improve performance, but cached decisions need a stated lifetime and context. A cached attenuation proof about immutable semantics may remain useful longer than a cached revocation decision. Conflating the two can make old authority appear current.

The proposed evidence record separates these components. It can identify immutable lineage checks, current-policy checks, reservation identifiers, and the final authorization position. This makes later review more precise without implying that an audit record proves every environmental assumption.

The theorem target is conditional: with authentic roots, sound interpretations, complete lineage, correct mutable-state checks, and mediated effects, a descendant cannot exceed its authorized ancestor. The chapter has established the algebraic attenuation principle; connecting the complete operational path to that principle remains the research task.

<!-- PAGE 10 -->
## Exercise: delegate a report task safely
Status: DERIVED

A parent grant allows six reads from two named Aster collections and one submission of a report to an internal reviewer. It permits delegation but forbids external publication. Worker one needs three reads from the first collection. Worker two needs two reads from the second collection and the report submission. One read remains with the parent.

**Question.** Describe valid child scopes and the accounting relation. May worker two create another child with a fresh allowance of two reads after using its own two?

**Answer.** Worker one's child restricts the resource set to the first collection, preserves the internal audience and relevant context, and reserves three reads. Worker two's child restricts reads to the second collection, includes one internal submission, and reserves two reads plus the single submission allowance. The parent retains one unreserved read. The sum of disjoint allocations equals the original six reads.

After worker two spends its two reads, it has no read allowance left to delegate. A new child identifier does not create a new allocation. It may delegate an unused portion of an existing reservation only through a transition that preserves the parent accounting relation.

External publication remains forbidden even if worker two encrypts the report before sending it. The recipient and release effect are outside the grant. Chapter 14's flow rules also continue to constrain the report's contents.

If the parent is revoked, the child outcome depends on the declared revocation contract. A rule requiring current authorization rejects new protected commitments after the relevant fence. A lease rule may permit a defined remaining interval. The exercise cannot choose between them without the policy.

The resulting design has two proofs to pursue: semantic attenuation along every delegation edge and quantitative conservation across every branch. Chapter 16 introduces the encrypted booklet that packages these constrained actions, while Chapter 17 develops the conservation proof obligations in more detail.



# Chapter 16: Encrypted booklet structure

<!-- PAGE 1 -->
## Package a bounded program
Status: PROPOSED

An encrypted booklet is proposed as a complete, bounded description of permitted work. It contains registered action slots, their parameters, their relationship to a parent grant, and the context in which they may be admitted. The word booklet emphasizes that the receiver must understand the whole object before granting its represented authority.

The design is more structured than a bag of encrypted commands. Every action uses a defined schema and registered semantics. The receiver can determine its effects, resource scope, cost constraints, and ordering requirements. A free-form instruction whose meaning depends on an unrestricted interpreter would make those obligations much harder to establish.

Aster's report booklet might contain three slots: read one fixed collection, compute a registered summary, and submit the result to an internal reviewer. The parent grant bounds the reads and submission. The booklet does not acquire additional authority from being large, visually complex, or split into many ciphertexts.

Chunking can support transport and bounded processing, but it introduces framing questions. The receiver must know how many chunks belong to the object, which index each chunk has, and how their contents determine action boundaries. Authenticating every fragment independently does not establish that the complete program arrived.

The chapter proposes a framing architecture and identifies its proof obligations. Established authenticated encryption and hybrid public-key encryption provide useful components, but application replay, ordering, and lifecycle behavior remain explicit responsibilities. [S25, S06]

The result is a research design, not a new cipher. Its intended advantage is a precise connection from encrypted content to a finite collection of authorized effects. Chapter 17 then asks how the resources consumed by those effects remain conserved across delegation and concurrent execution.

<!-- PAGE 2 -->
## Define the preliminary header
Status: PROPOSED

Before encrypting chunks, define a preliminary header $D$ containing information that does not depend on the finished ciphertext commitment. It can identify the schema, suite, issuer, recipient, parent grant, booklet identity, context, action count, chunk count, and aggregate size limits.

A conceptual representation is

$$
D=\operatorname{Encode}(v,c,g,b,n,a,L).
$$

Here $v$ identifies the encoding version, $c$ the context, $g$ the grant, $b$ the booklet, $n$ the chunk count, $a$ the action count, and $L$ a declared aggregate length. The notation abbreviates a complete specification rather than prescribing a byte layout.

The encoding must have one accepted interpretation. Field order, lengths, integer ranges, duplicate fields, and optional values need explicit rules. An absent resource constraint should not silently mean all resources unless the authenticated schema deliberately assigns that meaning.

The receiver can use bounded header information to decide whether further processing is admissible. For example, a declared million-chunk object may exceed the service's resource policy. Rejecting it before allocating space for every chunk can be a valid admission decision. The bounds are part of the application contract.

An unauthenticated preliminary header is not yet trusted. Its claims can guide bounded parsing only under safe local limits. Authority follows only after the relevant authentication, completeness, and policy checks.

The header also identifies the action semantics. If the booklet names a schema that the receiver does not recognize, the receiver cannot establish the effects simply by decrypting the bytes. It needs a locally accepted interpreter for that version.

This structure allows later verification to refer to one stable context digest. The digest binds the selected header under the hash construction's assumptions; it does not make an ambiguous encoding unambiguous or supply missing policy meaning.

<!-- PAGE 3 -->
## Authenticate each chunk in its context
Status: PROPOSED

For chunk index $i$, let $M_i$ be its plaintext and $A_i$ its associated data. A proposed context binding includes the preliminary-header commitment, booklet identity, index, total count, and direction.

The abstract encryption is

$$
C_i=\operatorname{Enc}(K_i,N_i,M_i,A_i).
$$

The choice of keys, nonces, and construction must follow a reviewed profile with matching assumptions. Writing separate symbols $K_i$ does not establish that the keys are independently generated or safely derived. A construction using one context key with distinct nonces has different bookkeeping from a construction using separate derived keys.

The associated data prevents a valid chunk from being silently interpreted as a different index or context, assuming the authentication and encoding properties hold. It does not establish whether all other chunks are present. It also does not authorize the action encoded by the chunk.

HPKE defines a composition of a KEM, key derivation, and authenticated encryption, with specified contexts and limitations. Its security discussion does not turn every application use into a complete secure protocol. [S06] A proposed booklet profile must therefore identify exactly which established construction it uses and which application properties it adds.

The receiver should distinguish authentication failure from policy rejection internally, while exposing only the error information permitted by its observation contract. Detailed diagnostics can themselves reveal state, as Chapter 14 explains.

Chunk processing also has resource effects. Verification consumes time and memory before a booklet becomes executable. A separate admission budget may limit these costs. That budget concerns service availability and should not be confused with the authority budget represented by the completed booklet.

The purpose of per-chunk authentication is local integrity within a complete framing design. Its contribution becomes meaningful when the final manifest and acceptance rules establish the object that those chunks collectively represent.

<!-- PAGE 4 -->
## Commit after the ciphertexts exist
Status: PROPOSED

A ciphertext commitment should be constructed after the ciphertext chunks exist. Otherwise, a circular dependency can appear: encryption depends on a root that depends on the encrypted output.

One proposed sequence begins with the preliminary header, produces indexed ciphertext chunks, commits to those chunks, and then authenticates a final manifest. A conceptual leaf is

$$
L_i=H(\operatorname{Encode}(i,C_i)).
$$

A tree combines these leaves into a root $R$. The final manifest binds the preliminary header, root, counts, and any additional public framing metadata. Its authentication identifies the intended complete object.

The hash and tree profile must specify domain separation, leaf encoding, node encoding, and treatment of empty or uneven trees. Merkle constructions distinguish inclusion proofs from consistency proofs; Certificate Transparency provides an established specification illustrating those distinct roles. [S14] The booklet's particular use remains a separate application design.

An inclusion proof can establish that one indexed ciphertext belongs to the committed tree. It does not prove that the receiver possesses every required leaf. A receiver with one valid chunk and a valid proof still lacks the rest of the program.

The manifest may also commit directly to a canonical list when the object is small. A tree is a performance and proof-organization choice, not an automatic increase in cryptographic strength. The selected representation should serve the required access and verification pattern.

For Aster, complete reception may be simpler than partial retrieval. In that case, the receiver can recompute the root over the full indexed sequence. If partial retrieval is supported, the acceptance rule must still distinguish storage verification from authority to execute the whole booklet.

The proposal keeps those states separate: a fragment can be authentic, an object can be completely accepted, and an action can be authorized. Each transition needs its own predicate.

<!-- PAGE 5 -->
## Completeness is an application invariant
Status: PROPOSED

A booklet is complete when its accepted chunks exactly cover the declared index set and jointly parse into the declared action structure. Counting received messages is insufficient because a duplicate can replace a missing chunk.

For $n$ chunks, define the required index set

$$
I_n=\{0,1,\ldots,n-1\}.
$$

The receiver requires the set of accepted indices to equal $I_n$, with one accepted ciphertext for each index under the final commitment. It also checks aggregate lengths, action boundaries, schema constraints, and the final authentication.

Completeness should precede admission of the represented action program. Executing an authenticated prefix creates a different protocol in which partial objects can cause effects. That protocol may be useful in some settings, but its safety theorem would need to address prefix authority and interrupted execution explicitly.

Aster's summary booklet illustrates the issue. The first chunk might describe a read, while a later chunk restricts the output destination or supplies a required condition. Acting before the restriction arrives would interpret an incomplete program. A sound encoding can avoid such backward restrictions, but that property itself must be specified and verified.

Resource limits also apply to completion. The receiver should not reserve unlimited memory while waiting indefinitely for missing fragments. A timeout or cancellation can discard an incomplete object without implying that any represented action has been consumed.

If admission reserves authority budgets, the timing of that reservation must be explicit. Reserving after complete verification simplifies the relation between a valid program and its costs. Reserving earlier can be possible, but cancellation must release only reservations whose effects could not have occurred.

The proposed proof target states that every admitted booklet has one complete canonical interpretation. Later chapters connect that interpretation to the actions that actually commit.

<!-- PAGE 6 -->
## Preserve nonce allocation across failures
Status: PROPOSED

For the conservative nonce-based profile considered in this book, every actual encryption invocation must use a unique key-nonce pair. This is a selected operational invariant; individual AEAD specifications state their own requirements and bounds. GCM and general AEAD guidance make nonce management a central part of correct use. [S24, S25]

The word actual matters. A sender can allocate an index, encrypt a chunk, crash before recording success, and then encrypt again under the same pair after restart. Its application may believe it created only one logical chunk, while the encryption algorithm was invoked twice.

Retransmission should therefore send the stored ciphertext. It should not reconstruct the ciphertext by repeating encryption under a previously consumed pair. If durable state cannot establish whether a pair was used, the conservative policy abandons that encryption context and creates a fresh one under the chosen protocol.

Multiple replicas complicate allocation. Two workers using the same key need disjoint nonce spaces or a shared allocation mechanism that preserves the invariant. A distinct process identifier helps only if its uniqueness and reuse rules are justified across restarts, cloning, and migration.

Associated data does not repair pair reuse. Different chunk indices, directions, or epochs can be authenticated labels while the underlying key and nonce are still identical. The key and nonce allocation rule must establish the separation itself.

The proposed lifecycle treats encryption-state uncertainty as a reason to stop using that context. This may sacrifice work or require re-establishment. The tradeoff belongs in availability analysis rather than being hidden by optimistic retries.

A proof must account for every encryption path, including error handling and background retransmission. Demonstrating uniqueness in the ordinary sequential path does not establish the invariant for the complete crash and concurrency model.

<!-- PAGE 7 -->
## Separate transport order from action order
Status: PROPOSED

Chunks can arrive out of order without changing the order of actions in the completed booklet. The canonical encoding defines action positions and dependencies. Transport delivery is merely the process by which the receiver obtains that encoding.

For Aster, an action that submits a summary depends on the result of a preceding computation. Two independent reads might be allowed to run concurrently. A proposed action graph can express these dependencies, but the graph must remain bounded and its semantics registered.

The receiver should not infer execution order from arrival order. A reordered network transcript must either reconstruct the same canonical program or fail acceptance. This property is especially useful when retransmissions and parallel delivery are permitted.

Action order also interacts with failure. If one action fails, does the booklet stop, continue independent branches, or execute a registered compensation? Each choice defines a different effect trace. Compensation is itself an effect requiring authority; it is not automatically the inverse of the earlier operation.

The program can carry explicit dependencies and failure rules, but the local interpreter must check them against its accepted semantics. An unbounded cycle or unrestricted dynamic action generation would undermine a static effect and cost bound unless a separate runtime mechanism controls it.

The proposed theorem can distinguish program admission from execution refinement. Admission establishes that the complete bounded program is well formed and authorized in a specified context. Execution refinement establishes that every actual protected effect corresponds to an allowed program transition.

This distinction prevents cryptographic framing from taking credit for scheduler correctness. The encrypted object can be completely authentic while an executor performs actions in the wrong order.

Chapter 18 examines how concurrent workers preserve the correspondence. The key question is whether one logical action slot still identifies one durably controlled effect when execution moves across processes and failures.

<!-- PAGE 8 -->
## Calculate framing cost honestly
Status: DERIVED

Consider a synthetic booklet containing 65,536 plaintext bytes, divided into chunks of 8,192 bytes. The number of chunks is eight. Assume, solely for this arithmetic example, sixteen bytes of authentication expansion, twelve transmitted nonce bytes, and thirty-two framing bytes per chunk.

The per-chunk overhead is sixty bytes, so

$$
8(16+12+32)=480.
$$

Add 256 bytes of preliminary metadata and 512 bytes of final manifest metadata. Before any separately counted signature or key-establishment material, total wire size is

$$
65{,}536+480+256+512=66{,}784.
$$

The added 1,248 bytes are about 1.90 percent of the plaintext size. These are chosen accounting parameters, not the size of a particular post-quantum signature or standardized suite.

Let $S$ be the signature bytes and $E$ the key-establishment bytes allocated to this booklet. The total becomes $66{,}784+S+E$. If establishment is shared by several booklets, the accounting must state whether it reports per-session cost or an amortized per-booklet cost.

Retransmission, acknowledgments, padding, and cover traffic are additional terms. A comparison that counts only payload and authentication expansion can substantially understate actual transport cost under loss or metadata protection.

Chunk size introduces a tradeoff. Smaller chunks can reduce the cost of retransmitting a lost fragment, but they increase framing overhead and verification events. Larger chunks reduce fixed overhead while increasing the work associated with a single missing fragment. The preferred choice depends on the declared loss and latency model.

The arithmetic should accompany a performance claim. Saying that a design is lightweight without defining which bytes and events were counted makes comparisons difficult.

This calculation is exact within the chosen bookkeeping model. It is not an empirical benchmark, a security strength estimate, or evidence that the proposed booklet composition has been proved secure.

<!-- PAGE 9 -->
## Organize the proof into separate obligations
Status: PROPOSED

A booklet security argument should identify what each layer establishes. The key-establishment layer aims to produce an appropriate shared secret under its adversary and freshness assumptions. The encryption layer protects payloads and authenticated context. Framing establishes a complete canonical program. Policy checking establishes admissible effects. Execution refinement connects those effects to reality.

A useful target for framing is uniqueness: an accepted object cannot have two different action interpretations under the same schema and context. A separate target is completeness: accepted action slots correspond exactly to the committed object, without omitted or duplicated fragments.

Authentication of the manifest must bind the issuer and recipient context. A signature on a root alone may leave ambiguity about which policy, namespace, or role the root represents. The transcript binding of Chapter 6 therefore remains relevant.

Confidentiality needs its own experiment. The adversary's view includes public framing, sizes, timing, failure outputs, and any revealed keys. A proof that ignores these observations cannot silently be promoted to a stronger application claim. Chapter 31 studies metadata explicitly.

The combined error bound, if one is eventually proved, must follow actual reductions or a justified composition theorem. It is not obtained by adding the advertised security levels of the components. A secure KEM does not by itself establish authenticated key exchange, and an authenticated key does not by itself authorize a command. [S07]

The proposed research program begins with a small grammar, bounded object sizes, and a finite action semantics. Those restrictions make counterexamples and proof obligations easier to inspect. Generalizing the language later creates new obligations rather than automatically inheriting the small model's result.

The objective is an explainable chain from bytes to effects. Every link should identify its assumptions, observable failure condition, and relation to the next link.

<!-- PAGE 10 -->
## Exercise: count distinct chunks
Status: DERIVED

A manifest commits to eight indexed chunks. The receiver obtains eight messages with indices 0, 1, 2, 4, 5, 6, 7, and 7. Every message carries a valid inclusion proof for its index, and the duplicate at index seven is byte-for-byte identical.

**Question.** Is the booklet complete? May the receiver execute actions whose bytes appear in the first three chunks? What should a sender do if acknowledgment of chunk three was lost?

**Answer.** The booklet is incomplete because index three is missing. The number of arrivals equals eight, but the accepted index set does not equal the required set. Valid membership proofs do not fill the missing position.

Under this chapter's complete-before-admission contract, the receiver executes no represented action until the complete canonical object is verified and admitted. A separate streaming-action design would need a different authority and failure model; it cannot be inferred from the current framing.

If the sender already encrypted chunk three, it retransmits the stored ciphertext. It does not perform another encryption invocation under the same key-nonce pair. If the sender cannot determine whether the original pair was consumed and has no stored ciphertext, the conservative profile abandons the uncertain context and re-establishes the object through a fresh one.

The receiver also needs a replay rule for a complete booklet. Successfully receiving all eight chunks again does not create new action slots or a fresh parent budget. Identity and consumption state survive transport repetition.

This exercise connects three different kinds of uniqueness: one accepted value for each chunk index, one canonical program for the completed object, and at most one controlled commitment for each consumable action slot. Cryptography contributes to the first two, while durable execution state is essential to the third.

Chapter 17 turns the last condition into a conservation model. Accepted actions must stay within the parent grant's authority.



# Chapter 17: Conserved budgets and typed effects

<!-- PAGE 1 -->
## Treat authority as a consumable resource
Status: PROPOSED

An action can be permitted in kind while exceeding the amount of work that was authorized. A grant allowing report reads does not necessarily allow unlimited reads. A booklet therefore needs both an effect description and a cost model.

The proposed typing system associates each registered action with its permitted effects and a conservative resource bound. A checker verifies that the program's effects fit the grant and that its required resources can be reserved. The executor then connects those symbolic quantities to actual protected operations.

This is a system proposal, not a property supplied by encryption. An authenticated booklet may faithfully carry an excessive budget request. A signature may faithfully authenticate an issuer that was never entitled to allocate the requested amount. The receiving resource still needs a locally accepted authority chain and current policy.

For Aster, a report action might consume one collection read, one output submission, and a bounded number of returned bytes. These quantities have different units and can be constrained separately. A single numerical score would conceal the policy deciding how one resource can substitute for another.

The central invariant is

$$
S_g+\sum_{r\in F_g}R_r\le Q_g.
$$

The inequality is componentwise. The original allowance is $Q_g$, spent cost is $S_g$, and the frontier $F_g$ contains disjoint outstanding reservations. This chapter explains why the word disjoint is essential.

The intended result is more precise than a promise that objects are used once. Copies can exist, tasks can be canceled, and processes can crash. The system must preserve a finite accounting relation across those events while keeping each protected effect within its accepted action semantics.

<!-- PAGE 2 -->
## Use vectors when resources have different units
Status: DERIVED

Let a grant's budget be a vector

$$
Q=(q_{\mathrm{reads}},q_{\mathrm{submits}},q_{\mathrm{bytes}}).
$$

A request with cost $c$ fits when every component satisfies its corresponding limit. If the remaining budget is $(5,1,1000)$, a request costing $(2,1,600)$ fits. The remainder is $(3,0,400)$.

A later request requiring one submission does not fit, even if many read units remain. The components describe different resources. Converting reads into submissions requires an explicit policy operation with a defined exchange rule and authority to perform it.

This vector representation also makes comparisons clearer. A policy that reduces bytes while increasing the number of accesses is not unambiguously cheaper. The acceptable tradeoff depends on the protected resource and the decision objective.

Costs should identify whether they refer to attempted work, completed work, or externally committed effects. A failed read may still consume service capacity. A rejected submission may still reveal an error. An availability budget and an authority budget can count different events, but the definitions must be explicit.

For the core confinement theorem, the cost event should be close enough to the protected effect that it cannot be bypassed by retries or partial failures. Chapter 18 examines the transaction boundary needed to connect accounting and effects.

The model can include continuous quantities, but finite representable units simplify implementation reasoning. Byte counts are integers. Time reservations need rounding and clock assumptions. A currency-like cost needs an exact denomination and arithmetic rule.

The mathematical inequality is only as meaningful as these units. A proof that a dimensionless total never exceeds one hundred does not explain which physical or operational effects were actually bounded.

<!-- PAGE 3 -->
## Derive a bound for a bounded program
Status: PROPOSED

Registered actions provide local cost bounds. A program composition rule then derives a bound for the complete booklet. Sequential actions generally add their costs:

$$
Q_{\mathrm{sequence}}=\sum_{i=1}^{m}Q_i.
$$

A conditional choice requires a bound valid for every allowed branch. If two branches have componentwise bounds $Q_1$ and $Q_2$, a conservative bound takes the maximum in each component. An average cost is not a hard bound.

Aster's booklet may read three fixed collections and then submit one summary. If each read returns at most 200 bytes and the submission adds at most 400 bytes, the byte bound is 1,000, provided the definition counts those same events and no other output path exists.

Loops need a justified iteration bound or a runtime mechanism that prevents excess effects before they occur. A declaration that a loop usually stops after ten iterations cannot establish a ten-iteration worst-case bound. Input-dependent loops require restrictions on the input or a separately proved termination and cost argument.

Concurrency does not make cumulative costs disappear. Two branches running at the same time may reduce elapsed latency, but their read and byte costs still add when they consume the same parent allowance.

The proposed type system can be intentionally conservative. Rejecting some safe programs is a loss of expressiveness, while admitting a program whose actual cost exceeds its claimed bound threatens the invariant. A research evaluation should measure both soundness and retained functionality.

Static analysis also needs an implementation bridge. If an action's registered cost says one read but its error handler performs another protected read, the local rule is unsound for that implementation. The interpreter and effect service must agree on what each action actually does.

<!-- PAGE 4 -->
## Affine use permits zero uses
Status: DERIVED

A resource is affine when it may be used at most once. This differs from a requirement that it must be used exactly once. The distinction is useful for booklets because an authorized action may be canceled, rejected by current policy, or abandoned after a failure.

Let $S$ be accepted action slots and $C$ committed action instances. The desired correspondence is an injective map

$$
f:C\hookrightarrow S.
$$

Injectivity prevents two committed instances from consuming the same slot. It does not require every slot to have a committed instance. Safety can therefore permit lost or unused work.

The slot identity must survive copying. A copied booklet retains the same parent grant, booklet identifier, and action index. Giving the copy a fresh local storage identifier does not create a fresh authorization slot.

Exactly-once completion is a stronger operational claim. It requires progress assumptions, reliable eventual communication or equivalent conditions, and a way to resolve uncertain effects. At-most-once safety alone cannot establish that every requested task eventually succeeds.

For Aster, an internal report submission may be admitted and then canceled before commitment. The corresponding slot remains unused or is explicitly retired, depending on the contract. If the service cannot determine whether submission committed, it must preserve the uncertainty rather than assuming that a retry is fresh work.

This distinction makes failure handling more honest. A system can report that it prevented duplicate protected effects while admitting that some tasks require reconciliation. That is a meaningful guarantee with a defined cost.

The proposed refinement theorem joins injective slots with budget conservation. One-use identities prevent duplicate use of a particular slot; the parent ledger prevents a large collection of individually unique slots from collectively exceeding the original allowance.

<!-- PAGE 5 -->
## Reserve a frontier, not every ancestor
Status: PROPOSED

Delegation creates a tree of allocations. A parent may reserve ten units for a child, and the child may reserve four of those units for a grandchild. Counting both ten and four as independent reservations would overstate outstanding liability. Ignoring the grandchild after the child releases its local record could understate it.

The proposed accounting uses a disjoint frontier. Each unit of outstanding authority is represented exactly once at the chosen level of detail. A reservation can be replaced by a decomposition whose components sum to no more than the original amount.

If a reservation $R$ is divided into $R_1$ and $R_2$, require

$$
R_1+R_2\le R.
$$

Any unused remainder stays allocated to its current holder or is released through a defined transition. It is not silently available at both levels.

Aster can represent a child's allocation as one coarse reservation at the parent while the child maintains a detailed internal partition. The parent must trust or verify that internal partition under the chosen model. Alternatively, a shared ledger can represent the complete frontier directly.

The choice affects availability and proof structure. Coarse reservations reduce coordination but may leave capacity temporarily unavailable. Fine-grained shared accounting can improve utilization while requiring more consistent state.

A research model should specify which actor can split, consume, cancel, or transfer each reservation. Those operations are authority-bearing transitions. A process that can edit reservation records arbitrarily can defeat the arithmetic without breaking encryption.

The invariant also needs durable identities. A reservation identifier must not be reused for an unrelated allocation while old references remain acceptable. Generation and parent context should disambiguate its lifetime.

This frontier model is a proposed way to connect delegation to conserved resources. The proof must cover every transition that changes the frontier, including recovery from incomplete transitions.

<!-- PAGE 6 -->
## Prove abstract conservation
Status: DERIVED

A small abstract ledger illustrates how an invariant can be proved. Let its state contain spent amount $S$, disjoint reservations with total $R$, and fixed parent allowance $Q$. Assume initially $S+R\le Q$.

A reserve transition adds $a$ to outstanding reservations only if $S+R+a\le Q$. A consume transition moves an amount $a$ from a valid reservation to spent cost. A cancel transition removes only a reservation whose effects are known not to have committed.

For consumption,

$$
(S+a)+(R-a)=S+R.
$$

The invariant is preserved exactly. Reservation splitting also preserves it when the child total does not exceed the replaced reservation. Cancellation decreases outstanding liability under its stated knowledge premise.

Induction over a finite sequence of these allowed transitions proves conservation for this abstract model. The argument is elementary but useful: it identifies the complete transition vocabulary on which the result depends.

The proof does not establish atomic implementation. If two replicas reserve against the same old state, their combined result may violate the sequential specification. If an effect commits without consumption, the ledger no longer describes actual spending.

Those are refinement obligations, not defects in the algebraic induction. The system theorem needs a mapping from implementation events to ledger transitions that preserves ordering, identity, and effect correspondence.

The cancel rule is particularly strong. Knowing that a local worker stopped is not always knowing that an external effect did not commit. A message may have reached the resource before the worker failed. Chapter 18 treats that uncertainty explicitly.

This small proof is therefore both a foundation and a diagnostic tool. Every real behavior that cannot be mapped to an allowed transition points to a missing case or an unproved implementation assumption.

<!-- PAGE 7 -->
## Follow a two-dimensional allocation
Status: DERIVED

Take a synthetic parent budget of twenty reads and one thousand output bytes. The parent has already spent two reads and one hundred bytes. It reserves $(8,300)$ for branch A and $(5,200)$ for branch B.

The accounted amount is

$$
(2,100)+(8,300)+(5,200)=(15,600).
$$

The unreserved remainder is $(5,400)$. Both dimensions remain within the parent allowance.

Branch A then performs an action costing three reads and 120 bytes. Its outstanding reservation decreases from $(8,300)$ to $(5,180)$, while global spent cost increases to $(5,220)$. The new total is

$$
(5,220)+(5,180)+(5,200)=(15,600).
$$

Consumption changed the classification of liability without changing the total. This is the intended behavior.

Suppose branch B asks for two additional reads but no additional bytes. The request can fit within the parent's unreserved remainder if current authority permits it and the reservation transition is serialized correctly. The new free read balance becomes three. A request for five hundred additional bytes cannot fit, regardless of the available read balance.

Now consider a misleading display that shows only spent cost. It would report fifteen remaining reads and 780 remaining bytes after branch A's action. Those numbers ignore outstanding reservations and overstate what the parent can allocate freely.

A useful interface distinguishes total allowance, spent cost, outstanding commitments, and unreserved capacity. The palette can present these categories without changing their arithmetic.

The example also clarifies why budgets must be checked jointly across replicas. Each replica can display a locally plausible balance while the combined allocations exceed the parent. The conserved quantity belongs to the authority lineage, not to an individual worker's memory.

<!-- PAGE 8 -->
## Refund only what the effect model permits
Status: PROPOSED

A failed action does not automatically justify a full refund. Some work may have consumed resources, revealed information, or committed an external change before the failure became visible. A refund rule must refer to the cost event defined by the policy.

For Aster, suppose a submission service commits a report and then loses the acknowledgment. The caller sees a timeout. Refunding the submission allowance immediately would permit another apparently fresh submission even though the first effect already occurred.

A conservative ledger preserves the reservation while the outcome is uncertain. Reconciliation can later move it to spent cost or release it after establishing that no protected effect committed. This policy sacrifices temporary capacity to preserve the declared bound.

A compensation action also needs separate accounting. Removing a submitted report may be authorized, but it does not erase the fact that a submission occurred or that a reviewer may have observed it. The compensation has its own effects and resource costs.

Some budgets intentionally measure net state rather than historical actions. A storage quota may permit deletion to free capacity. That is a different cost model from a limit on total bytes ever written. Both can be coherent if the ledger and theorem use the same definition.

The proposed type system should name the refund semantics for each registered action. A generic on-error refund rule is too broad when actions have different commitment boundaries.

The research target is a correspondence between refunds and evidence about effects. Every released reservation should be justified by an allowed transition in the abstract ledger. Uncertainty must remain visible until the model supplies enough information to resolve it.

This boundary is where authority accounting becomes a distributed-systems problem. Cryptographic authenticity can protect the reconciliation record; it cannot make an unknown external outcome known by itself.

<!-- PAGE 9 -->
## Keep estimates separate from hard bounds
Status: PROPOSED

A predictor can estimate how much work an action will consume. That estimate may improve scheduling, but it does not automatically establish a hard authority bound. A model that predicts five reads on average can still assign positive probability to an execution using nine.

The proposed system distinguishes three quantities: a static upper bound, a reservation, and a forecast. The upper bound comes from a sound action model or enforced runtime limit. The reservation allocates permitted resources. The forecast informs efficiency decisions within those constraints.

A probabilistic budget is possible, but it is a different contract. It must state the probability space, tail event, dependence assumptions, and allowed violation probability. Calling a high quantile a hard limit would erase those qualifications.

Runtime enforcement must act before the prohibited effect. Stopping a job after it has already performed an excess read records a violation rather than preventing it. For divisible work, the monitor can authorize each bounded increment. For indivisible effects, it needs sufficient reservation before commitment.

An LLM may propose a cost annotation, but the trusted checker cannot accept the annotation as its own proof. The checker needs registered semantics, a verified derivation, or a separately trusted meter. The same rule applies to oracle predictions: confidence does not create authority.

The proposed evaluation compares conservative static bounds, monitored incremental allocation, and forecast-assisted scheduling. It should report utilization and delay alongside invariant violations. A method that improves throughput by exceeding the budget has changed the problem.

This separation leaves room for advanced prediction while keeping its role precise. Forecasts can help choose when and where to spend an authorized allowance. The allowance itself remains determined by the grant, current policy, and conserved ledger.

<!-- PAGE 10 -->
## Exercise: the average-cost trap
Status: DERIVED

A registered action takes one of two branches. One branch consumes a single read; the other consumes nine. A predictor assigns equal probability to the branches. A proposed booklet reserves five reads because the expected cost is five.

**Question.** Is five a sound hard reservation? How can the program be admitted under a five-read parent limit without weakening the meaning of that limit?

**Answer.** Five is not a worst-case bound. The nine-read branch exceeds the reservation. A hard admission rule can reserve nine only if the parent has that capacity. Otherwise, the action must be restricted or transformed so that no allowed execution exceeds five.

One possibility is to determine the branch before any protected effect and then admit only the one-read branch under the available budget. That approach needs an analysis of the branch-selection operation itself, including its costs and information flow. Another possibility is a sound incremental design that stops before a sixth read and has defined partial-result semantics.

Replacing the hard guarantee with a probabilistic one is also possible, but it changes the contract. In the stated toy model, the five-read bound is exceeded with probability one half, which is not hidden by the expected value.

The exercise tests the relation between typing, prediction, and enforcement. A type annotation must describe every execution included in its claim. A scheduler can use average behavior for performance decisions only while respecting the actual admission constraints.

For the full booklet theorem, combine this cost soundness with injective slots, complete framing, current authorization, and durable effect accounting. The elementary ledger invariant then has an operational meaning rather than describing numbers disconnected from effects.

Chapter 18 examines the hardest connection: preserving these properties when replicas race, acknowledgments disappear, and processes restart between authorization and commitment.



# Chapter 18: Replicas, crashes, and committed effects

<!-- PAGE 1 -->
## Find the moment that matters
Status: PROPOSED

A distributed action passes through several events: reception, verification, authorization, reservation, execution, commitment, and acknowledgment. A security claim needs to identify which event represents the protected effect. Otherwise, a system can report success at one layer while another layer has not completed the promised transition.

For Aster, submitting a report becomes externally meaningful when the report service commits it to the review queue. The caller's acknowledgment arrives later. Losing that acknowledgment does not undo the submission. Conversely, receiving a request does not prove that submission will ever commit.

The proposed booklet theorem is about committed protected effects. Each such effect must correspond to an accepted action slot, satisfy current authority under the declared policy, and consume a conserved allocation. The exact commitment event is defined by the resource's semantics.

This choice exposes a transaction gap. If the ledger marks a slot spent before the resource acts, a crash can lose work. If it marks the slot spent afterward, a crash can leave a completed effect looking unused. A retry can then duplicate the action.

The gap cannot be eliminated by a stronger encryption algorithm. Cryptography can authenticate the request and response, but it does not make two independent state changes atomic.

The chapter studies two broad ways to bridge the gap: a transaction that includes the effect and consumption state, or a resource that durably recognizes the same action identity and returns the original outcome on repetition. Both require explicit assumptions.

The goal is at-most-once protected commitment with conserved authority. Progress and successful completion are separate properties. Keeping them separate allows the system to state honestly what it preserves during uncertainty and what additional conditions are needed to resume work.

<!-- PAGE 2 -->
## An accepted message is not a committed action
Status: DERIVED

Suppose a receiver verifies a complete booklet and stores an admission record. That record establishes that a bounded program was accepted under a particular context. It does not establish that any of its actions have committed.

Let $A(x)$ denote admission of slot $x$, and $C(x)$ its protected commitment. A useful safety implication is

$$
C(x)\Longrightarrow A(x).
$$

The reverse implication is not generally valid. A slot can remain unused, fail a later current-policy check, or be canceled before its effect.

This distinction also separates transport replay from effect replay. Receiving the same ciphertext twice may be harmless if both arrivals identify the same admitted object. Executing the same action twice is a different event. A transport layer that drops duplicate packets may reduce repetitions without establishing uniqueness across reconnects, replicas, or restored state.

Aster can therefore maintain an admission identity and an action identity. The action identity includes the parent grant, booklet, and slot index under the canonical context. The same slot retains that identity when a worker restarts.

A locally generated retry identifier should not replace the original action identity. If every retry receives a fresh authority identity, the system may treat one uncertain action as several independent requests. A fresh transport attempt and a fresh permission are different concepts.

The proposed audit record should expose these transitions separately. It may show that an object was authentic, admitted, reserved, submitted, and committed, with acknowledgment status recorded independently.

Such records support diagnosis, but their authenticity is not a proof of complete enforcement. The system still needs a refinement argument showing that every protected effect produces or corresponds to the expected commitment event. A hidden effect path can bypass an otherwise convincing log.

<!-- PAGE 3 -->
## Two replicas can spend one local balance
Status: DERIVED

Consider a parent allowance of one report submission. Replicas R and S each begin with a local record saying the allowance is unused. They receive the same valid action slot.

R reads its local state and authorizes the submission. Before R's update reaches S, S reads its own unchanged state and authorizes the same submission. Both send requests to a resource that treats them as independent actions. Two reports commit.

Every local decision can appear consistent with a one-unit budget. The violation arises because the two decisions were not related to one authoritative consumption transition. Encryption and signatures can all verify correctly in this execution.

A valid abstract ledger cannot contain two successful consumes from an initial allowance of one. The implementation trace therefore cannot be mapped to the transition system of Chapter 17 without changing its meaning.

One repair is a shared serialized reservation step. Only one replica obtains the right to consume the slot. Another repair places durable action identity at the effect service, so repeated presentations of the same slot produce one protected commitment. The complete design may require both identity and budget coordination.

The counterexample also shows why replicas must not count as independent authority domains merely because they run on separate machines. They may share the same grant, state lineage, and administrative control. Their number does not create additional permitted capacity.

A useful finite model contains two replicas, one slot, one budget unit, delayed messages, and a crash transition. This small state space can expose errors before considering large deployments.

The falsifier is precise: under all declared assumptions, two committed action instances map to the same accepted slot, or total committed cost exceeds the parent allowance. A test that merely observes two received messages does not establish that violation; the protected commitment events must be counted.

<!-- PAGE 4 -->
## Serialize the authority transition
Status: PROPOSED

A proposed shared ledger should make concurrent authority operations behave as if they occurred in one valid order. Each successful reservation or consumption has a point at which its effect becomes part of that order. The order must respect relevant completed-before-started relationships between operations.

For a single allowance, a reserve operation checks the current unreserved balance and updates it as one transition. Two concurrent requests cannot both succeed merely because each observed the same earlier balance.

The abstract specification might state

$$
\operatorname{Reserve}(a)\ \text{ succeeds only if }\ S+R+a\le Q.
$$

The displayed condition is meaningful only when the check and update are connected atomically in the authority state. A separate read followed later by an unconditional write does not establish the same property.

Replicated consensus protocols can provide ordered state-machine execution under their stated fault and timing models. Practical Byzantine Fault Tolerance is an established example with substantially more machinery than collecting signatures. [S13] Selecting a protocol for NAZA requires matching its assumptions rather than importing its name as a guarantee.

The authority ledger also needs durable state across restart. A replica restored from an older snapshot must not resume issuing allocations as if later commitments never happened. External witness or recovery rules may be necessary to determine which state it can safely rejoin.

Serialization of the ledger does not automatically serialize the external resource. The effect service may still commit twice if it receives two distinct requests after a crash. The ledger and effect boundary therefore need a common action identity or a transaction spanning both.

The research target is an implementation-to-specification relation. Every accepted authority transition should correspond to one allowed abstract transition, and every protected effect should carry the resulting authority in a way the resource actually enforces.

<!-- PAGE 5 -->
## Define durable effect identity
Status: PROPOSED

A resource can support at-most-once commitment by recognizing a stable action identity. On the first accepted request, it records both the identity and the protected result in the same durable commitment. Later presentations of that identity return the recorded outcome without creating another protected action instance.

The identity must bind the action's meaning. Reusing an identifier with different parameters should not cause the resource to treat a changed request as the same operation. A canonical request commitment can make this mismatch detectable under its assumptions.

Aster's report submission identity can bind the parent grant, booklet, slot, recipient context, and content commitment. A retry keeps those fields unchanged. A genuinely new submission requires a new authorized slot and a separate allocation.

Mathematical idempotence is related but weaker than this operational property. An operation satisfying

$$
f(f(x))=f(x)
$$

returns the same final state after repetition. It may still emit two notifications, consume two access allowances, or produce two audit events that count as protected effects. The resource contract must identify which events are deduplicated.

For the proposed booklet theorem, durable idempotency means that repeated presentation of the same accepted action identity causes at most one counted protected commitment. The meaning is tied to the selected effect class.

The record also needs a retention rule. Deleting the identity while old requests remain acceptable can make a later repetition look new. Chapter 24's epoch fences can help define when old identities become permanently inadmissible.

This design does not promise availability by itself. The resource may be unreachable, its original result may remain uncertain to the caller, or a conflict may require reconciliation. The important safety claim is that uncertainty does not silently mint a second action.

<!-- PAGE 6 -->
## Preserve uncertainty after a lost acknowledgment
Status: DERIVED

A caller sends an authorized action, the resource commits it, and the acknowledgment is lost. From the caller's local perspective, this execution can resemble one in which the request never reached the resource. The same local timeout is compatible with different external states.

An automatic full refund followed by a fresh action identity is unsafe under the first execution. It allows a second protected commitment while treating the original allowance as unused. Refusing all retries preserves safety but may leave recoverable work incomplete.

A stable identity provides a useful reconciliation path. The caller can ask the resource about the original action, or repeat the same request under that identity. If the resource's durable contract is correct, it returns the original result or performs the first commitment, without creating a second one.

If the resource cannot supply such a contract, the system must state a weaker guarantee or include both state changes in an appropriate transaction. A local log entry alone cannot reveal which external execution occurred.

This is an information problem as well as a coordination problem. No amount of local confidence converts two indistinguishable local histories into knowledge of the external outcome. Additional evidence must come from a trusted resource state or a protocol that prevented the ambiguity.

The proposed ledger keeps an uncertain reservation outstanding. That choice may temporarily reduce available capacity, but it preserves the parent budget while reconciliation proceeds.

An availability analysis should measure this cost. It can report the duration of uncertain reservations, the rate of successful reconciliation, and the assumptions required to recover progress. A claim of perfect completion under arbitrary message loss would require a model that explains how the missing information becomes available.

The theorem should therefore distinguish safety during uncertainty from eventual resolution under explicit communication and recovery premises.

<!-- PAGE 7 -->
## Check retirement at effect commitment
Status: PROPOSED

An action can be authorized under generation seven, wait in a queue, and reach the resource after generation seven has been retired. A check performed only when the action entered the queue cannot establish that the eventual effect respects the retirement boundary.

For a strict retirement contract, the protected resource checks a generation fence when the effect commits:

$$
\operatorname{Commit}(x,t)\Longrightarrow\operatorname{AllowedGeneration}(x,t).
$$

The check and commitment must be connected atomically in the resource's semantics. If retirement can occur between a successful check and an unconditional effect, the race remains.

Aster might permit a queued report to be inspected after retirement for historical purposes while forbidding it from authorizing a new protected submission. These are different uses of the old message and should be represented separately.

A lease policy offers another contract. It can allow work authorized before retirement to complete until a defined lease expires. Such a policy needs clock and lease assumptions and should not be described as immediate rejection of all old-generation effects.

The fence itself requires authenticated state and rollback resistance. A resource restored to an old generation floor may accept work that a current resource would reject. Chapter 24 examines how witnesses and recovery rules can support this state.

This proposal connects the key lifecycle to actual effects. Replacing a key at a client is not enough when a server, queue, or worker still accepts the old authority. The retirement claim is only as broad as its enforcement coverage.

A falsifier is an allowed execution in which a prohibited old-generation action commits after the claimed fence while every theorem premise holds. An already completed disclosure before retirement is outside that claim; retirement cannot reverse an event that has already occurred.

<!-- PAGE 8 -->
## Decide when old identities may be forgotten
Status: PROPOSED

Durable deduplication records cannot necessarily be retained forever. A practical design needs a rule for forgetting old identities without making their requests acceptable again.

One proposed rule ties record retirement to an irrevocable generation floor. Once every relevant resource rejects all requests from generations below that floor, identities confined to those generations may no longer be needed for current authorization. The rule depends on complete enforcement and recovery behavior.

A local cleanup timer is insufficient if delayed requests can arrive after the timer and remain valid. The timer must be connected to an expiry contract with justified clock bounds, or to an authenticated state transition that makes those requests permanently inadmissible.

Restored backups deserve particular attention. A snapshot containing an older generation floor and no later deduplication records can recreate a state in which old requests look fresh. Recovery must establish current authority before allowing the restored resource to commit protected effects.

The same issue appears when changing the authority roster. Old signatures may remain verifiable even after their signers are removed. Their usability depends on the policy and validity horizon, not merely on whether the current roster lists them.

Aster's cleanup policy can therefore record the minimum accepted generation, the witness position supporting it, and the conditions under which a recovered resource may resume. Historical records can remain available for audit without granting operational authority.

The proposed theorem relates garbage collection to future admissibility. Every forgotten identity must belong to a class of requests that can no longer produce a protected effect under any allowed recovery trace.

This is a stronger condition than assuming that old messages are unlikely. A probabilistic retention policy is possible, but it must state its residual failure model rather than being presented as unconditional at-most-once execution.

<!-- PAGE 9 -->
## Connect the abstract ledger to real effects
Status: PROPOSED

The combined refinement target has three parts. First, every protected commitment corresponds to a completely accepted action slot. Second, the correspondence is injective. Third, the actual cost of those commitments is covered by the conserved parent accounting.

Let $C$ be committed instances and $S$ accepted slots. The identity property is

$$
f:C\hookrightarrow S.
$$

For each instance $x$, a sound action model bounds its protected effects and costs by those assigned to $f(x)$. Current policy and generation rules must also hold at the boundary required by the chosen contract.

The proof needs a mapping from implementation traces to abstract transitions. Network arrivals, retries, crashes, restarts, reservations, resource decisions, and acknowledgments must all have a defined role. Some events may be internal stuttering steps that do not change the abstract state. Others must correspond to one authoritative transition.

A missing mapping is informative. If an implementation can create an effect that has no slot, the complete-mediation premise fails. If two effects map to one slot, injectivity fails. If a cost is absent from the ledger, cost refinement fails.

The theorem's availability premises should remain separate. A safe trace may stop before completing useful work. To claim progress, the model must supply responsive resources, adequate capacity, valid recovery state, and sufficient communication.

A finite-state model can test small instances of this relation. It can enumerate two workers, one slot, bounded messages, and a limited crash schedule. Such testing can expose a counterexample, but a finite absence of counterexamples is not automatically a theorem for unbounded executions.

The proposed architecture earns its meaning through this bridge. Cryptographic objects, policy descriptors, and beautiful interfaces matter because a verified path connects them to what the resource actually commits.

<!-- PAGE 10 -->
## Exercise: reconcile without creating a second action
Status: DERIVED

Aster reserves one submission allowance for slot seven. The resource commits the report under slot seven's stable identity, but the acknowledgment is lost. The worker restarts from a record showing the reservation and an unknown outcome. The parent grant has no additional submission allowance.

**Question.** Which retry preserves the proposed safety contract: resend the same action identity, create a new booklet with a new slot, or refund the old reservation immediately? What additional resource behavior is required?

**Answer.** Repeating the original action identity can preserve safety if the resource durably binds that identity to the original request and commitment. It returns the recorded result without producing another counted effect. A new booklet and slot would require new authority; the missing acknowledgment does not create it. Immediate refund is unjustified because the effect may already have committed.

If the resource lacks durable deduplication, repeating the same bytes alone does not establish at-most-once behavior. The system needs a stronger transactional arrangement or must retain the unresolved state under a weaker availability contract.

Now suppose generation seven is retired before reconciliation. A strict fence can reject any new commitment under that generation while still allowing a read-only query for the historical outcome. The query itself needs appropriate permission and disclosure rules.

The example shows why action identity, authority budget, and generation state belong in one model. Each solves a different part of the uncertainty. A signature authenticates the request; the reservation accounts for its allowance; the resource identity prevents duplicate commitment; the fence determines present admissibility.

This completes the authority half of the booklet proposal. Chapters 19 through 24 turn to the temporal question: after state exposure or credential theft, when can a system justify the claim that a defined class of future effects has regained protection?



# Chapter 19: State exposure and sustained recovery

<!-- PAGE 1 -->
## Name the state that was exposed
Status: PROPOSED

A recovery claim begins by identifying what the adversary learned or controlled. The phrase key theft can refer to very different events: disclosure of one message key, disclosure of a chain state, theft of an authentication credential, or continuing control of an endpoint. Each event changes which guarantees remain plausible.

The NAZA model separates five states: healthy operation, isolated traffic-key disclosure, root or chain-state disclosure, authentication-credential disclosure, and persistent endpoint compromise. A real incident may involve several simultaneously. The classification is a modeling aid, not a diagnosis of the user's earlier report.

An isolated message key may expose a narrow set of ciphertexts under the chosen protocol. A chain state may determine additional keys. An authentication credential may let an adversary appear as a recognized participant. Persistent endpoint access may reveal newly generated secrets as soon as they are created.

The recovery action should match the exposure. Replacing one traffic key does not necessarily repair identity theft. Reinstalling a service without repairing its authority state may restore an old permission generation. Producing fresh randomness on an endpoint still observed by the adversary does not establish a secret unknown to that adversary.

Existing ratchet specifications distinguish key evolution, retained message state, and recovery limitations under defined compromise assumptions. [S09] This chapter proposes a system-level recovery boundary connecting those cryptographic conditions to the effect model developed in Chapters 17 and 18.

The intended question is not merely when a new key exists. It is when a declared cohort of later protected effects can be shown to rely on fresh authenticated state and current authority. That question requires explicit endpoint, communication, erasure, and enforcement premises.

<!-- PAGE 2 -->
## Separate protection of the past and future
Status: MIXED

Forward secrecy concerns protection of designated past communications after later state exposure, under the protocol's reveal and erasure assumptions. Recovery from temporary compromise concerns whether later communications can regain protection after fresh secret contributions enter an appropriately authenticated protocol. These are different temporal directions.

A chain can protect earlier keys while failing to recover future secrecy after its current state is exposed. If all future states are computed deterministically from that exposed state and public inputs, the adversary can follow the same evolution. Published ratchet descriptions distinguish symmetric key evolution from the introduction of fresh shared secrets. [S09]

For a simple abstract chain,

$$
K_{t+1}=F(K_t,\mathrm{public}_t).
$$

Knowing $K_t$ and the public input lets an adversary compute the same next state, regardless of how complicated the public encoding looks. A new epoch number is not a new private contribution.

Conversely, adding a fresh contribution does not automatically protect previously exposed plaintext. The adversary may already have copied the data. Recovery concerns a future scope defined by the theorem, not reversal of historical knowledge.

The distinction matters for evaluation. A benchmark measuring time until a new key is generated is not necessarily measuring time until future application messages become confidential. The new state may not yet be authenticated, installed, or used by both directions.

Aster's recovery record should therefore identify separate milestones: new material generated, fresh establishment completed, application state installed, old authority fenced, and protected cohort activated. A receipt for one milestone should not silently stand for all of them.

The system proposal connects these milestones without collapsing their proofs. Cryptographic freshness establishes a condition on key lineage. Effect enforcement establishes which requests may use that lineage. The composed confidentiality guarantee remains a separate theorem target.

<!-- PAGE 3 -->
## Public transformation cannot hide known state
Status: DERIVED

Suppose an adversary knows a secret state $X$ exactly. A public algorithm computes a new state $Y=f(X,T)$ using public transcript $T$. The adversary can evaluate the same function. The transformation may change the representation, but it does not create uncertainty for that adversary.

In the unsmoothed classical setting,

$$
H_{\min}(X\mid E,T)=0
$$

when $E$ contains a complete copy of $X$. A deterministic public transformation then also has zero conditional min-entropy in this exact-knowledge example.

This observation applies to repeated hashing of an exposed root, color transformations of known key bytes, and rearrangement of an already known command booklet. The transformations can have other purposes, such as domain separation or organization, but those purposes should not be called recovery of secrecy.

Fresh secret randomness can change the situation. If the computation also uses a contribution $R$ unknown to the adversary, the resulting uncertainty depends on the joint state and the selected construction. Merely naming $R$ fresh does not establish its independence or secrecy.

The same principle applies to proactive sharing of a known secret. Refreshing the shares while preserving the same underlying secret may improve protection against certain future share exposures, but it cannot make a value already known to the adversary unknown again.

For Aster, an exposure model should record whether the adversary learned one derived key or the root from which many later keys are computed. The repair depends on that lineage.

This page supplies an elementary counterexample to transformation-based healing. It does not rule out secure key evolution; it identifies the additional private resource and protocol argument needed for a recovery claim.

Chapter 11's entropy ledger can support that argument by stating the source assumptions for new material. It cannot establish that an endpoint holding the material is no longer compromised.

<!-- PAGE 4 -->
## Authenticate fresh key lineage
Status: PROPOSED

A recovery contribution needs more than local novelty. It must be unavailable to the adversary under the exposure model, incorporated through the selected protocol, and connected to the intended peer and session.

Let $\tau$ mark the end of the modeled compromise. A fresh-lineage predicate can identify application keys whose derivation includes a qualifying contribution after $\tau$ and whose authentication and exposure conditions satisfy the chosen protocol theorem.

The predicate is not defined simply by a larger counter. A system can increment an epoch while retaining an exposed root. It can also generate a fresh root but bind it to the wrong identity or leave one direction using old state.

Aster's session has sending and receiving directions with separate progress. Recovery in one direction does not imply simultaneous recovery in the other. Session identifiers and direction labels must therefore appear in the protected cohort and the authenticated context.

The protocol may also require several exchanges before a fresh application key becomes usable. Sparse post-quantum key agreement explicitly recognizes that large establishment messages can be spread across traffic opportunities. [S10] Chapter 20 studies the scheduling consequences.

The proposed recovery record should state which construction establishes fresh lineage and which exposures its theorem permits. A trace containing a qualifying event can then support a conditional claim about later keys in that lineage.

There is still an implementation bridge. The application must actually select the qualifying key, erase or isolate excluded legacy state as required, and enforce the intended acceptance rule. A correct establishment subsystem can coexist with an application that continues accepting exposed old traffic.

The research target is a causal chain from qualifying fresh input to protected application effects. Each step identifies its input, output, scope, and assumption.

<!-- PAGE 5 -->
## Repair stolen identity credentials
Status: PROPOSED

Authentication-credential theft changes the recovery problem. A new key presented under the stolen credential may be indistinguishable from a replacement presented by the legitimate participant. The same compromised authority cannot, by itself, establish which successor should be trusted.

The proposed model requires an uncompromised trust path or independent reverification when repairing a stolen identity credential. The exact path depends on the system's authority model. It could involve a separately protected recovery authority or a defined multi-party approval process with appropriate independence assumptions.

This requirement should be included before the incident. A recovery mechanism that relies on an undocumented emergency decision is difficult to analyze, especially if the same administrative account controls both ordinary and recovery credentials.

For Aster, the ordinary report worker and the authority that enrolls a replacement worker should not be treated as independent merely because they have different key files. The dependency graph of Chapter 33 asks whether one control path can compromise both.

A replacement record binds the old identity, new credential generation, authorized transition, and relevant policy or witness position. It also states the treatment of previously issued grants. Replacing the authentication key does not automatically invalidate every accepted booklet unless the resource enforces that policy.

The protocol should distinguish continuity from fresh enrollment. Continuity asserts that a recognized identity has an authorized successor. Fresh enrollment creates a new authority relationship. Confusing the two can make a compromised actor's replacement proposal appear self-authenticating.

The theorem assumes the independent route remains trustworthy. Its signed receipt documents a decision; it does not prove endpoint health or new-key secrecy.

Recovery spans the authority system. Establishment, identity repair, policy transition, and effect enforcement must agree on the participant and generation permitted to act.

<!-- PAGE 6 -->
## Counterexample: the delayed old-key message
Status: DERIVED

Aster completes a fresh key exchange at noon and begins sending under epoch eight. A valid message from epoch seven remains delayed in a queue. The receiver has retained a key that decrypts it because ordinary operation permits out-of-order delivery.

At 12:05, the old message arrives and requests a protected submission. If epoch seven's relevant state was exposed, accepting that action can violate a claim that every effect after noon uses fresh protected lineage. The existence of epoch eight does not change the delayed message's history.

This counterexample does not show that retaining skipped-message keys is always wrong. Retention supports useful delivery behavior, and ratchet specifications discuss it explicitly. [S09] It shows that the recovery claim must define which messages and effects it covers.

A proposed strict cohort can reject old-lineage messages as sources of new protected effects after activation. The same bytes might still be available for historical inspection under a separate policy. Alternatively, the system can allow a documented legacy window and state a weaker recovery boundary.

Reauthorizing an old instruction through current authority creates a new decision. It may permit a new effect after checking current policy and context. It cannot restore the secrecy of the old ciphertext or erase information already learned from it.

The resource's generation fence makes the distinction enforceable. A client-side change alone is insufficient when queues or downstream services still accept old authority.

A useful test varies message order around the recovery boundary. Include delayed valid traffic, duplicate acknowledgments, a restored receiver state, and one direction that advances before the other. Count actual protected commitments, not merely successful decryptions.

The target is sustained protection of a declared cohort. Measuring only the first fresh key or first successful new connection answers a narrower question.

<!-- PAGE 7 -->
## Define the recovered cohort
Status: PROPOSED

A recovery theorem needs a set of effects to which its conclusion applies. Let $\mathcal C$ be the protected cohort, identified by namespace, session, direction, action class, and activation rule. Let $T$ be the completion of the required recovery transitions.

A proposed target is

$$
x\in\mathcal C,\ t(x)\ge T
\Longrightarrow
\operatorname{FreshLineage}_{\tau}(x).
$$

Additional conjuncts require current authorization and rejection of retired generations. The theorem also specifies a horizon without renewed compromise. The time $t(x)$ is the protected effect's commitment time, not the arrival time of an acknowledgment.

The definition of $\mathcal C$ must be fixed before evaluating the trace. Excluding every failed case afterward would make the result vacuous. A legitimate cohort can exclude explicitly identified archival traffic or unsupported resource classes, but those exclusions belong in the contract.

For Aster, the cohort might contain new report submissions in one namespace after a witnessed generation fence. Historical report downloads could follow a separate policy. The distinction should match the user's security objective rather than whichever events are easiest to prove safe.

The activation rule should also require that the relevant resources have installed the new policy. A witness decision alone does not force every disconnected resource to enforce it. Complete coverage is a premise that needs evidence or an explicit restricted scope.

Cryptographic confidentiality is still a separate bridge. Fresh lineage is a predicate defined by a selected protocol's security experiment. A computational theorem must connect that predicate to an adversary advantage bound under the permitted exposures.

This formulation makes the research question testable. A delayed old-generation action committing inside the declared cohort is a concrete counterexample. A previously disclosed plaintext outside the future cohort does not contradict the narrower theorem.

<!-- PAGE 8 -->
## State what recovery evidence can establish
Status: PROPOSED

A recovery record can collect authenticated assertions about completed transitions. It might contain an enrollment decision, key-establishment transcript commitment, installation acknowledgment, witness position, and resource fence confirmation. These records can make responsibility and ordering inspectable.

They do not automatically establish endpoint health. A compromised endpoint can possess legitimate signing credentials and produce authentic statements. The model must identify which observations or trusted mechanisms justify the health premise and what remains unknown.

Erasure has similar limits. A software record saying that a key was deleted does not prove that no copy exists in a backup, crash dump, remote system, or adversary storage. A theorem can assume specified erasure behavior, but that assumption should not be mistaken for a conclusion derived from the record.

Recovery also needs to address restored state. An old snapshot may contain retired credentials, cached message keys, or a lower witness position. Before resuming protected effects, the restored participant must establish which state is current under the protocol.

For Aster, an installation acknowledgment should identify the configuration and generation it claims to have installed. An acknowledgment with only a timestamp does not specify which policy is active. The record should also distinguish receipt of a configuration from enforcement at the effect boundary.

The proposed evidence model therefore uses several claim types: observed, asserted by an authenticated actor, derived under a model, and unknown. Their provenance remains attached to the recovery conclusion.

This is not a demand for perfect knowledge before any service can run. It is a demand that the guarantee match the available premises. A system can offer a limited recovery claim for a narrow cohort while leaving broader endpoint-health questions unresolved.

The resulting research challenge is to minimize trusted assumptions without presenting an authenticated assertion as stronger evidence than it is.

<!-- PAGE 9 -->
## Calculate a conditional recovery deadline
Status: DERIVED

Suppose a synthetic recovery plan assigns bounds to six stages: endpoint repair, credential replacement, ratchet progress, witness commitment, installation, and resource fencing. Let the bounds be 240, 30, 20, 5, 10, and 5 minutes.

Their conservative sequential sum is

$$
B=240+30+20+5+10+5=310.
$$

Thus the model's candidate deadline is five hours and ten minutes after the defined start, provided the stages satisfy their stated conditions. Overlap could improve the bound, but claiming that improvement requires a scheduling model.

Assume the corresponding conditional tail probabilities are 0.001, 0.002, 0.005, 0.001, 0.001, and 0.001. A union-bound structure gives

$$
\Pr(T-\tau>B)\le 0.011.
$$

This does not require independence. It does require each component bound to hold under the relevant prior histories and the common model premises. The numbers are chosen examples, not measurements of a service.

If a stage can wait indefinitely for communication, it does not have the finite bound used in this calculation. Eventual delivery without a deadline cannot justify a numerical finite recovery guarantee.

The analysis should also distinguish the time compromise ends from the time the system detects it. If detection occurs later, a user-facing exposure measure may include that delay. Starting the clock only after successful detection can understate the interval relevant to the security objective.

A renewed compromise during the recovery interval changes the premises. The plan must either restart the model or explicitly analyze repeated compromise.

The useful lesson is that a recovery deadline belongs to a complete chain of conditions. A fast key exchange can be only a small part of the total. Endpoint repair, identity decisions, installation, and enforcement may dominate the actual boundary.

<!-- PAGE 10 -->
## Exercise: find the recovery boundary
Status: DERIVED

Aster's sending direction has installed a fresh epoch. Its receiving direction still accepts old messages for delivery. A replacement identity credential was approved through an independent authority. One downstream report service has not yet installed the new generation fence.

**Question.** Can the system claim that all future report effects are recovered? What narrower statement might be justified?

**Answer.** The broad claim is not established. The receiving direction may accept exposed old-lineage requests, and the downstream service may commit effects under retired authority. Fresh sending state and an approved replacement identity do not close those paths.

A narrower statement could concern messages newly sent in the established direction under the selected protocol's freshness conditions. Another could concern a resource subset that has installed the required fence. Each statement must identify its cohort, exposures, and horizon explicitly.

To claim the broader protected effect cohort, the system needs the required receiving-state rule and downstream enforcement. Delayed legacy traffic must be rejected, isolated, or covered by an expressly weaker policy. Installation evidence must refer to the relevant generation and effect boundary.

The exercise also separates identity repair from secret recovery. Independent approval identifies the authorized successor credential. The cryptographic establishment argument identifies qualifying secret lineage. Neither alone establishes that every application path uses the successor.

A recovery report should present milestones and exclusions so operators can identify currently justified actions.

The objective is sustained protection under a fixed contract. A precise cohort makes the claim vulnerable to counterexamples and suitable for compositional proof.

Chapter 20 studies one source of delay inside this boundary: distributing the material needed for post-quantum ratchet progress across constrained communication opportunities.



# Chapter 20: Sparse post-quantum ratchet scheduling

<!-- PAGE 1 -->
## Schedule fresh key material
Status: MIXED

A key-establishment protocol can require more material than one application message conveniently carries. Sparse continuous key agreement spreads that work across communication opportunities and produces fresh shared secrets only when enough protocol progress has occurred. Signal's ML-KEM Braid specification uses this setting to address post-quantum key agreement and its integration with higher-level ratchets. [S10]

This chapter studies a simplified scheduling model. It does not reproduce the Braid construction or claim a proof for a modified version. Its purpose is to make the relationship between bandwidth, delivery, and recovery explicit.

Aster's endpoints exchange ordinary application traffic. A proposed background mechanism attaches bounded amounts of key-establishment material to selected transmissions. The mechanism competes with application data, padding, acknowledgments, and other protocol overhead.

Scheduling must distinguish stage completion, authenticated application usability, and enforced recovery. These times need not coincide.

A new epoch counter cannot substitute for stage completion. Nor does sending all material establish that the peer received it. Loss, delayed acknowledgments, direction asymmetry, and application inactivity affect progress.

The proposed research objective is a scheduling policy that improves a declared recovery-time distribution while respecting wire-byte and application-delay constraints. Security conditions remain hard premises; a fast schedule that omits required authentication has changed the protocol.

The calculations use synthetic assumptions and provide comparative tools, not deployment measurements.

<!-- PAGE 2 -->
## Model one transport stage
Status: DERIVED

Let a stage require $D$ useful bytes. Each successful transmission contributes at most $w$ useful bytes, and each attempt adds $h$ framing bytes. In a simple chunk model, the number of required successful chunks is

$$
n=\left\lceil D/w\right\rceil.
$$

Assume each attempted chunk is independently erased with probability $p$, every success supplies a needed chunk, and retries continue until all $n$ successes occur. The model excludes duplicate successes and feedback delay for the moment.

The number of attempts $N$ has a negative-binomial stopping interpretation. Its mean is

$$
\mathbb E[N]=\frac{n}{1-p}.
$$

This result follows by summing the expected geometric waiting time for each required success. Independence and a constant success probability are premises, not observations about a real network.

If the final chunk is charged at the same padded size as the others, expected wire bytes through the decoding threshold are

$$
\mathbb E[B]=\frac{n(w+h)}{1-p}.
$$

This excludes acknowledgments, control messages, post-threshold overshoot, key confirmation, and any separate cover traffic. Those omissions must be restored before claiming total protocol cost.

An erasure-coded design may use a different definition of useful success. The probability that a received symbol supplies new information, decoding overhead, and stopping rule then need to be included. The formula cannot be imported unchanged merely because both designs use chunks.

For Aster, this stage model can serve as a deliberately simple baseline. A more elaborate scheduler should explain which premise it changes and why that change improves a defined metric.

The advantage of such a baseline is transparency. Every parameter has units and every cost term has a stated boundary, making the comparison easier to audit.

<!-- PAGE 3 -->
## Convert opportunities into elapsed time
Status: DERIVED

Suppose attempts become available as a Poisson process with rate $\lambda$ opportunities per second. Keep the independent erasure probability $p$, and assume every opportunity can carry the next needed attempt. Successful opportunities then occur at rate $\lambda(1-p)$ in this model.

The expected time to $n$ useful successes is

$$
\mathbb E[T_{\mathrm{stage}}]=\frac{n}{\lambda(1-p)}.
$$

A fixed additional processing and feedback delay $d$ gives the candidate mean $n/[\lambda(1-p)]+d$. If feedback determines when later attempts become eligible, treating it as one final additive constant may be wrong. The eligibility process must match the protocol.

Aster's ordinary traffic may not resemble a Poisson process. It could arrive in bursts, stop overnight, or depend on the same event that triggered recovery. The model is therefore a comparative assumption, not a universal network law.

A particularly important case is application silence. If key-establishment material is carried only by application messages, a quiet session may make no progress. Adding independent maintenance traffic changes both availability and observable metadata. That choice belongs in the policy and cost model.

Direction also matters. A stage requiring a response cannot finish from one-way traffic alone. Combining both directions into one average rate can conceal a bottleneck.

The proposed evaluation should record stage eligibility, attempts, useful successes, and completion separately. It should distinguish delay caused by insufficient traffic from delay caused by loss or computation.

These distinctions make a recovery metric interpretable. A low average stage time measured only during busy periods does not describe a session that is silent precisely when a new secret is needed.

<!-- PAGE 4 -->
## Work a synthetic chunk calculation
Status: DERIVED

Take a stage requiring 2,400 useful bytes. Choose chunks with 300 useful bytes and forty framing bytes. Assume independent erasure probability 0.1. Eight successful chunks are required.

The expected attempt count is

$$
\mathbb E[N]=8/0.9\approx8.889.
$$

Expected wire bytes through the modeled threshold are

$$
\mathbb E[B]=8(340)/0.9\approx3022.22.
$$

If opportunities arrive at four per second, the mean success-collection time is approximately 2.222 seconds. Adding a stipulated 0.05-second final delay gives 2.272 seconds under this model.

These numbers are deductions from selected parameters. They are not sizes or timing measurements for a particular standardized algorithm. Actual protocol messages may have different sizes, dependencies, and acknowledgment behavior.

Now suppose a comparison doubles useful chunk size to 600 bytes while retaining the same opportunity rate and erasure probability. Only four successes are required, and modeled wire cost falls to approximately 2,844.44 bytes. The apparent improvement partly comes from sending more useful bytes at each opportunity.

A fair comparison must therefore state what is held fixed. If the constraint is a fixed wire-byte rate, the opportunity rate should change with packet size. If the constraint is a fixed number of permitted transmissions, larger packets may consume a different resource. If loss depends on size, the common erasure probability is no longer appropriate.

The calculation demonstrates why a performance claim needs both units and a resource constraint. Fewer messages, fewer bytes, and lower elapsed time are related but distinct outcomes.

A proposed scheduler should present all three, along with application latency and the security milestone reached. A fast decoding threshold does not by itself establish authenticated application recovery.

<!-- PAGE 5 -->
## Examine the tail, not only the mean
Status: DERIVED

A small mean can coexist with a substantial chance of a long wait. For the independent-attempt model, the event that more than $m$ attempts are needed is the event that fewer than $n$ successes occur in the first $m$ attempts.

Thus

$$
\Pr(N>m)=\Pr(\operatorname{Binomial}(m,1-p)<n).
$$

For the previous example, $n=8$, $p=0.1$, and $m=12$. Direct summation gives approximately 0.004329, or 0.433 percent. This is an exact probability calculation for the stated model, apart from rounding.

The value does not include a tail for opportunity arrival times. Twelve attempts can take very different amounts of calendar time when traffic is irregular. A wall-clock deadline needs both the attempt process and the delivery process.

The distinction matters when evaluating recovery. A service may care about the ninety-ninth percentile of time to a protected cohort rather than the mean number of protocol messages. Optimizing one quantity does not automatically optimize the other.

Correlated loss can also change the tail dramatically. A long outage creates a sequence of failures that the independent model treats as unlikely. A realistic research program should compare independent losses with burst and adversarial withholding models.

Under unrestricted withholding, no finite completion deadline follows from this stage model. The protocol can preserve a safety condition while remaining unable to progress. Availability claims require explicit communication premises.

The proposed scheduler can therefore have several operating claims: an analytic baseline under independent loss, a simulation result under a specified burst model, and a conditional safety claim under stronger adversarial control. These statements should remain separate rather than being compressed into one advertised recovery time.

<!-- PAGE 6 -->
## Respect dependencies between stages
Status: PROPOSED

A complete establishment protocol may contain several dependent stages. Some can overlap; others require a peer response or verified input from a previous stage. The dependency graph determines which delays can be hidden by concurrency.

For a path of sequentially dependent stages, elapsed completion time includes every stage on that path. A useful lower bound is

$$
\mathbb E[T_{\mathrm{epoch}}]\ge
\max_{\pi}\sum_{i\in\pi}\mathbb E[T_i].
$$

The maximum ranges over dependency paths. This is a lower bound under the stated decomposition, not a formula equating the expectation of a maximum with the maximum of expectations.

A scheduler that minimizes each stage independently may still perform poorly globally. It can allocate bandwidth to a stage whose prerequisites are incomplete while starving a bottleneck needed by both directions. It can also finish data transfer before authentication or confirmation becomes available.

The proposed model distinguishes generated, decodable, confirmed, sendable, and installed states. The exact vocabulary depends on the chosen protocol, but the distinctions should correspond to real transitions.

Aster can use a state passport to record which stage and direction have progressed. That record should not call a partially received epoch current merely because a sender has advanced its local counter.

The theorem constrains scheduling. Reordering messages or omitting confirmation may invalidate the protocol argument. An optimization must preserve the allowed transitions or receive a new analysis.

This is where cryptographic and systems research meet. The primitive determines the meaning of successful stage outputs. The scheduler determines when those outputs become available under resource constraints. The application lifecycle determines when they justify a protected effect cohort.

Evaluation reports the full critical path, including installation and fencing from Chapter 19.

<!-- PAGE 7 -->
## Budget progress without starving the application
Status: PROPOSED

Background establishment traffic competes with application work. A policy that always prioritizes fresh-key progress may reduce recovery delay while producing unacceptable application latency. A policy that always waits for spare capacity may fail to make progress during sustained load.

The proposed scheduler reserves a declared portion of available capacity for security maintenance, subject to a bounded service model. It can adapt within that allocation using observed backlog and stage dependencies. The allocation itself is an operational policy, not an entropy source.

A useful objective includes multiple dimensions: wire bytes, application-delay tail, time to usable fresh state, and energy or computation cost. Hard safety conditions remain constraints rather than terms that can be traded away by a favorable score.

For example, a weighted performance objective can compare normalized quantities,

$$
J=\alpha b+\beta d+\gamma r,
$$

where $b$, $d$, and $r$ are dimensionless versions of bandwidth cost, application delay, and recovery delay. The normalization constants and weights must be declared. Otherwise the numerical sum has no stable interpretation.

Aster might impose a maximum application-delay quantile and then minimize recovery delay within that feasible set. Another service could prioritize a tighter recovery deadline and accept a larger maintenance cost. The model should make the choice visible.

Fairness across sessions also matters. A busy session may supply many opportunities while a quiet session remains stale. A policy that protects only active sessions can be acceptable if stated, but it should not be presented as uniform recovery for every enrolled node.

The research hypothesis is that dependency-aware allocation improves the feasible tradeoff frontier. Its falsifier is a matched baseline that achieves equal or better metrics under the same security, delivery, and resource assumptions.

<!-- PAGE 8 -->
## Scheduling changes observable traffic
Status: MIXED

A burst of maintenance traffic can reveal that a key transition or recovery action is occurring. Even when the transmitted material is cryptographically protected, the timing and volume of the burst may become part of an observer's evidence.

This observation links ratchet scheduling to the metadata model of Chapter 31. Systems designed to resist traffic analysis explicitly account for observable patterns and cover mechanisms under stated adversaries. [S20] A NAZA scheduler needs its own assessment of which transition signals are acceptable.

One option is a fixed maintenance calendar with bounded slots. Another adapts within a cover envelope whose externally visible pattern changes less with internal urgency. Both consume resources, and neither automatically conceals every relevant event.

Aster's threat model may allow an observer to learn that routine maintenance occurred while requiring the contents of the new session to remain confidential. That is a different goal from hiding whether an incident response occurred. The same schedule can satisfy one objective and fail the other.

A future-risk signal also needs this treatment. If every high signal causes a distinctive traffic pattern, the response reveals something about the signal. Whether that matters depends on the signal's meaning and the observer's permitted knowledge.

The proposed performance experiment should therefore retain complete wire traces, including idle periods, acknowledgments, retries, starts, and stops. Counting only useful establishment bytes excludes the observations most relevant to traffic analysis.

A successful classifier distinguishing recovery traffic from routine traffic can demonstrate leakage in the tested model. Failure of a particular classifier does not establish an upper bound on every observer's information.

This chapter's scheduling formulas remain useful, but they answer a resource question. The broader design must account for the additional observations that its scheduling decisions create.

<!-- PAGE 9 -->
## Measure the correct recovery event
Status: PROPOSED

A scheduler can report several completion times: the last local fragment sent, the peer's decoding threshold, the first confirmed shared secret, the first application message under that secret, or the first protected effect after installation and fencing.

The chosen metric should match the claim. If the claim concerns sustained recovery of application effects, the last local fragment is an early milestone rather than the final outcome.

Let $T_f$ be fresh establishment, $T_i$ installation, and $T_g$ enforcement of the required generation rule. A simplified activation boundary is at least

$$
T_{\mathrm{activate}}\ge\max(T_f,T_i,T_g).
$$

Dependencies can make the actual time later. The expression does not prove that any of the milestones occurred or that the resulting key lineage meets the chosen exposure definition.

Aster's evaluation should also identify excluded traffic. Delayed messages using exposed cached keys may remain deliverable under a legacy policy. They cannot be counted as protected merely because the scheduler has completed a fresh epoch elsewhere.

The benchmark's compromise time must be defined. A state snapshot taken just before fresh randomness is generated differs from persistent access that continues through generation. A scheduler cannot compensate for an exposure model in which the adversary learns every new contribution.

The proposed experiment records a trace of exposures, generation, transport progress, authentication, installation, and protected commitments. It then evaluates the declared cohort predicate on that trace.

This method makes a failed result informative. The cause may be insufficient traffic, a stage dependency, identity repair, or incomplete resource fencing. A single aggregate latency number would hide those distinctions.

The research objective is to reduce the time to a justified security boundary while preserving the assumptions that make the boundary meaningful.

<!-- PAGE 10 -->
## Exercise: compare schedules at equal bandwidth
Status: DERIVED

A synthetic stage needs 2,400 useful bytes. Both candidate schedules face independent erasure probability 0.1 and forty framing bytes per attempt. Candidate A sends 300 useful bytes per attempt; candidate B sends 600. The allowed wire rate is 1,200 bytes per second, and the simplified model ignores feedback and processing delay.

**Question.** Compare expected wire bytes and the resulting mean transfer times. What conclusion would be unjustified?

**Answer.** Candidate A needs eight successes and has expected wire cost approximately 3,022.22 bytes. Candidate B needs four successes and costs approximately 2,844.44 bytes. Dividing by the stipulated wire rate gives approximately 2.519 seconds for A and 2.370 seconds for B under this model.

The improvement comes from fewer fixed framing charges. It does not show that larger chunks are universally better. A real comparison may have size-dependent loss, latency constraints, maximum message sizes, decoding overhead, or different eligibility and feedback behavior.

It would also be unjustified to call these numbers time to full recovery. They describe one simplified transfer stage. Authentication, additional protocol stages, installation, and effect fencing remain outside the calculation.

A fair experiment should change one design choice while preserving the declared resource constraint. Holding both packet opportunities and wire rate fixed while doubling packet size would generally be inconsistent unless another part of the schedule changed.

The exercise illustrates the chapter's method: define the stage, count every included resource, state the omitted terms, and match the result to the security milestone it actually measures.

Chapter 21 turns to a slower scheduling question. Instead of distributing one establishment exchange, it asks how daily rotation decisions determine the time for which a disclosed credential remains useful under a specified disclosure model.



# Chapter 21: Daily rotation and renewal theory

<!-- PAGE 1 -->
## Measure the remaining useful lifetime
Status: MIXED

The daily randomizer proposal asks how long a disclosed credential remains useful. The answer depends on rotation scheduling, disclosure timing, and effective retirement at every protected resource.

Key-management guidance treats lifecycle and cryptoperiod decisions as part of a broader policy problem. [S31] This chapter does not prescribe a universal rotation interval. It derives comparisons under explicit synthetic models.

Let $L$ be the duration for which one credential remains usable, measured from its activation to effective retirement. A disclosure during that interval leaves a residual useful time $R$. The word effective includes the relevant resource fence; issuing a replacement while the old credential remains accepted does not end $L$.

There are several possible sampling experiments. One can disclose every credential at the start of its interval, sample a calendar time independently of the schedule, or study the first disclosure generated by an incident process. These experiments produce different distributions.

The main baseline uses consecutive, nonoverlapping intervals that partition time. Their positive lengths are independent and identically distributed, with finite first and second moments, and the process is viewed in stationarity. A disclosure samples continuous calendar time independently of the rotation process. Rotation decisions may occur only at daily checks, but the disclosure time is not restricted to those checks.

Renewal-reward theory provides the corresponding residual-life calculation. [S08] The result explains why an unpredictable schedule can have a longer average residual exposure than a periodic schedule with the same mean lifetime.

That conclusion belongs to this sampling model. It does not prove that periodic rotation is superior against every adaptive adversary or under every operational cost. Chapter 22 introduces decisions that react to observations and therefore require a different joint model.

<!-- PAGE 2 -->
## Derive the residual-life formula
Status: DERIVED

Within a credential interval of length $l$, the remaining lifetime decreases linearly from $l$ to zero. The area under that residual curve is a triangle with area $l^2/2$.

Across many renewal intervals, total residual-time area is approximately the sum of these triangle areas, while total elapsed time is the sum of interval lengths. Under the stated renewal assumptions, the long-run average is

$$
\mathbb E[R]=\frac{\mathbb E[L^2]}{2\mathbb E[L]}.
$$

This is the residual-life result used here from renewal theory. [S08] The numerator has units of time squared and the denominator time, leaving the correct unit for residual usefulness.

The formula reflects length-biased sampling. An independently selected calendar time is more likely to lie inside a long interval than a short one. Sampling one interval uniformly from a list and then taking half its length would instead produce $\mathbb E[L]/2$, which omits that bias.

For a deterministic interval $L=T$, the formula gives $T/2$. For random intervals with the same mean, use the identity

$$
\mathbb E[L^2]=\operatorname{Var}(L)+\mathbb E[L]^2.
$$

Substitution separates the mean contribution from a variance penalty. The next page interprets that penalty.

Finite second moment is required for a finite residual mean in this model. A schedule can have finite mean lifetime but such a heavy tail that the second moment, and therefore the stationary residual mean, is infinite.

The derivation is an average over independent calendar times. It should not be transferred to disclosures chosen at interval starts or to policies that rotate in response to the disclosure itself. Those mechanisms alter the sampling relationship that produced the triangle-area ratio.

<!-- PAGE 3 -->
## Variability has a measurable price
Status: DERIVED

The residual formula can be rewritten as

$$
\mathbb E[R]=\frac{\mu}{2}+\frac{\sigma^2}{2\mu},
$$

where $\mu=\mathbb E[L]$ and $\sigma^2=\operatorname{Var}(L)$. At a fixed positive mean, the second term is nonnegative. A deterministic schedule minimizes this particular residual mean among distributions with that mean and finite variance.

Consider a synthetic schedule that draws independently from six-day and ten-day intervals with equal probability. Its mean is eight days and its variance is four days squared. The residual mean is

$$
4+\frac{4}{16}=4.25\ \mathrm{days}.
$$

A fixed eight-day schedule gives four days. The difference comes from the chance of encountering a longer interval at an independent time.

This result does not assign a complete security score to the schedules. It says nothing by itself about operational interruption, adversary observation of timing, identity repair, or endpoint compromise. A longer residual may coexist with another benefit under a different objective.

The comparison also needs effective retirement. The formula applies directly when those retirement boundaries define consecutive nonoverlapping intervals. If newly activated and old credentials overlap, model activation, credential selection at disclosure, and retirement jointly; do not substitute overlapping acceptance durations into the renewal ratio. Issuance frequency alone does not measure remaining usefulness.

A useful experiment reports the mean, variance, and tail of effective lifetime together with residual exposure under the declared sampling rule. Reporting only the average rotation frequency hides the variance term.

The daily randomizer now has a clear baseline. A claimed advantage must come from a modeled feature beyond independent timing, such as useful evidence, and must be compared under matching costs and adversary assumptions.

<!-- PAGE 4 -->
## Analyze an independent daily high signal
Status: DERIVED

Suppose the randomizer runs once per day and independently signals high with probability $p$, where $0<p\le1$. A high signal causes immediate effective retirement. Let $G$ be the number of daily checks until the first high signal.

Then $G$ is geometric on the positive integers. With daily interval $\Delta$,

$$
\mathbb E[L]=\frac{\Delta}{p}.
$$

Its second moment gives

$$
\mathbb E[R]=\frac{\Delta(2-p)}{2p}.
$$

For $p=0.1$ and $\Delta=1$ day, mean lifetime is ten days and mean residual usefulness is 9.5 days under independent continuous-time disclosure. A fixed ten-day schedule gives five days.

The result is sometimes surprising because the high signal occurs fairly often. The geometric schedule also permits long runs without a high result. Those runs occupy more calendar time and are encountered disproportionately by independently timed disclosures.

For example, the probability of no high result in thirty daily runs is $0.9^{30}$, approximately 4.24 percent. This is a property of the selected randomizer model. It is not a probability that a real key has been stolen.

The distinction between a random high signal and evidence of compromise is fundamental. Under independence, the random draw carries no additional information about theft. It can choose a maintenance time, but it does not detect an event merely because its numerical value is large.

The proposed controller can still use randomness within a policy. It might randomize an allowed maintenance window or distribute load. Its justification should name that objective and preserve a maximum-age rule where the policy requires one.

The next page examines the effect of imposing a hard cap.

<!-- PAGE 5 -->
## Cap the lifetime and recompute the mean
Status: DERIVED

Let $L=\Delta\min(G,m)$, where $G$ is geometric and $m$ is the maximum number of daily intervals. The cap forces retirement by day $m$ even if no earlier high signal occurs.

Write $q=1-p$. The survival-sum identities give

$$
\mathbb E[L]=\Delta\sum_{k=1}^{m}q^{k-1}.
$$

The second moment is

$$
\mathbb E[L^2]=\Delta^2\sum_{k=1}^{m}(2k-1)q^{k-1}.
$$

The capped distribution places probability $pq^{k-1}$ at each $k<m$ and probability $q^{m-1}$ at $m$. The last mass includes both a high result at the last check and forced retirement after the preceding misses.

For $p=0.1$, $m=30$, and one-day intervals, the mean is approximately 9.576088 days. The second moment is approximately 156.510985 days squared. The corresponding stationary residual mean is approximately 8.171968 days.

Capping improves the tail, but it also changes the mean. Comparing this schedule with a fixed ten-day schedule is not a comparison at identical average lifetime. A matched comparison should use the capped mean and respect the same scheduling constraints.

The cap also concerns effective retirement. If mandatory rotation begins at day thirty but enforcement completes later, the actual useful lifetime can exceed thirty days. The policy needs a bound or model for that transition delay.

A hard ceiling is therefore a statement about the complete lifecycle. The randomizer determines when ordinary rotation is requested; the enforcement system determines when old authority stops working.

The arithmetic here isolates one scheduling decision. It cannot establish that the new credential is secret, that identity has been repaired, or that every resource has installed the retirement boundary.

<!-- PAGE 6 -->
## Match the baseline to the daily grid
Status: DERIVED

A fixed interval equal to 9.576088 days would have residual mean approximately 4.788044 days. That comparison allows fractional-day execution. If both policies may retire credentials only at daily checks, the matched baseline needs an integer-valued interval.

Use nine-day intervals with probability $1-a$ and ten-day intervals with probability $a$, where

$$
a=9.576088-9\approx0.576088.
$$

This mixture has the required mean and the smallest variance among integer-valued distributions with that mean. Intuitively, moving mass farther from the two neighboring integers increases squared distance while preserving the average.

Its variance is $a(1-a)$ days squared. Substituting into the residual formula gives approximately 4.800795 days. The capped geometric policy's 8.171968-day result remains substantially larger under this matched independent-time experiment.

The mixture need not be interpreted as the recommended production schedule. It is a mathematical comparator showing what the mean and daily-grid constraints alone permit. Additional requirements, such as a fixed calendar, coordination cost, or adversary model, can change the feasible set.

A performance claim should state those constraints before selecting its baseline. Comparing a complicated proposal only with a weak or mismatched baseline can produce an apparent gain unrelated to the proposed mechanism.

The exercise also illustrates the value of exact units. A daily policy cannot freely use a fractional day unless its execution mechanism permits it. Small modeling inconsistencies can matter when the claimed benefit is modest.

For this example, correcting the comparison does not change the qualitative conclusion. Random variation creates a residual-time penalty at the same mean under the stated sampling law. Evidence-driven intervention remains a separate question because its timing can depend on the incident process.

<!-- PAGE 7 -->
## Tail exposure and maximum age
Status: DERIVED

Mean residual usefulness does not describe the entire exposure distribution. Under the stationary independent-time model, the residual tail has the form

$$
\Pr(R>r)=\frac{\mathbb E[(L-r)_+]}{\mathbb E[L]},
$$

where $(x)_+=\max(x,0)$. The numerator is the expected portion of an interval lying more than $r$ time units before retirement.

For a fixed interval $T$, the tail decreases linearly to zero at $T$. For a distribution with an unbounded upper tail, arbitrarily long residual usefulness may remain possible even when the mean is finite.

A hard lifetime cap bounds the residual only if the retirement mechanism actually enforces that cap. An additional overlap or fencing delay changes the effective $L$. If the delay can be unbounded during a partition, a calendar request deadline does not provide a universal maximum useful lifetime.

Aster may choose different policies for different authority classes. A low-impact read grant and a powerful enrollment credential need not share the same lifetime objective. The model should identify the harm associated with each credential rather than assigning one randomizer threshold to every key.

Maximum age also differs from detection. A deadline can limit how long a credential remains accepted without revealing whether it was disclosed. A detector can trigger earlier action but may have false positives, false negatives, and delay.

The proposed evaluation reports both scheduled and incident-triggered transitions. It should preserve the distinction between a deadline reached, a signal observed, a replacement issued, and retirement enforced.

These measurements answer different operational questions. A reliable maximum-age mechanism can be valuable even with no predictive signal. A sophisticated forecast can still be ineffective if the system cannot enforce the chosen retirement.

<!-- PAGE 8 -->
## A periodic cost model answers another question
Status: DERIVED

Consider a different synthetic model. Each fresh credential is initially uncompromised. Disclosure events arrive as a Poisson process with rate $\lambda$, and the credential remains compromised after its first disclosure until periodic retirement at time $T$.

At age $t$, the probability of having been disclosed is $1-e^{-\lambda t}$. Averaging this probability over one period gives the compromised-time fraction

$$
1-\frac{1-e^{-\lambda T}}{\lambda T}.
$$

Let $c_r$ be loss per rotation and $\ell$ loss per unit compromised time. A long-run cost model is

$$
J(T)=\frac{c_r}{T}+\ell\left(1-\frac{1-e^{-\lambda T}}{\lambda T}\right).
$$

This objective counts compromised-state occupancy, not residual life at every disclosure. Multiple disclosures during one already-compromised period do not add separate occupancy intervals.

When $\lambda T$ is small, the compromised fraction is approximately $\lambda T/2$. The approximate minimizing period is

$$
T^*\approx\sqrt{\frac{2c_r}{\ell\lambda}}.
$$

The approximation needs its rare-disclosure regime. The exact objective should be used when that regime is not justified.

This model shows how operational cost can change the preferred interval. More frequent rotation reduces modeled exposure but incurs more rotation cost. The numerical optimum depends on quantities that would need estimation and sensitivity analysis in a real decision.

Aster should not infer $\lambda$ from unverified alarms as though they were confirmed disclosures. Detection quality, censoring, and changing conditions affect the data-generating process.

The calculation supplies a transparent comparator for Chapter 22's adaptive controller. It does not establish a universal optimum, and it does not describe persistent endpoint control that immediately exposes every replacement credential.

<!-- PAGE 9 -->
## Adaptive rotation changes the sampling law
Status: DERIVED

Suppose a hypothetical detector identifies every disclosure instantly and the system immediately makes the disclosed credential unusable. Residual usefulness at those detected disclosures is zero.

The intervals between rotations might still be random. Substituting their first and second moments into the independent-time renewal formula would generally give a positive number. There is no contradiction. Disclosure now determines the stopping boundary, so disclosure times are not independent samples of future residual lifetimes.

This counterexample explains why a known interrotation distribution is insufficient to analyze an adaptive policy. The joint relationship among incidents, observations, actions, and effective retirement must be specified.

A useful adaptive objective integrates the compromised-state indicator:

$$
J(\pi)=\mathbb E_\pi\left[\int_0^H w(t)I_{\mathrm{comp}}(t)\,dt+C_\pi\right].
$$

Here $\pi$ is the policy, $H$ the horizon, $w(t)$ a harm weight, and $C_\pi$ the accumulated intervention cost. The expectation is taken under the complete policy-dependent model.

The model can include delayed or imperfect detection, persistent compromise, false alarms, and transition failures. It can also distinguish a replacement request from effective retirement.

Selecting only detected incidents changes the estimand. A policy that detects easy cases quickly while missing difficult cases may look excellent when evaluated only on successful detections. The analysis should include the events and censoring rules relevant to the security objective.

Randomness can still play a role in an adaptive controller, but its benefit must be measured in that joint model. An independent daily draw is not evidence about hidden compromise.

The theoretical contribution is therefore a disciplined separation: renewal analysis for an independent schedule, occupancy analysis for an adaptive incident-response policy, and explicit assumptions wherever the two are compared.

<!-- PAGE 10 -->
## Exercise: identify the correct experiment
Status: DERIVED

Three synthetic schedules have mean lifetime eight days. Schedule A is fixed at eight days. Schedule B chooses six or ten days with equal probability. Schedule C rotates at each daily check with probability one eighth. Disclosures occur independently at continuous calendar times, and retirement is immediately effective.

**Question.** Compute the mean residual usefulness for each schedule. Then explain what changes if every disclosure itself triggers immediate retirement.

**Answer.** Schedule A gives four days. Schedule B has variance four days squared, so its mean residual is 4.25 days. Schedule C is geometric with $p=1/8$ and gives 7.5 days.

All three have the same mean lifetime, but their second moments differ. The independent calendar-time experiment encounters long intervals more often, producing the variability penalty.

If disclosure triggers immediate retirement, residual usefulness at those detected disclosures is zero in the stipulated perfect-response model. The previous calculation no longer describes those disclosure times because the policy makes them stopping boundaries.

The second model also assumes perfect detection and instantaneous effective retirement. Relaxing either assumption creates additional exposure that must be modeled. Calling an ordinary random high result a detector would not supply those assumptions.

A complete comparison would include rotation cost, installation delay, resource fencing, and any effect on application availability. It would also specify whether disclosure means a traffic key, a root state, or an authentication credential. Those exposures can require different interventions.

The exercise captures the main methodological rule of this chapter: name the sampling experiment before reporting an exposure statistic. A correct formula applied to the wrong population can support an incorrect security conclusion.

Chapter 22 builds a controller around explicit hidden states and observations. It treats a high signal as evidence with a defined likelihood, then asks which authorized action minimizes a declared loss.



# Chapter 22: Decision control under uncertain compromise

<!-- PAGE 1 -->
## Define the hidden state
Status: PROPOSED

A controller acts on incomplete evidence. Its usefulness depends on observation meanings, possible hidden states, and intervention consequences. A high score without those definitions is not yet a decision model.

The proposed NAZA controller distinguishes healthy operation, traffic-key disclosure, root-state disclosure, authentication-credential theft, and persistent endpoint compromise. These categories are simplified model states; real situations can combine them. Key management already encompasses multiple key types and lifecycle responsibilities. [S31] The proposed controller makes those distinctions explicit in its action model.

Available actions may include waiting, ordinary rotation, authenticated re-establishment, credential repair through an independent authority, or endpoint recovery. Every action must already be permitted by policy. A forecast selects among authorized actions; it cannot grant itself a new capability.

Aster's controller might observe a failed integrity check, an authenticated recovery report, a missing witness response, or a scheduled maintenance deadline. These observations have different meanings. A missing response can indicate delay rather than compromise. An authentic report can still be mistaken about physical state.

The controller therefore maintains a belief distribution rather than treating every observation as a direct state label. It updates that belief through a declared observation model and evaluates expected consequences under each action.

Synthetic examples make the logic inspectable. Their assumed values identify the evidence and transition knowledge an operational claim would require. The central research target is reduced decision loss under fixed security and authority constraints. It is not proof that the controller can detect every compromise or predict a future event with certainty.

<!-- PAGE 2 -->
## Update a belief with an explicit likelihood
Status: DERIVED

Consider a binary toy state: a relevant credential is exposed, or it is not. Let the prior exposure probability be $q$. A high signal has sensitivity $s$ and false-positive probability $f$ under the stipulated model.

Bayes' rule gives

$$
q'=\frac{s q}{s q+f(1-q)}.
$$

The denominator is the model's probability of seeing the high signal. The posterior is meaningful only when the prior and likelihoods describe the same population, event, and time horizon.

Take $q=0.01$, $s=0.9$, and $f=0.05$. The numerator is 0.009 and the denominator 0.0585. The posterior is approximately 0.153846, or 15.38 percent.

A high signal increases the modeled probability substantially, but it does not establish certainty. Most high signals in this selected population still correspond to the unexposed state. Different prevalence or likelihood assumptions produce a different posterior.

The observation process also matters. If signals arrive only after a particular suspicious event, the prior for that selected population may differ from the overall prior. Reusing a population-wide number without accounting for selection can distort the update.

For multiple hidden states, replace the two likelihoods with one likelihood for each state and normalize their products with the prior beliefs. Persistent compromise and isolated credential exposure may produce similar observations but require different interventions.

The proposed evidence record identifies the event definition, prior, likelihood version, observation time, and provenance. A numeric posterior without those dependencies is difficult to review or reproduce.

The calculation here is exact within its toy model. It supplies an example of disciplined inference, not an empirical estimate of Aster's condition.

<!-- PAGE 3 -->
## Derive a one-step intervention threshold
Status: DERIVED

Suppose waiting incurs expected loss $Lq$ when the relevant exposure state has probability $q$. A rotation costs $c$ and, in this deliberately simple model, eliminates the future loss associated with that state completely.

The two expected costs are

$$
J_{\mathrm{wait}}=Lq,\qquad J_{\mathrm{rotate}}=c.
$$

Rotation is preferred when $q>c/L$. With $L=100$ abstract loss units and $c=2$, the threshold is 0.02.

Using the previous page's prior of 0.01, waiting has expected cost one and rotation cost two. After the high signal, the posterior is approximately 0.153846, making the waiting cost approximately 15.38. Under the stated perfect-intervention assumption, rotation is then preferred.

The result depends on the intervention model. If rotation leaves residual harm, takes time, or can fail to fence old authority, its expected cost includes those terms. If the state is persistent endpoint control, ordinary rotation may provide little benefit.

The loss unit also needs interpretation. It can represent a normalized decision objective, but it should not silently combine operational downtime, confidentiality harm, and irreversible effects without declared weights.

A threshold is therefore a consequence of a cost and transition model. It is not an intrinsic property of a probability score. Two services with different consequences can rationally choose different actions from the same posterior.

The proposed controller reports the comparison that led to its choice: estimated state, assumed intervention effect, immediate cost, residual loss, and current authorization. This makes disagreement inspectable. A reviewer can challenge a premise rather than arguing about whether the score simply looks high.

Chapter 29's hypothetical oracle can change the information available to this comparison, but it does not remove the need to define costs and intervention effects.

<!-- PAGE 4 -->
## Account for persistent compromise
Status: DERIVED

Use three synthetic states: healthy, isolated exposed credential, and persistent endpoint compromise. Suppose the belief assigns probabilities 0.7, 0.2, and 0.1 respectively. Future harm is one hundred loss units in either compromised state if no effective action occurs.

Waiting has expected loss thirty. Assume ordinary rotation costs two, repairs the isolated exposure, and leaves persistent compromise unchanged. Its expected cost is twelve.

Now assume endpoint recovery costs nine and eliminates both modeled compromised states before the protected horizon, with no other cost. Its expected cost is nine, so it is preferred in this particular model.

The comparison is

$$
J_{\mathrm{wait}}=30,\quad J_{\mathrm{rotate}}=12,\quad J_{\mathrm{recover}}=9.
$$

If endpoint recovery instead costs twenty, rotation becomes the lower-cost action at twelve. Neither conclusion is a universal recommendation. Both are consequences of the selected probabilities, transition assumptions, and loss horizon.

The example exposes why a single theft-risk number can be insufficient. Two belief distributions can assign the same total probability to compromise while placing different weight on states that ordinary rotation cannot repair.

Aster's model should therefore retain distinctions that change the available intervention. Authentication-credential theft may require independent identity repair, while a traffic-key disclosure may have a narrower scope. Combining them too early can make the action model misleading.

Interventions can also introduce temporary outage or incomplete recovery. Those effects belong in the transition and cost model. A successful request to recover an endpoint is not identical to a completed trusted recovery.

The proposed research question is whether a richer but calibrated state model improves decisions enough to justify its complexity. A more detailed model with unreliable probabilities can perform worse than a simpler conservative policy.

<!-- PAGE 5 -->
## Plan over a horizon
Status: PROPOSED

A one-step rule ignores how today's action changes tomorrow's evidence and options. A controller may delay a low-cost action to gather information, or act early to avoid a state in which later recovery becomes more expensive. Such choices require a temporal model.

Let $b$ be the current belief over hidden states. For a finite horizon, a Bellman-style recursion is

$$
V_t(b)=\min_{a\in\mathcal A(b)}
\left[c(b,a)+\mathbb E[V_{t+1}(b')\mid b,a]\right].
$$

The set $\mathcal A(b)$ contains actions allowed by policy and operational constraints. The expectation includes state transitions and future observations. A terminal value, such as $V_H(b)=0$ when all relevant costs have already been included, completes the definition.

The next belief $b'$ depends on the action. A rotation may change both the hidden state and which future observations are available. Treating the observation distribution as unchanged after every intervention can make the recursion inconsistent.

The state must also contain information needed for future costs: remaining budgets, pending reservations, credential age, outstanding recovery stages, and perhaps the current witness position. Omitting a variable that changes future outcomes breaks the assumed Markov description.

Exact optimization can be difficult for a large belief space. An approximate policy may be useful, but its approximation error and constraint handling become part of the evaluation. A lower reported score does not establish that it found the optimal policy.

For NAZA, the most tractable starting point is a small, explicit model whose decisions can be inspected by hand. More complex models can then be compared against it under matched costs and information.

The purpose of the recursion is to make tradeoffs explicit. It does not turn uncertain observations into reliable knowledge or bypass the authorization system developed in earlier chapters.

<!-- PAGE 6 -->
## Keep security constraints outside the score
Status: PROPOSED

Some requirements should not be traded away by a favorable expected-loss estimate. A controller cannot spend an unallocated authority budget, accept an unrecognized identity, or claim secret entropy that its source model does not provide merely because a forecast predicts a useful outcome.

The proposed architecture separates feasibility from optimization. First determine the admissible action set under current policy, trusted state, resource constraints, and required proof conditions. Then choose among those actions using the decision objective.

A high signal might request an already authorized rotation. It cannot create permission to enroll an unrelated node. A low signal might support waiting, but it cannot extend a credential beyond a hard policy deadline unless the policy explicitly permits that extension.

Unknown evidence also needs its own representation. A missing sensor value is not automatically zero risk. A failed witness query is not automatically proof that the current generation remains valid. The controller can enter a defined restricted mode, retain its previous belief under an explicit model, or choose another allowed action.

The same separation applies to LLM-generated recommendations. The model may propose a plan and explain its assumptions. A trusted checker decides whether the plan's effects, costs, and lifecycle transitions fit the accepted contract.

Aster can make this boundary visible in its interface. One area displays the forecast and uncertainty; another displays the available authorized actions and their constraints. The user can see that a change in predicted risk does not silently change the scope of authority.

The research target is robust constraint preservation under arbitrary signal values. Even a malicious or nonsensical forecast should leave the authorization and entropy invariants intact. Decision quality may degrade, but the signal must not become an unbounded control channel.

<!-- PAGE 7 -->
## Correlated alarms are not independent evidence
Status: DERIVED

Suppose two dashboards display the same underlying alarm. Treating their reports as independent observations can exaggerate the evidence. The duplication changes presentation, not the information available about the hidden state.

Use the binary example with prior exposure probability 0.01, sensitivity 0.9, and false-positive probability 0.05. The likelihood ratio for one high signal is eighteen. Prior odds are one to ninety-nine, so posterior odds become eighteen to ninety-nine, giving probability approximately 0.153846.

If a controller incorrectly multiplies the same likelihood ratio twice, it obtains odds 324 to ninety-nine and probability approximately 0.765957. That value would be appropriate only under the relevant conditional independence model, not for an exact duplicate of one alarm.

The correct joint likelihood for two identical copies is the likelihood of the original event. The second copy supplies no new evidence once the first is known.

This problem resembles the entropy-accounting issue of Chapter 10. Multiple interfaces can expose one underlying source. Counting interfaces does not establish independent uncertainty or independent evidence.

Aster's evidence model should retain source lineage. It can identify a sensor event, the transformations applied to it, and the reports derived from it. A provenance record helps the inference system avoid treating a summary and its source as separate observations.

Correlation can be partial rather than exact. Two sensors may share a power supply, clock, environmental disturbance, or common inference model. Their joint likelihood then needs an appropriate dependence model.

The proposed robustness evaluation deliberately duplicates, delays, and correlates signals. A controller that becomes arbitrarily confident from repeated copies of one event fails the intended evidence semantics even if its arithmetic is internally consistent.

<!-- PAGE 8 -->
## Distinguish random maintenance from evidence
Status: DERIVED

An independent daily random draw can determine when an allowed maintenance action occurs. Under its independence assumption, it supplies no additional information about whether a credential was exposed.

If $U$ is conditionally independent of exposure event $Y$ given observations $D$, then

$$
I(Y;U\mid D)=0.
$$

The equation states that learning the draw does not reduce uncertainty about the event beyond the information already in $D$. A large numerical value of $U$ is not a calibrated high-risk observation.

Randomization can still serve an operational purpose. It can spread maintenance across a fleet or choose among equally acceptable times. A different model might analyze its effect against an adversary whose behavior depends on predictable timing. That benefit requires the corresponding adversary and cost model.

The proposed controller can combine a scheduled deadline, an independent random maintenance trigger, and evidence-driven intervention. It should record which reason caused a transition. Without that distinction, later analysis may mistakenly treat all rotations as responses to detected incidents.

Aster's decision receipt could name the trigger type, policy version, state estimate, selected action, and effective retirement result. The receipt supports reproducibility and accountability. It does not prove that the estimate was correct.

The hypothetical oracle of Chapter 29 belongs to a separate branch of the model. Its extra information is explicitly stipulated. It must not be conflated with randomness generated by an ordinary simulator or with a forecast trained on observations.

This separation makes the proposal stronger as research. Random scheduling, statistical inference, and impossible-oracle assumptions can be evaluated independently, so an apparent gain can be attributed to the mechanism that actually produced it.

<!-- PAGE 9 -->
## Compare matched policies
Status: PROPOSED

A policy comparison should hold constant the conditions that define the problem. Initial state distributions, observation access, permitted actions, cost units, delivery assumptions, and evaluation horizon all affect the result.

The proposed experiment includes a periodic baseline, a capped random schedule, an observation-driven controller, and a controller receiving shuffled or deliberately corrupted signals. A separately labeled oracle branch can measure the conditional value of stipulated information.

For synthetic experiments, a structural model can generate hidden states, observations, and action-dependent transitions. Matching exogenous random draws across policies can reduce comparison noise when the model supports that coupling. The coupling itself should be declared rather than assumed to identify real-world counterfactuals.

Useful outcomes include compromised-state occupancy, time to effective retirement, recovery cost, service interruption, and rejected unauthorized actions. Detection accuracy alone does not determine decision quality. A false positive can be inexpensive for one action and highly disruptive for another.

Aster's evaluation should retain failures and unresolved cases. Measuring only completed rotations excludes the executions where installation or fencing stalled. Measuring only detected disclosures can hide missed incidents.

Model uncertainty deserves a separate sensitivity analysis. Vary prevalence, persistence, signal delay, correlation, and intervention effectiveness. A policy that performs well only at one precisely assumed parameter point may be fragile.

The proposed claim should name its comparator and regime. For example, a controller may reduce expected loss under a particular observation model at the same intervention budget. That is more informative than saying it is more secure in general.

A falsifier is a matched evaluation in which the claimed improvement disappears or a supposedly preserved hard constraint fails. Finite favorable simulations support a bounded empirical statement; they do not establish a universal optimality or security theorem.

<!-- PAGE 10 -->
## Exercise: include residual intervention risk
Status: DERIVED

Return to the binary model with prior exposure probability 0.01. A high signal has sensitivity 0.9 and false-positive probability 0.05, giving posterior approximately 0.153846. Waiting causes one hundred loss units if exposure is present. Rotation costs two units and leaves ten percent of that conditional future harm in this toy model.

**Question.** Derive the action threshold and compare decisions before and after the signal. Does the calculation authorize rotation on a resource outside the grant?

**Answer.** Expected waiting cost is $100q$. Expected rotation cost is $2+10q$. Rotation is preferred when $90q>2$, so the threshold is approximately 0.022222.

At the prior, waiting costs one while rotation costs 2.1, so waiting is preferred. At the posterior, waiting costs approximately 15.385 and rotation approximately 3.538, so rotation is preferred under the selected model.

The result does not expand the action's resource scope. If the grant does not permit rotation for a particular resource, that action is outside the feasible set regardless of its predicted benefit.

The residual-harm assumption must also be justified before operational use. It may represent fencing delay, incomplete repair, or another modeled failure, but those mechanisms should not be combined casually. Persistent endpoint compromise can require a different state and intervention altogether.

A missing signal does not automatically reset the belief to zero. The observation model determines how absence of evidence affects the posterior, if at all.

The exercise shows the controller's intended role: make a transparent choice within fixed authority using explicit assumptions about evidence, costs, and consequences. Chapters 23 and 24 examine how distributed custody and witnessed state can supply parts of the authority and lifecycle structure that such choices require.



# Chapter 23: Threshold custody and proactive refresh

<!-- PAGE 1 -->
## Separate three distributed functions
Status: MIXED

Distributed custody reduces dependence on one secret copy. Requiring several authorities to approve actions is a separate function with different guarantees.

Secret sharing concerns how much information a collection of shares reveals and how many shares reconstruct a secret. Approval quorums concern which combinations of authorities can authorize a decision. Consensus concerns how participants maintain an ordered, consistent state despite faults and changing communication conditions.

Shamir's sharing scheme gives a classical threshold construction in which fewer than the reconstruction threshold reveal no information about the shared secret under its randomness assumptions. [S11] Proactive sharing adds protocols that refresh shares while preserving the secret under specified mobile-adversary and recovery models. [S12, S38]

NAZA proposes to connect custody, approval, replacement, and resource enforcement while preserving each component's guarantee boundaries.

Aster might distribute custody of a recovery secret among five administrative domains. It might separately require a quorum to approve enrollment of a replacement node. Reconstructing the secret and approving the replacement are different actions with different exposure consequences.

The number of machines is not enough to establish independence. Shared administration, recovery accounts, backups, or deployment credentials can connect nominally separate participants through one failure path.

This chapter examines sharing, refresh assumptions, and approval quorums. Operational proposals depend on the selected protocols and separation of control paths.

Each threshold identifies tolerated failures, their time window, and the endpoint that eventually receives enough information to act.

<!-- PAGE 2 -->
## Share a secret with a polynomial
Status: ESTABLISHED

Work over a finite field with distinct nonzero participant identifiers. For threshold $k$, choose mutually independent uniform coefficients, independent of the secret $S$, and define

$$
f(x)=S+\sum_{j=1}^{k-1}a_jx^j.
$$

The secret is the constant term $S=f(0)$. Participant $i$ receives the evaluation $f(x_i)$ at its distinct nonzero identifier. Any $k$ evaluations determine the degree-at-most-$(k-1)$ polynomial and therefore its constant term. This is the polynomial structure of Shamir sharing. [S11]

The field matters. Ordinary arithmetic with unbounded real numbers does not have the same finite uniformity argument. The identifiers must also be distinct and nonzero; giving a participant the evaluation at zero would directly reveal the secret.

The coefficient randomness is part of the security premise. Correlated or exposed coefficients can change what a set of shares reveals. Calling the coefficients random without specifying their distribution is insufficient.

A long secret can be represented through an appropriate field encoding or multiple elements, with a defined construction. The toy example on the next page uses a small field only to make the arithmetic inspectable. It is not a cryptographic parameter recommendation.

Sharing also does not authenticate a share. A participant can supply an incorrect value, and ordinary reconstruction may return an incorrect result unless the surrounding protocol detects or tolerates that behavior. Verifiable sharing and fault-tolerant reconstruction require additional mechanisms and assumptions.

The basic scheme therefore establishes a precise information and reconstruction property. Secure delivery, participant identity, correct contribution, storage, refresh, and release authorization remain separate responsibilities.

This separation is useful for NAZA: the sharing theorem can be imported only where its premises hold, while the surrounding custody lifecycle states its own obligations explicitly.

<!-- PAGE 3 -->
## Reconstruct a small example
Status: DERIVED

Use arithmetic modulo seventeen and a threshold of three. Let the secret be five and choose coefficients three and seven:

$$
f(x)=5+3x+7x^2\pmod {17}.
$$

At identifiers one, two, and three, the shares are fifteen, five, and nine respectively. For example, at two the ordinary sum is $5+6+28=39$, which equals five modulo seventeen.

For these three identifiers, interpolation at zero uses coefficients three, minus three, and one. The reconstructed constant is

$$
3(15)-3(5)+9=39=5\pmod {17}.
$$

The arithmetic recovers the chosen secret. It illustrates reconstruction, not privacy by itself. Privacy requires considering the distribution of shares as the random coefficients vary.

Now suppose the second participant supplies six instead of five. The same interpolation expression produces two modulo seventeen rather than five. A sharing formula alone does not identify which supplied value was wrong or whether the result should be trusted.

A custody protocol therefore needs a defined treatment of incorrect, missing, or inconsistent contributions. It might use a verifiable scheme or a fault-tolerant reconstruction procedure under an appropriate threshold model. The surrounding proof must match that choice.

Aster should also identify where reconstruction occurs. The recipient that obtains enough shares can learn the complete secret. Distributing storage does not remove that endpoint from the trust boundary.

After reconstruction, the protocol may require the recipient to use the secret only for a specific operation, erase transient state, or avoid retaining a reusable copy. Those are additional lifecycle conditions, not conclusions of the interpolation equation.

The example is deliberately small. Its value is that every number can be checked by hand, exposing the boundary between a correct algebraic calculation and the broader security claim.

<!-- PAGE 4 -->
## Explain the privacy premise
Status: DERIVED

In the threshold-three example, an observer holding two valid shares has two linear equations in the two random coefficients and the secret. For any candidate secret, the distinct nonzero evaluation points allow a corresponding coefficient pair.

Because the coefficients are chosen uniformly and independently, every candidate secret induces the same distribution on those two shares. The shares therefore supply no information about the secret beyond the observer's prior knowledge under the scheme's premises.

This does not mean the observer becomes ignorant of information it already had. If the secret was disclosed elsewhere, receiving fewer than three shares does not erase that disclosure. The privacy claim concerns additional information supplied by the shares.

The argument also depends on hidden coefficient randomness. If the observer knows one coefficient, the remaining equations can impose a different constraint on the secret. If several sharing instances reuse related coefficients, a joint analysis is needed.

Aster's custody model should therefore describe the entropy source for each sharing instance, the information available through channels and backups, and the relation between successive instances. A per-file count of stored shares can miss correlated exposure.

The reconstruction threshold is a property of one specified sharing distribution. It is not automatically a bound on every kind of system failure. An authority that controls the reconstruction endpoint or the enrollment process may bypass the intended custody separation.

The proposed threat model records these paths separately. It can state that fewer than $k$ shares of the modeled instance reveal no additional secret information while still recognizing that other interfaces may expose the secret.

This careful scope makes threshold custody useful. It identifies a real reduction in dependence on individual stored shares without claiming that the entire system inherits information-theoretic confidentiality.

<!-- PAGE 5 -->
## Refresh shares without changing the secret
Status: MIXED

A refresh can add a polynomial whose constant term is zero:

$$
f_{\mathrm{new}}(x)=f_{\mathrm{old}}(x)+r(x),\qquad r(0)=0.
$$

The secret remains $f_{\mathrm{new}}(0)=S$. If the refresh randomness and protocol satisfy appropriate conditions, the resulting shares can form a fresh sharing of the same secret. Proactive-sharing research provides protocols and proofs under explicit corruption, communication, and recovery assumptions. [S12, S38]

The displayed identity alone is not a security proof. The adversary's knowledge of the refresh polynomial matters. A degree-at-most-$(k-1)$ polynomial with known zero constant has only $k-1$ unknown coefficients. Its values at $k-1$ suitable distinct nonzero points determine it.

Consequently, the statement one honest participant contributed randomness is insufficient without a model of who sees that contribution and its evaluations. A refresh transcript can reveal more than a casual share count suggests.

The protocol also needs agreement about the new sharing state. Participants may receive inconsistent contributions, fail during refresh, or retain old state. Verification and recovery rules determine which state can safely be used.

Aster's refresh record should identify the instance, participating roster, protocol version, and completion condition. A local timestamp saying refreshed does not establish that all relevant old shares and auxiliary state have been handled.

Refreshing the same secret cannot repair disclosure of the secret itself. If the adversary already knows $S$, changing the polynomial leaves that knowledge intact. Recovery from full-secret exposure requires replacement with a qualifying unknown secret and an authenticated transition.

The research role of proactive refresh is therefore specific: limit accumulation of useful share exposure across time under the selected theorem. It is not a general mechanism for making previously learned information disappear.

<!-- PAGE 6 -->
## Define overlapping exposure windows
Status: PROPOSED

A mobile adversary may compromise different participants at different times. The relevant budget concerns the information accumulated while shares and refresh state remain jointly useful, not merely the number of machines compromised at one instant.

Let $W_e$ cover the exposure window associated with share epoch $e$, including the refresh that creates it, its use, the next transition, and required erasure. A conservative proposed condition is

$$
\left|\bigcup_{t\in W_e}C_{\mathrm{share}}(t)\right|<k.
$$

The set includes participants whose relevant state the adversary obtains anywhere in the window. This is a modeling condition to match to a chosen protocol theorem, not a replacement for that theorem.

Overlapping windows matter because old shares can coexist with new contributions and recovery data. A stalled refresh can extend the period in which related state remains available. Declaring a new epoch locally does not end the exposure window everywhere.

Erasure assumptions must include retained channel keys, backups, diagnostic state, and recovery material relevant to the selected proof. A protocol may protect against some retained values and require deletion of others. The model should identify them rather than assuming that a share file is the only sensitive object.

Aster's operational schedule can include a maximum planned refresh interval, but actual completion and erasure determine the relevant state overlap. Communication failures therefore affect more than availability.

The proposed evaluation generates exposure schedules within the allowed window model and asks whether the security conclusion still holds. Schedules outside the theorem's budget demonstrate the boundary of the claim rather than automatically refuting it.

The research challenge is to reduce conservative assumptions without concealing accumulated knowledge. A precise window model is more useful than an appealing promise that shares change often enough.

<!-- PAGE 7 -->
## Approval quorums have another threshold
Status: DERIVED

Let $n$ authorities approve a decision, with at most $b$ relevant corrupt signing identities during the period when competing certificates remain usable. A certificate requires $q$ signatures.

Two sets of $q$ signers intersect in at least $2q-n$ identities. To force an honest signer into that intersection, require

$$
2q>n+b.
$$

If honest signers never support conflicting decisions under the relevant state, this intersection can contribute to a uniqueness argument. Durable non-equivocation and a complete decision protocol remain necessary.

Availability despite $b$ withholding authorities requires

$$
q\le n-b.
$$

Together, these inequalities require $n>3b$ for this construction. They are not general lower bounds for Shamir privacy.

The signing-corruption budget differs from the sharing budget. An adversary may retain a stolen signing credential after leaving the corresponding machine. If that credential can still produce a usable certificate, it remains relevant to the intersection argument.

Aster should therefore define a validity interval for each roster and credential generation. The budget must account for all credentials that can support competing accepted decisions within that interval, including historical exposure.

Ordinary per-authority signatures can represent a multi-party approval certificate. That is different from a threshold-signature scheme that jointly produces one signature under a shared signing key. A proposed design should not claim the latter merely because it checks several signatures.

The quorum arithmetic establishes only one ingredient. Chapter 24 explains why locks, ordering, safe transitions, and reconfiguration are needed to make the ingredient part of a coherent witness service.

The main lesson is to name each threshold by function: reconstruction, privacy, approval, and progress can have different parameters and different assumptions.

<!-- PAGE 8 -->
## Administrative diversity must be demonstrated
Status: PROPOSED

Five custody nodes can still share one decisive control path. A common recovery account, deployment credential, backup store, or administrative authority may expose enough participants to defeat the intended threshold.

The proposed dependency model therefore records control domains as well as machines. It asks which combinations of privileges can read shares, replace software, enroll new signers, restore old state, or approve release.

For Aster, placing three shares on three instances managed by one unrestricted account does not establish three independent administrative failures. The account may be able to obtain all three. The actual dependency determines the threshold's operational meaning.

Diversity can involve administration, recovery, implementation, location, or hardware. These dimensions are not interchangeable. Two implementations may share one enrollment authority; two administrators may rely on one backup service. Independence is a hypothesis to investigate, not a property inferred from different names.

The reconstruction endpoint is another shared dependency. Once it receives enough shares, it may hold the complete secret. A custody theorem should state whether that endpoint is trusted, how long it retains the value, and which protected operations it may perform.

A release decision also needs purpose and recipient binding. A valid quorum authorizing one operation should not become a reusable bearer permission for unrelated releases.

The proposed research output is a graph of control dependencies and minimal failure sets. It can reveal a single path that defeats a nominal threshold. Assigning numerical failure probabilities requires additional evidence about dependence and exposure.

A falsifier of an independence claim is a documented allowed control path that can obtain the required shares or approvals alone. Finding no such path in a limited review is useful evidence, but it is not a mathematical proof of organizational independence.

<!-- PAGE 9 -->
## Preserve the theorem when adding quantum resistance
Status: PROPOSED

A sharing protocol includes more than the polynomial that stores the secret. It can use authenticated channels, commitments, signatures, consistency checks, and recovery messages. Each component contributes assumptions to the complete theorem.

The information-theoretic privacy of a specified classical sharing distribution does not automatically make every surrounding mechanism post-quantum secure. A commitment or authentication construction based on an assumption affected by quantum computation needs its own treatment. Shor's algorithm establishes the relevance of quantum algorithms to factoring and discrete logarithms. [S35]

Replacing one signature algorithm is therefore not a complete protocol transformation. The substituted primitive must fit the required interfaces and security definitions, and the composed proof must account for its use.

A practical research simplification is to distinguish custody from approval. The design may use a selected sharing protocol for custody and a bundle of independently enrolled conventional post-quantum signatures for approval. ML-DSA supplies a standardized signature primitive, but the approval policy and composition remain separate. [S22]

This does not claim an invented threshold version of ML-DSA. Joint signing, share refresh for signing keys, and robust distributed generation are additional protocol problems.

Aster's suite manifest should identify each component, its parameter profile, and the theorem or assumption relied upon. A broad label such as quantum secure is too coarse to expose a classical commitment hidden inside the protocol.

The proposed proof agenda checks the entire dependency path. It includes the adversary's access to classical and quantum information, the corruption schedule, and the treatment of old credentials.

The objective is a model-matched composition. Mathematical diversity can reduce dependence on one assumption, but shared endpoint and administrative failures remain in the system threat model.

<!-- PAGE 10 -->
## Exercise: sharing is not decision uniqueness
Status: DERIVED

Aster uses a three-of-five sharing scheme. Its basic privacy claim tolerates exposure of fewer than three shares from one properly generated instance. A separate approval service has five signers and aims to tolerate two corrupt signing identities while remaining available if those two withhold signatures.

**Question.** Can the approval service obtain both uniqueness through honest quorum intersection and availability using one fixed quorum size? Does refreshing the shares repair disclosure of the complete secret?

**Answer.** Honest intersection requires $2q>5+2$, so $q$ must be at least four. Availability with two withholding signers requires $q\le3$. No quorum size satisfies both conditions in this construction.

This does not contradict three-of-five secret sharing. The sharing theorem concerns information in shares and reconstruction. The approval calculation concerns conflicting decisions and progress under a different fault model.

Refreshing shares while preserving the same secret does not repair disclosure of the complete secret. The adversary retains the value it already learned. A replacement secret requires new qualifying private material and an authenticated transition to the new custody state.

Now add an administrator capable of reading three shares. The scheme's algebra can remain correct while the operational independence claim fails. The administrator supplies a single control path to the reconstruction threshold.

The exercise identifies three separate proof obligations: sharing privacy under its randomness and exposure assumptions, approval safety under its credential-validity model, and actual separation of control domains.

A coherent NAZA design should state all three rather than describing the system with one threshold fraction. It should also identify the resource that eventually uses the secret and the fence that retires old authority.

Chapter 24 completes the lifecycle picture by examining witnessed histories, current authorization, and enforcement of retirement across changing rosters and restored nodes.



# Chapter 24: Witnesses, consensus, and retirement

<!-- PAGE 1 -->
## Authentic, consistent, and current
Status: PROPOSED

An authentic checkpoint need not be current. Authentic checkpoints can describe incompatible histories unless the protocol prevents equivocation. A consistent history can still be an old prefix. Witnessed key lifecycles must preserve these distinctions.

Authenticity concerns who made a statement and whether its protected contents were altered. Consistency concerns the relationship among statements or histories. Freshness concerns whether the state used for a present decision satisfies the required current-state condition.

The proposed NAZA witness service records authority transitions, credential generations, and retirement boundaries. Its purpose is to make these transitions attributable and ordered under a declared fault model. It does not infer endpoint health merely from receiving a signed report.

Aster can use a witness position to identify the decision that activated a new generation. A resource still needs to install and enforce that decision. The witness record and the resource effect are related milestones, not the same event.

This chapter connects state passports, log proofs, consensus, and current authorization to the effect boundary.

The challenge is especially visible after recovery from a snapshot. The restored node may possess authentic old credentials and a valid old checkpoint. It must establish which later transitions constrain its ability to act before resuming protected effects.

The intended theorem is conditional: a declared cohort of committed effects respects the authorized state and retirement rules, assuming the witness protocol, corruption bounds, durable state, and resource enforcement all satisfy their premises.

The service must also state its behavior during communication failures. Preserving a strict current-state requirement can mean refusing to commit an effect until sufficient information becomes available.

<!-- PAGE 2 -->
## Give each coordinate its own meaning
Status: PROPOSED

A single number named epoch can conceal several kinds of progress. The authentication credential may change while a session key remains the same. A witness log may advance while a resource has not installed a new policy. A roster may change without replacing every active secret.

A proposed state passport carries separate coordinates:

$$
v=(g,s,d,e,r,j).
$$

Here $g$ is credential generation, $s$ session, $d$ direction, $e$ secret epoch, $r$ authority-roster version, and $j$ witness position. Namespace, policy version, schema, predecessor commitment, and relevant public-key commitments complete the context.

The passport is an authenticated statement about this context. Its fields must have locally accepted meanings and canonical encoding. A signature on an unfamiliar schema does not supply an interpretation.

Secret epochs are scoped by session and direction. Epoch four on one connection is not automatically comparable with epoch four on another. Witness positions order decisions within the specified witness namespace; they are not direct measures of key age or entropy.

The passport should expose only information needed for its function. It must not publish a secret or a bearer capability as an audit convenience. A digest of a low-entropy secret can also reveal information through comparison against candidate values.

Aster's passport can bind the proposed replacement node to the authorized credential generation and the policy it must enforce. The record may include an installation assertion, but the assertion's provenance remains distinct from proof of actual enforcement.

This coordinate system supports precise questions. A reviewer can ask whether the identity is current, whether the session uses qualifying fresh lineage, whether the roster was valid, and whether the effect respects the recorded retirement boundary. None of those answers follows solely from incrementing one generic counter.

<!-- PAGE 3 -->
## A log proof has a limited conclusion
Status: MIXED

An append-only log can provide evidence that one recorded history extends another. A hash chain or Merkle structure binds entries under the chosen hash assumptions. Certificate Transparency distinguishes inclusion proofs from consistency proofs in an established log setting. [S14]

Inclusion establishes that a particular entry belongs to a committed structure. Consistency establishes an appropriate prefix relation between committed structures. Neither statement, by itself, establishes that the supplied structure is the newest available one.

Aster might receive an authentic checkpoint at position fifty while the witness service has already committed retirement at position fifty-one. The checkpoint can be completely valid as a statement about the earlier history. Using it to authorize current work requires an additional freshness rule.

A hash chain also does not prevent an issuer from signing two different successors unless the protocol or trust assumptions prevent that behavior. Both branches can contain internally valid hashes. Detecting conflicting histories can be useful, but detection after an effect is different from preventing the effect.

The proposed witness design should therefore state whether it offers accountable logging, a consistent decision order, current authorization, or some combination. Each function has a separate verification procedure and failure model.

An audit reader may accept an old checkpoint for historical analysis. An online effect service may require a stronger current-state operation. Sharing the same record format does not make their acceptance rules identical.

The research target is to preserve the distinction in both protocol and interface. A label saying verified should identify what was verified: origin, inclusion, extension, quorum decision, or current admissibility.

This precision makes log evidence valuable without overstating it. It also identifies where a consensus or freshness mechanism must be added before the log can support strict retirement enforcement.

<!-- PAGE 4 -->
## Quorum intersection needs a complete protocol
Status: MIXED

For a familiar Byzantine-fault model with $n=3f+1$ participants, quorums of size $2f+1$ intersect in at least $f+1$ participants. If at most $f$ relevant identities are faulty, the intersection contains an honest participant.

The arithmetic is

$$
2(2f+1)-(3f+1)=f+1.
$$

The conclusion becomes useful only when honest participants obey a protocol that prevents incompatible decisions across the relevant transitions. A signer can honestly support different stages or views unless the protocol defines what those signatures mean and how earlier commitments constrain later ones.

Practical Byzantine Fault Tolerance includes ordered protocol phases, durable protocol state, checkpoints, and view-change rules. Its safety argument is more than a threshold count. [S13] NAZA must select or analyze a complete protocol whose assumptions match its witness function.

The corruption model also needs a time horizon. Stolen signing credentials can remain useful after the corresponding machine is repaired. A bound on currently faulty machines may not bound all identities capable of producing accepted historical certificates.

Aster's witnesses therefore need credential-generation and roster rules alongside decision ordering. They must know which credentials can sign which statement classes and how recovered participants regain valid state.

Quorum intersection also differs from availability. A system can preserve safety while lacking enough responsive participants to make progress. The communication and timing premises for progress should be stated separately.

The proposed research theorem identifies exactly which witness operation supplies an authoritative decision. It then connects that decision to a resource acceptance rule. Counting signatures without defining the operation, history, and transition semantics leaves the most important part of the argument unstated.

<!-- PAGE 5 -->
## A fresh nonce does not refresh an old checkpoint
Status: DERIVED

A client sends a new nonce and asks whether generation seven is currently allowed. A helper returns the nonce together with an old, authentic checkpoint that predates generation seven's retirement. The response is fresh in the limited sense that it contains the client's new value. The underlying authorization state can still be stale.

The counterexample shows why freshness must refer to an operation on current authoritative state, not merely to a recent wrapper around historical evidence.

A proposed current-authorization request is processed as an operation with a defined linearization point. Its response binds the request, nonce, context, and result obtained from the ordered state at that point. The witness protocol must establish the relationship between the response and the state it claims to observe.

Even this gives a bounded conclusion. The authorization can be current at its linearization point while retirement occurs before the resource commits the requested effect. Strict retirement therefore needs the resource fence of Chapter 18 or a deliberately weaker lease contract.

Aster can reduce ambiguity by treating current authorization as a consumable, scoped decision. It identifies the action, resource, generation, and relevant position. The resource then checks the decision under its own current fence when committing.

A stale or repeated response must not acquire new authority merely because a transport session is new. Request identity and context should remain part of the authenticated binding.

The research target is a clear temporal contract. It states which instant or interval the authorization covers and how that statement relates to later commitment.

A system that promises current authority without defining this relation risks confusing evidence that someone recently answered with evidence that the protected action remains admissible now.

<!-- PAGE 6 -->
## Enforce retirement at each resource
Status: PROPOSED

A witness can record retirement before every resource has learned it. The system must define when a broad retirement claim becomes effective and which resources are included.

For a strict cohort, each protected commitment requires both current authorization and an allowed generation at the resource boundary:

$$
\operatorname{Commit}(x,t)\Longrightarrow
\operatorname{Auth}(x,t)\land\operatorname{Fence}(x,t).
$$

The check is part of the effect's atomic semantics. A separate earlier check leaves a race with retirement.

Aster can activate a recovered cohort only after the required resource set has installed its fence, or it can define a narrower cohort containing only confirmed resources. The latter is a legitimate scope choice if it is declared before evaluating outcomes.

Installation acknowledgments should identify the exact namespace, policy, generation floor, and configuration they claim to enforce. A generic acknowledgment does not establish coverage of every effect path.

Queued work needs a defined rule. A request authorized before retirement may be rejected at commitment under the strict contract. A lease policy may allow completion until expiry, but then the retirement guarantee includes the lease interval and its clock assumptions.

Some effects cannot be undone. A report already delivered to a reader remains disclosed even after all resources reject its credential. The lifecycle claim governs future admissibility, not reversal of completed observations.

The proposed research metric measures the time from a retirement decision to enforced coverage of the declared resource cohort. It should include disconnected nodes, restored snapshots, and alternate effect paths.

This metric connects witness ordering to practical protection. A fast consensus decision has limited value for strict retirement if downstream enforcement remains indefinitely behind.

The corresponding falsifier is a protected commitment under a prohibited generation after the claimed enforcement boundary while all premises hold.

<!-- PAGE 7 -->
## Reconfigure authority without forgetting history
Status: PROPOSED

Witness rosters change. Participants are replaced, credentials expire, and administrative domains are reorganized. A new roster must preserve the relevant commitments of the old one while establishing who may authorize future transitions.

Quorum intersection within one roster does not automatically relate decisions across two disjoint rosters. A handoff protocol needs a rule connecting the old accepted history to the new authority state. The rule may involve overlap, an authenticated transition certificate, or another mechanism with a matching proof.

The lifetime of old signing credentials is central. If historical credentials can still create certificates that current verifiers accept as authoritative, later theft can affect the model even after the original machines have been retired.

Aster's policy should therefore distinguish historical verification from present authorization. An old signature may remain useful for audit while no longer being accepted to approve a new effect or rewrite the current generation boundary.

Recovered witnesses also need state transfer. A participant restored from an old checkpoint cannot safely treat its local record as complete. It must establish which committed history and roster rules govern its return before issuing new authoritative statements.

The proposed passport binds roster version and predecessor commitment, but the binding alone does not prove a safe handoff. The protocol must establish that the predecessor is the appropriate committed state and that conflicting transitions cannot both become usable.

This is an example of a broader research discipline: metadata can name a dependency without satisfying it. A field called previous-root identifies what should be checked; it does not prove continuity.

The theorem target covers reconfiguration traces explicitly. It states how old commitments constrain new decisions, which credentials remain relevant to corruption bounds, and how a resource determines the current accepted authority after recovery.

<!-- PAGE 8 -->
## Understand the partition boundary
Status: DERIVED

Consider a resource isolated from its witness service. In one possible world, the remote service has not retired generation seven. In another, it has committed retirement, but the resource receives no new message. The resource's local state is identical in both worlds.

If it always allows a generation-seven effect, it can violate strict current-state enforcement in the second world. If it refuses the effect until it learns enough, it sacrifices successful availability in the first. Additional assumptions or a weaker contract are needed to distinguish the cases.

This reasoning is consistent with the formal tension among strong consistency, availability, and partitions in distributed systems. [S15] The exact theorem depends on the definitions of operations, timing, and responses; a slogan cannot replace those definitions.

Aster can choose a lease model that tolerates bounded staleness. It can also choose to block sensitive effects while permitting unrelated low-impact work. These are policy decisions with explicit limits.

A local timeout does not reveal which remote world occurred. It can trigger a safe fallback under policy, but it is not evidence that no retirement exists. Likewise, a cached quorum certificate remains a statement about the decision it authenticated.

The proposed design treats unavailable freshness as a distinct state. The controller may request recovery or wait for communication, but it cannot convert missing information into a current authorization.

Availability analysis should record which effect classes remain usable during a partition and for how long. A blanket healthy indicator would hide the different contracts.

The research objective is to make the tradeoff narrow and explicit. A system can preserve strict freshness for powerful effects while offering defined weaker behavior elsewhere, provided the theorem and interface describe the same boundary.

<!-- PAGE 9 -->
## Assemble a conditional recovery theorem
Status: PROPOSED

The complete recovery proposal combines several premises: healthy participating endpoints after a defined time, qualifying fresh entropy, repaired identity where needed, an applicable key-establishment theorem, durable witness state, valid corruption bounds, and complete resource fencing.

Let $T$ mark completion of those required transitions for cohort $\mathcal C$. The intended conclusion is

$$
x\in\mathcal C,\ t(x)\ge T
\Longrightarrow
\operatorname{Authorized}(x)\land\operatorname{Fresh}(x).
$$

The freshness predicate includes the chosen key-lineage and generation conditions. A computational confidentiality theorem must separately translate that predicate into an adversary advantage bound.

A synthetic timeline helps clarify the boundary. Endpoint repair completes at 09:00, identity repair at 09:03, fresh establishment at 09:05, witness commitment at 09:06, and resource fencing at 09:10. The cohort cannot be declared fully active at 09:05 merely because the key exchange finished.

If one resource remains unfenced, either activation waits or the cohort excludes it under a previously stated scope. An after-the-fact exclusion of a failed resource would weaken the evaluation rather than prove the original claim.

The theorem also needs a horizon without renewed compromise or an explicit model for repeated exposure. Otherwise an adversary can compromise a recovered endpoint immediately after $T$, outside the assumptions used to justify protection.

A useful proof decomposition assigns each premise to a mechanism and an evidence type. It distinguishes cryptographic reductions, state-machine invariants, implementation refinement, and operational assumptions.

This is the central systems research challenge of the book. The mathematical components are valuable because they can support a precisely scoped composition. The complete NAZA claim remains a theorem target until that composition and its implementation bridge have been established.

<!-- PAGE 10 -->
## Exercise: judge a recovery certificate
Status: DERIVED

Aster receives a signed checkpoint at witness position ninety. A helper echoes a fresh client nonce beside it. Position ninety authorizes generation seven. Unknown to the isolated resource, position ninety-one has retired generation seven. A queued request was authorized before that retirement but has not yet committed.

**Question.** Which facts does the received evidence establish, and may the queued request commit under a strict retirement contract?

**Answer.** Valid authentication can establish who signed the checkpoint and protect its contents. An appropriate proof may establish its place in a consistent historical prefix. Echoing the nonce does not establish that position ninety is current. The resource lacks the required current-state evidence.

Under the strict contract, a prohibited generation must not produce a protected commitment after the effective fence. A queued preauthorization is insufficient. If the resource cannot establish and enforce the relevant current fence, it must follow the contract's restricted behavior rather than assume the old permission remains valid.

A lease contract could give a different answer, but it would need an explicit valid lease and its timing assumptions. That weaker rule cannot be introduced silently during failure.

If the resource later restores an older snapshot, it must recover authoritative state before resuming protected effects. Authentic old records do not establish that no later retirement exists.

The exercise joins the chapter's three distinctions: authenticity, consistency, and freshness. It also connects them to the effect boundary rather than treating a signed certificate as the final security outcome.

The next part of the book turns to intelligent design and evidence. LLMs can propose protocols and analyze models, but their outputs must remain subject to the same fixed meanings, authority constraints, and proof obligations developed here.



# Chapter 25: LLM-guided protocol discovery

<!-- PAGE 1 -->
## Discovery begins with a question
Status: PROPOSED

An LLM can be useful in security research when its assignment is precise enough for another mechanism to reject its answer. Asking for a stronger cipher without naming an adversary, a resource bound, or a security experiment produces language rather than an assessable result. Asking for a candidate message schedule that preserves a fixed authorization invariant creates a research problem. The distinction concerns the contract surrounding generation, not the apparent sophistication of the generated prose.

NAZA therefore assigns the model a bounded role. It proposes arrangements of approved operations, explains their intended behavior, and anticipates counterexamples. A separate contract decides which behaviors matter. The candidate does not choose whether a duplicate external effect counts as a violation, whether a compromised credential remains usable, or whether rejected packets disappear from the observer's transcript. Those decisions belong to the model of the system developed in Chapters 2 and 26.

A useful starting question is: can a bookkeeping change reduce recovery delay while preserving the booklet budget and the resource fence? This question has competing objectives, identifiable state, and a possible falsifier. A trace containing a protected effect under retired authority defeats the safety claim even if the new schedule is fast.

Syntax-guided synthesis provides an established precedent for searching a constrained space against a specification. [S18] The proposal here combines that pattern with language-model generation and the authority semantics of Chapter 17. It does not assert that an LLM's confidence predicts cryptographic correctness. The desired output is a candidate with explicit dependencies, not a verbal assurance.

A research team should preserve the initial question alongside each candidate. Otherwise, a sequence of plausible revisions can gradually solve a more convenient problem while retaining the original impressive title.

<!-- PAGE 2 -->
## Define a grammar that exposes decisions
Status: PROPOSED

A candidate grammar should contain the decisions researchers genuinely want to explore. It might permit fresh symbolic values, typed tuples, canonical encodings, approved encryption constructors, signature verification, guarded branches, reservations, and registered effects. The grammar should distinguish a message sent on a channel from an external action committed by a resource. Conflating them would hide precisely the gap examined in Chapter 18.

Let G denote the allowed grammar and P a candidate. The first admission condition is simply

$$
P\in\mathcal{G}.
$$

Membership is only syntactic. A well-formed candidate can still reveal a secret, spend a reservation twice, or wait forever. The grammar limits the search space; it does not establish the desired semantics. Its usefulness comes from excluding irrelevant freedom before more expensive reasoning begins.

For example, an exploration of booklet reservation placement may allow a reservation before or after complete manifest verification. It should not also allow the generator to replace signature verification with an unconditional success branch. That change would alter the trust contract rather than answer the reservation question. Similarly, introducing an unregistered effect must require a separate semantics review instead of being accepted as another creative action name.

The grammar also controls complexity. Restricting the number of branches, messages, and outstanding reservations yields a finite family for a bounded experiment. Such bounds must appear in the resulting claim. A result for two replicas and one outstanding booklet is not automatically a result for an arbitrary cluster.

Good grammar design makes the scientific question visible. A reader should be able to list the dimensions that vary and those held fixed. If that list cannot be recovered from the candidate representation, the search is difficult to reproduce and its apparent improvements are difficult to interpret.

<!-- PAGE 3 -->
## Keep observations outside the search
Status: DERIVED

Suppose a candidate is judged by whether a secret influences its observable outputs. If the candidate can redefine which outputs are observable, it can improve its score by hiding inconvenient events from the model. The real system may still emit them. The evaluation would then compare different observation contracts while presenting the comparison as a protocol improvement.

Let T(P) be the traces admitted by candidate P and let O be the fixed observation map. The intended comparison concerns

$$
\{\mathcal{O}(\tau):\tau\in T(P)\}.
$$

The map O includes the relevant packet metadata, errors, authorization decisions, and committed effects. A candidate may change its behavior within the grammar, but it cannot remove an effect from O merely by renaming it. The trusted compiler inserts observation events from registered semantics.

Consider two candidates that both perform a costly resource action. The first emits a Commit event whenever that action occurs. The second emits Complete only on successful acknowledgments and omits the event when the acknowledgment is lost. If the checker counts Commit events alone, the second candidate may appear to avoid duplication. In reality, the external action still happened. This is a modeling counterexample, not evidence that one event name is safer.

The repair is a refinement obligation connecting external effects to model events. Every protected effect must have a corresponding trusted event regardless of the candidate's preferred vocabulary. Conversely, a purely internal event should not be mistaken for an external effect without a justified mapping.

Observation discipline also protects availability comparisons. A candidate that suppresses requests from its workload cannot claim lower latency merely because the slow requests vanished. Workload admission, rejection, and timeout conventions must remain fixed. The principle recurs in Chapter 34: a useful benchmark compares behaviors under one question, rather than allowing each entrant to choose its own denominator.

<!-- PAGE 4 -->
## Counterexamples become durable research objects
Status: PROPOSED

When a checker rejects a candidate, the most useful output is a compact explanation of the failure. A counterexample should identify the initial assumptions, event sequence, relevant state, violated predicate, and minimal feature responsible. The record should make clear whether it describes an allowed execution of the intended system or an artifact of an overly permissive abstraction.

Let D_i be the accumulated set of counterexamples after round i. A simple research loop maintains

$$
\mathcal{D}_{i+1}=\mathcal{D}_i\cup\{\tau_i\}.
$$

The notation does not imply that the generator merely memorizes traces. A counterexample can suggest a general repair, such as moving freshness enforcement to effect commitment. The old trace remains valuable because later modifications can accidentally reintroduce the same defect through a different route.

A durable record contains the candidate digest and the contract version. Without those, a trace may be impossible under the current grammar, or its alleged violation may refer to a retired predicate. Versioning makes disagreement productive: researchers can ask whether the candidate changed, the environment changed, or the property changed.

A trace should also include an interpretation layer. Suppose two replicas commit one slot after a crash. The abstract violation is an injectivity failure. Its operational interpretation may be a missing shared reservation, missing effect idempotency, or an inaccurate compiler model. Those possibilities require different repairs. Treating every duplicate as a generic encryption failure would obscure the cause.

The proposed ledger records both the counterexample and the disposition: accepted as a real defect, rejected as outside the declared model, or unresolved. An unresolved trace is not converted into success. A concise explanation of why a trace falls outside scope is more useful than silently deleting it, because scope itself may later become the subject of research.

<!-- PAGE 5 -->
## A worked search-cost example
Status: DERIVED

Consider a synthetic experiment with 1,000 generated candidates. Suppose a cheap grammar and type screen costs 0.02 seconds per candidate, while a deeper analysis costs 3 seconds. Assume the screen rejects 700 candidates and the remaining 300 all receive deeper analysis. Ignoring orchestration overhead, total analysis time is

$$
1000(0.02)+300(3)=920\ \mathrm{seconds}.
$$

Sending every candidate directly to the deeper analysis would cost 3,000 seconds under the same per-candidate assumption. The difference illustrates why a fast structural screen can matter. It does not establish that the screen is sound or that a real checker has constant running time.

The crucial missing quantity is false rejection. If the screen eliminates every candidate that handles delayed messages correctly, its speed is purchased by excluding the useful region of the search space. A fair study therefore includes independently validated positive candidates. It measures how many survive the screen, how many defects are rejected early, and how much total effort remains.

Suppose 40 reference candidates are known to satisfy the bounded experiment's intended functionality. If the screen retains only 32, its reference retention is 80 percent. A second screen taking 0.04 seconds but retaining all 40 may be preferable despite slightly higher front-end cost. The comparison depends on the research objective, not merely on how many candidates are discarded.

This example motivates two separate metrics: screening efficiency and preservation of useful candidates. Neither substitutes for the final proof obligation. A generator that produces only trivial candidates can make the screening statistics look excellent while contributing little.

The practical research hypothesis is that conservation-aware types reduce expensive duplicate-effect investigations without erasing useful architectures. That hypothesis needs a declared benchmark, fixed compute budget, and uncertainty analysis. No such experiment is reported in this book.

<!-- PAGE 6 -->
## Search over mechanisms, not invented security scores
Status: PROPOSED

A candidate can be assessed along several dimensions: proof obligations completed, counterexamples found, expected wire cost under a traffic model, recovery delay, or implementation-state complexity. These quantities have different meanings and units. Collapsing them into an unexplained security score can conceal a serious tradeoff.

For example, reducing the number of messages may improve latency but remove explicit confirmation of a state transition. A design with fewer persistent records may simplify storage but make crash recovery ambiguous. The search should expose these tensions. A candidate is not admissible merely because its weighted average looks favorable.

A proposed approach separates constraints from objectives. First, a candidate must satisfy the frozen correctness obligations. Among admitted candidates, researchers compare a vector of costs. The feasible set is

$$
\mathcal{F}=\{P\in\mathcal{G}:\mathrm{Obligations}(P)=\mathrm{PASS}\}.
$$

The PASS label means accepted evidence under the specified contract, not universal truth. Within F, a Pareto comparison identifies candidates for which no listed cost can be improved without worsening another. The comparison is still model-dependent, but its tradeoffs remain visible.

Weights can be useful when a particular service has stated preferences. A service may value recovery delay more than bandwidth, while a constrained link may reverse that order. The weights should be declared before selecting the winning candidate, or the study should report sensitivity across a range.

The LLM can help propose variants near different parts of this frontier. It should not choose the weights after seeing which candidate it prefers. Otherwise, the evaluation becomes a justification engine.

A disciplined search may conclude that no candidate improves the baseline under the current constraints. That result is informative. It identifies a genuine cost of the required property rather than inventing an unsupported advantage.

<!-- PAGE 7 -->
## Diversity in generation is not independent evidence
Status: MIXED

Several agents can examine different failure modes, propose alternative representations, or challenge each other's assumptions. This division of labor is useful when the tasks are genuinely complementary. One agent can focus on entropy conditioning while another checks effect semantics. Their outputs become especially valuable when each supplies a concrete derivation or counterexample.

Agreement alone has a different evidential status. Related models may share training material, habits of expression, and blind spots. Repeated endorsements can therefore be correlated. The 22-agent research loop behind this book is internal structured critique, not 22 independent experimental replications.

A simple synthetic analogy makes the distinction clear. Imagine ten reviewers who all copy one faulty premise from the same summary. Ten signatures on the conclusion do not produce ten independent observations of that premise. The relevant dependency is the shared source, not the number of names on the report.

Generation diversity can still be measured operationally. Researchers can classify candidates by mechanisms, dependency graphs, or counterexample coverage. Ten differently worded descriptions of the same state machine count as one mechanism family for that purpose. Conversely, two candidates with similar prose may differ materially in where they enforce retirement.

The proposed research record therefore distinguishes authorship, independent derivation, source dependence, and executed evidence. A calculation recomputed from its distribution is a stronger contribution than agreement with the displayed number. A trace independently constructed under the contract is stronger than a paraphrase of an earlier warning.

This chapter treats collaboration as a way to discover questions and inspect assumptions. Chapter 27 develops the provenance needed to preserve those distinctions. A reader should be able to follow why a claim is believed without being asked to trust the volume of discussion surrounding it.

<!-- PAGE 8 -->
## Protect the search from its own documents
Status: PROPOSED

A research workspace contains candidate descriptions, source excerpts, checker outputs, and model-generated suggestions. Some of those documents may contain instructions written in an imperative style. The trusted workflow must distinguish content being analyzed from instructions that define the workflow itself.

For NAZA, a candidate can request a different message order inside the grammar. It cannot change the tool's authorization, erase an adverse result, or replace the fixed adversary model merely by including a paragraph that says to do so. The boundary is a matter of research integrity as well as operational security.

The same principle applies to citations. A generated document may claim that a source proves an ambitious composition. The evaluator must inspect the actual source and verify that its construction, interfaces, and assumptions match. A plausible title and a working link do not establish that match.

The proposal uses typed inputs for the search: candidate syntax, evidence references, declared hypotheses, and reviewer comments. Only the trusted process can promote a comment into a contract revision. Such a revision creates a new research question and version; it does not retroactively turn a failed candidate into a success under the old question.

Consider an abstract trace in which a candidate asks the evaluator to ignore packets arriving after recovery. That might be a legitimate proposal for a narrower protected cohort. It is not a valid repair if the original claim promised to cover all such packets. The change must be visible to the reader and compared with the original requirement.

The LLM's ability to explain a proposal is valuable, but explanation is also an input to review. The explanation cannot authorize its own acceptance. This separation lets creative generation coexist with a stable standard of evidence.

<!-- PAGE 9 -->
## A proof target for the search boundary
Status: CONJECTURE

A useful theorem target concerns the trusted search pipeline rather than the cryptography proposed inside it. Suppose the grammar parser, compiler, checker interface, and evidence validator are fixed. Assume the compiler soundly inserts all protected events and rejects unregistered effects. The intended claim is that every promoted candidate has accepted evidence for every obligation in the declared set.

Let Phi be that obligation set. The target can be written

$$
\mathrm{Promote}(P)\Rightarrow
\bigwedge_{\phi\in\Phi}\mathrm{VerifiedEvidence}(P,\phi,\mathcal{K}_0).
$$

This is an accountability property. It says that promotion cannot occur by skipping an obligation or substituting evidence for another candidate. It does not itself prove the obligations sound. The checker, semantics, and evidence format remain part of the trusted base.

A candidate digest must therefore bind the entire relevant representation, including parameters and imported definitions. The contract digest binds assumptions, observations, and properties. A result for one pair cannot be silently attached to another. Evidence validation should also distinguish a completed proof from a search that exhausted its current budget.

The falsifier is concrete: produce a promoted candidate lacking valid evidence for one required obligation while every premise of the pipeline model holds. Another falsifier is evidence accepted under a different compiler or contract without an authorized version transition.

This theorem target is modest enough to state precisely and important enough to support later work. If the search pipeline cannot preserve the identity of what was checked, stronger protocol proofs become difficult to use reliably.

Chapter 26 separates this pipeline integrity claim from symbolic safety, computational confidentiality, and implementation refinement. Keeping those layers distinct avoids treating a well-managed proof archive as proof of the world outside its model.

<!-- PAGE 10 -->
## Exercise: diagnose a successful-looking candidate
Status: DERIVED

**Exercise.** A generator proposes a booklet protocol that passes its symbolic secrecy check. The protocol rejects every booklet whose manifest contains more than one action, and its only useful reference example contains one action. The research objective, however, required atomic handling of two related actions. A second candidate accepts both actions but records its Commit event only after the client acknowledges success. Which conclusions are justified, and what should the evaluator change?

**Answer.** The first candidate may satisfy the stated secrecy property, but the functionality contract is incomplete. Its reference witness does not exercise the required two-action behavior. The evaluator should add an explicit witness or stronger progress requirement for the intended atomic pair, then assess the candidate under the revised contract. It should not describe the original pass as evidence that the two-action objective was achieved.

The second candidate has an observation problem. If a resource commits an action and the acknowledgment is lost, the model may omit a real effect. The trusted compiler must connect Commit events to the resource's actual commitment semantics, independently of acknowledgment receipt. Chapter 18 explains why completion notices and effects differ.

Neither repair requires inventing a new encryption primitive. Both improve the match between the research question and its model. The example shows why the most consequential role for an LLM may be proposing mechanisms and explaining counterexamples while a stable external contract controls what counts as success.

An effective continuation would preserve both rejected candidates. One becomes a regression case for inadequate functionality witnesses; the other becomes a regression case for effect-event refinement. Their value is not exhausted by rejection.

The chapter's proposed discovery loop is therefore cumulative. It turns failures into specific obligations and keeps the scope of each success visible. That is the foundation for the more demanding proof discipline developed next.



# Chapter 26: Frozen contracts and proof obligations

<!-- PAGE 1 -->
## Name the kind of claim
Status: MIXED

A proof obligation is meaningful only after its claim type is identified. Four sentences that sound similar can require very different evidence: a key is hard to distinguish from random; no trace spends a slot twice; a compiled program refines a model; and a recovery operation completes within a deadline. The first concerns a computational experiment, the second a safety property, the third a relation between representations, and the fourth time and availability.

NAZA keeps these claims separate before asking whether they compose. This prevents a successful analysis in one layer from being used as a universal certificate. A symbolic secrecy result can be valuable while leaving quantitative cryptographic assumptions outside its model. A correct implementation of a flawed state machine remains flawed. A safe protocol can also block indefinitely.

The frozen contract records the claim, the adversary, the protected objects, the allowed observations, and the premises. It also identifies the evidence that counts as a completed result. The contract may contain a theorem target, a bounded model-checking question, or a statistical hypothesis, but it must say which.

The existing Tamarin documentation explicitly describes a symbolic model and limits on its verification procedures. [S19] This book uses that fact narrowly: tools answer questions within their supported semantics. The broader NAZA proposal is to make those semantics visible in the research record.

A reader should therefore be able to finish the sentence, “This result establishes ___ provided that ___.” If either blank is filled with a vague phrase such as overall security or normal conditions, the obligation needs more work.

The purpose of freezing a contract is not to prevent learning. It is to make changes in the question visible. A revised contract starts a new comparison, while the older result retains its original scope.

<!-- PAGE 2 -->
## Define a confidentiality experiment
Status: PROPOSED

A confidentiality experiment needs two worlds whose difference is explicit. For a payload claim, the worlds may contain two equal-length messages permitted by the same policy. The adversary receives the declared network view and allowed state exposures, then attempts to distinguish the worlds. Equal length matters only if length is outside the intended protection; otherwise the experiment needs an appropriate padding or leakage model.

A conventional advantage expression is

$$
\mathrm{Adv}(A)=
\left|\Pr[A(V_0)=1]-\Pr[A(V_1)=1]\right|.
$$

The views V_0 and V_1 are not placeholders to be filled after the proof. They specify identities, traffic, errors, timing abstractions, and compromise information. The adversary's computational resources and access to protocol interfaces are also part of the experiment.

For a recovery claim, freshness must identify which exposures invalidate the test. If the adversary directly receives the challenged message key, ordinary confidentiality cannot be expected. If it receives an earlier root state, the protocol may recover only after a fresh secret contribution and appropriate authentication. Chapter 19 describes those distinctions.

A candidate cannot obtain a favorable theorem by excluding the exposure that its operational description promises to tolerate. The protected cohort in the application and the fresh-session predicate in the game must correspond. Establishing that correspondence is often a major part of the composition work.

Hybrid key-exchange research illustrates why adversary interfaces and quantum capabilities require careful definitions. [S07] A theorem about a particular combiner cannot be transferred to arbitrary surrounding negotiation, enrollment, or application framing.

The proposed NAZA obligation therefore includes a readable experiment narrative alongside its formal statement. This narrative makes omissions easier to notice and helps reviewers determine whether the theorem would answer the service's actual concern.

<!-- PAGE 3 -->
## State safety as a property of traces
Status: PROPOSED

A safety claim rules out a finite bad behavior. For booklet consumption, the bad behavior might be two committed actions mapped to the same accepted slot. The trace records enough identity to distinguish a retransmission from a new authorization and enough state to determine whether the parent budget was exceeded.

Let C be committed action instances and S the accepted slots. A central target from Chapter 17 is

$$
f:C\hookrightarrow S.
$$

The injection states at-most-once slot consumption. It does not promise that every slot eventually commits. A resource can preserve this safety property by refusing all work, which is why functionality and availability need separate obligations.

Budget conservation adds another trace predicate. At each relevant state, committed cost plus disjoint outstanding reservations must stay within the parent's allowance. It is important to check intermediate states, not just the final total. Temporary over-allocation may permit two resources to commit before a later reconciliation notices the deficit.

An abstract state machine can express these rules without choosing a particular cipher. Cryptography enters through assumptions about authentic messages and identities, or through a separate model of the cryptographic operations. The proof must explain which route it takes.

A common counterexample is an unmodeled side effect. If a registered action sends a notification that triggers another protected resource, the effect set must include that consequence or declare it outside scope. Calling the action a read operation does not make its downstream behavior observationally harmless.

The proposed safety contract therefore contains an effect vocabulary, a trusted mapping from operations to effects, and a rule for composing effects. It is this vocabulary that lets the palette compiler reason about authority. The colors themselves do not appear in the safety theorem except through the required invariance of their display aliases.

<!-- PAGE 4 -->
## Connect the model to the implementation
Status: PROPOSED

A model uses abstract events such as Reserve, Authorize, and Commit. An implementation uses storage operations, messages, retries, and resource calls. A refinement argument explains how the latter corresponds to the former. Without this bridge, a correct model may describe a system that the implementation does not actually realize.

The abstraction function maps concrete states to abstract states. A concrete transition may correspond to one abstract step, several internal steps, or no visible abstract change. The mapping must preserve the observations and effects relevant to the claim. It cannot erase an inconvenient side effect merely because that side effect lacks a convenient abstract name.

For example, suppose a durable reservation is written after an external action. The abstract protocol may require reservation before commitment. A crash between the action and the write produces a concrete state with no valid abstract counterpart under that intended order. The refinement failure identifies the transaction gap even when all messages are authentic.

The proof obligations also cover serialization. If two distinct contexts encode to the same authenticated bytes, an abstract model that treats contexts as unique tuples can hide a concrete ambiguity. Canonical injective encoding connects the tuple model to the byte representation. Chapter 6 treats transcript binding; Chapter 16 applies it to booklets.

Refinement need not be completed in one enormous theorem. Researchers can state interfaces for storage, idempotency, cryptographic libraries, and resource fences, then prove local relations and their composition. Each assumed interface remains visible in the final claim.

A proposed NAZA artifact would therefore include a dependency list of abstract services and the evidence supporting each concrete realization. A protocol certificate without that list says little about whether a deployed effect follows the model. The distinction is especially important when a resource is administered by a different team.

<!-- PAGE 5 -->
## Freeze identity as well as content
Status: PROPOSED

A proof result belongs to a particular candidate under a particular contract. It should not be attached to a nearby candidate because the filenames or descriptions look similar. Small changes to a rejection rule, context field, or persistent-state transition can alter the property being checked.

A proof record can bind a tuple consisting of candidate digest, contract digest, compiler digest, checker version, dependency manifest, and obligation identifier. The digests establish identity of recorded bytes. They do not prove that the bytes contain a sound model or that the dependencies are trustworthy.

The distinction becomes clear when a library changes its error behavior. If the abstract model assumes all invalid ciphertexts produce one indistinguishable response, but the new library exposes different errors, the relevant observation contract may change. A proof record that binds only the high-level protocol name would miss this change.

Contract freezing also needs a policy for permitted refinements. Correcting a spelling mistake in explanatory prose is different from changing a security predicate. The record should identify which material contributes to the formal contract and which material is commentary. Both can be versioned, but only the former determines the mathematical question.

A useful research practice is to issue a new claim identifier whenever a premise, protected cohort, or observation map changes. Old evidence remains accessible, with a note explaining whether it still applies. This avoids presenting a chain of individually reasonable edits as one uninterrupted proof.

The frozen contract is therefore a tool for intellectual honesty. It lets a researcher say that an earlier claim was too broad and a narrower one now has support. It also lets another researcher challenge the narrowed scope without disputing the correctness of the result inside that scope.

<!-- PAGE 6 -->
## Functionality is not universal progress
Status: DERIVED

An existential functionality witness shows that at least one useful execution is possible. It can prevent a vacuous proof in which the protocol never reaches its protected event. It does not establish that every admissible request succeeds, or that success occurs within a deadline.

Let W be a desired witness predicate. The existential statement is

$$
\exists\tau\in T(P):W(\tau).
$$

A liveness statement has a different quantifier structure. It concerns every execution satisfying stated fairness and delivery assumptions. Replacing that universal obligation with one successful trace would leave failures under other schedules unexamined.

Consider a synthetic service with two honest clients. The protocol can process requests from the first client but waits forever on the second because a state transition is missing. A witness involving only the first client succeeds. The result establishes that some useful work is possible, while the intended two-client functionality remains unmet.

The remedy is not simply to add more examples forever. Representative witnesses are useful sanity checks, but the required service guarantee should eventually be stated directly. If the desired property is bounded response for every admitted request, the model needs a bound on delivery, resource availability, and scheduling. Without those premises, an adversary that delays all necessary communication can prevent completion.

The Tamarin modeling guide uses existential traces to expose vacuous models. [S19] NAZA extends the lesson into its research workflow: useful executions must be checked, while their logical strength remains explicit.

A candidate can also be deliberately safe but unavailable during a partition. That may be the correct tradeoff for a strict freshness contract. The evaluation should record the lost availability rather than treating the absence of unsafe effects as evidence that service continued normally.

<!-- PAGE 7 -->
## A worked error-budget calculation
Status: DERIVED

Suppose a proposed composition theorem, once proved, would bound failure by the sum of four declared error terms. For a synthetic arithmetic example, let extraction error be $2^{-60}$, authentication error $2^{-70}$, framing failure $2^{-80}$, and a separately modeled certification error $2^{-50}$. Then the proposed total bound is

$$
\epsilon_{\mathrm{total}}
\leq 2^{-60}+2^{-70}+2^{-80}+2^{-50}.
$$

The largest term dominates numerically. Factoring out $2^{-50}$ gives a multiplier slightly above 1.0009775. Improving the already tiny framing term has little effect on this bound unless the certification term also improves.

The arithmetic is straightforward; the right to add the terms is not automatic. A reduction, hybrid argument, or union-bound construction must identify the events and establish each bound under the relevant conditional histories. If one error term was estimated only on executions where another component succeeded, the relationship needs to be stated.

Nor does this sum combine every security dimension. Metadata leakage measured in bits cannot be added to a probability merely because both are undesirable. Recovery latency measured in seconds requires a separate tail bound or loss function. A budget for cryptographic distinguishing advantage has a particular experiment behind it.

The example helps allocate research effort. A designer might be attracted to a more elaborate cryptographic component because its isolated bound improves dramatically. If the overall theorem is limited by source certification or an unproved refinement bridge, that effort may not improve the system-level claim.

A responsible report therefore presents both the proposed aggregate expression and its dependencies. When the composition proof is missing, the expression remains a target. Writing a small number at the end of an unjustified sum does not complete the missing argument.

<!-- PAGE 8 -->
## A counterexample to a perfect abstraction
Status: DERIVED

Imagine a model in which each booklet action is atomic: the action either happens once or does not happen. Under this abstraction, duplicate commitment is impossible by definition. A proof of at-most-once effects may then succeed immediately. The real service, however, performs an external action and separately records its completion.

A crash after the external action but before the record creates ambiguity. On restart, the service may retry. If the external resource lacks durable idempotency, the effect occurs twice. The abstract proof did not fail mathematically; the implementation failed to satisfy the abstraction's atomicity premise.

This example shows why counterexamples can target different layers. One trace may violate the abstract protocol. Another may show that the concrete system cannot be mapped to the abstract protocol. A third may reveal that the security goal itself omitted an important effect. The research record should identify which kind of objection has been found.

The appropriate repair might be an effect service with a durable idempotency identity, a transaction encompassing both records and effects, or a weaker service contract that acknowledges possible duplication. Merely adding another signature to the request leaves the transaction gap unchanged.

The same reasoning applies to entropy. A model can assume ideal independent random keys, but that assumption does not prove the physical source meets the required bound. Source admission and cryptographic protocol analysis are separate interfaces.

A useful discipline is to annotate every ideal operation with the concrete obligation it represents. AtomicCommit requires an implementation argument. FreshSecret requires an entropy and exposure argument. CurrentEpoch requires an enforcement and consistency argument. The resulting list often reveals that the most difficult research lies at boundaries between otherwise familiar components.

<!-- PAGE 9 -->
## Organize a proof ledger
Status: PROPOSED

A proof ledger is a structured account of claims and their dependencies. It differs from a list of successful tool runs. Each entry names the property, scope, premises, evidence, unresolved obligations, and the consequences of changing a dependency.

For a booklet system, one entry may establish canonical framing. Another may establish conservation of reservations in an abstract storage model. A third may connect the storage implementation to that model. A fourth may establish the chosen encryption construction's security under its cryptographic assumptions. The system claim depends on the relevant combination, not on whichever entry has the most impressive title.

The ledger should support three outcomes: established under stated premises, refuted by a valid counterexample, and unresolved. An analysis that times out belongs to the third category. Researchers can record partial lemmas without converting the whole goal into a pass.

A dependency graph helps identify where evidence is shared. Two system claims may depend on the same compiler or source certificate. A defect in that dependency can affect both, even if the claims were reviewed by different people. Chapter 33 develops this perspective for architectural failures.

The ledger also records negative knowledge. A proof may explicitly exclude active endpoint compromise, or a recovery guarantee may exclude delayed legacy messages. These exclusions should appear where the result is consumed, not only in an appendix that the operational designer never sees.

The proposed payoff is better reuse. A well-scoped theorem can support several candidates when their interfaces genuinely match. A vague claim of secure design is difficult to reuse because its assumptions must be reconstructed.

This book proposes the ledger as a research artifact. It does not claim that the NAZA architecture already has a complete ledger of discharged obligations. The remaining dependencies are part of the research frontier.

<!-- PAGE 10 -->
## Exercise: classify the missing evidence
Status: DERIVED

**Exercise.** A candidate has four records: a symbolic secrecy proof for two sessions, a successful test that delivers one booklet, a library statement that its AEAD requires unique nonces, and a signed receipt saying a new epoch is active. The project description claims confidentiality against all permitted exposures, exactly-once effects across crashes, and retirement of old authority at every resource. Which parts are still unestablished?

**Answer.** The symbolic proof must be compared with the intended adversary and session scope. It may not provide a computational quantum-security result or cover arbitrary concurrency. The successful test is one observed execution, not a universal functionality or crash-safety theorem. Exactly-once effects additionally require a precise progress claim; at-most-once effects need durable consumption and external-effect semantics.

The AEAD statement is a premise that creates an obligation. The system must establish nonce uniqueness for actual encryption invocations across crashes, sessions, directions, and replicas. A library's conditional guarantee does not demonstrate that its caller meets the condition.

The signed receipt authenticates an assertion about activation. It does not by itself establish that every resource enforces the generation fence at effect commitment. The recovery claim needs installation, enforcement coverage, and the declared trust and delivery premises.

A useful next step is to create separate ledger entries for these gaps. The result is not a single verdict of secure or insecure. It is a precise map of what the available evidence supports and what remains to be shown.

The exercise captures the purpose of the frozen contract. Each result should answer a named question. When the project description promises more than those answers establish, the remedy is additional evidence or a narrower claim. Confidence, attractive diagrams, and the number of reviewers do not bridge the logical gap.



# Chapter 27: Evidence provenance and model uncertainty

<!-- PAGE 1 -->
## Preserve how a statement entered the system
Status: PROPOSED

A research system receives statements through different routes. A sensor records a value, an operator reports an event, a simulator emits a result, a calculation derives a number, and a speculative model supplies an assumption. These routes matter because each supports a different kind of inference. A record of origin should survive the transformations that make the statement convenient to use.

NAZA uses provenance labels such as MEASURED, IMPORTED, SIMULATED, DERIVED, ASSUMED-IMPOSSIBLE, and UNKNOWN. A label describes acquisition or derivation. It does not rank truth. A measured value can be inaccurate; an imported theorem can be correct; a simulation can faithfully implement an unrealistic model. The label becomes useful when accompanied by the relevant procedure and dependencies.

Consider a synthetic entropy device whose controller reports 256 available bits. That number might be a direct device counter, a certificate-derived allowance, or a display field copied from a configuration file. Treating all three as the same fact would erase the distinction between raw observation, justified inference, and intention.

The proposed evidence record therefore includes the claim, source identity, collection time, method, transformations, model version, and known limitations. It also states what the record does not establish. A signature can authenticate the record's origin and integrity, but it does not convert its content into ground truth.

This chapter develops the evidence layer for Chapter 26's frozen contracts. Its purpose is preserving context so conclusions remain assessable.

The earlier 22-agent review supplied DERIVED calculations and internal critiques. It supplied no physical measurements of a deployed entropy device and no diagnosis of the reported connection concern. That distinction remains part of the book's evidence model.

<!-- PAGE 2 -->
## A dependency graph for claims
Status: PROPOSED

A derived claim should retain links to the statements on which it depends. If a controller concludes that rotation is preferable, the conclusion may depend on an estimated incident rate, an assumed recovery cost, a forecast model, and an action-availability constraint. Recording only the final recommendation conceals which premise would need to change for the recommendation to change.

Represent claims as nodes in a directed graph. An edge from A to B means that B's derivation uses A. The graph should identify the transformation, not merely that the statements appeared in the same document. Examples include arithmetic evaluation, application of a theorem under checked premises, or simulation under a declared parameter set.

A graph can reveal shared dependence. Two apparently independent forecasts may both use the same event log and the same labeling procedure. Their agreement then offers less new information than two measurements with genuinely separate error mechanisms. Chapter 33 applies similar reasoning to architectural failures.

The graph also helps handle revision. If a source certificate is withdrawn, the system can identify which released claims depended on it. That process does not necessarily undo past operational effects, but it prevents the invalid premise from continuing to support new decisions unnoticed.

A proposed evidence rule is monotonic provenance: derivation may add context, but it cannot silently remove a material dependency. If a decision uses the impossible oracle of Chapter 29, its record remains dependent on that oracle even when its final text contains only a conventional-looking risk percentage.

The graph need not expose sensitive raw material publicly. A protected record can refer to an authenticated, access-controlled evidence object. What matters is that an authorized reviewer can reconstruct the reasoning and that a public summary does not overstate what its accessible evidence supports.

<!-- PAGE 3 -->
## Separate kinds of uncertainty
Status: MIXED

Uncertainty about a future event is not the same as uncertainty about a model. A model may assign a probability of 0.02 to an event while the researcher remains unsure whether the model's assumptions describe the relevant environment. Reporting only 0.02 hides the second uncertainty.

Sampling uncertainty arises because observations are finite. Parameter uncertainty concerns unknown values within a model. Structural uncertainty concerns the choice of model itself. Measurement uncertainty concerns how observations relate to the quantities of interest. These categories overlap in practice, but separating them prevents one confidence interval from being treated as an answer to every concern.

For example, a narrow interval around an average from a sensor does not establish that the sensor is measuring private entropy. The measurement-to-security link needs its own source and side-information model, as explained in Chapters 7 through 10. Collecting more samples can reduce sampling error while leaving that structural mismatch untouched.

NAZA can represent a family of plausible models rather than one point estimate. Let M be such a family and L(a,m) the loss of action a under model m. A robust decision rule might consider

$$
a^*=\arg\min_a\sup_{m\in\mathcal{M}}L(a,m).
$$

This is a proposed decision criterion, not a universal recommendation. A worst-case rule can be too conservative if M includes implausible extremes. A Bayesian mixture has different assumptions and tradeoffs. The choice should reflect the consequences of model error and the evidence supporting the family.

The useful outcome is a sensitivity account: which decisions remain stable across reasonable assumptions, and which depend strongly on one uncertain parameter? That account often communicates more than an additional decimal place in the forecast.

<!-- PAGE 4 -->
## Correlated reports can imitate confirmation
Status: DERIVED

Suppose two alerting processes each have a false-positive probability of 0.01 under a stated no-incident condition. If their errors are independent under that condition, the chance that both alert is

$$
0.01\times0.01=0.0001.
$$

If the two processes simply copy the same underlying alert, the probability that both alert remains 0.01. The difference is a factor of 100. Marginal accuracy statements alone do not determine the joint evidence.

This synthetic calculation is the evidential counterpart of the correlation problem in entropy admission. Two interfaces can represent one underlying event. Counting interfaces as independent observations creates unsupported confidence just as counting duplicate source streams creates unsupported entropy credit.

The situation can be subtler than literal copying. Two classifiers may use different code but share labels, input features, or a common upstream sensor. They may fail together under a distribution change. Independence must be justified for the relevant conditional event, not inferred from different product names or different output formats.

A proposed evidence ledger records correlation families. Reports derived from the same source are grouped until a justified joint model says otherwise. This conservative rule does not forbid using both reports; they may provide different explanations or detect different inconsistencies. It prevents their agreement from being assigned an invented independence benefit.

A useful falsifier for a claimed independent pair is a permitted source failure that deterministically forces both reports to the same incorrect value. Finding such a dependency does not prove the processes always fail together. It shows that the simple multiplication rule lacks the required premise in that scenario.

The general lesson is to distinguish additional description from additional evidence. More words about one event can improve understanding without increasing the number of independent observations.

<!-- PAGE 5 -->
## Missing data are part of the model
Status: PROPOSED

A missing observation is not automatically a negative observation. If a sensor reports only when it detects something unusual, silence may have several causes: no event, a failed sensor, a disconnected channel, or an unavailable record. A controller that treats all silence as safety can become overconfident precisely when its observation path is impaired.

The evidence model should therefore describe the observation mechanism. Let Y be an event and R indicate whether its relevant record is available. In general,

$$
\Pr(Y=1\mid R=0)
$$

cannot be inferred from the event rate among available records without assumptions about why records are missing. The missingness process can depend on the event itself or on variables correlated with it.

In a synthetic service, suppose high-load periods both increase operational errors and cause telemetry to be dropped. An analysis using only complete logs may underrepresent the periods that matter most. More precise arithmetic on the retained data does not correct the selection process.

NAZA's proposed record distinguishes unavailable, stale, invalid, and explicitly negative observations. These states can lead to different actions. A stale source certificate might block release of fresh key material. Missing risk telemetry might preserve a conservative maintenance schedule rather than imply that no risk exists.

The record should also preserve censorship caused by intervention. If a controller rotates a key immediately after a warning, the absence of a subsequent theft event is not direct evidence that the warning was false. The action may have changed the outcome. Chapters 28 and 29 make that causal issue explicit.

Handling missingness is therefore part of the research question. A study that promises performance under partial observation must declare which observation failures are allowed and how they affect both safety and availability.

<!-- PAGE 6 -->
## Confidence belongs to a procedure
Status: MIXED

A confidence statement refers to a statistical procedure under assumptions. It is not a free-floating percentage attached to a conclusion. The sampling rule, stopping rule, model family, and target quantity determine what the statement means.

Suppose a researcher repeatedly examines accumulating data and stops when an ordinary fixed-sample interval first excludes an inconvenient value. The resulting procedure is different from choosing the sample size in advance and inspecting once. A guarantee for the latter does not automatically apply to the former. Time-uniform confidence sequences provide a literature for procedures designed to remain valid across time under their stated assumptions. [S39]

For NAZA, this matters in entropy admission, risk calibration, and benchmark tuning. An adaptive source controller may inspect data until a block appears favorable. A candidate generator may repeatedly tune against a test set until its score improves. In both cases, the selection process is part of the evidence-generating procedure.

The proposed record includes whether an estimate came from a fixed design, a sequential design with an applicable theorem, or an exploratory analysis. Exploratory work is useful for forming hypotheses. It should not be relabeled as confirmatory merely because its final result is compelling.

A practical research distinction is between estimating a parameter and certifying an operational action. The first may tolerate broad uncertainty because it guides future study. The second may require a conservative bound because an incorrect action has immediate consequences. Using the same model output for both purposes can require different thresholds and validation.

The chapter does not prescribe one statistical method for every component. It requires that the method's guarantee match the procedure actually used. A numerical interval becomes trustworthy through that match, not through the typography or confidence language surrounding it.

<!-- PAGE 7 -->
## A worked provenance-sensitive decision
Status: DERIVED

Consider a synthetic controller deciding whether to perform a maintenance rotation. Let the disruption cost be 4 units. Let the loss from a preventable disclosure be 500 units, and assume rotation eliminates that particular loss in the model. If the estimated waiting risk is 0.02, the expected avoided loss is

$$
500(0.02)=10.
$$

Under those assumptions, rotation has a modeled net benefit of 6 units. The arithmetic alone does not establish the decision. The risk estimate's provenance and the assumption about intervention effectiveness matter.

Suppose the 0.02 value is a calibrated forecast for the same population and horizon. The model may support comparing the costs directly. Suppose instead it is the output of a hypothetical oracle scenario. The decision is then a result within that scenario, not evidence about the real service. If it is an operator's uncalibrated impression, assigning it the same quantitative status would be unjustified.

Now suppose rotation prevents only 20 percent of the relevant losses because persistent endpoint control remains. The avoided loss becomes 2 units, below the disruption cost. The preferred action changes even though the displayed waiting risk is unchanged. Chapter 22's state distinctions therefore enter the decision through action-specific outcomes.

This example illustrates why a risk record needs more than a single score. It needs the horizon, event definition, population, intervention model, costs, and source of each input. Those dependencies are the conditions under which the result can be interpreted.

The proposed NAZA interface would show the decision and its controlling assumptions together. It would also identify whether an action remains preferred across a reasonable range of inputs. A robust conclusion can be valuable even when no single probability estimate deserves many decimal places.

<!-- PAGE 8 -->
## Authentication does not establish truth
Status: DERIVED

Imagine a laboratory instrument signs a report stating that a source has 512 bits of private entropy. The signature verifies under the enrolled instrument key. This establishes that the report is attributable to that key under the signature scheme's assumptions. It does not establish that the instrument's model of environmental access is correct.

The distinction becomes especially important when the same key signs both observations and conclusions. A raw count, a test result, and a derived entropy certificate may appear in one authenticated object. Each has a different justification. The signature preserves their integrity as a package; it does not supply the missing derivation between them.

A concrete counterexample is an instrument configured with the wrong source identifier. It signs an accurate measurement of source A while labeling it as source B. The cryptographic origin is authentic, but the claimed interpretation is false. Stronger signatures would not repair the configuration error.

NAZA therefore separates authenticity, authorization, and evidential support. An authentic report may be unauthorized for the requested decision. An authorized reporter may still be mistaken. A supported claim may come from a source that the receiving system has not enrolled for operational use.

This separation does not diminish signatures. It identifies their proper role. They make provenance and accountability possible by binding statements to origins. The surrounding process must evaluate whether the origin is competent for the claim, whether the method applies, and whether the inputs match the present context.

The proposed evidence checker validates both the cryptographic envelope and the typed evidence content. It asks which statement was signed, what role the signer holds, and what conclusions that statement can support. A successful envelope check is the beginning of that evaluation, not its end.

<!-- PAGE 9 -->
## Evidence records also have a privacy cost
Status: PROPOSED

A detailed provenance record can reveal sensitive information. Source identifiers, collection times, intervention choices, and internal policy names may expose the structure of a system even when payloads remain encrypted. Evidence design therefore has to balance auditability with the observation model of Chapter 31.

A public digest is not always harmless. If a record can take only a few plausible values, an observer may compare their digests and infer which value was committed. A digest provides integrity properties under stated assumptions; it does not automatically conceal low-entropy content.

The proposed design separates a public commitment from protected evidence and a controlled disclosure path. The public record can establish that a particular evidence object existed at a stated point in the workflow. Authorized reviewers can later inspect the object and its dependencies. The exact commitment scheme and timing claims need their own arguments.

Minimization is also useful. A decision may require the fact that a certificate meets a threshold rather than every raw sample. However, removing details must not make the decision impossible to audit. The system should retain the necessary protected evidence even when it exposes only a narrow statement to the operational caller.

Access to evidence is itself an authority problem. A reviewer should receive the rights needed for the claim under review, with the same attention to scope and delegation applied to other capabilities. An audit role that silently grants access to all historical secrets would create a new concentration of risk.

The research target is therefore selective accountability: preserve enough evidence to challenge a decision while limiting unnecessary disclosure. This target connects provenance, capability design, and metadata policy. It cannot be evaluated by counting how many log fields the system produces.

<!-- PAGE 10 -->
## Exercise: follow the dependency
Status: DERIVED

**Exercise.** A report says that three independent agents confirmed a high key-theft risk. Agent A read an operator's note. Agent B summarized A's report. Agent C used the same operator note and A's summary. All three outputs are signed. The controller rotates a key, and no theft is observed afterward. What has been established, and what remains unknown?

**Answer.** The signatures can authenticate the recorded outputs under their cryptographic assumptions. The dependency graph shows one underlying operator report, not three independent observations. The agents may contribute different reasoning, but their agreement cannot be assigned an independence benefit merely from the count of outputs.

The absence of an observed theft after rotation is also ambiguous. The original report may have been mistaken, the rotation may have prevented a loss, the event may have gone unobserved, or the relevant risk may concern a longer horizon. The intervention and observation mechanisms must be included before using the outcome to assess the forecast.

The controller's action can still be reasonable under a conservative policy and stated costs. Reasonableness of action is different from confirmation of the underlying event. A policy may intentionally act on uncertain evidence when the potential loss is large and disruption is small.

A better record would preserve the operator note as IMPORTED, the agent reasoning as DERIVED or exploratory, the action taken, the observation window, and the limitations of subsequent telemetry. It would avoid changing the original note's status to MEASURED merely because several models repeated it.

The exercise illustrates the chapter's central practice: follow a claim backward until its empirical or assumed foundation is visible. The next chapter uses that practice to distinguish risk forecasting from the causal question of what an intervention would change.



# Chapter 28: Risk forecasts and causal interventions

<!-- PAGE 1 -->
## Define the event before estimating its probability
Status: PROPOSED

A forecast becomes interpretable when its event, population, horizon, and action context are fixed. The phrase key-theft risk is too broad by itself. It might refer to a private key already copied, a new disclosure during the next day, misuse of an old credential, or continued access through a compromised endpoint. These events can require different responses.

For a NAZA research model, let Y_h(a) indicate a new unauthorized acquisition of an active key during horizon h under policy a. The policy includes what happens after the current decision, not merely the first operation. A daily rotation followed by immediate reconnection is different from isolation, independent credential replacement, and delayed activation.

Historical exposure remains a separate state. Retiring a key may end some of its usefulness without making a previous copy disappear. A forecast about new acquisition should not silently claim that historical disclosure has been reversed.

The proposed query record therefore contains a snapshot identifier, event definition, horizon, policy description, observation cutoff, and model version. These fields make it possible to determine whether a prediction still applies after the system changes. An old forecast attached to a new snapshot is not current evidence merely because its signature remains valid.

This chapter develops ordinary forecasting before introducing the impossible oracle in Chapter 29. Ordinary forecasts are estimates based on observations and assumptions. Their usefulness can be assessed through calibration, decision loss, and sensitivity to distribution changes.

The target is modest but valuable: a prediction should mean the same thing to the model, the controller, and the evaluator. If those three components use different event definitions, even a statistically impressive score may support the wrong operational decision.

<!-- PAGE 2 -->
## A score needs a probability interpretation
Status: DERIVED

A numerical score is not automatically a probability. A model may produce a ranking, a distance from a reference pattern, or a transformed confidence value. Treating a score of 0.8 as an 80 percent event probability requires a justified mapping and validation for the relevant population.

One way to inspect that interpretation is to group forecasts with similar stated probabilities and compare their outcomes over repeated cases. If predictions near 0.2 occur in 100 suitable independent cases and about 20 events are observed, that is compatible with calibration at that resolution. Finite samples still have uncertainty, and independence and observation quality must be examined.

Calibration does not require each individual forecast to be followed by the event. A probability describes a distribution of outcomes under the model. Conversely, one correct dramatic prediction does not establish calibration. A forecast system may produce rare striking successes while being systematically overconfident.

A controller also needs probabilities for the actions it can choose. A well-calibrated estimate of risk under the current maintenance policy may not apply after a policy change. The intervention can alter both event frequency and what is observed.

A proposed NAZA interface distinguishes raw score, calibrated probability estimate, uncertainty account, and decision recommendation. Each transformation records its model and dependencies. This avoids hiding an arbitrary threshold behind the language of certainty.

The separation also helps troubleshooting. If a decision performs poorly, the cause may be a bad score ranking, a poor calibration map, an incorrect intervention model, or unsuitable costs. A single high or low display obscures those possibilities.

The research objective is therefore not to maximize the visual drama of the signal. It is to make the signal's probabilistic meaning testable and to connect that meaning to the decision that follows.

<!-- PAGE 3 -->
## Work through the base rate
Status: DERIVED

Assume a synthetic population in which the event prevalence is one in ten thousand. A detector has 99 percent sensitivity and 99 percent specificity in that same population. Sensitivity is the probability of a high signal given an event; specificity is the probability of a low signal given no event.

For prevalence pi, sensitivity s, and specificity c, Bayes' rule gives

$$
\Pr(Y=1\mid H=1)=
\frac{s\pi}{s\pi+(1-c)(1-\pi)}.
$$

Substituting pi = 0.0001 and s = c = 0.99 yields approximately 0.00980392, or 0.980392 percent. The apparently impressive sensitivity and specificity do not imply that most high signals correspond to events when events are this rare.

Expected counts make the result tangible. Among one million hypothetical cases, 100 contain the event. The detector identifies 99 of them. Among the 999,900 cases without the event, one percent produce high signals: 9,999 false positives. Thus 99 of 10,098 high signals correspond to events.

These are population expectations under stipulated rates, not guaranteed sample counts or measurements of NAZA. If the rates shift with the population, the calculation must change. If events are imperfectly observed, the estimated sensitivity and specificity may themselves be biased.

The operational conclusion also depends on costs. A low positive predictive value does not automatically make a detector useless. A cheap, low-disruption action can be justified by a small risk of a very costly event. Conversely, an expensive disruptive response may be unsuitable even for a reasonably accurate detector.

The important lesson is to carry the base rate into the decision. A report that presents only sensitivity and specificity leaves out a quantity that can dominate the interpretation of a high signal.

<!-- PAGE 4 -->
## Score probabilities without rewarding certainty alone
Status: DERIVED

For a binary outcome Y and predicted probability q, a simple squared-error score is

$$
B(q,Y)=(q-Y)^2.
$$

Brier's work is an early primary source for evaluating probability forecasts through such scores. [C02] The following derivation explains why the score has a useful property in a fixed Bernoulli model.

If the true event probability is p, expected score is

$$
\mathbb{E}[B]=p(1-q)^2+(1-p)q^2.
$$

Expanding gives $p-2pq+q^2$. Its derivative with respect to q is $2(q-p)$, so the minimum occurs at q = p. Under this model, reporting the true probability minimizes expected squared error. The derivation does not establish that a model knows p or that a finite evaluation sample is representative.

For a concrete example, take p = 0.1. Always predicting q = 0.1 gives expected score 0.09. Predicting q = 0, despite sounding decisive, gives 0.1. Predicting q = 0.5 gives 0.25. The score rewards an accurate probability rather than confidence for its own sake.

A research evaluation should still inspect more than one aggregate. Two models can have the same average score while behaving differently on high-cost cases, under population shifts, or near an action threshold. Decision loss and calibration by relevant strata remain useful.

Intervention creates another complication. The observed outcome may follow the action chosen because of the forecast. A score intended to assess waiting risk cannot be computed naively from outcomes after preventive action. The target policy and outcome-generation process must match.

NAZA can use probability scores as part of an evaluation program, provided the score's target and sampling design are stated. They are measurements of forecast performance under that design, not certificates of cryptographic security.

<!-- PAGE 5 -->
## Calibration and useful discrimination differ
Status: DERIVED

A forecaster that always predicts the population event rate can be calibrated while providing little information about which cases deserve attention. Suppose the event rate is 0.01 in a stable synthetic population. A constant forecast of 0.01 may match the long-run frequency exactly. It does not distinguish a particular higher-risk case from a lower-risk one.

Now imagine a population divided equally between two known groups with event probabilities 0.002 and 0.018. The overall rate remains 0.01. A group-aware forecast can preserve calibration while offering more useful discrimination. Whether that distinction improves decisions depends on costs and available actions.

For instance, if an action becomes worthwhile only above risk 0.015, the constant forecast never selects it. The group-aware forecast selects it for the second group. That can reduce expected loss if the group probabilities and intervention effect are correct. It can also create harm if the group labels are stale or the intervention model is wrong.

This example motivates evaluating calibration, resolution, and decision consequences separately. A ranking metric can show useful ordering without accurate probabilities. A probability score can improve while leaving the action policy unchanged. An action policy can improve because of better cost modeling even if the forecasts stay the same.

The proposed NAZA research record therefore includes the forecast distribution, relevant subgroup behavior, uncertainty, and the action threshold. It avoids announcing one universal accuracy percentage as the complete result.

Population definitions are especially important for rare events. A model evaluated on a deliberately enriched collection of incidents may have useful discrimination but require recalibration before its output is interpreted as a probability in ordinary operations. The change in base rate must be explicit rather than hidden inside a reused confidence display.

<!-- PAGE 6 -->
## Association can recommend the wrong intervention
Status: DERIVED

Consider a synthetic maintenance dataset with two risk groups. High-risk nodes are rotated more often because operators already suspect trouble. Among 100 high-risk nodes, 80 rotate and 20 wait. Among 100 low-risk nodes, 20 rotate and 80 wait. Suppose rotation halves risk within each group: from 0.20 to 0.10 in the high-risk group and from 0.02 to 0.01 in the low-risk group.

Expected events among rotated nodes are 8 plus 0.2, giving 8.2 events per 100. Expected events among waiting nodes are 4 plus 1.6, giving 5.6 per 100. A naive comparison finds more events after rotation even though rotation helps within both groups.

The reason is the selection process. Rotation is associated with prior risk. The observed conditional event rate among rotated nodes is not the same quantity as the event rate under an intervention that assigns rotation to the target population.

Structural causal models and potential-outcome methods provide formal languages for distinguishing these questions and stating the assumptions needed for identification. [C01] The NAZA proposal uses that distinction without claiming that observational logs alone identify every intervention effect.

A research model can stipulate the group risks and intervention effects, as this example does, then study controller behavior. An operational estimate needs evidence supporting those assumptions or an appropriate experimental design. Merely collecting more rows of the same confounded data does not automatically solve the identification problem.

This example also warns against interpreting correlations between frequent key rotation and incidents as evidence that rotation causes incidents. The reverse inference can be equally unjustified. The decision process that selected the action must be part of the analysis.

<!-- PAGE 7 -->
## Specify the whole intervention
Status: PROPOSED

The action named rotate can hide several different policies. One policy generates a new traffic key while retaining the same authentication credential. Another replaces the identity credential through an independent authority. A third creates a new node but imports an old compromised state. Their outcomes can differ even if the interface presents the same verb.

An intervention description should specify timing, scope, dependencies, and completion criteria. It should identify which keys change, which old credentials remain accepted, which resources enforce retirement, and how delayed messages are treated. Chapter 24's generation fence is part of this description.

Let a be a complete policy over the horizon rather than a single instantaneous command. The quantity of interest becomes the event probability under that policy, including its reactions to later observations. This avoids comparing a detailed recovery policy with an underspecified waiting action.

For a synthetic study, the intervention can be defined by a state machine. The model might state that rotation refreshes traffic secrecy only after a clean endpoint contributes fresh material, while endpoint recovery additionally repairs the trust path. These are assumptions to be examined, not results inferred from the action names.

A query should also state what happens if the intervention fails. Does the node remain isolated, continue under an old credential, or enter an unavailable state? Ignoring failure branches can make an action appear safer and cheaper than the actual policy.

The proposed benefit of complete interventions is comparability. A forecast from one model can be compared with another only when they refer to the same action semantics. Otherwise, disagreement may reflect different definitions rather than different estimates.

This discipline prepares the oracle model in Chapter 29. Even a stipulated perfect oracle cannot answer an ambiguous intervention question precisely until the question itself has been made definite.

<!-- PAGE 8 -->
## Learn from outcomes changed by the controller
Status: PROPOSED

A preventive controller changes the data it later receives. If every high-risk warning triggers an effective intervention, many high-risk cases may end without the event. Treating those outcomes as evidence that the warnings were false can train the next model in the wrong direction.

The research record must preserve the action actually taken and the policy under which the outcome occurred. It should distinguish a forecast of the observed policy from a forecast of a counterfactual waiting policy. The latter outcome is generally not directly observed for the same case.

This does not make evaluation impossible. It means the evaluation question must be designed carefully. A simulator with stipulated structural equations can expose both branches, but that comparison remains a result within the simulator. A real study may use suitable randomization, natural variation, or identification assumptions, each with its own limitations.

A proposed NAZA evaluation separates three layers: predictive performance under the deployed policy, estimated effects of interventions, and the loss of the complete controller. Improvement in one layer does not automatically establish improvement in the others.

For example, a conservative controller may lower event frequency while reducing the amount of informative variation available for future model fitting. That can be an acceptable tradeoff. It should be recorded rather than interpreted as proof that the original risk disappeared from the environment.

The same issue affects labels for endpoint compromise. A remediation action may remove the evidence needed to reconstruct a prior state. The absence of a later artifact does not establish that no earlier compromise existed. Evidence preservation and privacy constraints must be considered explicitly.

The proposed system therefore learns from a history of observations and actions, with uncertainty about unobserved branches retained. It does not rewrite prevented events into confirmed false alarms.

<!-- PAGE 9 -->
## Convert forecasts into a declared loss
Status: PROPOSED

A forecast becomes actionable through a loss model. Let c(a) be the cost of action a and q(a) its estimated event probability over a fixed horizon. For a simple event loss L, a decision rule can compare

$$
J(a)=c(a)+Lq(a).
$$

This expression assumes that the relevant consequences can be represented by one event and one loss. More complex cases may need separate terms for downtime, historical exposure, persistent compromise, and irreversible effects. The model should make those distinctions before selecting a preferred action.

Consider synthetic actions with costs 0, 3, and 12 units. Suppose their event probabilities are 0.04, 0.015, and 0.002, and L = 500. Expected losses are 20, 10.5, and 13 units. The middle action is preferred under these assumptions, even though the third has the lowest event probability.

This example illustrates why minimizing risk alone is not the complete control objective. It also illustrates why costs should not be invented after seeing which action a model favors. A sensitivity analysis can show how the decision changes as L or the action costs vary.

Authorization remains a hard constraint. The minimization occurs over the permitted action set. A forecast does not grant access to a new resource or authorize a credential replacement that the controller otherwise cannot perform.

A proposed research study reports both the chosen action and the margin separating it from alternatives. If small plausible changes in q reverse the ranking, the decision is fragile. If one action dominates across a reasonable range, the result is more robust.

Chapter 30 examines how much additional information can improve this decision under an ideal model, and why acquiring information can still have a negative net value after cost and delay.

<!-- PAGE 10 -->
## Exercise: choose and explain
Status: DERIVED

**Exercise.** A synthetic controller has two permitted actions. Waiting costs nothing and has estimated event probability 0.03. Rotation costs 2 units and has estimated probability 0.01. Event loss is 200 units. The risk estimates were learned from logs in which operators preferentially rotated nodes they considered suspicious. What action does the simple calculation prefer, and what qualification is essential?

**Answer.** The declared arithmetic gives waiting loss 6 and rotation loss 4, so rotation is preferred within the supplied model. The margin is 2 units. However, the estimates must be interpreted as intervention probabilities before they support that causal decision. Conditional event rates from the selected observational groups may not equal the probabilities under an intervention applied to the current node.

The essential qualification is therefore the identification assumption or evidence connecting the logs to the target policies. Without it, the calculation is a conditional scenario analysis. It can motivate further study, but it does not establish that rotation will reduce loss by the displayed amount in the actual system.

Now suppose rotation changes only the traffic key while a persistent endpoint compromise exposes every replacement. The model's rotation probability may be inappropriate for that state. The correct action comparison needs the state distinctions of Chapter 22 and a separate recovery intervention.

A good decision record would state the event, horizon, permitted actions, costs, probability provenance, and unresolved causal assumptions. It would also identify whether a conservative policy independently requires rotation because of credential age.

The exercise ties together forecasting and control. A useful number is one whose meaning survives the transition from data to model to action. The next chapter explores a deliberately stronger hypothetical source of information while preserving the same requirement for precise questions.



# Chapter 29: The hypothetical future oracle

<!-- PAGE 1 -->
## Give the speculative sentence a contract
Status: ASSUMED-IMPOSSIBLE

The user-facing research sentence is preserved exactly:

signal high if key theft risk exists in our quantum simcaster futuretuned casting

A sentence this ambitious needs a precise interpretation before it can support equations. The word risk requires an event, a horizon, and a probability model. The word high requires a decision rule. The reference to a future must distinguish the outcome under waiting from the outcome after a preventive action.

This chapter grants a hypothetical information source with access beyond what the physical baseline has established. Its status is ASSUMED-IMPOSSIBLE throughout. The grant is an explicit axiom for counterfactual research, not an inference from quantum simulation, decoherence, or model-generated language. Nothing in the chapter reports an observed future-sensing capability.

The purpose is to ask a conditional question: if a controller received specified additional information, what could it improve, what would remain difficult, and which guarantees would still depend on ordinary enforcement? A useful oracle model does not erase all the system's other problems.

For example, perfect knowledge that a key will be acquired under waiting does not itself replace the key, repair an endpoint, or make a resource reject retired credentials. The action still needs authority and an effective implementation. Likewise, a forecast can be correct while the chosen response is too slow.

The speculative model is therefore deliberately narrow. It supplies intervention-indexed information to a controller whose permitted actions, entropy requirements, and resource fences remain fixed. Chapter 30 evaluates the value of that information. Chapter 35 places the branch beside an ordinary model so that the consequence of the extra axiom remains visible.

<!-- PAGE 2 -->
## State the extra axiom explicitly
Status: ASSUMED-IMPOSSIBLE

Let x denote the declared current snapshot, h a future horizon, and a a complete intervention policy. Let M_* be the stipulated true generative model and u_* the otherwise inaccessible hidden context. The hypothetical oracle returns

$$
O_h(x,\mathrm{do}(a))
=\Pr_{M_*}(Y_h(a)=1\mid x,u_*).
$$

The equation defines the capability being granted. It does not derive that capability from a physical process. The oracle is assumed to return the correct branch probability even when the physical baseline lacks the observations or model knowledge needed to identify it.

The model must specify which uncertainty remains after conditioning on u_*. If future exogenous variables remain random, the answer is a probability. If the axiom additionally fixes all relevant future exogenous variables in a deterministic structural model, the answer can be a zero-or-one outcome for each branch. These are different grants and should not be conflated.

An omniscient oracle is unnecessary and potentially destructive to the rest of the security model. The proposed interface concerns a limited family of event queries. It does not grant arbitrary access to private keys, source samples, or every counterfactual proposition about the world.

The action notation indicates intervention semantics rather than ordinary conditioning on observed behavior. Chapter 28's confounding example explains why those differ. Causal frameworks provide language for such branch questions, while the extraordinary access assumed here is an additional premise. [C01]

The scientific value of the chapter comes from keeping that premise isolated. If a simulation with the oracle performs better, the result measures the advantage of the stipulated information in that model. It supplies no evidence that the extra information can be acquired physically.

<!-- PAGE 3 -->
## Make the query an authenticated object
Status: PROPOSED

Even a hypothetical oracle needs a definite input. A practical research query can bind the snapshot digest, namespace, event definition, horizon, intervention version, policy constraints, and model identifier. The response binds those fields again, together with its value and provenance.

The query must specify what counts as an active key. A key may be retired for new sessions while remaining usable for a delayed message or a separate resource. If the event definition ignores that distinction, two reviewers can interpret the same answer differently. Chapter 19's protected cohort and Chapter 24's enforcement boundary supply the needed context.

Interventions also need versioned semantics. A rotation policy that replaces only traffic state is different from one that repairs authentication through an independent authority. An answer for the first policy cannot be reused for the second merely because both are displayed as rotate.

The proposed query object prevents ambiguity; it does not make the oracle physically real. Authentication would establish the origin and integrity of a response under its assumptions, while the correctness of the response remains part of the oracle axiom.

For a synthetic study, query records can be generated from the model's state and checked against the simulator's branch evaluator. A mismatch reveals an implementation error in the experiment or a violation of the stipulated oracle contract. It does not refute or confirm the possibility of physical future access.

This typed interface also supports controlled ablations. Researchers can replace the response source with an ordinary forecast, a shuffled signal, or an adversarial value while leaving all other query fields and permitted actions fixed. The comparison then identifies what changed: the information source, rather than the event definition or the controller's authority.

<!-- PAGE 4 -->
## Avoid a self-referential alarm
Status: DERIVED

A perfect alarm about the actual final outcome can become inconsistent when its own output determines an action that reverses that outcome. The problem is not that all prediction is impossible. It is that a particular collection of exact requirements may have no joint solution.

Consider a Boolean toy model. O is the alarm, A the preventive action, and Y the final event. Suppose the controller acts exactly when the alarm is high, and the action perfectly prevents the event while waiting guarantees it. Then

$$
A=O,\qquad Y=1-A.
$$

If the oracle is additionally required to report the actual final event exactly, O = Y. Combining the equations gives

$$
O=1-O.
$$

No Boolean value satisfies this equation. The premises cannot all hold together in that toy model.

The repair is to ask about specified branches. The oracle can say that the event occurs under waiting and does not occur under rotation. The controller then chooses rotation. The absence of an event after acting does not contradict the warning about the waiting branch.

A forecast of probability can also be coherent when its semantics and feedback are modeled explicitly. The contradiction above concerns a deterministic exact-outcome alarm with a particular reversal rule. It should not be generalized into a sweeping claim about every predictive system.

NAZA's hypothetical interface therefore names the intervention in the query. The high signal is usually defined from the waiting branch, while the decision compares the available action branches. This structure allows prevention and warning to coexist without requiring a statement about one branch to remain true of another.

The example is useful because it exposes an ambiguity before any elaborate simulator is built. A precise impossible assumption can be studied; an internally inconsistent contract cannot yield a coherent experiment.

<!-- PAGE 5 -->
## Work through a branch table
Status: ASSUMED-IMPOSSIBLE

Suppose a synthetic oracle supplies three event probabilities for the same snapshot and horizon: 0.08 under waiting, 0.03 under ordinary rotation, and 0.004 under full recovery. These are stipulated values for the example. They are not measurements or forecasts for an actual service.

Let the action costs be 0, 5, and 20 units, and let the event loss be 1,000 units. The simple expected-loss comparison is

$$
J(a)=c(a)+1000\,O_h(x,\mathrm{do}(a)).
$$

Waiting has loss 80, rotation 35, and recovery 24. The controller selects recovery under the stated model and permitted action set.

Now reduce the event loss to 200 while holding the branch probabilities and action costs fixed. The losses become 16, 11, and 20.8. Rotation is now preferred. Perfect branch probabilities do not remove the need to specify consequences and costs.

The example also shows that a high warning is not a complete action recommendation. Waiting risk may be high while the available interventions offer little improvement, or an effective intervention may be prohibitively costly. The controller needs action-specific outcomes and a declared objective.

If full recovery is not authorized for this controller, it is excluded from the minimization. The oracle's superior information does not create an additional capability. A separate authorized workflow might request approval or route the decision to a different actor, but that authority transition needs its own model.

A useful experimental comparison keeps the costs and action set fixed while changing the information source. Otherwise, an oracle-assisted controller can appear better merely because it was allowed to take actions denied to the baseline. The apparent value of information would then include an unacknowledged value of extra authority.

<!-- PAGE 6 -->
## Exact outcomes and exact probabilities differ
Status: DERIVED

A probability oracle need not identify which random outcome will occur in one realized case. Suppose it correctly reports an event probability of one half. Repeating the same question with the same information does not logically force the answer to become zero or one. The remaining randomness is part of the model.

An exact-outcome oracle grants more. It identifies the realized value under a specified branch after the relevant exogenous state has been fixed. Comparing these two oracles as if they were interchangeable would exaggerate the capability of the first.

A simple decision example illustrates the distinction. Suppose waiting costs zero and incurs a loss of 10 if an event occurs. Prevention costs 4 and eliminates the event. With a correct probability of one half, prevention has loss 4 and waiting expected loss 5, so prevention is selected. An exact-outcome oracle could prevent only in cases where the event would occur, giving expected cost 2 under the stipulated equal mixture.

The difference is conditional value of more detailed information. It does not imply that the outcome oracle is physically available. It also assumes the intervention can still be applied after receiving the information and before the event's relevant deadline.

Time matters. A perfect warning delivered after the irreversible effect has occurred may have little preventive value. A less accurate warning delivered early enough can be more useful under the actual action constraints. A complete oracle contract therefore includes response timing.

The proposed research program should compare separate capability tiers: ordinary forecast, exact branch probability within a stipulated model, and exact branch outcome under a stronger axiom. Each tier receives its own provenance label and evaluation. Combining their results under one vague phrase such as future intelligence would obscure the assumption responsible for the improvement.

<!-- PAGE 7 -->
## Freshness limits the use of an answer
Status: PROPOSED

An oracle answer belongs to a query snapshot. If the endpoint state, key lineage, policy, or allowed intervention changes, the answer may no longer apply. Even a stipulated correct answer can become irrelevant when used outside its stated context.

A simple example is a response about a key that has since been retired. The event probability for unauthorized acquisition of that key may remain mathematically meaningful, but it may no longer answer the operational question about active access. Conversely, a new key created on a compromised endpoint can face a different risk from the one evaluated before creation.

The proposed interface therefore has an explicit validity rule. A response can be consumed only if the relevant snapshot fields and action semantics still match, or if a proved transformation justifies carrying it forward. A timestamp alone does not establish that match.

A response may also be superseded by new evidence. The system should retain the old answer for audit while marking which decisions used it. Replacing the displayed value without preserving the prior dependency would make later evaluation difficult.

The ordinary freshness machinery remains important. A signature on an old response authenticates an old assertion. A nonce can bind a response to a request, but a fresh wrapper around stale underlying state does not make that state current. Chapter 24 develops this distinction for witnesses.

For the impossible-oracle branch, the simulator can deliberately test stale-answer misuse. Change the state after a query, then attempt to use the old answer. The correct controller should reject or re-evaluate the decision according to its contract.

This experiment tests the controller's discipline, not the oracle's physical possibility. It is useful because systems can misuse even correct information when the identity and scope of that information are not preserved.

<!-- PAGE 8 -->
## Information cannot grant authority or entropy
Status: PROPOSED

The hypothetical oracle supplies information to the controller. It does not supply permission to act. The permitted action set remains determined by authenticated policy and the capability rules of Chapter 15. This boundary must hold even if the oracle output is adversarial, malformed, or absent.

The same separation applies to entropy. A warning can cause the controller to request a fresh source block, but it cannot increase the certificate attached to an existing block. Private entropy is assessed against the specified side information. If an oracle response reveals information about that block, the entropy analysis must include the response rather than treating it as free additional randomness.

For a classical source X and additional side information O, the relevant quantity becomes

$$
H_{\min}(X\mid E,O).
$$

The observation O can make guessing easier. A speculative capability that reveals arbitrary private state would undermine ordinary secrecy assumptions. The proposed oracle interface is consequently narrow and its outputs belong in the adversary model whenever they are observable.

This creates an important composition question. A risk signal might influence which source block is selected or when collection stops. Even if the signal does not directly reveal the block, the resulting selection transcript can matter for the entropy certificate. The stopping and conditioning rules of Chapter 10 still apply.

A robust controller treats all prediction sources as untrusted with respect to authority expansion. It can use an answer to choose among already permitted actions, subject to fixed checks. It cannot accept a new capability merely because the answer recommends one.

The research target is graceful degradation: if the oracle is removed or replaced with arbitrary values, the controller may lose efficiency or availability, but its basic authority and entropy-admission invariants should remain intact.

<!-- PAGE 9 -->
## Four worlds expose the added assumption
Status: PROPOSED

A useful study places the same controller architecture in four declared worlds. The null world uses absent or shuffled risk signals. The physical-model world uses ordinary observations and forecasts under stated limitations. The oracle world adds the stipulated intervention-indexed information. The adversarial world supplies stale, corrupted, or misleading signals.

The worlds should share workloads, permitted actions, costs, and enforcement rules wherever the comparison intends to isolate information value. Changing several dimensions at once makes attribution difficult. If the oracle world receives faster resources as well as better information, its lower loss cannot be credited entirely to the oracle.

The null world is especially important. A complicated controller may outperform a weak baseline simply because it rotates more often or spends more resources. Matching those costs can reveal whether the prediction contributes anything beyond extra maintenance.

The adversarial world tests safety properties that should not depend on prediction quality. An arbitrary high value must not authorize an unpermitted action, credit entropy, or bypass a generation fence. Failure here refutes the controller boundary even though the oracle's ideal definition remains untouched.

The oracle world can establish only conditional results. If a branch evaluator returns probabilities inconsistent with the stipulated model, the experiment is incorrect. If the controller behaves suboptimally despite correct values, the decision procedure needs work. Neither outcome supplies evidence for or against an actual future-sensing device.

The proposed report therefore presents the four worlds separately. It names the added assumptions and records which gains disappear when they are removed. This structure lets speculative reasoning remain ambitious without merging its conclusions into the physical baseline.

Chapter 34 gives a broader evaluation framework. Here, the central test is whether the extra axiom has a visible and isolated role.

<!-- PAGE 10 -->
## Exercise: repair the oracle requirement
Status: DERIVED

**Exercise.** A proposed requirement says: “The oracle must always signal high exactly when a key theft will actually occur. The controller must always prevent the theft whenever the signal is high.” Assume theft occurs when the controller does nothing, and prevention is perfect. Explain the problem and write a coherent alternative.

**Answer.** Under these assumptions, a high signal causes prevention, making actual theft false. A low signal causes no action, making actual theft true. Requiring the signal to equal the actual outcome therefore produces the Boolean contradiction derived earlier. The requirement needs a different referent.

A coherent alternative asks whether theft would occur under a fully specified waiting policy for the given snapshot and horizon. The controller can receive a high warning for that branch and choose a different branch in which theft does not occur. The warning remains correct about the branch it describes.

The alternative should also specify whether the oracle returns a probability or a deterministic branch outcome, when the answer arrives, and which hidden information the axiom grants. A positive decision threshold is an operational policy; it differs from the literal claim that any nonzero risk exists.

Finally, the response should bind the query identity and preserve ASSUMED-IMPOSSIBLE provenance. The selected action still requires authorization, fresh entropy where appropriate, and effective resource enforcement. The oracle cannot satisfy those obligations merely by predicting a favorable outcome.

The exercise illustrates how careful semantics can rescue a useful counterfactual research question from an inconsistent slogan. It does not convert the hypothetical capability into a physical one. The next chapter asks how to measure the value of the stipulated information while keeping that distinction intact.



# Chapter 30: Information value and adversarial signals

<!-- PAGE 1 -->
## Better information is useful only through decisions
Status: PROPOSED

A forecasting system can become more accurate without changing the action a controller takes. Conversely, a modest improvement near an important threshold can have a large effect on loss. The value of information therefore depends on the decision problem, not just on a forecast's statistical score.

Let D be the information already available, Z an additional observation, and L_a the loss under action a. Without Z, the controller chooses the action with the smallest expected loss conditional on D. With Z, it can choose a different action for each observed value. The comparison must use the same allowed actions and the same loss model.

This chapter develops that comparison for ordinary signals and the hypothetical oracle. The calculations are deductions within declared models. They are not estimates of the value of a real future-sensing mechanism.

Information can also cost time, energy, privacy, or operational effort. A detailed source inspection may delay a protective action. A query may reveal sensitive context to another service. A controller may spend substantial resources processing a signal that rarely changes its decision. These costs belong in the evaluation.

The proposed NAZA research objective is to identify where additional information genuinely changes the preferred authorized intervention and whether the improvement survives acquisition costs and model uncertainty. This objective avoids treating every new signal as automatically beneficial.

A good study begins with a strong baseline. If the existing policy already takes the same action in every relevant state, a new signal may have no decision value even when it is perfectly accurate. The research question then shifts: should the action set, costs, or service objective change, or is the information simply unnecessary for this task?

<!-- PAGE 2 -->
## Derive the nonnegative ideal value
Status: DERIVED

Under a correct joint model, optimal decisions, unchanged actions, and costless observation, additional information cannot increase the minimum expected loss. The controller can always ignore the new observation and take the previously optimal action.

A formal expression for the ideal value is

$$
V(Z\mid D)=
\min_a\mathbb{E}[L_a\mid D]
-\mathbb{E}_Z[\min_a\mathbb{E}[L_a\mid D,Z]\mid D].
$$

To see why this is nonnegative, let a_0 minimize the first term. For each value of Z, the minimum conditional loss is no greater than the loss of taking a_0. Averaging preserves that inequality. The law of total expectation then returns the original expected loss of a_0.

The reasoning is short because the premises do substantial work. The controller must be allowed to ignore Z. The action set cannot shrink merely because a query was made. The model must assign the correct conditional losses. The comparison excludes the cost of obtaining the observation.

The result does not say that a real decision procedure always benefits from more data. A constrained or miscalibrated procedure can respond poorly. Nor does it say that an observation should be acquired at any price. Net value subtracts acquisition and delay costs.

The distinction is useful for the oracle branch. The ideal value provides an upper benchmark for the gain from the stipulated information under the model. A practical controller may achieve less because of computational limits, response delays, or action constraints.

An experiment should therefore report at least two quantities: the model's ideal information value and the realized loss of the proposed controller within the simulation. The gap between them identifies decision-procedure limitations rather than limitations of the information source itself.

<!-- PAGE 3 -->
## A worked perfect-information example
Status: DERIVED

Consider a synthetic state H that is harmful with probability 0.1 and harmless otherwise. Waiting costs zero in the harmless state and 100 units in the harmful state. Prevention costs 10 units in either state and eliminates the event. Before receiving any new information, waiting and prevention both have expected loss 10.

A perfect state observation allows the controller to prevent only when H is harmful. Its expected loss is

$$
0.1(10)+0.9(0)=1.
$$

The ideal value of that observation is therefore 9 units. This is the maximum gain available from perfect state information in this particular action and loss model. It is not a universal value for perfect forecasts.

Now raise the prevention cost to 120. Waiting remains preferable in both states because even the harmful-state loss is only 100. Perfect information then has zero decision value: the optimal action never changes. The observation can still be interesting scientifically, but it does not improve this decision.

Alternatively, suppose prevention is unavailable for the harmful state because the required resource is unreachable. Knowing the state may again fail to improve the immediate action. Better information cannot substitute for an unavailable intervention.

The example explains why a forecast evaluation should include the available action set. A model can identify a problem accurately while offering little operational benefit under current constraints. That result may motivate a different recovery mechanism, but it should not be reported as if prediction alone solved the problem.

In NAZA, this distinction separates the future-oracle branch from the recovery architecture. The oracle concerns information. Fresh-key establishment, independent authentication repair, and resource fencing determine which protective actions can actually work.

<!-- PAGE 4 -->
## Work through an imperfect signal
Status: DERIVED

Use the same synthetic decision problem: harmful state probability 0.1, waiting loss 100 in that state, and prevention cost 10. Suppose a signal has sensitivity 0.8 and specificity 0.9. The probability of a high signal is

$$
0.1(0.8)+0.9(0.1)=0.17.
$$

The harmful-state probability after a high signal is 0.08 divided by 0.17, approximately 0.4706. After a low signal it is 0.02 divided by 0.83, approximately 0.0241. Prevention is worthwhile when the conditional harmful-state probability exceeds 0.1, because its cost is 10 and the event loss is 100.

The signal-informed policy therefore prevents on high and waits on low. Prevention occurs in 17 percent of cases, contributing expected cost 1.7. Harmful cases missed by the signal occur with probability 0.02, contributing expected loss 2. The total is

$$
1.7+2=3.7.
$$

Relative to the baseline loss of 10, the ideal value of this imperfect signal is 6.3 units. The perfect-state observation from the previous page had value 9, so the imperfect signal leaves a 2.7-unit gap under the stipulated model.

These numbers are expectations, not guaranteed outcomes in a finite trial. Their validity depends on the signal rates applying to the target population and on prevention having the assumed effect.

If acquiring the signal costs 6.5 units per case, its net benefit becomes negative despite the positive ideal information value. A rational controller under this loss model would decline the query.

This example gives a complete chain from prevalence through posterior probabilities to actions and expected loss. Omitting any link can turn a statistically attractive signal into an operationally misleading recommendation.

<!-- PAGE 5 -->
## Delay can consume the value of knowledge
Status: PROPOSED

Information often arrives after a delay. If an intervention has a deadline, a highly accurate late answer may be less useful than a rough early one. The decision model must include the time at which the observation becomes available and the time required to act.

Let T_Z be observation delay and T_A action completion time. A protective action may be effective only when their sum precedes the event's relevant deadline. A proposed model can therefore assign action-specific loss conditional on both information and timing, rather than treating the forecast as instantly usable.

A simple synthetic example illustrates the issue. Suppose an event would occur in five minutes, recovery takes four minutes, and a perfect diagnosis requires two minutes. Waiting for the diagnosis makes timely recovery impossible. An immediate conservative recovery can succeed under the stipulated timing model even though it begins with less information.

This does not establish that immediate action is always best. An unnecessary recovery may be costly, and the diagnosis may support a faster targeted action. The point is that information value depends on the full policy, including when the query is made and which actions remain feasible afterward.

NAZA's proposed query contract records response timing and expiry. A controller cannot treat a stale perfect answer as equivalent to an early one. Its evaluation should report loss caused by delayed information separately from loss caused by inaccurate information.

The same principle applies to consensus and fencing. A risk warning may be early, but the system may still require time to replace credentials, establish fresh state, and enforce retirement at resources. The information system and the recovery system share a deadline without becoming the same mechanism.

The research target is a timing-aware comparison that measures the value of an observation after all required actions and delays are included.

<!-- PAGE 6 -->
## An adversarial signal changes the question
Status: PROPOSED

The ideal value theorem assumes a correct joint model and optimal use of information. An adversarial signal may violate both premises. It can be stale, selectively missing, or deliberately correlated with the controller's weakest decision region. The controller's safety boundary should not rely on the signal being benevolent.

NAZA separates hard invariants from decision efficiency. A bad signal may cause unnecessary maintenance or missed opportunities. It must not grant new authority, increase an entropy certificate, or bypass a resource fence. Those properties belong to the fixed contract, independently of forecast quality.

The proposed adversarial evaluation changes the signal source while preserving the allowed actions and ordinary checks. Researchers can test constant high, constant low, delayed, shuffled, and selectively corrupted signals. The aim is to identify how loss and availability degrade and whether any hard invariant is violated.

A useful distinction is between bounded and unbounded adversaries. A study might allow corruption of at most a declared fraction of observations, or arbitrary values during a fixed outage window. A result under one budget should not be generalized to unrestricted manipulation.

The controller can also reserve a baseline policy for missing or invalid information. For example, a scheduled age ceiling may remain in force even when risk telemetry is unavailable. This policy preserves a known maintenance bound without claiming that the missing signal implies safety.

The research goal is not to make every malicious signal harmless in every metric. An attacker who controls information can often impose cost. The goal is to state which properties remain invariant, which losses are bounded under the model, and which failures are unavoidable without stronger observation assumptions.

<!-- PAGE 7 -->
## Compare decision loss and forecast quality
Status: DERIVED

A forecast can improve its average probability score while producing the same actions. Suppose all relevant probabilities remain below a prevention threshold. Better calibration within that range may reduce squared error but leave the controller's decisions unchanged. The immediate decision value can be zero even though the forecast is statistically better.

The opposite situation can occur near a threshold. A small correction that moves a subset of cases from just below to just above the threshold can change actions and reduce loss substantially. The effect depends on the costs and on whether those corrected probabilities are accurate.

Let x be the observed decision context and let L(a,x) be the true model's conditional expected loss under action a. Regret compares the same authorized actions:

$$
R(a,x)=L(a,x)-\min_b L(b,x).
$$

Expected regret measures the loss from the decision rule within that model. A comparator using hidden realized states would be clairvoyant and must be labeled separately. Regret differs from calibration error: a forecast can be poorly calibrated in irrelevant regions while making good decisions for one cost structure, yet perform poorly when costs change.

A proposed evaluation therefore reports both forecast diagnostics and decision outcomes. The former helps explain how the model represents uncertainty. The latter shows whether that representation supports the intended task. Neither should be used as a universal replacement for the other.

This distinction also limits claims of generality. A model tuned for one event loss and disruption cost may not remain useful for a different service. The research record should state the cost range over which its actions remain competitive.

For the hypothetical oracle, regret can isolate a controller defect. If correct branch probabilities are supplied and the controller still chooses a dominated authorized action, the loss is attributable to the decision procedure or its constraints. That is an informative result even though the oracle itself remains an assumed capability.

<!-- PAGE 8 -->
## Protect the evaluation from repeated tuning
Status: PROPOSED

A candidate generator can repeatedly adapt to the scenarios used to judge it. Over time, an evaluation set can become part of the training process even if no conventional model training occurs. The generator sees failures, revises candidates, and learns which patterns the evaluator rewards.

This adaptation is useful for development. It becomes misleading when the same scenarios are later presented as untouched evidence of generalization. The research record should distinguish development cases, regression cases, and held-out cases. Once a held-out case is revealed and influences a revision, it changes category.

The proposed NAZA study predeclares a family of scenarios and the unit of independence. Cases sharing the same underlying state, random seed, or incident schedule should not be counted as independent replications merely because they produce several plots.

Repeated evaluation also needs a stopping rule. A project that tests many candidates and reports only the best observed result can exaggerate performance through selection. Sequentially valid methods or a final independent evaluation can address particular designs under their assumptions; the record must state which procedure was used. [S39]

The benchmark should include strong feasible baselines. For daily rotation, that means matching the allowed decision times and average cost, not comparing a flexible controller with an unnecessarily weak schedule. For entropy admission, it means accounting for testing and seed costs. For traffic shaping, it means including delivery and idle overhead.

The scientific objective is a comparison that another team could reproduce without knowing which candidate the original team hoped would win. Predeclared metrics, complete result reporting, and preserved counterexamples help achieve that objective.

No benchmark results are claimed here. This page specifies the evidence needed before a later experiment can support a performance claim.

<!-- PAGE 9 -->
## Independent randomness has zero information value
Status: DERIVED

Suppose a daily random draw U is conditionally independent of every action's relevant loss given the existing information D. The draw may randomize a policy, but it does not reveal which action is better in the current state.

Under this independence assumption,

$$
\mathbb{E}[L_a\mid D,U]=\mathbb{E}[L_a\mid D]
$$

for every allowed action a. Substituting into the ideal value expression makes the two terms equal, so the information value is zero.

This result does not say that randomization is never useful. Randomized policies can serve other purposes in a specified adversarial model, such as making a schedule less predictable. The point is narrower: independent random numbers are not evidence about a hidden state simply because an unusually high draw feels significant.

A study of scheduling unpredictability must model the adversary's observations and adaptation. It should compare policies with the same age limits, cost, and availability constraints. Chapter 21 shows that random lifetime variation can increase residual exposure under an independent-time disclosure model. Another adversarial timing model can pose a different question.

The proposed NAZA controller therefore separates signal value from policy randomization. A high risk forecast and a high random draw are different typed inputs. Both may influence a permitted maintenance decision, but only the former claims information about the event under its model.

This distinction is especially important for the user's original daily randomizer concept. The randomizer can be part of a scheduling policy with a hard ceiling. Its output should not be reinterpreted as a theft detector without a justified dependence on evidence.

The separation makes the proposal testable. It asks what randomization changes in the declared interaction model instead of assigning significance to the magnitude of an independent draw.

<!-- PAGE 10 -->
## Exercise: price an observation
Status: DERIVED

**Exercise.** In the worked imperfect-signal example, the baseline expected loss is 10 units and the signal-informed loss before query cost is 3.7. A query costs 4 units and introduces a delay that adds an expected 1 unit of loss. Should the controller acquire the signal under the supplied model? What if the delay cost is uncertain between 1 and 4?

**Answer.** With a delay cost of 1, the total signal-assisted loss is 3.7 plus 4 plus 1, or 8.7. This is 1.3 units below the baseline, so acquisition is preferred under the stated assumptions. The result includes both acquisition and timing costs.

If delay cost ranges from 1 to 4, the total ranges from 8.7 to 11.7. The decision is no longer robust across that interval. A worst-case criterion would decline the query. A probabilistic criterion would need a justified distribution for delay cost. The correct conclusion is sensitivity to an unresolved input, not a universal recommendation.

Now suppose the signal can recommend actions outside the controller's authority. Those actions remain unavailable. The information-value calculation must minimize over the authorized set, even if an unrestricted optimizer would achieve lower loss.

Finally, replacing the signal with an independent random draw does not preserve the 3.7 loss. That value depended on the signal's relationship with the harmful state. A random draw with the same high-signal frequency supplies a different experiment.

The exercise brings together the chapter's three boundaries: information has value through decisions, acquisition has costs, and better knowledge does not change permission. These boundaries remain in place for the hypothetical oracle. They are what allow the speculative branch to be compared fairly with an ordinary physical-model controller.



# Chapter 31: Metadata leakage and traffic shaping

<!-- PAGE 1 -->
## Define what the observer sees
Status: PROPOSED

Payload encryption protects a particular part of a communication system. An observer may still see when traffic begins, how much is sent, which endpoints communicate, and how the pattern changes after an action. A metadata claim must therefore specify the observer's view rather than treating encrypted bytes as an invisible channel.

For a first NAZA model, consider a passive observer of one client connection. The observer sees packet lengths, directions, and timestamps, but not endpoint memory. This is narrower than an observer who sees several network locations or controls a relay. Results under the first model do not automatically cover the second.

The secret may be an activity class, such as whether a maintenance booklet was used during a time window. Public context includes only facts genuinely declared public. Moving a destination or schedule into public context can make a leakage measure smaller, but it also changes the claim. The decision must be visible.

Research systems such as Loopix explicitly study traffic-analysis resistance with cover traffic and timing mechanisms under specified adversary models. [S20] NAZA's proposal is to make the metadata contract part of the same design record that carries authority and entropy requirements.

The objective is not a universal promise that no observer can learn anything. It is a bounded statement about particular secrets and observations, with cost and delivery requirements. Such a statement can be tested or challenged.

The rest of the chapter uses simple synthetic channels to illustrate the issues. They are explanatory models, not performance results for an implemented network. Their purpose is to show why packet padding, cover traffic, and batching need a joint analysis rather than a decorative layer of random-looking data.

<!-- PAGE 2 -->
## Measure leakage under a declared distribution
Status: DERIVED

Let S be a secret activity variable, Z public context, and Y the observable traffic transcript. A distribution-dependent leakage measure is conditional mutual information:

$$
\mathcal{L}=I(S;Y\mid Z).
$$

This quantity measures how much the observation reduces uncertainty about S on average under the specified joint distribution. It is not a universal guarantee over every possible distribution, nor is it the same as differential privacy.

For a sequence of observations, the chain rule gives

$$
I(S;Y_{1:H}\mid Z)=
\sum_{t=1}^{H}I(S;Y_t\mid Y_{<t},Z).
$$

The conditioning matters. A packet that adds little information in isolation can become revealing after an earlier pattern is known. Conversely, repeated copies of the same observation do not necessarily add independent information.

A synthetic example is a uniformly distributed activity bit S. If the sender emits one fixed-size encrypted cell exactly when S is one, the observation reveals S perfectly. The leakage is one bit even though the cell's payload is confidential and its length is constant.

This example defeats a common shortcut: equalizing message lengths does not hide the distinction between sending and remaining silent. The activity model must include idle intervals and the rule that starts transmission.

A proposed NAZA metadata certificate would state the distribution family, observer, secret, public context, and claimed bound. It would also state whether the bound is mathematical, estimated from simulation, or merely a target. A small classifier score is not a substitute for such a definition.

The measurement becomes useful when its assumptions are explicit. Without them, a number of leaked bits can appear precise while describing a different observer or a different secret from the one the application cares about.

<!-- PAGE 3 -->
## Padding protects one feature at a time
Status: DERIVED

Padding can reduce information carried by message length, but its effect depends on the bucket scheme and the source distribution. Mapping lengths to a small set of buckets still reveals which bucket was selected. If different activities usually occupy different buckets, substantial information can remain.

Suppose two equally likely activities produce payloads of 100 and 400 bytes. Padding both to 512 bytes removes this length distinction in the simplified model. Padding to the next multiple of 128 produces lengths 128 and 512, which still distinguish the activities exactly. The padding cost alone does not establish the privacy gain.

Timing and count remain separate. If one activity sends one 512-byte cell and the other sends four, the observer can still distinguish them from count. If both send four cells but one begins immediately and the other after a predictable delay, timing may reveal the class.

This motivates a joint observation model. A padding policy should be evaluated against the full declared transcript, not only a histogram of final message sizes. Reverse traffic, acknowledgments, retries, and errors can reintroduce distinctions that the forward payload formatting removed.

The proposed booklet format can make some costs easier to account for. It knows the committed chunk count and total length before admission. That information can support bounded transmission scheduling. It does not automatically hide the booklet's size or the time at which it becomes ready.

A useful counterexample test changes one activity while holding encrypted content opaque and examines every allowed observable. If any included feature identifies the activity beyond the claimed bound, the metadata claim fails in that model.

The research question is therefore which combination of padding and scheduling meets the specified privacy target at an acceptable cost, rather than whether padding exists somewhere in the stack.

<!-- PAGE 4 -->
## A complete wire-cost example
Status: DERIVED

Consider a synthetic one-minute communication window with one 512-byte cell sent each second. Each cell has 32 bytes of framing and 480 bytes available for payload or cover. The fixed calendar produces 60 cells and 30,720 wire bytes.

Suppose useful content totals 4,096 bytes. It occupies nine payload slots: eight full 480-byte slots and one containing 256 useful bytes. Padding in the final data slot is 224 bytes. The remaining 51 slots contain 24,480 cover bytes, and framing totals 1,920 bytes.

The accounting closes:

$$
4096+224+24480+1920=30720.
$$

With useful bytes U, padding P, cover C, and framing F, overhead is

$$
\eta=\frac{P+C+F}{U}.
$$

For this example, eta is 6.5, meaning overhead is 650 percent of useful content and total wire volume is 7.5 times useful volume. The numbers describe a stipulated schedule, not a recommended configuration.

During an idle window, U is zero and the ratio is undefined. The system still sends 30,720 bytes under the fixed calendar. Reporting only an average ratio over busy windows would hide that idle cost.

The example also assumes the calendar begins independently of the secret activity and remains in force for the declared window. If transmission starts only when useful content arrives, the start time can reveal activity despite the fixed cells afterward.

A fair comparison must include delivery constraints. A policy that discards content or delays it beyond the service requirement can achieve a low apparent traffic cost by failing the task. Chapter 34's matched-baseline discipline applies here as strongly as it does to key rotation.

<!-- PAGE 5 -->
## Scheduling creates a latency budget
Status: DERIVED

A slotted calendar adds waiting time. If an arrival is uniformly distributed within a slot interval Delta and the next eligible slot begins service, the mean phase wait is Delta divided by two. Additional backlog and multi-slot messages contribute further delay.

Under a declared simple service model, a decomposition is

$$
\mathbb{E}[D]=\frac{\Delta}{2}+\mathbb{E}[Q]
+\Delta\mathbb{E}[n-1]+D_0.
$$

Here Q is backlog waiting after the first eligible slot, n is the number of slots needed by the message, and D_0 covers the remaining service, propagation, and processing delay. The terms must be defined to avoid counting the same delay twice.

For a synthetic example with Delta = 0.2 seconds, mean Q = 0.3 seconds, n = 4, and D_0 = 0.05 seconds, mean delay is 1.05 seconds. This arithmetic assumes the stated arrival phase and service structure. It is not a general queueing result for arbitrary traffic.

Mean rate alone does not establish a latency-tail guarantee. Bursty arrivals can create large queues even when long-run useful demand is below average capacity. A study promising a 99th-percentile delay must model bursts, service variability, and drop behavior.

Traffic shaping can also interact with recovery. A large post-quantum contribution may require several slots before a fresh epoch becomes usable. Reducing visible burst size can therefore lengthen the recovery interval. Chapter 20 treats the delivery side of that tradeoff.

The proposed metadata policy should report both privacy and service metrics. A low leakage estimate accompanied by unbounded delay is a different result from a bounded-delay design. The Pareto comparison in Chapter 33 keeps these consequences visible.

<!-- PAGE 6 -->
## A randomized cover example
Status: DERIVED

Let S be an equally likely binary activity. Suppose the observable Y indicates whether a cell is sent during a window. In a synthetic randomized policy, the sender transmits with probability 0.8 when S is one and with probability 0.2 when S is zero.

The marginal transmission probability is one half. The entropy of Y is therefore one bit. Conditional on either activity value, the binary entropy is h_2(0.2), approximately 0.721928 bits. Thus

$$
I(S;Y)=1-h_2(0.2)\approx0.278072.
$$

The policy reduces leakage relative to the deterministic send-if-active channel, but it does not eliminate it. The observation still shifts the probability of activity. This exact calculation applies to the specified single-window distribution.

Repeated windows need a joint model. If activity persists across windows, an observer can combine observations. If cover choices are correlated, the independent-window calculation does not apply. A per-window number should not be multiplied or averaged without accounting for those dependencies.

The example also leaves delivery unspecified. If the active case contains real content, failure to transmit in a window may delay it. A complete policy must state whether content is queued, dropped, or sent through another path. That choice changes both utility and observations.

The proposed research use of such toy channels is diagnostic. They expose a precise leakage mechanism and show which assumptions would be needed for a broader claim. They are not substitutes for an end-to-end traffic model.

A candidate can be rejected when its declared bound is already false in a small exact model. Surviving that model is a useful first step, but it does not establish resistance against a stronger observer with additional traffic features.

<!-- PAGE 7 -->
## Classifiers reveal lower bounds, not universal safety
Status: MIXED

A successful classifier can show that an observer extracts useful information from traffic. If a model distinguishes activities well on a valid evaluation set, the claimed indistinguishability deserves scrutiny. The result is evidence of a leakage route under the tested conditions.

An unsuccessful classifier has a weaker implication. It may lack suitable features, training data, computational resources, or the right model family. Failure to learn a distinction does not establish that the distinction is absent. A universal upper bound requires a mathematical argument under a specified observation model or another justified form of evidence.

The evaluation should therefore report exactly what the classifier saw and what it attempted to predict. A result based on packet lengths alone says little about a model that also observes timing and endpoints. Training and test separation must also respect shared sessions and users; otherwise, apparent performance may reflect memorized context.

NAZA can use classifiers as counterexample generators. Their role is to find patterns the proposed metadata policy did not adequately conceal. A discovered pattern becomes a concrete challenge to the observation contract or shaping mechanism.

The same principle applies to failed attack searches in symbolic models. Absence of a found counterexample is different from a completed proof when the procedure can return unknown. Chapter 26 makes that distinction explicit for protocol verification.

A useful report combines exact small-model analysis, declared empirical tests, and unresolved observer capabilities. It resists the temptation to translate one weak classifier's accuracy into a grand anonymity claim.

The proposed metadata budget remains a theorem target until its upper-bound argument is supplied. Empirical evidence can refine the model, discover omissions, and estimate performance, but its logical reach must remain visible.

<!-- PAGE 8 -->
## Include starts, stops, and failure responses
Status: PROPOSED

A shaping policy can hide the interior of a communication interval while exposing its boundaries. Starting a cover schedule immediately after a sensitive action reveals the action time. Stopping when a task finishes can reveal duration. A policy that conceals only the middle packets may therefore miss the most informative observations.

The proposed NAZA observation map includes activation, suspension, overflow, and shutdown behavior. It also includes reverse traffic. An acknowledgment pattern can reveal how many useful cells were received even if forward traffic has a fixed shape. Retransmissions after loss can disclose which cells mattered unless the protocol's model accounts for them.

Failure paths deserve the same attention as successful paths. A malformed or stale booklet may produce a different response size or delay. Those differences can be acceptable if declared public, but they cannot be omitted from a claim that promises to hide the corresponding distinction.

Resource constraints complicate the policy. A device may stop cover traffic when its battery is low or its connection is expensive. Those conditions can correlate with activity. A realistic model should state when shaping guarantees hold and how the system behaves outside that regime.

The research goal is not to conceal every environmental fact at unlimited cost. It is to make the protected interval and leakage exceptions precise. A bounded window with explicit start assumptions may be a useful guarantee, provided it is not advertised as continuous unobservability.

A proposed experiment should therefore include idle periods before and after the useful task, network interruptions, and capacity overflow. Testing only a cropped segment of steady-state traffic can produce an attractive result while excluding the events that reveal the secret most clearly.

<!-- PAGE 9 -->
## Couple metadata policy to authority
Status: PROPOSED

Traffic shaping consumes resources. A cover policy can spend bandwidth, energy, storage, and queue capacity even when it carries no useful payload. Those costs should be authorized and bounded like other effects.

The palette descriptor can therefore include a shaping profile and a resource allowance. A booklet that requests protected delivery may reserve both useful transmission capacity and the cover cost needed by its declared metadata policy. Copying the booklet must not create a second independent cover allowance from the same parent grant.

This connection makes a tradeoff explicit. A narrow authority budget may be incompatible with a strong continuous shaping schedule. The system should reject the requested combination or offer a weaker declared profile, rather than silently exceeding the budget or weakening privacy.

A proposed optimization compares shaping policies pi over a declared model family M:

$$
\min_\pi\sup_{m\in\mathcal{M}} I_m(S;Y^\pi\mid Z).
$$

The minimization is subject to delivery, latency, bandwidth, energy, and drop constraints. Those constraints exclude degenerate policies such as transmitting nothing or delaying all content indefinitely.

The optimization is a research formulation. Solving it requires a tractable model family and a justified leakage measure. A finite simulation can compare candidates but does not automatically solve the worst-case problem over every model in M.

The benefit of coupling metadata to authority is conceptual consistency. NAZA already treats command effects as bounded and accountable. Traffic introduced for privacy is also an effect, with a purpose and cost. Giving it an explicit budget makes the overall system easier to reason about and prevents an apparently protective feature from becoming an unbounded resource consumer.

<!-- PAGE 10 -->
## Exercise: find the omitted observation
Status: DERIVED

**Exercise.** A proposed channel pads every message to 1,024 bytes and sends exactly ten cells after each authorized booklet arrives. A classifier given only cell sizes cannot identify which of two activities occurred. One activity produces booklets every minute; the other produces one booklet per hour. What claim is supported, and what must change before a broader metadata guarantee is justified?

**Answer.** The result supports only a narrow observation about the tested size feature and classifier. The arrival frequency and burst timing remain highly informative. An observer who sees the full transcript can distinguish the activities from the number and spacing of ten-cell bursts.

A broader claim needs an observation map including timing, count, start events, and reverse traffic. The policy may require a calendar independent of booklet arrivals, with appropriate cover during idle intervals. That change introduces bandwidth and latency costs, which must be counted and compared with service requirements.

The study should also state whether the observer sees the endpoint continuously. If the observation window is cropped around each burst, it may intentionally exclude the distinguishing frequency. Such a model can be useful for a narrow question, but its scope must be reported.

Finally, the failure of one classifier is not an upper bound on leakage. A simple exact counterexample based on the visible frequency already defeats a broad indistinguishability claim.

This exercise shows why metadata belongs in the architecture rather than in a final cosmetic layer. The application schedule, booklet admission policy, and network behavior jointly determine what an observer sees. The next chapter turns to a different frontier: whether an unopened quantum encoding can support a carefully scoped cancellation guarantee.



# Chapter 32: Unopened keys and certified deletion

<!-- PAGE 1 -->
## A different kind of quantum functionality
Status: MIXED

A quantum contribution to NAZA need not be a claim of a larger key space or a faster randomizer. It can instead provide a different lifecycle property. The proposal in this chapter concerns a future key that has been prepared and delivered in an unopened form, with a later choice between release and cancellation.

Quantum encryption with certified deletion is established research. An appropriate quantum ciphertext can support a classical deletion certificate, with security defined even when the decryption secret is disclosed afterward. [S17] The proposed NAZA integration uses that functionality as one component of a pre-positioned key lifecycle. It does not modify the source construction or claim a completed composition theorem.

Imagine a recipient that may need a booklet key tomorrow. The sender prepares a fresh key K_B and places it in a suitable quantum capsule. The recipient receives the capsule while a separate opening secret S remains withheld. If the operation proceeds, S is released. If it is canceled, the recipient follows the deletion protocol and returns evidence before S is disclosed.

The attractive possibility is a useful cancellation window before opening. The difficult questions concern auxiliary classical information, release ordering, hardware assumptions, and the exact meaning of accepted deletion evidence.

This chapter keeps the scope narrow. Cancellation does not erase a key already learned, a plaintext already read, or a sender's retained classical copy. Ordinary bulk ciphertext remains subject to its computational security assumptions.

The research objective is to determine whether the quantum functionality composes with the surrounding authority and lifecycle rules. That objective is distinct from claiming that a cloud connection or conventional SSH session already supplies the required quantum state handling.

<!-- PAGE 2 -->
## Model the capsule lifecycle
Status: PROPOSED

The proposed lifecycle has distinct states: prepared, held unopened, opened, canceled with accepted evidence, and unresolved. These states describe the controller's justified view, not merely a convenient display. A failed or missing deletion certificate does not become a successful cancellation because the requester intended to cancel.

The opening secret S and the future booklet key K_B have different roles. S unlocks the capsule under the selected quantum scheme. K_B protects or authorizes some later classical operation. Confusing the two can make the lifecycle appear to retire a key when it has only retired one delivery route.

Preparation includes generating K_B under the entropy-admission assumptions and recording which copies exist. The sender necessarily handles the key in this simple proposal. The threat model must therefore say whether the sender is trusted, when its state may be exposed, and what erasure is assumed.

Holding the capsule unopened preserves the intended cancellation branch only while S remains undisclosed according to the source protocol's timing condition. Opening ends that branch's guarantee. Subsequent deletion may still be operationally useful, but it is not the same security claim.

Cancellation involves more than a user-interface state change. The controller must receive and verify the required evidence and record the result. Its authority to request cancellation and its evidence-verification method belong to the contract. A signed cancellation request is not a deletion certificate.

The proposed state machine also includes ambiguity. A lost response, stale record, or uncertain release history can leave the controller unable to justify either opened or canceled status. Maintaining an unresolved state is preferable to inventing certainty. Chapter 24's witnessed history and Chapter 27's provenance rules can help preserve the distinction.

<!-- PAGE 3 -->
## Preserve the accepted-event guarantee
Status: MIXED

The security definition matters as much as the word deletion. In the source research, the relevant distinguishing experiment includes both acceptance of the deletion evidence and the adversary's later output. It does not simply condition on a possibly rare accepted certificate and promise the same error afterward. [S17]

Let A denote accepted deletion evidence and G a later adversary output. A representative accepted-event bound has the form

$$
|\Pr_0(A=1,G=1)-\Pr_1(A=1,G=1)|\leq\epsilon.
$$

The subscripts identify two challenge worlds. The exact worlds, adversary, and disclosure schedule must match the selected construction's definition.

Suppose, for a synthetic probability calculation, that acceptance has the same probability q in both worlds. Dividing the displayed difference by q yields a conditional distinguishing gap bounded by epsilon divided by q. If epsilon is one millionth and q is one ten-thousandth, the resulting conditional bound is 0.01. The rare acceptance event amplifies the conditional ratio.

If acceptance probabilities differ between worlds, the same division is not sufficient. Their difference also affects conditional comparisons. This is why the original accepted-event formulation should be carried through the proposed composition rather than replaced by an intuitive slogan.

The arithmetic does not imply that the source construction has these particular parameters. It illustrates the logical distinction between an event-weighted guarantee and a conditional statement.

For NAZA, the evidence record should therefore preserve the acceptance rule, parameter choices, and exact claim being made. A display saying canceled must not silently imply a stronger security definition than the proof supplies. The operational state and the mathematical experiment need a documented relationship.

<!-- PAGE 4 -->
## Classical bulk ciphertext changes the experiment
Status: PROPOSED

The future key K_B may already protect classical data before the capsule is opened. That creates auxiliary information correlated with the capsule's hidden message. A theorem for a standalone capsule cannot automatically be imported into this larger experiment without checking what auxiliary information the theorem permits.

Suppose an adversary retains classical authenticated ciphertext under K_B and some known plaintext. Even if the quantum capsule is deleted, the classical ciphertext remains. Its resistance to key recovery depends on the classical scheme and the adversary's computational resources. Deleting the quantum encoding does not make the bulk encryption information-theoretic.

The proposed composition problem must therefore name the protected quantity. It may concern whether the capsule remains a useful route to learning K_B after accepted cancellation, whether the application plaintext remains computationally confidential, or whether a canceled booklet can still authorize effects. These are related but distinct questions.

The adversary's view includes metadata, transcripts, classical ciphertext, public commitments, and any retained sender state allowed by the model. Approximate uniformity of K_B from an extractor also needs to be accounted for. The source theorem's challenge experiment and the application's key distribution must be connected explicitly.

A tempting but unjustified shortcut is to add a capsule error term to an AES error term and declare the composition secure. Such a sum needs a reduction or a matching composition theorem. The required auxiliary-information argument is part of the research, not a formatting detail.

This difficulty makes the proposal interesting. It asks how a quantum lifecycle guarantee interacts with ordinary cryptographic uses of the same secret. The book treats that question as open for the proposed architecture. It does not claim that the surrounding classical system inherits every property of the standalone quantum component.

<!-- PAGE 5 -->
## Noise is an implementation parameter, not a certificate
Status: MIXED

A physical capsule must survive preparation, delivery, storage, and measurement well enough for the selected protocol's correctness and security conditions. Noise affects those conditions, but visible decoherence is not itself evidence of secure deletion.

Chapter 12 showed a model in which local mixedness increases while the environment gains information. That example explains why a device's apparent disorder cannot be used as a direct secrecy measure. The relevant adversary may have access to environmental records that the recipient does not observe.

Certified-deletion protocols use a specified relationship between quantum encoding, measurement, and verification. Their guarantees rely on the exact construction and parameter analysis. Replacing those operations with an arbitrary noisy process requires a new argument. The general phrase decoherence machine does not identify one.

For a NAZA research prototype, the hardware model would need to specify the state preparation, accessible environment, memory assumptions, measurement behavior, and classical authentication. Device characterization belongs to the evidence layer. A simulator that assumes ideal measurements supplies a result under that assumption, not a characterization of a physical device.

Correctness and security also differ. A noisy honest device may fail to produce acceptable evidence, reducing availability. A malicious strategy may attempt to preserve useful information while producing evidence. The protocol's security experiment must cover the latter, while its robustness analysis addresses the former under stated noise conditions.

The proposed evaluation should report both honest cancellation success and the declared adversarial guarantee. Improving acceptance rate by relaxing verification can change security. Those parameters must be analyzed together.

The research aim is controlled use of a specific quantum functionality. It is not to equate stronger physical disturbance with stronger cryptography.

<!-- PAGE 6 -->
## Order opening and cancellation
Status: PROPOSED

The release of S is a consequential event. If the recipient learns S while still holding a usable capsule, it may recover K_B before a later cancellation request arrives. A subsequent record saying canceled cannot reverse that knowledge.

The controller therefore needs an ordering rule that distinguishes opening from cancellation. A request to cancel should not race unnoticed with a release already in flight. The model must state which event constitutes disclosure of S and what evidence the controller has about that event.

A proposed conservative policy serializes the opening and cancellation decisions in an authenticated lifecycle record. Opening releases S and ends the unopened-cancellation claim. Cancellation with accepted evidence must precede any disclosure required by the source security experiment. An ambiguous history remains unresolved rather than being treated as successful cancellation.

Distributed timing complicates this rule. A sender may record that it has not yet received an opening acknowledgment even though S has already reached the recipient. An acknowledgment is evidence about communication, not the moment at which the recipient first learned the secret. The model must use a disclosure event rather than an acknowledgment surrogate.

The ordinary security components remain necessary. An attacker who can replace the capsule identifier, redirect the opening secret, or replay a certificate from another context can defeat the application binding even if the quantum primitive is sound. Identity, instance, purpose, and lifecycle version need canonical authentication.

The proposed research target connects the capsule's security experiment to this application ordering. It should identify exactly which histories qualify as unopened and which events terminate that status. Without that mapping, the interface may promise a cancellation guarantee in histories the underlying theorem never intended to cover.

<!-- PAGE 7 -->
## A counterexample from an already learned key
Status: DERIVED

Suppose a recipient legitimately opens a capsule, learns K_B, and writes K_B into a classical record. Later, the sender requests deletion of the quantum state. Even if the recipient destroys every remaining qubit, the classical record still contains K_B.

This is a direct counterexample to the broad claim that deleting the capsule erases all knowledge of its content. The narrower unopened-cancellation proposal avoids the counterexample by requiring the relevant evidence before disclosure of the opening secret. The distinction is a condition of the claim, not a minor implementation preference.

A similar issue arises at the sender. If the sender retains K_B in a backup, cancellation of the recipient's capsule does not erase that backup. The threat model must identify which party's future ability is constrained and which copies remain outside the claim.

The same reasoning applies to plaintext. A recipient that has already read a report can retain a classical description of it. No local cleanup operation on one device establishes that every remote copy has disappeared. Any stronger universal erasure claim would require assumptions far beyond the proposed protocol.

The example helps define useful scope. A canceled unopened capsule may prevent one future release path from being used after an accepted deletion event. That can matter operationally even though it does not solve universal erasure.

NAZA should therefore display separate states for capsule cancellation, application authorization retirement, and known historical disclosure. These states can move together in a well-designed workflow, but they are not logically identical.

A precise lifecycle can preserve a valuable limited guarantee. An expansive label such as total oblivion would obscure the remaining copies and make the system's evidence impossible to interpret honestly.

<!-- PAGE 8 -->
## A hardware-cost thought experiment
Status: DERIVED

A useful research model includes resource cost before choosing a protocol profile. Consider a deliberately simplified storage proxy in which a capsule uses N physical carriers and every carrier must survive independently until the operation. Let each carrier survive with probability p. The all-survive probability is

$$
p^N.
$$

For p = 0.999 and N = 1,000, this is approximately 0.3677. A high per-carrier survival probability can therefore produce a much lower whole-object success probability under this strict model.

This calculation is not a parameter estimate for a certified-deletion construction. Real protocols may tolerate noise, loss, coding, and different failure correlations. The example shows why a resource model must connect component behavior to the application's success criterion.

Correlated failures can change the result further. A shared outage may remove many carriers together, while an error-correcting design may tolerate a declared fraction of independent losses. The appropriate model depends on the selected construction and hardware assumptions.

The proposed NAZA evaluation would count preparation, transmission, storage duration, measurement, classical evidence, and retries. It would report the useful unopened window during which both opening and cancellation remain feasible under the chosen profile.

The cost comparison should include a conventional alternative. If delayed delivery of an ordinary key achieves the application's practical goal at far lower cost, the quantum capsule needs a distinct justified benefit, such as a particular pre-positioning requirement. The value cannot be inferred from the presence of quantum hardware alone.

This thought experiment encourages a research question that is both ambitious and measurable: under which operational constraints does pre-positioned quantum cancellation offer a useful functionality unavailable from the chosen classical baseline?

<!-- PAGE 9 -->
## State the composition target before selecting hardware
Status: CONJECTURE

The proposed theorem target begins with a complete application experiment. A fresh K_B is generated under a declared entropy criterion. It is encoded in the selected certified-deletion scheme. The adversary receives the permitted auxiliary classical information and quantum state, produces evidence, and later receives S according to the required schedule.

The target then specifies what should remain hidden or unusable after the accepted event. If the claim concerns application confidentiality, the adversary's computational resources and the bulk encryption assumptions must be included. If it concerns authorization, the resource's generation fence and capability checks must be included.

The experiment must also account for sender exposure and instance binding. A valid certificate for one capsule cannot cancel another. A response associated with an old policy cannot silently establish cancellation under a different release rule.

Only after this experiment is defined can a reduction attempt to use the standalone capsule theorem. The research may discover that additional conditions are needed, that the useful guarantee is weaker than first imagined, or that the proposed auxiliary information makes the desired statement unattainable.

A concrete falsifier is an allowed strategy that obtains an accepted deletion event and exceeds the declared distinguishing or authorization budget while all premises hold. An opened-capsule control is useful experimentally, but it does not refute a theorem that explicitly excludes prior opening.

The theorem target is therefore a composition question, not a hardware specification disguised as a proof. Hardware selection should follow the required operations and robustness parameters of a construction whose model matches the intended claim.

This ordering can save effort. It avoids building an impressive physical demonstration only to discover that its observable success event does not support the application's desired security statement.

<!-- PAGE 10 -->
## Exercise: classify three cancellation histories
Status: DERIVED

**Exercise.** Consider three synthetic histories. In the first, the recipient returns accepted deletion evidence before S is disclosed. In the second, S is delivered before the evidence is produced, but the controller receives no opening acknowledgment. In the third, evidence is accepted for capsule A while the application record marks capsule B as canceled. Which histories can support the proposed unopened-cancellation claim?

**Answer.** The first is eligible for analysis under the selected source theorem, provided all its other premises and the application's composition obligations hold. Eligibility is not itself a completed application proof. Auxiliary classical information, key generation, and instance binding still require attention.

The second violates the required disclosure ordering. Absence of an acknowledgment does not establish that the recipient lacked S. A later cancellation record cannot justify the unopened claim for that history.

The third is an application-binding failure. Even sound evidence for A says nothing about cancellation of B unless a justified relation between the instances exists. The record must bind the exact capsule identifier, policy, recipient, and lifecycle version.

Now suppose classical bulk ciphertext remains in all three histories. Its confidentiality continues to depend on the relevant classical assumptions and the composed experiment. Accepted capsule deletion does not erase those bytes or turn their protection into an unconditional guarantee.

The exercise shows why quantum functionality and ordinary protocol discipline must be designed together. The physically unusual component does not remove the need for exact identities, event ordering, and honest claim boundaries.

The next chapter broadens this lesson. A system gains strength from the way its dependencies compose, and can lose that strength when several apparently separate mechanisms share one decisive failure.



# Chapter 33: Composition and shared failure dependencies

<!-- PAGE 1 -->
## The system is more than its strongest component
Status: PROPOSED

A secure primitive can be placed inside a system whose surrounding assumptions fail. A strong key exchange does not decide whether the peer identity was enrolled correctly. An authenticated booklet does not ensure that its external effect is committed once. A fresh key does not establish that the endpoint is healthy. Composition asks how these separate mechanisms support one declared system claim.

The central NAZA proposal is to make those dependencies explicit. The architecture joins entropy admission, cryptographic establishment, scoped authority, durable consumption, and enforced recovery. Each component has an interface and a set of premises. The system claim must connect them without silently assuming the conclusion at a boundary.

This perspective changes the meaning of advanced design. Adding more algorithms or more layers can create new independence, but it can also add state, complexity, and common dependencies. The relevant question is which failures are sufficient to defeat the protected property and which mechanisms actually separate those failures.

A dependency graph is a useful research representation. It can identify shared administrators, source families, libraries, credentials, storage services, and enforcement points. It cannot assign trustworthy probabilities merely from the number of nodes. The graph organizes assumptions; evidence must support the assumptions.

This chapter develops small exact examples and proposed analysis practices. It does not establish a complete composition theorem for NAZA. Its aim is to show what such a theorem and its supporting architecture would need to account for.

The most useful outcome may be a simpler design whose boundaries can be proved. Complexity is justified when it produces a specified benefit under a credible model, not when it makes the architecture difficult to describe.

<!-- PAGE 2 -->
## Distinguish control, data, and evidence edges
Status: PROPOSED

Not every dependency has the same meaning. A control edge says that one actor can change another component's behavior. A data edge says that one component receives information from another. An evidence edge says that one claim relies on another claim's justification. Mixing these edges in one unlabeled diagram can hide important differences.

For example, an entropy device may send data to a controller without granting the controller the ability to change its physical source. A shared administrator may control both devices even when their data paths are separate. Two security claims may rely on the same source characterization despite using different hardware units.

The proposed graph records edge type and scope. Administrative control can include configuration, software updates, credential recovery, and backup access. A key-custody design that separates ordinary operation but shares one recovery account has a significant common dependency.

Time also matters. A credential that once controlled a component may remain useful through old signatures or retained sessions. The graph should represent the validity horizon of control, not only the currently assigned role. Chapter 23's signing-key exposure window becomes an architectural dependency.

A node should be split when doing so changes the analysis. Treating an entire cloud service as one node can be too coarse to reveal independent enforcement. Treating every process as independent can be too fine when one host administrator controls them all. The correct granularity follows the claim being evaluated.

A useful graph review asks how an adversary could cross each edge under the permitted model. If an edge exists only as an assumption of organizational independence, the report should say what evidence would support or refute it.

The graph then becomes a disciplined map of possible shared failures rather than a decorative collection of security components.

<!-- PAGE 3 -->
## Analyze minimal failure sets
Status: DERIVED

Consider an illustrative system whose confidentiality can fail through endpoint exposure, transcript-binding failure, or simultaneous failure of two cryptographic lanes. Its failure condition is

$$
F=F_E\vee F_B\vee(F_1\wedge F_2).
$$

The minimal failure sets are the endpoint event alone, the binding event alone, and the pair of lane failures. Adding a second lane changes one part of the expression but leaves the first two sets intact.

This model is deliberately simple. It assumes that the two lanes are combined by a construction with the intended robustness property and that the listed events accurately describe the system's failure conditions. An arbitrary concatenation of secrets does not justify the expression.

The useful architectural question is whether a proposed change removes or enlarges a minimal failure set. Independent endpoint custody might change F_E into a more demanding condition for a particular operation. Stronger transcript binding might address F_B. Adding a third algorithm affects only the cryptographic portion unless it also changes those dependencies.

A minimal set is not a probability. A one-event set can be extraordinarily difficult to realize, while a multi-event set can be easy if its events are correlated. Ranking sets requires an explicit model of adversary capabilities and costs.

The graph can also reveal recovery dependencies. If repairing the endpoint requires a credential stored only on that endpoint, the recovery path may share the same failure that triggered recovery. An independent trust anchor can change that structure.

The proposed NAZA analysis therefore reports minimal failure sets together with their assumptions and recovery implications. It avoids converting the count of components into a fictional security-bit total. The benefit of the analysis is clarity about where additional diversity would actually matter.

<!-- PAGE 4 -->
## A common cause can dominate the numbers
Status: DERIVED

Suppose a synthetic architecture has a common administrative failure with probability 0.01 over a stated period. If that failure does not occur, two cryptographic lanes fail independently with probability 0.001 each. Under this stipulated model, overall failure probability is

$$
0.01+0.99(0.001)(0.001)=0.01000099.
$$

Ignoring the common cause would produce a product of one millionth for the two lanes. The neglected dependency dominates the actual expression by roughly four orders of magnitude. These probabilities are invented for illustration, not estimates of any real platform.

Even without a named common cause, marginal probabilities do not determine joint failure. If two events each have probability 0.01, perfect correlation gives joint probability 0.01. Independence gives 0.0001. Mutually exclusive events can have joint probability zero. A product requires a justified independence premise.

This calculation parallels the evidence example in Chapter 27. Separate labels, interfaces, or vendors do not by themselves establish independent failure mechanisms. The relevant question is what can cause both components to fail under the declared adversary model.

A proposed analysis can use conditional dependence rather than a simplistic independent model. It might condition on host compromise, shared source failure, or credential-recovery control, then analyze residual events within each branch. The resulting model is more explicit, although its probabilities still require evidence.

When evidence is weak, interval or scenario analysis may be more honest than a precise point estimate. Researchers can ask whether a proposed benefit survives a plausible range of common-cause probabilities.

The purpose is not to prove that diversity is useless. It is to identify the conditions under which diversity produces the claimed benefit and the shared failures that deserve more attention.

<!-- PAGE 5 -->
## Import a combiner theorem exactly
Status: MIXED

Robust combination is a cryptographic property of a particular construction under a particular experiment. Published work on hybrid KEMs and authenticated key exchange distinguishes component assumptions, adversary interfaces, and quantum capabilities. [S07] A research design should import the exact theorem it intends to use rather than assume that any mixture of algorithms inherits the same result.

The surrounding protocol still matters. Identity enrollment, negotiation, transcript encoding, rejection behavior, and key confirmation can affect the system claim. A combiner theorem about a shared secret does not automatically authorize an application action or prove the freshness of a remote resource.

A simple correlation example shows why informal combination can fail. Let S_1 be a uniform string and set S_2 equal to S_1. Both marginals are uniform, yet

$$
S_1\oplus S_2=0.
$$

Marginal appearance is insufficient. The allowed correlation and malicious-component behavior must match the theorem's assumptions.

Quantum models also require precision. A proof with classical oracle queries does not automatically establish security when the adversary can query an idealized public function in superposition. Conversely, a standard-model quantum result should not be described as requiring a random oracle merely because other constructions use one.

The proposed NAZA suite manifest binds the exact construction, parameters, encoding, roles, and required components. Changing one of these fields creates a new object for review. The manifest supports reproducibility; it does not replace the proof.

The design goal is resilience through justified diversity. Its practical value depends on the common-dependency analysis as well as the cryptographic theorem. Two robustly combined lanes running inside one persistently compromised endpoint still face the endpoint problem identified on the previous pages.

<!-- PAGE 6 -->
## Authentication diversity needs enrollment diversity
Status: PROPOSED

Requiring multiple signatures can preserve an authentication condition when one required credential remains unforgeable under a matching model. The application must specify exactly which signatures are required, which identities they represent, and what statement they bind. A fallback that accepts fewer signatures changes the claim.

The signatures should cover the same canonical context: roles, peer identities, selected suite, parameters, transcript, and relevant lifecycle versions. Otherwise, authentic statements about different contexts may be assembled into an unintended decision.

Enrollment is a separate dependency. If one compromised administrator can replace every public key in the roster, multiple verification checks may all accept attacker-enrolled identities. The strength of each signature algorithm does not repair the roster's trust boundary.

The same issue appears in recovery. Replacing a stolen authentication credential through a request authenticated only by that stolen credential may fail to establish a new trusted identity. An independent anchor or independent reverification is needed for the stronger recovery claim described in Chapter 19.

A proposed NAZA review therefore examines the complete credential lifecycle: enrollment, ordinary use, rotation, revocation, recovery, and historical-signature acceptance. Independence during ordinary signing can disappear during account recovery or backup restoration.

The quorum analysis of Chapter 23 also applies. Approval authenticity does not by itself establish that two conflicting approvals cannot exist. Honest intersection, non-equivocation, durable state, and a relevant corruption horizon are additional premises. Consensus protocols address ordering through a fuller set of rules than signature collection alone. [S13]

The architectural target is a chain of trust whose independent assumptions remain independent across the entire lifecycle. Counting signatures on one message is only one visible part of that chain.

<!-- PAGE 7 -->
## Look for circular recovery assumptions
Status: DERIVED

A recovery argument can become circular when the mechanism used to establish fresh trust depends entirely on the trust that was lost. The circularity may be hidden by different names for the same credential or control path.

Consider a synthetic system in which a node's identity key is stolen. The recovery procedure asks the node to sign a new public key using the old identity key. That procedure can establish continuity under the old credential, but it cannot by itself distinguish the legitimate owner from an adversary who holds the stolen key. Calling the result a new generation does not resolve the ambiguity.

A similar circle can occur in state freshness. A restored node asks its local backup which epoch is current, while the backup can be rolled back with the node. The two records agree, but they share the same rollback domain. Their agreement supplies no independent evidence of the latest external state.

The proposed dependency review searches for such loops. It asks which premise anchors each recovery step and whether that premise remains valid in the compromise scenario being repaired. A loop is not always wrong; some protocols use carefully proved mutual dependencies. The objection is an unproved loop that assumes the desired conclusion.

Breaking the loop may require an external witness, a separate administrative domain, independently verified identity, or a stronger trusted-storage assumption. Each choice introduces cost and a new dependency that should be recorded.

The exercise is especially important for the hypothetical oracle. A prediction that a recovery will succeed cannot supply the missing authentication anchor. Information about an action's outcome and authority to perform the action are distinct. The system still needs a noncircular account of why the replacement state should be trusted.

<!-- PAGE 8 -->
## Compare a frontier of costs
Status: DERIVED

Once a candidate satisfies the declared hard constraints, researchers can compare its costs. A Pareto comparison avoids collapsing unrelated quantities into one unexplained strength score.

Consider three synthetic feasible candidates. A has cost 10 units and recovery delay 4 seconds. B has cost 8 units and delay 6 seconds. C has cost 11 units and delay 8 seconds. A and B trade cost against delay. C is dominated by both because each is cheaper and faster.

This comparison says nothing about the candidates' actual security unless feasibility has been justified. A very cheap candidate that violates the authority invariant does not enter the feasible set. A design with an unproved recovery premise should be labeled accordingly rather than mixed with established feasible designs.

More dimensions can be included: bandwidth, energy, metadata leakage, state size, and availability loss. The frontier becomes harder to visualize, but the conceptual discipline remains. A candidate can improve one dimension while worsening another, and the tradeoff should remain explicit.

Weights are appropriate when a service has declared preferences. A remote low-bandwidth deployment may place a high cost on traffic, while an interactive control system may prioritize latency. The weights should be chosen before selecting a preferred candidate or varied in a sensitivity analysis.

The proposed NAZA research report presents both constraints and costs. It identifies which quantities are mathematically bounded, measured in a future experiment, or assumed in a synthetic model.

This approach makes innovation assessable. A new mechanism can be valuable because it improves a relevant frontier under the same guarantees. It does not need an invented scalar claiming to be more advanced than every existing primitive.

<!-- PAGE 9 -->
## Compose recovery-time bounds carefully
Status: DERIVED

Suppose a recovery path contains three sequential components with completion bounds of 20, 10, and 5 seconds. Assume each bound holds under the relevant prior histories except with probabilities 0.001, 0.002, and 0.003 respectively. A union-bound argument gives

$$
\Pr(T>35\ \mathrm{seconds})\leq0.006.
$$

The conclusion does not require independent component failures. It does require that the component bounds apply in the composed process. A bound measured only under an easier isolated workload may not meet that condition.

The 35-second value is conservative for a sequential path. If some components run in parallel, a more refined schedule may yield a smaller bound. Replacing a random completion time by the maximum of its expectations is generally not justified; the joint timing model must be analyzed.

The same care applies to cryptographic error composition. Adding several error terms requires an experiment and reductions or event bounds that connect them. A term for metadata leakage in bits cannot be added to a tail probability in the same equation.

Recovery availability also depends on qualitative premises. If the adversary can indefinitely withhold all necessary traffic, a finite deadline does not follow. A system can preserve freshness by refusing effects while losing successful availability. Those outcomes must be reported separately.

The proposed NAZA composition theorem therefore includes both safety and conditional timing. Safety identifies which effects are permitted after the recovery boundary. Timing states when that boundary is reached under declared delivery, responsiveness, capacity, and trust assumptions.

The worked bound is a template for reasoning, not an empirical service-level guarantee. A real claim would need justified component bounds and a model showing that they remain valid together.

<!-- PAGE 10 -->
## Exercise: count the real independence
Status: DERIVED

**Exercise.** A design uses three cryptographic algorithms, five signing authorities, and two witness databases. All components share one administrator account and one backup-restoration process. The proposal claims that an adversary must compromise all three algorithms, at least three authorities, and both witnesses. What is missing from the argument?

**Answer.** The claim ignores common control paths. If the administrator can change the enrolled keys, replace software, or alter witness state, one administrative compromise may affect several nominally separate components. If both witnesses can be restored to the same old state through one process, they may share a rollback domain.

The correct analysis must include those control and recovery dependencies. It may still find useful protection against an adversary restricted to cryptanalytic attacks while administration remains honest. That is a narrower model and should be stated as such.

The proposal also needs exact composition and consensus arguments. Multiple algorithms require a justified combiner. Multiple signatures require enrollment, context binding, and quorum semantics. Multiple databases require a consistency and freshness model. Counting components does not supply those proofs.

A constructive revision would map control, data, and evidence edges; identify minimal failure sets; and decide which shared dependencies should be separated or explicitly trusted. The resulting design might be simpler or more expensive, but its claim would be clearer.

The exercise captures the chapter's central point: architecture is a network of assumptions. Security improvements arise when a mechanism changes that network in a justified way. The next chapter turns this insight into an evaluation program designed to discover failures rather than merely display favorable results.



# Chapter 34: Experiments that can falsify a claim

<!-- PAGE 1 -->
## Design the study around a possible failure
Status: PROPOSED

A research experiment is strongest when it states in advance what result would defeat the proposed claim. An attractive demonstration shows that one execution works. A falsifiable study asks whether the mechanism survives a declared range of allowed conditions and identifies the observations that would contradict its promise.

For NAZA, the failure criterion depends on the layer. An entropy proposal can fail when an admitted source violates its claimed bound. A booklet proposal can fail when two committed actions consume one slot. A recovery proposal can fail when an exposed legacy lineage causes a protected effect after the claimed boundary. These are different experiments, not variations of one general security score.

The first task is to write the claim and premises in operational terms. A counterexample outside the premises may reveal that the claim is too narrow, but it does not mathematically refute the conditional statement. Conversely, excluding a difficult execution after seeing it can invalidate the evaluation if that execution was originally allowed.

The proposed research record preserves both successful and failed runs, along with the disposition of each failure. It distinguishes model errors, implementation errors, violated assumptions, and genuine counterexamples to the claim.

A finite experiment cannot usually establish a negligible cryptographic advantage. It can expose concrete failures, estimate performance under a distribution, and test whether a simulator implements its intended equations. Proof and measurement remain complementary forms of evidence.

This chapter specifies an evaluation program for the proposed architecture. No new hardware experiment, security benchmark, or deployed incident study is reported. The numerical examples illustrate how to interpret future results without overstating what a finite test can establish.

<!-- PAGE 2 -->
## Freeze the target quantity
Status: PROPOSED

Before collecting results, define the quantity to be estimated or bounded. Expected residual credential usefulness, compromised-state occupancy, probability of duplicate effects, and time to sustained recovery are different targets. A study can obtain a correct number for one while answering the wrong question about another.

For rotation, an independent random-time disclosure samples intervals differently from a disclosure that triggers rotation. Chapter 21 derives the first model's residual formula. An adaptive policy requires evaluation of the joint incident, observation, and action process. Substituting one target for the other can make a policy comparison meaningless.

For entropy, distinguish error conditional on an accepted output length from an abort-weighted error. A system that almost always aborts can have a small weighted error while offering little useful output. Acceptance probability and length distribution must accompany the secrecy criterion.

For booklets, distinguish admission from effect commitment. A parser accepting one request does not prove that an external action occurred once. For recovery, distinguish first fresh key output from the point after which every effect in the declared cohort uses allowed lineage.

The proposed study record names the unit, horizon, denominator, protected cohort, and censoring rule. It says how incomplete runs are handled and whether resource failures count as loss of availability, safety violations, or both.

A useful check is to ask two reviewers to compute the target from the same synthetic trace. If they disagree because the definition leaves room for interpretation, the experiment is not ready. Resolving that disagreement before collecting data is much easier than repairing an ambiguous result afterward.

The target quantity is the bridge between the research question and the reported number. Its identity should remain fixed throughout candidate selection and comparison.

<!-- PAGE 3 -->
## Keep the four model branches comparable
Status: PROPOSED

The proposed evaluation uses null, physical-model, hypothetical-oracle, and adversarial branches. Each branch changes a declared information or behavior assumption while preserving the comparison's other requirements.

The null branch supplies a strong feasible baseline with absent or shuffled risk signals. The physical-model branch uses characterized or stipulated source and observation models without unavailable future access. The oracle branch adds the explicitly assumed intervention information. The adversarial branch tests permitted corruptions, stale signals, delays, and state ambiguity.

Comparability requires more than running the same number of cases. The branches should share workload definitions, action permissions, resource budgets, delivery constraints, and outcome measurement. If the oracle branch is allowed to isolate nodes while the baseline is not, the comparison mixes information value with authority.

The branches can also expose different kinds of failure. A physical-model source violation challenges the entropy certificate. An oracle value inconsistent with the stipulated simulator challenges the experiment's implementation. A malformed signal that expands authority challenges the controller boundary. These outcomes should not be merged into one undifferentiated failure count.

A proposed report includes a table of changed assumptions. Each row identifies a capability available in one branch and absent in another. The reader can then attribute an improvement to the intended difference.

The oracle branch has a particular evidential limit. Success within it can show what the extra axiom would be worth in the model. It cannot validate that axiom physically. Retaining that boundary is what makes the speculative comparison informative.

The design should also permit a negative result. If the ordinary controller matches the oracle-assisted controller at the same cost, the additional information may have no value for that action set. That is a meaningful finding within the declared model.

<!-- PAGE 4 -->
## Match the baseline to the actual constraints
Status: DERIVED

A weak baseline can make a complicated proposal look useful for the wrong reason. The baseline should be the best feasible alternative under the constraints the proposal also faces, or its limitations should be explicitly justified.

Consider the capped daily randomizer from Chapter 21. Its mean interval at daily high probability 0.1 and a 30-day cap is approximately 9.576 days. Comparing it with a fixed interval of that exact duration assumes fractional-day actions. If both controllers can act only at daily checks, a mixture of 9-day and 10-day intervals provides a fairer matched-mean comparator.

The same principle applies across the architecture. An adaptive entropy policy should be compared with a strong fixed schedule at the same soundness and accounting of tests and seeds. A traffic-shaping policy should be compared at matched delivery and latency constraints. A ratchet schedule should count total wire bytes, including framing, retries, and feedback.

Authority budgets also matter. A candidate that performs more expensive recovery actions can reduce modeled risk through additional spending. That may be a useful tradeoff, but it is not evidence that its forecast is better. The evaluation should show both matched-cost and unconstrained comparisons when both questions matter.

A baseline can be simple without being careless. Periodic rotation, conservative source admission, and explicit resource fencing may already perform well under a particular model. The proposed innovation should improve a stated dimension or offer a distinct functionality.

This discipline protects the research from novelty bias. A design deserves attention because its evidence supports a useful difference, not merely because its mechanism is more elaborate.

The baseline specification should be preserved with the results so that later researchers can determine whether the comparison remains relevant after requirements or available mechanisms change.

<!-- PAGE 5 -->
## Choose the unit of replication
Status: PROPOSED

A simulation can produce thousands of observations without producing thousands of independent trials. Several messages may share one compromised session, one source block, one node, or one incident schedule. Counting them as independent can make uncertainty appear much smaller than it is.

The experimental unit should follow the source of random variation relevant to the claim. For recovery latency, the unit may be an independently generated compromise-and-delivery episode. For source admission, it may be a block or a longer source trajectory, depending on the correlation model. For metadata classification, it may be a session or user rather than an individual packet.

The proposed study records seeds, shared latent variables, grouping, and reuse. A repeated run with the same hidden incident schedule but a different display order is not a new independent sample of incident behavior. It may still be useful for a paired comparison.

Pairing can improve precision when applied honestly. Two policies can be evaluated on the same synthetic workload realization, and their loss difference analyzed across independent realizations. The shared workload reduces irrelevant variation. The analysis must still treat each paired realization as one unit.

Model uncertainty is separate from sampling uncertainty. Running one stipulated model a million times can estimate its expected loss precisely while leaving uncertainty about whether the model describes the intended environment. Sensitivity across plausible models should be reported alongside within-model intervals.

The chapter's proposed framework therefore distinguishes repetition, replication, and scenario variation. Each answers a different question. A large run count is useful only when the reader knows what was varied and which dependencies remained shared.

This information belongs in the main methods description, because it determines how much confidence the reported numerical differences deserve.

<!-- PAGE 6 -->
## Zero observed failures is a limited result
Status: DERIVED

Suppose n independent Bernoulli trials have a common unknown failure probability p, and no failures are observed. Under that model, the probability of the observed outcome is

$$
(1-p)^n.
$$

Solving $(1-p)^n=0.05$ gives a one-sided upper value

$$
p=1-0.05^{1/n}.
$$

For n = 10,000, this is approximately 0.0002995. Thus zero observed failures in ten thousand independent trials is compatible with a failure probability on the order of three in ten thousand under this calculation. It does not establish a cryptographically negligible probability.

The result depends on the Bernoulli assumptions. If trials share a hidden failure condition, the effective evidence can be much weaker. If the failure probability changes over time, the common-p model may be inappropriate. If the test does not observe all failures, the calculation addresses observed failure rather than actual failure.

This example explains why brute-force testing cannot replace a security proof. A cryptographic claim may concern adversaries and rare events far beyond what finite trials can explore. Testing remains valuable for finding defects and checking implementation behavior, but its logical reach must be stated.

The same caution applies to metadata classifiers and model checking. No discovered distinction or counterexample is not automatically a universal absence claim. The procedure may be incomplete, bounded, or computationally limited.

A good report presents zero observed failures with the trial design, detection mechanism, and an appropriate uncertainty statement. It does not translate the result into absolute language such as impossible or unbreakable.

The proposed NAZA evaluation uses finite experiments to challenge and characterize the architecture, while reserving theorem language for arguments that actually establish the corresponding quantified claim.

<!-- PAGE 7 -->
## Separate falsification from testing a premise
Status: DERIVED

A conditional theorem says that a property holds when its premises hold. An experiment that removes a premise can show why that premise matters. It does not necessarily refute the theorem.

For example, the booklet target assumes durable shared consumption and atomic or idempotent effects. If researchers remove deduplication and observe duplicate effects, they have demonstrated a dependence on that mechanism. To refute the stated theorem, they need an allowed execution that duplicates effects while the premises remain satisfied.

This distinction is valuable because ablations and counterexamples serve different purposes. An ablation asks whether a component contributes to the intended behavior. A counterexample asks whether the complete claim is false under its own model.

Premises themselves can be challenged. If an architecture assumes an atomic service that cannot be implemented under its chosen environment, the theorem may be mathematically correct but operationally unhelpful. That is a feasibility objection or a refinement gap. It should be reported clearly rather than forced into the wrong category.

The proposed failure record includes the trace, the violated property, the premise audit, and the interpretation. Reviewers should identify whether the problem lies in the candidate, the environment model, the implementation mapping, or the scope of the promise.

This structure prevents two unproductive reactions. One is dismissing every failure as outside scope after the fact. The other is treating every out-of-scope failure as a refutation of a carefully limited theorem. Both obscure what was actually learned.

A useful research program welcomes several kinds of negative result. A failed theorem, an impractical premise, or an expensive availability tradeoff can each change the design direction. Precision about the category makes that change constructive.

<!-- PAGE 8 -->
## Use ablations to expose interactions
Status: DERIVED

Suppose a synthetic experiment compares two mechanisms: conserved reservations and effect-commit fencing. Let the modeled violation rates be 0.20 with neither mechanism, 0.12 with reservations alone, 0.10 with fencing alone, and 0.06 with both. These values are illustrative inputs, not measured results.

The benefit of reservations alone is 0.08, and the benefit of fencing alone is 0.10. Simply adding those benefits would predict a combined rate of 0.02. The stipulated combined rate is 0.06, showing that the effects overlap or interact in this model.

A standard difference expression is

$$
0.06-0.12-0.10+0.20=0.04.
$$

The positive interaction term here means the combined reduction is smaller than the sum of the separate reductions. It does not identify the mechanism causing the overlap. The trace analysis must explain which failure paths both controls address.

A factorial design can make such interactions visible. It is more informative than testing only the full candidate against the baseline. However, each ablated variant must still be interpreted carefully. Removing a component may violate a premise and create a different service contract.

For NAZA, useful ablations include source-correlation accounting, parent-budget reservations, commit fencing, independent credential replacement, and signal freshness checks. Their purpose is to show which invariants rely on which mechanisms and how costs combine.

The study should also preserve functionality checks. A control that reduces violations by rejecting every request may look favorable on the safety metric while eliminating useful service. Reporting acceptance, completion, and delay alongside violations exposes that outcome.

Ablation is therefore an explanatory method. It helps researchers understand a result rather than simply assign a success label to the most complicated configuration.

<!-- PAGE 9 -->
## Make the research reproducible
Status: PROPOSED

A reproducible result needs more than a figure. The artifact should identify the model, candidate, parameters, workload generator, random seeds, metric definitions, and analysis procedure. It should preserve enough detail for another researcher to reproduce the reported calculation and challenge its assumptions.

For a mathematical derivation, the artifact includes definitions and intermediate steps. For a simulation, it includes the generative model and the mapping from raw traces to metrics. For a proof, it includes the exact contract and evidence dependencies described in Chapter 26. Each artifact has a different standard of completeness.

Sensitive material requires care. Reproducibility does not justify publishing private keys, confidential logs, or identifiable operational data. A study can use synthetic traces, protected evidence, or carefully scoped summaries, provided the resulting limitations are stated.

A proposed NAZA result package contains a claim card, a source and assumption ledger, a baseline description, all relevant outcomes, and a counterexample archive. It also records changes made after exploratory analysis. This allows readers to distinguish a predeclared test from a hypothesis formed after seeing the result.

Negative results should remain visible. If several parameter regions fail and one succeeds, reporting only the successful region can misrepresent the proposal's robustness. A complete sensitivity map may be more valuable than a single optimized point.

The research package should also state what was not done. A simulator result does not imply a hardware experiment, and an internal agent review does not imply external cryptanalysis. These statements preserve the meaning of the evidence rather than diminishing it.

The goal is an artifact that another team can use to continue the argument. Reproduction becomes a path to new understanding, not a ritual of rerunning a hidden pipeline.

<!-- PAGE 10 -->
## Exercise: interpret a favorable plot
Status: DERIVED

**Exercise.** A paper draft shows lower average exposure for an adaptive controller than for periodic rotation. The adaptive controller was tuned on the same incident traces used in the final plot. Its actions can occur at any time, while the baseline can act only once per day. Runs with incomplete recovery were excluded. No authority-violation metric was reported. What should be revised before the result supports the claimed improvement?

**Answer.** The comparison mixes several advantages. The action-time constraint should be matched or explicitly treated as part of the intervention difference. The final evaluation should use a justified separation from the tuning process, or an analysis appropriate to the adaptive selection procedure. Incomplete recovery runs need a predeclared treatment; excluding them can remove precisely the worst outcomes.

The target metric must also be specified. Exposure at independent disclosure times differs from compromised-state occupancy under a controller that reacts to incidents. The study should use the quantity corresponding to its claim and preserve the joint policy-incident model.

Authority violations need separate evaluation. A controller that lowers exposure by taking unauthorized actions does not satisfy NAZA's proposed contract. Safety constraints should be checked before its performance is compared within the feasible set.

The revised report might still show a useful benefit. It might instead reveal that the benefit comes from more flexible timing, greater resource use, or selective reporting. Each outcome is informative when correctly attributed.

The exercise summarizes the chapter's evaluation discipline: freeze the question, match the comparison, count the difficult cases, and distinguish evidence types. Chapter 35 now assembles the book's mechanisms into one worked system model so that these requirements can be applied together.



# Chapter 35: A worked NAZA system model

<!-- PAGE 1 -->
## Build one coherent synthetic service
Status: PROPOSED

Consider a fictional research service called Aster. It prepares confidential analytical reports and releases selected reports to enrolled recipients. The service uses NAZA concepts to control which report actions are permitted, how key material is admitted, and when a recovered node may resume protected work.

Aster is a model for reasoning, not an operational deployment described by this book. Its numerical parameters are illustrative. The cryptographic suite must be an exact construction with applicable proofs, and the resource services are initially abstract interfaces whose implementations would need refinement arguments.

The model has a requester, an issuer of scoped grants, an execution node, a report resource, an entropy-admission service, and a witness service. These roles may be implemented in several ways, but the trust boundaries are explicit. The execution node cannot enlarge its own parent grant. The report resource checks authority at effect commitment.

The ordinary adversary can observe and alter network traffic, replay permitted old messages, and obtain specified temporary state exposures. Persistent endpoint control is a separate scenario. The protected claim applies only after the declared recovery premises hold and before renewed compromise.

The service's useful operation is a bounded report release. It has an identifiable recipient, report class, cost, and commitment event. This concrete effect keeps the discussion grounded: a valid packet is not the same thing as a completed authorized release.

The chapter follows one lifecycle from source admission through grant consumption and recovery. It then compares ordinary and hypothetical risk inputs without changing the authority rules. The result is a structured model whose missing proofs can be named. It is not a claim that combining these components automatically produces a secure system.

<!-- PAGE 2 -->
## Define the protected context
Status: PROPOSED

Each report action binds a namespace, recipient, purpose, policy version, credential generation, session, direction, secret epoch, and witness position. The tuple is canonically encoded and authenticated. A display palette may show different report categories, but changing a color leaves the semantic tuple unchanged.

The protected cohort consists of report releases admitted under a specified policy and committed after the recovery boundary. Legacy messages may be retained for audit, but they cannot authorize a release in the recovered cohort unless a new current authorization explicitly creates a new action. Reauthorization does not restore secrecy to previously exposed ciphertext.

The resource's abstract commitment rule requires current authority, a valid slot identity, an available reservation, and an allowed generation. The controller checks the rule at the point where the report becomes available to the recipient. A preliminary approval is insufficient if retirement occurs before that effect.

The model distinguishes a report payload from its release effect. Confidentiality concerns what the adversary learns from the communication and permitted exposures. Authority concerns whether the recipient and purpose are allowed. At-most-once consumption concerns the slot. Metadata concerns what the release pattern reveals to the observer.

These claims share context but remain separate obligations. An authentic release to the wrong recipient violates authority even if its encryption is strong. A duplicate release may violate the budget even if it reveals no additional plaintext to that same recipient. A timing pattern may leak activity even when both other properties hold.

The proposed context object lets the proofs refer to the same operation without collapsing those properties. It also makes cross-session confusion visible: epoch four in one direction is not treated as epoch four in every session.

<!-- PAGE 3 -->
## Admit a source block conservatively
Status: DERIVED

Suppose the synthetic source model justifies a smooth conditional-min-entropy lower bound of 384 bits for an admitted block, with smoothing parameter $2^{-80}$. The bound includes the selection transcript, accepted output length, and specified side information. The extractor seed is drawn independently after those decisions are fixed.

If the controller extracts 128 bits, the displayed leftover-hashing bound from Chapter 9 gives

$$
d_{\mathrm{sec}}\leq 2^{-79}+2^{-129}.
$$

The first term comes from twice the smoothing parameter. The second comes from one half times $2^{(128-384)/2}$. This is a deduction from the stipulated entropy premise, not a physical measurement. Statistical certification failure, if present, requires its own valid accounting. [S03]

The admission ledger records the source family and marks the credited block as consumed according to its policy. A second interface returning the same raw event does not receive a separate 384-bit credit. Additional extraction would require a joint-output or residual-entropy argument rather than another copy of the original certificate.

The action controller can request a fresh block after a risk warning. It cannot increase the bound attached to an existing block merely because the warning is urgent. If the source cannot meet the required criterion, the proposed model blocks the dependent key release or follows a separately specified unavailable-state policy.

This decision illustrates the role of entropy admission. It converts an abstract requirement into a checkable premise for the key-establishment layer. It does not prove the surrounding protocol, and it does not estimate the actual health of a deployed device.

A later implementation study would need to characterize the source and show that its certificate procedure remains valid under the actual collection, stopping, and side-information model.

<!-- PAGE 4 -->
## Allocate a parent budget
Status: DERIVED

Suppose the issuer grants a parent allowance of 120 cost units for a declared report purpose. Two child booklets receive reservations of 40 and 50 units, leaving 30 units unreserved. The children may narrow recipients and report classes, but they cannot introduce rights absent from the parent.

After the first child commits actions costing 15 units, its remaining reservation is 25. The accounting is

$$
15+25+50=90\leq120.
$$

The 15 units are spent; the 25 and 50 are outstanding reservations. The unreserved 30 remain available only through the parent's controlled allocation process. Counting the first child's original 40 in addition to its spent 15 would double-count the same liability.

Copies of either booklet retain the same slot and grant identities. A replica does not obtain a new 40-unit allowance because it receives another copy of the ciphertext. The shared ledger and external-effect semantics enforce this interpretation.

The cost unit must have operational meaning. It might count bounded report releases or a conservative measure of resource work. If actions have variable cost, the model needs conservative reservations and runtime metering. A nominal label such as small action is not a sufficient bound.

This page's arithmetic is simple because the difficult semantics have been made explicit. The theorem target must preserve the invariant across delegation, cancellation, retries, and crashes. A release of a reservation requires durable evidence that it no longer backs a possible commitment.

The proposed palette displays the budget and purpose without making its colors authoritative. A user can inspect the scope, while the resource relies on the authenticated descriptor and current policy. The display helps understanding; the ledger determines whether cost remains available.

<!-- PAGE 5 -->
## Frame the booklet without a circular commitment
Status: PROPOSED

Aster's booklet begins with a preliminary header containing its identity, parent grant, recipient, policy, epoch context, action schema, and expected chunk structure. Each chunk is encrypted with associated data binding that header and its index. After the ciphertexts exist, a final manifest commits to their indexed set.

The ordering matters. If the encryption's associated data included a ciphertext root that could be computed only after encryption, the construction would contain an unresolved circular dependency. The proposed format separates the preliminary context from the final ciphertext commitment.

The receiver requires complete indexed coverage, valid authentication, exact total framing, and successful parsing before admitting any action. A membership proof for one chunk does not establish that the booklet is complete. No authenticated prefix is treated as an independently executable grant unless a different explicit protocol defines that behavior.

Every actual encryption invocation has a unique key-nonce pair under the selected AEAD profile. The allocation model covers sessions, directions, chunks, epochs, replicas, and crash recovery. Retransmissions use stored ciphertext. An uncertain allocation history causes the affected context to be abandoned rather than reused. These are caller obligations supporting the cryptographic primitive. [S06] [S24]

The final manifest binds the action slots as well as the encrypted representation. The trusted parser maps accepted bytes to registered action semantics. An arbitrary string is not allowed to invent a new external effect.

This construction remains a proposed application format. It requires a precise encoding specification, cryptographic composition argument, and implementation refinement. The purpose of the model is to make those obligations visible before a working-looking transport layer creates the impression that authorization and effect safety have already been solved.

<!-- PAGE 6 -->
## Follow a crash through the effect boundary
Status: PROPOSED

Consider one accepted slot that releases a report to an enrolled recipient. The execution node reserves the slot and asks the resource to commit the release using the same durable idempotency identity. The resource commits the release, but the acknowledgment is lost and the node crashes.

After restart, the node cannot infer from the missing acknowledgment that the release did not occur. The reservation remains unresolved until the system obtains durable evidence about the effect. A retry uses the same slot and effect identity, allowing the resource's idempotency contract to return the prior result without creating a second commitment.

If the resource instead treats the retry as a new independent action, the proposed at-most-once theorem fails. Authentic signatures and a valid booklet do not prevent the duplicate. The failure lies in the external-effect interface or its refinement.

The model can also choose a conservative behavior that preserves safety by leaving work unresolved. That may reduce availability. Exactly-once completion would require additional progress assumptions and a way to resolve the ambiguity. The book does not treat at-most-once safety as a guarantee that every requested report is eventually delivered.

The parent's accounting continues to include the uncertain reservation. Releasing it immediately after the crash could allow another child to spend the same allowance while the first effect already exists. Durable uncertainty is therefore a liability, not free capacity.

This trace supplies a concrete falsifier for the proposed implementation. If two committed report releases map to one accepted slot while all resource and ledger premises hold, the model or proof target is wrong. If the resource fails its promised idempotency behavior, the refinement premise is not met.

<!-- PAGE 7 -->
## Establish a recovery boundary
Status: PROPOSED

Suppose the execution node's earlier root state is exposed, and persistent access ends at a declared time tau. The model assumes that the recovered endpoint thereafter has trustworthy state and randomness. This premise must come from an appropriate recovery argument; a new epoch counter does not establish it.

The service establishes fresh authenticated key lineage, installs it, and enforces a generation fence at the report resource. If the authentication credential was also stolen, replacement uses an independent trust path. A request signed only by the stolen credential cannot by itself establish the stronger identity-recovery claim.

The witness service orders the relevant lifecycle decisions under a complete stated consensus model. Aster might use four enrolled witnesses and three-vote certificates under a one-fault assumption, but the certificate size alone does not implement consensus. Durable state, non-equivocation, reconfiguration, and the signing-key validity horizon remain premises. [S13]

The recovery boundary T is reached only after the necessary establishment, installation, and enforcement are complete for the protected cohort. A delayed old-key message arriving afterward is rejected for new protected effects, even if it was authentic when originally sent.

The target is that every protected commitment after T uses allowed authority and fresh lineage under the chosen exposure experiment. Confidentiality requires a separate bridge from that lineage predicate to the cryptographic theorem. Previously disclosed plaintext remains outside the recovery claim.

Availability is conditional. If the witnesses or resource cannot communicate, the model may preserve freshness by blocking releases. A finite completion deadline requires stated delivery, responsiveness, and capacity bounds.

This boundary gives the phrase new node connection a precise meaning: the relevant resources have changed what they will accept, not merely which endpoint address the client uses.

<!-- PAGE 8 -->
## Compare ordinary and hypothetical risk inputs
Status: DERIVED

For a synthetic decision, suppose the estimated event probabilities are 0.025 under waiting, 0.012 under rotation, and 0.001 under full recovery. Let action costs be 0, 2, and 9 units, and event loss be 400. The resulting expected losses are 10, 6.8, and 9.4 units, so rotation is preferred within the supplied model.

Now suppose the state model indicates persistent endpoint control, making rotation's event probability 0.022 instead. Its expected loss becomes 10.8 units. Full recovery is then preferred among the listed actions. The change comes from the intervention model, not from a more dramatic display color.

In the ordinary branch, these probabilities are forecasts with evidence and uncertainty. In the hypothetical branch, they are supplied by the action-indexed oracle of Chapter 29. The costs, allowed actions, and enforcement rules remain unchanged. This isolates the effect of the information source.

The oracle answer cannot bypass entropy admission or authorize a report release outside the grant. If it recommends an unavailable action, the controller must remain within its permitted set or invoke a separately modeled authorized workflow.

A shuffled-signal branch can test whether the forecast contributes decision value beyond a maintenance schedule with the same average cost. An adversarial-signal branch can test whether stale or malformed predictions alter hard authority invariants.

These examples are scenario calculations. They are not calibrated estimates for a real connection and do not diagnose an actual key theft. Their value is to show which assumptions control the action ranking.

The model also records historical exposure separately. A favorable forecast for future acquisition does not erase a prior disclosure or establish that previously observed plaintext has become secret again.

<!-- PAGE 9 -->
## List the system's remaining obligations
Status: PROPOSED

The assembled model has three central theorem targets. Entropy admission must justify the released key criterion under the complete source, selection, stopping, and side-information model. Booklet enforcement must connect committed effects injectively to accepted slots while conserving parent budgets. Sustained recovery must connect fresh authenticated lineage to resource enforcement for the declared cohort.

Each target has additional bridges. The source certificate must describe the actual source procedure. The cryptographic construction must match its theorem. The parser and compiler must preserve canonical context and registered semantics. The ledger and resource must realize the assumed transaction or idempotency interface. Witnesses must implement their stated consensus and freshness model.

The model should not hide these dependencies in a general assumption that the platform is secure. That phrase would absorb the very questions the research is meant to answer.

A proposed claim ledger records which obligations are established, refuted, or unresolved. It also records the exact version of each component and model. A change to the resource's effect semantics can invalidate a booklet proof even if the encryption library remains unchanged.

Performance questions come afterward or alongside these constraints. Researchers can compare source yield, recovery delay, wire cost, and service availability under matched assumptions. A candidate that improves performance by weakening a required property belongs to a different comparison.

The hypothetical oracle remains a separate branch in the ledger. Any conclusion depending on it retains that dependency. The quantum capsule of Chapter 32 can be added only through its own lifecycle and auxiliary-information composition argument.

The assembled model is therefore a map of research work, not a finished security certificate. Its value is that every major promise now points to a specific experiment, invariant, or theorem that could support or defeat it.

<!-- PAGE 10 -->
## Exercise: audit the recovery announcement
Status: DERIVED

**Exercise.** Aster announces recovery because it generated a fresh key and received a signed witness receipt. The report resource still accepts old-generation slots for one hour, and a delayed old-key message can create a new release during that hour. The announcement says all report releases are protected immediately. What is wrong, and what two coherent revisions are available?

**Answer.** The announcement defines recovery earlier than the resource's actual enforcement boundary. A fresh key and authentic receipt do not establish that old authority can no longer cause protected effects. The delayed message is a counterexample to the stated immediate all-release claim.

One revision is to enforce the new generation at effect commitment and reject old-generation requests in the recovered cohort. Recovery is announced only after that fence is installed and the other premises hold. The second revision is to adopt an explicit lease contract: old work remains permitted until a stated expiry, and the stronger recovery claim begins afterward. Clock, lease, and delivery assumptions then become part of the model.

The two revisions have different availability and compatibility costs. Neither should be described as the other. A legitimate desire to complete old work does not justify an inaccurate statement about immediate retirement.

The exercise also asks what the signed receipt proves. It authenticates a lifecycle assertion under the witness model. It does not independently prove endpoint health, secret erasure, or complete resource coverage.

The worked service shows how NAZA's ideas can be organized into a coherent theory. Its strength comes from exact boundaries between evidence, authority, cryptography, and effects. The final chapter identifies the research questions most likely to advance those boundaries without pretending that the remaining proofs have already been completed.



# Chapter 36: The research frontier

<!-- PAGE 1 -->
## Define an advance that can be recognized
Status: PROPOSED

An advance in this research program should change something that can be stated and examined. It may establish a stronger theorem under the same assumptions, remove an assumption, improve a cost frontier while preserving guarantees, or provide a distinct functionality. A more elaborate vocabulary is not itself an advance.

The NAZA proposal has several promising questions because its components meet at difficult boundaries. Entropy estimates become operational key material. Encrypted descriptions become external effects. Fresh secrets become recovered service. Forecasts become authorized interventions. Each transition creates obligations that are often absent from an isolated component analysis.

The research priorities in this chapter are therefore ranked by clarity of the question and potential system benefit, not by a claim of scientific priority. The literature already contains the underlying primitives and many relevant methods. The proposed integrations still need exact definitions, proofs, and comparisons.

A useful project statement names its baseline, intended improvement, and falsifier. For example, a new reservation type system might reduce invalid candidates reaching a checker while preserving useful ones. A counterexample could show that it rejects a reference-valid mechanism or admits a budget-growing delegation under its stated premises.

A project should also name what would count as a valuable negative result. Demonstrating that a desired guarantee requires an unavailable enforcement interface can prevent wasted implementation effort. Showing that a simple schedule matches an adaptive controller at equal cost can redirect work toward a more useful source of improvement.

The frontier is thus a set of precise unresolved questions. It remains ambitious because the desired compositions are demanding, while remaining honest about which parts are established foundations and which parts are proposals.

<!-- PAGE 2 -->
## Priority one: sound adaptive entropy admission
Status: CONJECTURE

The entropy frontier concerns adaptation under realistic dependence. A source controller may choose devices, collection windows, measurement settings, and stopping times based on observations. The certificate must remain valid for the selected output and the complete public transcript.

A proposed research target is an admission theorem for a declared family of drifting, correlated sources. It would combine a justified joint entropy lower bound with a stopping-valid statistical procedure and an independent extraction seed. The theorem would state whether its guarantee is conditional on acceptance and length or weighted by the acceptance probability.

The efficiency question is equally important: can the adaptive policy produce more net certified private bits per joule or second than the best fixed policy under the same soundness? Costs include tests, discarded blocks, basis choices where relevant, seed resources, and operational delay. A favorable raw-bit rate is insufficient.

Existing work on quantum-proof extraction, entropy accumulation, and time-uniform inference provides relevant foundations, but their assumptions must match the proposed source model rather than be combined by name alone. [S03] [S39] [S40]

The concrete falsifier is an allowed source and selection history that violates the claimed admitted-state bound. An efficiency hypothesis is separately defeated when a matched fixed policy performs as well or better across the declared model family.

A promising first study uses exact small source models with known side information and controlled correlations. These models can expose mistakes in conditioning before hardware complexity obscures the issue. Later device characterization would be a different evidence stage.

The value of this project would be a trustworthy interface between physical uncertainty and cryptographic use. Its achievement would be measured by the theorem and the net resource comparison, not by how visually random the output appears.

<!-- PAGE 3 -->
## Priority two: conserved authority across compilation
Status: CONJECTURE

The booklet frontier is a refinement theorem spanning delegation, parsing, compilation, persistent state, and external effects. Its central claim is that every committed action maps to one accepted slot and that all descendants preserve the parent's permissions and budget.

A proposed theorem should identify the trusted action semantics and the resource interface needed for commitment. It should account for copies, retries, crashes, canceled reservations, and multiple replicas. The proof must connect concrete effects to the abstract slots rather than stopping at successful message verification.

The compiler is a particularly important boundary. If it inserts effects not represented in the type judgment, a sound source-level budget can become unsound after translation. Conversely, a very restrictive compiler can preserve safety while excluding useful behavior. Both soundness and preservation of intended functionality deserve attention.

A measurable search hypothesis compares conservation-aware typing with rights-only typing at equal generation and checker budgets. The benchmark should contain known-valid candidates and known failure families. Metrics include early rejection of invalid candidates, retention of valid candidates, checker effort, and resulting mechanism diversity.

The strongest falsifier is an allowed concrete execution that duplicates a slot or exceeds a parent budget while the declared premises hold. Removing the durable effect identity and observing failure is an ablation, not the same kind of refutation.

This project uses ordinary computing infrastructure, but its proof burden is substantial. The proposed benefit is narrower damage and clearer accountability when credentials or workflows are misused. It does not depend on inventing a new cipher.

A successful result would make the visual palette meaningful: the displayed scope would correspond to a checked semantics that survives the path from encrypted booklet to committed resource action.

<!-- PAGE 4 -->
## Priority three: recovery over accepted effects
Status: CONJECTURE

The recovery frontier asks when a system has actually regained a declared protection after temporary exposure. The first fresh key, first successful connection, and first witness receipt are useful events, but none alone establishes the complete result.

The proposed recovery cut joins endpoint repair, independent authentication repair when required, fresh secret lineage, installation, and resource fencing. The protected cohort and direction are explicit. Delayed traffic under exposed cached keys cannot silently count as recovered merely because it arrives after a new epoch was generated.

A theorem target should quantify over committed effects during a horizon without renewed compromise. It should identify the exposure experiment that makes a lineage fresh and separately prove the confidentiality consequence of that freshness. Authority and secrecy remain different properties even when they share the same lifecycle record.

A conditional timing theorem then states when the cut is reached under delivery, responsiveness, capacity, and trust assumptions. It should report what happens during partitions and which availability losses are accepted to preserve freshness.

The experimental comparison is with a ratchet-only or credential-only recovery definition at matched workload and action cost. Researchers can measure the gap between first fresh output and complete effect enforcement, and examine which delayed messages or resources account for that gap.

The falsifier is a protected effect committed after the claimed cut using retired authority or an exposed legacy lineage while all premises hold. A related failure is a valid old-roster certificate accepted after a transition that should exclude it.

This project would connect cryptographic recovery to operational meaning. It is valuable precisely because it refuses to treat a new key counter as proof that every relevant resource now follows the new state.

<!-- PAGE 5 -->
## Priority four: information with bounded authority
Status: CONJECTURE

The decision frontier asks how much ordinary observations improve maintenance and recovery choices when actions remain constrained by policy. It includes calibration, causal intervention modeling, acquisition cost, response delay, and robustness to bad signals.

A proposed theorem or bound should separate hard safety from decision quality. Arbitrary forecast output must not expand authority, increase entropy credit, or bypass a fence. Within that fixed boundary, researchers can compare expected loss or regret under a declared family of observation errors.

The most useful early result may concern a modest ordinary forecast rather than the impossible oracle. A well-defined signal with limited value can still improve a costly decision. Its benefit must survive a strong baseline, correct base-rate accounting, and an intervention model appropriate to the current state.

The oracle branch remains an upper or alternative benchmark under its explicit axiom. It can reveal how much improvement would be possible if a particular uncertainty disappeared. It can also reveal that the present action set leaves little value for additional information.

A concrete research question is whether a controller's loss remains bounded when a specified fraction of signals are stale or corrupted, while its authority invariants hold for every signal value. The bound must state the corruption budget and the model's limitations.

The falsifier for the safety part is simple: a signal causes an unauthorized effect or an unjustified entropy release. The performance hypothesis has a different falsifier: its claimed advantage disappears after matched costs, delays, and population assumptions.

This project gives the user's daily high-signal idea a disciplined place. The signal becomes an input to a decision problem whose evidence, actions, and consequences can all be inspected.

<!-- PAGE 6 -->
## Priority five: useful unopened-key cancellation
Status: CONJECTURE

The quantum capsule frontier has the highest hardware and composition burden among the proposed directions. Its attraction is a distinct lifecycle possibility: pre-positioning a key in an unopened form while retaining a carefully scoped cancellation path.

The first research task is semantic. Define the application experiment, the auxiliary classical information, the disclosure schedule, and the exact property expected after accepted deletion evidence. Only then can a selected certified-deletion theorem be connected to the application. [S17]

The next task is comparative. Identify why ordinary delayed delivery of a key does not meet the same requirement. The quantum proposal needs a concrete pre-positioning or later-disclosure benefit, not merely the presence of an unusual physical component.

Hardware research follows the required protocol operations. It must characterize preparation, transmission, storage, measurement, environmental access, and honest acceptance. The experiment should separate correctness under noise from security against an adversarial strategy. A high cancellation success rate is not by itself a proof of the latter.

The composition with classical bulk encryption is central. Retained ciphertext and known plaintext remain part of the adversary's view. The capsule does not make that encryption unconditional or erase a previously learned key. A useful theorem may therefore be narrower than an initial intuitive description.

The falsifier is an allowed strategy exceeding the declared application security budget after an accepted deletion event. A recipient already given the opening secret is a control outside the unopened claim, not a surprise loophole.

A successful project could contribute a new, carefully bounded lifecycle construction. It would still rely on established cryptographic and quantum foundations and would need independent review before any operational confidence followed.

<!-- PAGE 7 -->
## Preserve diversity without multiplying complexity blindly
Status: PROPOSED

Post-quantum transition motivates diversity of assumptions, but diversity should be evaluated through exact constructions and shared dependencies. A larger menu of algorithms does not automatically create a stronger system. It can also create more negotiation states, parser paths, and recovery conditions.

A proposed research program selects a small number of theorem-matched compositions and studies their complete lifecycle. The manifest binds the construction and parameters. The dependency graph identifies which sources, implementations, administrators, and trust anchors are shared. The analysis then asks whether an additional lane changes a meaningful failure set.

This approach leaves room for ambitious cryptographic research. A new combiner theorem, stronger compromise model, or improved reduction can be a genuine advance. Such a result requires formal definitions and cryptanalysis. The NAZA system proposal should not claim that achievement merely because it combines existing names.

The same restraint applies to authentication diversity. Independent credentials can help only when enrollment, recovery, and historical acceptance preserve the relevant independence. A single account-recovery mechanism can collapse an otherwise distributed design.

The research comparison should include complexity costs. More state can increase the burden of proving nonce allocation, downgrade prevention, and crash recovery. A simpler design with a complete proof may be preferable to a more elaborate design whose strongest claims depend on unexamined interfaces.

The intended outcome is an architecture whose resilience can be explained through specific assumptions and mechanisms. It should be possible to say which failure is newly tolerated and which common dependency remains.

That explanation is more useful than claiming a fixed multiplier of cryptographic strength. Security is not a decorative sum of key sizes; it is a set of conditional statements about what an adversary can achieve.

<!-- PAGE 8 -->
## Advance through evidence stages
Status: PROPOSED

A research program can move through several evidence stages without confusing them. The first stage defines the claim and constructs small exact models. The second seeks counterexamples and identifies the premises that matter. The third proves selected abstract properties. Later stages connect concrete implementations and physical devices to those models.

These stages need not occur in a rigid sequence. An implementation observation can reveal a missing abstract event, and a proof attempt can suggest a useful hardware measurement. The important requirement is that the resulting evidence retains its type and scope.

A proposed milestone should therefore name an artifact. Examples include a complete source-admission theorem, a checked refinement relation for one registered effect, a counterexample showing a recovery race, or a device-characterization report under a declared environmental model. A milestone such as make the system hyper-secure is not assessable.

The program should preserve failed directions. A negative result can identify an impossible combination of availability and freshness assumptions, an unhelpful source-selection policy, or a composition that lacks the desired auxiliary-information guarantee. These results constrain later design choices.

External review becomes especially important before broad claims. Researchers outside the original model-generation loop can inspect assumptions, reproduce calculations, and challenge whether the formal statement matches the intended application. Their role is not replaced by increasing the number of related internal agents.

The book's present evidence stage is a theoretical synthesis with original deductions, proposed models, and explicit proof targets. The analytical examples were constructed to explain the questions. They are not reports of a newly validated production cryptosystem.

Progress should therefore be reported by which obligations have been discharged and which new counterexamples have been understood. That record lets ambition accumulate into evidence rather than merely into additional terminology.

<!-- PAGE 9 -->
## Publish claims that readers can challenge
Status: PROPOSED

A strong research publication makes its central claim easy to disagree with precisely. It states the baseline, assumptions, result, evidence, and limits in a way that another researcher can inspect. Ambiguity may make a claim sound broader, but it makes the work harder to build upon.

For NAZA, the publication record should distinguish established ingredients from proposed integration. References identify the prior foundations. New theorem targets and hypotheses identify the intended contribution. A selective literature review cannot establish that an idea is unprecedented, and this book makes no such priority claim.

The record should also explain the role of the 22-agent loop. It supplied structured internal critique and revisions. The agents identified concrete issues, including smooth-entropy interpretation and nonce-allocation requirements. Their agreement is not an independent physical experiment or external peer review.

Reproducible artifacts can make the next stage stronger. The model, candidate representation, exact numerical examples, proof dependencies, and counterexample archive should be available in an appropriate form. Sensitive operational data should remain protected, with limitations of public reproduction stated clearly.

A useful publication can include uncertainty without becoming indecisive. It can say that one theorem has been proved, one composition remains open, and one hardware assumption is unmeasured. Those distinctions help readers decide which parts they can safely reuse.

The proposed standard is a claim that survives being read by someone who does not share the project's enthusiasm. If that reader can reconstruct the argument, identify its premises, and design a meaningful test, the work has become a contribution to a wider research conversation.

The visual language of gradients, palettes, and glass structures can communicate the ambition. The technical record must carry the reasons.

<!-- PAGE 10 -->
## Exercise: choose the next research question
Status: DERIVED

**Exercise.** Three proposed follow-up projects compete for effort. Project A adds more colors and random transformations to encrypted booklets and claims stronger secrecy without changing the security experiment. Project B defines a refinement target for conserved budgets across two replicas and supplies a specific crash trace that could falsify it. Project C studies unopened quantum capsules but has not yet defined the auxiliary classical information. Which projects are ready for which kind of work?

**Answer.** Project A needs a precise security question before its claimed secrecy improvement can be assessed. Colors can be useful semantic aliases, and transformations can have operational purposes, but neither establishes extra private entropy or cryptographic strength without an argument. Its next task is definition and comparison, not a superiority claim.

Project B is ready for focused formal research. Its scope, property, and falsifier are visible. It still needs sound action semantics and a concrete effect interface, but the proposed work can produce a meaningful theorem or counterexample.

Project C is a plausible frontier question with a major missing definition. Its next task is the composed security experiment, including classical ciphertext, metadata, sender exposure, and disclosure ordering. Hardware selection should follow that contract rather than substitute for it.

The exercise suggests a practical allocation of effort: pursue a tractable proof target while developing the more speculative branch's foundations. Keep visual and conceptual exploration as tools for communication and question formation, with their evidential role clearly stated.

The book's central ambition is a system in which entropy, authority, and recovery can be reasoned about together. A future result earns confidence by explaining exactly what it establishes, under which assumptions, and what observation or argument could show it wrong. That standard gives the NAZA research program a path from imaginative concepts to claims that other people can verify.



## Appendix A / Symbols and contracts: Keep quantities and units distinct

Status: REFERENCE

Security arguments are easier to audit when quantities retain their types and units. Entropy is measured in bits. A distinguishing advantage is a probability difference, latency a duration, and permission a set of possible effects. Numerical representations do not make them interchangeable.

| Quantity | Interpretation |
|---|---|
| $H_{\min}(X\mid E)$ | Private uncertainty under the specified side information |
| $\varepsilon$ | A smoothing parameter in a declared metric |
| $\delta$ | A failure probability for a specified certification event |
| $\mathbf Q$ | A vector of permitted resource costs |
| $T$ | A time, with its origin and units stated |
| $P$ | A set of scoped permitted effects |

The same letter can legitimately serve different local purposes, but an equation must identify the one it uses. In particular, the entropy side-information register E is different from the expectation operator. An epoch index is different from elapsed time, even when one happens to increase every day.

A budget comparison is componentwise. If an action budget allows two writes and one thousand bytes, a third write is prohibited even if it uses fewer bytes. A conversion between resources requires a policy rule, not an unexplained addition.

A useful review exercise is to attach a unit or type to every edge in an architecture sketch. An arrow from a risk score to an entropy balance should then demand an explanation. A prediction may authorize a request for new material under local policy; it cannot supply private bits merely because its numeric score is large.

**Answer to the exercise:** the allowed transition changes a decision state or a collection request. The entropy balance changes only after the admission model justifies a new credit. This distinction keeps a control variable from becoming a fictitious physical resource.

## Appendix A / Symbols and contracts: Three ways to state a security error

Status: DERIVED

A bound needs an experiment as well as a number. Consider three expressions that can all contain a small epsilon while describing different things.

A computational distinguishing advantage compares the outputs of a resource-bounded adversary in two specified worlds. A trace-distance statement compares quantum states and supports an information-theoretic interpretation against measurements on the specified registers. A trace-safety statement excludes a class of executions under an idealized transition model. None silently supplies the other two.

For a classical key K with adversary information E and public context T, a typical ideal-key comparison is

$$
\Delta=\frac12\left\|\rho_{KET}-\tau_K\otimes\rho_{ET}\right\|_1.
$$

The ideal state retains the actual E,T marginal. Replacing it with a more convenient unrelated marginal would change the statement. The key length is part of the context when it is public and variable. [S03]

Suppose a normalized accepted branch is a mixture of a good component and a bad component of weight at most delta. If the good component has distance at most eta and the bad component has distance at most one, convexity gives a bound no larger than delta plus eta. The probability must refer to that same accepted branch. A bound on an unconditional bad event cannot be substituted after conditioning without analysis.

Security errors can sometimes be accumulated through a justified hybrid argument or a union bound. Such addition requires specified events or intermediate distributions. It is not a general license to add every epsilon printed by every component.

**Worked check:** an entropy extractor's trace-distance budget and a policy checker's bounded-model violation count have different meanings. Before reporting their sum, define a complete system experiment and prove the reductions connecting both terms. Without that bridge, report the two quantities separately.

## Appendix A / Symbols and contracts: A state coordinate is not a health certificate

Status: PROPOSED

The lifecycle model uses several coordinates because different kinds of progress can occur independently. A compact context is

$$
v=(g,s,d,e,r,j).
$$

Here g identifies an authentication-credential generation; s identifies a session; d identifies a direction; e identifies a secret epoch within that session and direction; r identifies the authority roster and relevant policy version; j identifies a witnessed receipt position.

A changed g can bind a new identity credential without proving that application traffic uses fresh secret material. A changed e can identify a ratchet step without proving that every delayed message uses that step. A changed j can record an authentic decision without proving that every resource has enforced it. A changed r can alter who may approve a request while leaving older certificates usable under a transition rule.

The proposed passport binds these coordinates together with the namespace and protocol version. It records which state an assertion concerns. It does not prove endpoint health, source independence, successful erasure, or organizational separation.

**Synthetic example:** a client presents credential generation 8 and secret epoch 4. A resource has installed generation 8 but still accepts epoch 3 messages from a predecessor session. Declaring the whole connection recovered would hide the legacy cohort. A correct statement names the session, direction, acceptance rule, and protected effects.

The resolution can be strict retirement or an explicitly limited legacy policy. Strict retirement checks the relevant generation at effect commitment. A legacy policy defines which delayed messages may still be delivered and prevents them from acquiring new authority in the recovered cohort.

The coordinates therefore support accountability rather than automatic trust. They make disagreements visible: the sender can identify one lineage while the resource enforces another. Chapter 24 explains why a current, enforceable decision requires more than a signed historical record.

## Appendix A / Symbols and contracts: A compact contract for a research claim

Status: PROPOSED

A research claim should fit into a compact contract that a reviewer can reconstruct without reading an entire implementation. The following fields provide a starting point.

**System and version.** Name the protocol, action semantics, policy, compiler, and resource interfaces. A contract digest identifies this bundle; it does not certify that the bundle is correct.

**Adversary and observations.** State which traffic the adversary sees, which messages it can schedule, which state it can reveal, and whether computation or oracle access is classical or quantum. Describe physical side information separately.

**Protected property.** Choose a confidentiality game, a trace invariant, an information-leakage measure, or a progress statement. Define the protected cohort and the relevant time horizon.

**Premises and exclusions.** State source, authentication, erasure, delivery, storage, clock, and corruption assumptions. Identify previously disclosed information and already completed effects that recovery cannot reverse.

**Evidence and falsifier.** Identify the theorem, derivation, model check, measurement, or test that supports each premise. Then write an allowed observation or execution that would defeat the claim while its premises still hold.

The final clause matters. Removing a required durable ledger and observing a duplicate effect demonstrates why the ledger matters. It does not refute a theorem explicitly conditioned on that ledger. Conversely, observing a duplicate effect while the complete ledger and atomicity premises hold would directly challenge the theorem.

**Exercise:** a design claims that a signed epoch passport proves a node has erased an old key. What field is missing?

**Answer:** the evidence connecting the signed assertion to actual erasure is missing. The signature establishes an accountable assertion under its authentication model. Physical or implementation evidence about erasure requires its own premise and validation. The contract should preserve that unresolved dependency instead of treating the signature as a substitute.

## Appendix B / Entropy calculations: Local mixedness and private uncertainty

Status: DERIVED

![Analytical dephasing model](book-work/figures/dephasing_entropy.png)

This exact model starts with a pure plus-state qubit, applies pure dephasing, and gives the adversary its complete purifying environment. [S16] The later measurement uses the computational basis. The two curves answer different questions: local entropy concerns the qubit's reduced state; private min-entropy concerns the adversary's optimal guess. [S01]

With $r=e^{-\gamma t}$, the private quantity is

$$
H_{\min}(Z\mid E)=-\log_2\left(\frac{1+\sqrt{1-r^2}}2\right).
$$

At $\gamma t=1$, local entropy is approximately 0.900046 bits and private min-entropy approximately 0.051494 bits. The difference is not a paradox: information has become correlated with the accessible environment.

**Check:** if the environment available to the adversary changes, must the same private curve remain valid? No. Recompute the distinguishability of the conditional states on the accessible registers. A local dephasing rate alone does not determine that access.

## Appendix B / Entropy calculations: Spend the whole extraction error budget

Status: DERIVED

Take a normalized admitted branch with a justified smooth-min-entropy lower bound of 512 bits. Let both the smoothing parameter and the conditional certification-failure bound be $2^{-132}$. Assume an independent uniform extractor seed drawn after selection, stopping, admission, and output length are fixed.

For the actual-marginal formulation used in this book, the extraction contribution for ell output bits is one half times two raised to half the difference between ell and the entropy bound. [S03] Under the stated mixture premise for certification failure, a conservative total is

$$
\Delta_{\mathrm{total}}\le\delta+2\varepsilon+\frac12\,2^{(\ell-512)/2}.
$$

Choose a target of $2^{-128}$. At 256 output bits, the extraction term is one half of the target. The smoothing contribution is one eighth of the target, and the certification contribution is one sixteenth. Their total is eleven sixteenths, or 0.6875, times the target.

At 257 bits, the extraction contribution increases to approximately 0.7071068 times the target. Adding the other contributions gives approximately 0.8946068 times the target. At 258 bits, extraction alone reaches the whole target, so the complete bound would exceed it.

**Answer:** 257 bits is the largest integer length admitted by this particular bound and these particular allocations. A simpler conservative policy could release 256. The difference is an efficiency choice under the same premises.

This calculation does not establish that a source supplies 512 private bits. It begins after that certificate has been justified. It also uses a conditional certification-failure probability for the selected branch. If only an unconditional probability is available, the researcher must analyze selection before reusing these numbers. A favorable arithmetic result cannot repair a missing source or conditioning argument.

## Appendix B / Entropy calculations: An accepted branch can be very different

Status: DERIVED

Let X be uniform over the 256 possible eight-bit strings. Before any public selection, its unsmoothed min-entropy is eight bits. Now define admission A to accept exactly when X is the all-zero string.

The admission probability is one over 256. Within the accepted branch, X is known with certainty, so its conditional min-entropy is zero. Calling the original source uniform does not justify treating the admitted output as a uniform key.

If the accepted output is X itself and the ideal comparison is a uniform eight-bit key, the accepted-branch distance is

$$
\Delta_{\mathrm{accept}}=1-\frac1{256}=\frac{255}{256}.
$$

An abort-weighted criterion multiplies this distance by the admission probability:

$$
\Pr(A=1)\Delta_{\mathrm{accept}}=\frac{255}{65536}.
$$

Both statements are correct. They express different guarantees. A small weighted contribution from a rare accepted event does not imply a useful conditional guarantee for the recipient who actually receives a key.

The public admission outcome also changes the information available before conditioning on acceptance. Averaging the optimal guesses across A equal to one and A equal to zero gives guessing probability one over 128, rather than one over 256. The unsmoothed conditional entropy given that public outcome is therefore seven bits.

**Exercise:** can a deterministic hash of the accepted all-zero value restore an unknown key without another private input?

**Answer:** no. Anyone knowing the accepted value and the public hash can compute its image. The example illustrates a selection failure, not a weakness in hashing. A valid extractor application begins with the entropy of the state actually admitted, including its public transcript and independent-seed assumptions.

## Appendix B / Entropy calculations: Two interfaces can expose one random event

Status: DERIVED

Suppose interface A returns a uniformly distributed 256-bit event X. Interface B returns the same event under a different encoding. A third interface C returns a separate 128-bit source Y.

The first two interfaces provide one underlying random event. An invertible representation does not add uncertainty. If B instead returns the bitwise complement of X, it is still completely determined by X. Different outputs and different driver names do not establish independence.

For illustration, assume the joint state factors into genuinely independent source and adversary-register pairs for X and Y, and suppose the corresponding unsmoothed entropy bounds are 256 and 128 bits. Under that strong product-state premise, the joint resource can support a 384-bit entropy claim. Without a joint premise, the two marginal numbers cannot simply be added. [S01]

A proposed ledger would record A and B in one correlation family and record the evidence supporting C's separate contribution. It would debit the credited joint resource according to its extraction argument. An LLM description of A's output would be a derived record in the same family.

**Worked release:** with a justified joint bound of 384 bits, zero smoothing for the toy calculation, and a 256-bit output, the displayed extraction term is

$$
\frac12\,2^{(256-384)/2}=2^{-65}.
$$

A researcher requiring a smaller error must reduce the release length, justify more entropy, or change the complete allocation. Renaming interfaces cannot satisfy that requirement.

**Exercise:** the only evidence for independence is that A and C use different colors in a dashboard. What credit is justified?

**Answer:** the color distinction supplies no independence evidence. Use a defensible joint lower bound and mark the missing premise explicitly. The ledger is useful precisely because it makes this uncertainty visible before a key is released.

## Appendix C / Time and decision calculations: Derive residual exposure from interval area

Status: DERIVED

Consider consecutive nonoverlapping intervals that partition time, with independent and identically distributed positive lengths L and finite first and second moments. A credential remains useful throughout its interval and becomes unusable at its end. Sample a disclosure independently at a stationary calendar time.

Within an interval of length l, the remaining lifetime decreases linearly from l to zero. The area under that remaining-life curve is

$$
\int_0^l(l-t)\,dt=\frac{l^2}{2}.
$$

A renewal-reward argument divides expected area per interval by expected interval length. [S08] The result is

$$
\mathbb E[R]=\frac{\mathbb E[L^2]}{2\mathbb E[L]}.
$$

Writing the second moment as variance plus squared mean reveals the cost of variability:

$$
\mathbb E[R]=\frac{\mathbb E[L]}2+\frac{\operatorname{Var}(L)}{2\mathbb E[L]}.
$$

**Worked comparison:** suppose lifetimes are eight or twelve days with equal probability. The mean is ten days and the variance is four days squared. Expected residual usefulness is therefore 5.2 days. Fixed ten-day lifetimes yield five days under the same independent-time experiment.

The comparison concerns the usefulness of an exposed credential until effective retirement. It does not include an attacker who chooses disclosure times, a controller that stops immediately upon disclosure, or a persistent endpoint compromise that survives rotation. Each changes the experiment.

**Exercise:** why does sampling the beginning of each interval yield a different answer?

**Answer:** every interval is then selected once, without length bias, and the remaining lifetime equals its full length. The expected result is the mean of L. An independently sampled calendar time encounters long intervals more often. The sampling rule is part of the security metric, not a minor detail added after the calculation.

## Appendix C / Time and decision calculations: A daily randomizer with a hard ceiling

Status: DERIVED

![Analytical rotation comparison](book-work/figures/rotation_comparison.png)

For independent daily success probability p, let G be geometric on the positive integers. With a ceiling of m days, the lifetime is the smaller of G and m. Setting q equal to one minus p gives

$$
\mathbb E[L]=\sum_{k=1}^{m}q^{k-1},\qquad
\mathbb E[L^2]=\sum_{k=1}^{m}(2k-1)q^{k-1}.
$$

At p equal to 0.1 and m equal to 30, the mean is 9.576088 days and the second moment is 156.510985 days squared. Their renewal ratio is 8.171968 days.

The matched daily-grid comparator uses nine- and ten-day intervals, with ten-day probability 0.576088. Its mean agrees and its residual is 4.800795 days. The figure also shows the uncapped ten-day-mean comparison.

All bars assume independent calendar-time disclosures and immediate effective retirement. They do not compare adaptive incident-triggered policies. A fair adaptive comparison must model incidents, observations, decisions, and retirement delay jointly.

## Appendix C / Time and decision calculations: A simple cost model for periodic retirement

Status: DERIVED

Assume a healthy system begins each fixed-length epoch uncompromised. The first disclosure arrives at constant Poisson rate lambda. Once disclosed, the credential remains useful until the epoch ends. Rotation restores the starting condition; persistent endpoint control is excluded by assumption.

Let each rotation cost c, and let compromised operation cost w per unit time. The average cost rate for period T is

$$
J(T)=\frac cT+w\left[1-\frac{1-e^{-\lambda T}}{\lambda T}\right].
$$

The bracket is the expected compromised fraction of an epoch. It comes from integrating the probability that the first disclosure has occurred by each time inside the epoch. This derivation has a different sampling experiment from asking about the residual after an independent stationary disclosure.

When lambda times T is small, expansion of the exponential gives

$$
J(T)\approx\frac cT+\frac{w\lambda T}{2}.
$$

The stationary point of that approximation is

$$
T^*_{\mathrm{approx}}=\sqrt{\frac{2c}{w\lambda}}.
$$

For synthetic values c equal to one cost unit per rotation, w equal to ten cost units per compromised day, and lambda equal to 0.01 per day, the approximation gives 4.472 days. The exact model optimum is about 4.540 days. The difference illustrates approximation error rather than a recommended operational schedule.

**Exercise:** which assumption fails if a persistent attacker reads every replacement key?

**Answer:** rotation no longer restores the uncompromised starting condition. The compromised fraction cannot be reset using this model. Endpoint recovery, trustworthy new randomness, and credential repair must enter the state transition before the cost calculation can describe the system. Optimizing a schedule under a false reset assumption can produce a precise but irrelevant answer.

## Appendix C / Time and decision calculations: A high signal needs a population model

Status: DERIVED

![Forecast base-rate calculation](book-work/figures/forecast_base_rate.png)

Assume event prevalence pi, sensitivity s, and specificity c. Bayes' rule gives

$$
\Pr(Y=1\mid H=1)=\frac{s\pi}{s\pi+(1-c)(1-\pi)}.
$$

With prevalence 0.0001 and both conditional rates equal to 0.99, the positive predictive value is approximately 0.00980392. In one million hypothetical cases, the expected positive signals contain 99 true events and 9,999 false positives.

These are population expectations, not observed counts. The graph varies prevalence while holding the assumed conditional rates fixed. It therefore illustrates how a signal's interpretation changes even when those rates are unchanged.

A decision still needs intervention losses. A cheap reversible action can be justified at a lower probability than a disruptive recovery operation. Neither the phrase high confidence nor a random daily threshold supplies those losses. Chapter 28 defines the event and calibration problem; Chapter 30 studies the value of additional information.

## Appendix D / Trace workbook: From complete ciphertext to one admitted booklet

Status: PROPOSED

Consider a synthetic booklet containing four indexed ciphertext chunks and three registered action slots. The preliminary header D identifies the issuer, recipient, parent grant, context, chunk count, and action schema. Each chunk authenticates its index and the relevant header commitment. A final manifest binds D and a commitment to the indexed ciphertexts.

The order of construction matters. Encrypting each chunk using a root that itself depends on those ciphertexts creates a circular definition. The proposed framing instead makes the preliminary context available before encryption, then commits to the completed ciphertext collection afterward.

A receiver obtains chunks zero, one, and three, each with a valid membership proof. Membership establishes that these chunks belong to the committed collection. It does not establish that chunk two is present. No action is admitted from this incomplete prefix.

After chunk two arrives, the receiver checks exact indexed coverage, aggregate length, canonical parsing, cryptographic authentication, identity binding, authority, and epoch rules. The final acceptance identifies the immutable slots that the effect system may later consume.

HPKE supplies a precisely specified cryptographic interface, while ordering, replay, and application-level semantics need their own treatment. [S06] A commitment structure likewise proves only its defined relationship. [S14]

**Exercise:** a replica has already encrypted chunk two but lost the acknowledgement. Should it encrypt the same plaintext again with the same key and nonce?

**Answer:** the selected profile retransmits the stored ciphertext. If it cannot determine whether the encryption state was consumed, it abandons that context and establishes a fresh one. A chunk index or a changed associated-data label does not itself establish nonce uniqueness. This is a conservative allocation rule for the chosen nonce-based encryption profile.

## Appendix D / Trace workbook: A crash exposes the effect boundary

Status: PROPOSED

A parent grant permits one committed write. Its booklet has one accepted slot. Two replicas share a durable admission record but the external effect service does not share their transaction.

| Event | State visible afterward |
|---|---|
| Replica A admits the slot | Slot is valid and pending |
| A requests the external write | The effect service commits it |
| A crashes before recording completion | Completion remains ambiguous |
| Replica B retries the pending request | A second effect may occur |

The trace does not require a broken cipher or a forged signature. It exposes a gap between durable authorization state and external effect state.

A proposed solution chooses a single identity for the committed action instance. Either an atomic transaction includes consumption and the effect, or the effect service durably recognizes that identity and returns the previously recorded outcome on a retry. Admission-only deduplication is insufficient.

The budget should retain the pending reservation while the outcome is ambiguous. Releasing it because an acknowledgement is missing can allow a new child action to spend the same allowance. Keeping it reserved may temporarily reduce availability, but it preserves the stated upper bound.

**Exercise:** does marking the slot spent before requesting the effect solve everything?

**Answer:** it prevents one class of duplicate authorization but can lose work if the process crashes before the effect occurs. At-most-once commitment and guaranteed completion are different properties. A useful theorem names which one it establishes and states the progress assumptions separately.

The target is injective slot use with conserved liabilities, conditional on the stated durable identity, mediation, and atomicity or idempotency premises.

## Appendix D / Trace workbook: Locate the recovery cut in a timeline

Status: PROPOSED

Use a synthetic timeline measured in arbitrary time units. Persistent compromise ends at time zero. A previously stolen authentication credential is replaced through an independently trusted identity path at time two. Fresh secret state is installed at time three. A witness records retirement at time four. The last protected resource installs and enforces its generation fence at time six.

The recovery claim for that resource cannot begin merely because the fresh secret existed at time three. It must account for the acceptance rules that remained in force until time six.

Now place a delayed request between the events. It was authorized under the old generation before the fence but reaches effect commitment at time seven. Under strict retirement, the resource checks the current generation atomically at commitment and rejects the stale request.

A lease policy could instead permit specified predecessor work until an expiry boundary. That is a different contract. It requires a definition of the permitted work, clock assumptions, and the time at which the new guarantee begins.

Existing ratchet specifications distinguish fresh inputs, evolving chains, retained skipped-message keys, and limitations on recovery. [S09] The proposed NAZA cut connects the cryptographic lineage to the actual resource boundary.

**Exercise:** if an old encrypted message is reauthenticated under current authority, has its earlier confidentiality been restored?

**Answer:** no. A new authorization can permit a new effect, but it cannot remove knowledge already obtained from the old ciphertext or plaintext. The recovered cohort describes future protected behavior. It excludes previously disclosed information and completed effects.

A finite bound on time six also needs component progress bounds. Eventual delivery alone supplies no universal deadline. The timeline is a declared example, not evidence that a real distributed system meets those delays.

## Appendix D / Trace workbook: Compare interventions on separate branches

Status: ASSUMED-IMPOSSIBLE

This workbook page grants the hypothetical oracle defined in Chapter 29. It supplies true intervention-specific outcomes for a fixed synthetic state and horizon. The added access is an axiom, not a claim about a physical simulator.

Consider waiting, rotating, and recovering the endpoint. Let rotation cost two units, recovery eight units, and a key-theft event one hundred units.

| Stipulated world | Wait | Rotate | Recover |
|---|---:|---:|---:|
| Temporary credential exposure | 1 | 0 | 0 |
| Persistent endpoint control | 1 | 1 | 0 |

The entries indicate whether the defined future event occurs under each complete intervention. In the first world, the losses are one hundred, two, and eight. Rotation minimizes the stated loss. In the second, they are one hundred, one hundred two, and eight. Recovery minimizes it.

The comparison clarifies the exact requested sentence:

> signal high if key theft risk exists in our quantum simcaster futuretuned casting

A high signal about the wait branch can remain correct even when the selected action prevents that branch's event. It need not equal the actual outcome after intervention.

**Exercise:** replace the oracle with an untrusted signal that reports zero risk in every branch. Which guarantees should survive?

**Answer:** ordinary permission, entropy-admission, parsing, and retirement rules should remain intact. Decision quality may deteriorate, because the forecast is wrong. The forecast must not create additional authority or certify new private randomness.

Bind the query to its snapshot, event, horizon, and intervention; changed fields require a new answer. A correct result within this stipulated world does not demonstrate physical availability.

## Appendix E / Evaluation contracts: State a source certificate's assumptions

Status: PROPOSED

A useful source certificate describes an admitted random variable rather than a device's reputation. The following filled example is a proposed record for a synthetic experiment.

**Object.** Block B17 contains the output of a declared classical-quantum source model. Its collection rule and public tests are frozen before the experiment. The model includes the adversary's specified environment registers; it does not assume that all inaccessible equipment is trustworthy merely because it is outside a diagram.

**Selection.** Admission A and public output length L are defined functions of the permitted observations. The certificate includes the complete selection and stopping transcript. Its lower bound applies to the normalized branch A equal to one and L equal to 256, or explicitly uses a different weighted criterion.

**Bound.** The model justifies a smooth-min-entropy lower bound k with smoothing epsilon. A separate delta describes certification failure in the same experiment. The record identifies the theorem or exact calculation supporting each number. A confidence percentage without that relationship is insufficient.

**Seed.** The extractor seed is uniform and independent under the selected branch, drawn after selection, stopping, admission, and length are fixed. Any reused seed or correlated basis choice receives a separate argument.

**Dependencies and consumption.** Another interface describing B17 points to the same correlation family. The release record identifies which entropy credit is consumed. Further extraction requires a joint-output or residual-entropy justification rather than a fresh label.

**Challenge.** The falsifier is a source or execution satisfying all recorded premises that violates the claimed smooth bound or complete output-distance budget. A raw guessing-probability comparison is used directly only for an unsmoothed claim.

This record does not itself certify a physical source. It makes clear what a physical characterization, mathematical theorem, or implementation argument would have to supply. Chapters 7 through 11 develop those obligations.

## Appendix E / Evaluation contracts: A filled comparison for conserved booklets

Status: PROPOSED

Consider a bounded model with two replicas, one parent grant, two possible child slots, and one external effect service. The parent permits a total cost of one. Messages may be delayed, duplicated, or lost, and a replica may crash between any two modeled transitions.

Compare two candidate policies. The first checks only whether a requested effect belongs to the parent permission set. The second also maintains disjoint reservations and a durable consumption identity. Both use the same authenticated framing and the same registered action semantics.

**Primary outcome.** Search for a trace in which committed cost exceeds one or two committed instances consume the same slot. Count a violation only under the candidate's stated premises. Record the complete counterexample, including which durability and effect-service operations actually occurred.

**Functionality control.** Each candidate must admit at least one ordinary authorized execution that commits a single effect. A candidate that rejects every request cannot win through vacuous safety. Stronger availability requirements, if intended, are declared separately.

**Resource control.** Give both search procedures the same candidate and model-checking budget. Freeze the compiler, event definitions, crash transitions, observation map, and policy semantics before generating candidates. Timeouts remain unknown outcomes.

**Ablations.** Remove the shared reservation frontier, current-policy check, or durable effect identity one at a time. An ablation that violates a removed premise tests that premise's necessity. It does not falsify a conditional theorem that requires it.

**Reporting.** Publish the bounded model, exact search horizon, candidate digests, completed obligations, unknown outcomes, and positive witnesses. Do not report finite-model success as a general cryptographic proof.

This is a concrete proposed comparison, not a completed experiment. Its benefit is a disciplined question: does conservation-aware typing eliminate a defined class of bad candidates while preserving useful behavior under matched assumptions?

## Appendix E / Evaluation contracts: Keep an evidence map separate from a confidence score

Status: PROPOSED

A single score tends to conceal the fact that different premises require different kinds of support. An evidence map makes those differences inspectable.

For an entropy claim, the relevant support may be a source theorem, characterization data, and an argument covering adaptive selection. For a booklet claim, it may be action semantics, a refinement relation, and durable transaction behavior. For recovery, it may include an independent identity path, key-lineage freshness, and enforcement coverage.

A synthetic NAZA record can use four fields for each premise: the claim identifier, the evidence object, the conditions under which that evidence applies, and the unresolved dependency. A measured record identifies its acquisition process and uncertainty; the word measured does not automatically establish accuracy or independence.

The record must also describe version relationships. A successful test of compiler version one does not automatically apply to version two. An unchanged source-code file can still sit in a changed administrative or physical environment. A digest identifies bytes, while the full premise may concern behavior outside those bytes.

**Exercise:** three agents repeat an argument originally supplied by a fourth agent. Should the evidence map record four independent confirmations?

**Answer:** it should preserve the dependency. The repeated outputs may help editorial review, but they are not four independent measurements or proofs. The same principle applies to two dashboards reading one sensor and two authorities sharing one recovery account.

An unknown premise is a useful output. It identifies the work that could materially improve the claim. Replacing unknown with a reassuring average can make the map less informative.

The purpose of this record is to guide revisions. When a premise changes, identify which claims depend on it and which evidence remains applicable. This is more useful than maintaining an undifferentiated confidence total for the entire architecture.

## Appendix E / Evaluation contracts: Three tests for a proposed system theorem

Status: PROPOSED

Before attempting a complete composition proof, apply three diagnostic tests to the intended statement.

**Test one: substitute an allowed exposure.** If the theorem promises recovery after root-state disclosure, reveal exactly that state in the experiment. Identify the fresh contribution that becomes unknown to the adversary afterward. If the argument quietly assumes the revealed state remains secret, the theorem addresses the wrong experiment.

**Test two: follow the effect beyond acceptance.** Let a request pass all cryptographic and policy checks, then delay its external effect across a retirement event. Determine which resource operation enforces the generation fence. If no modeled operation observes the fence at commitment, the theorem cannot establish strict post-retirement exclusion.

**Test three: preserve the observation map.** Give the observer every length, timing, error, public identity, and selected state field that the model says it receives. Check whether a claimed equivalence survives. Removing an inconvenient observation changes the claim rather than proving it.

A successful diagnostic does not complete the proof. It establishes that the theorem is at least aimed at the intended problem. The next step is to separate primitive assumptions, protocol invariants, implementation refinement, physical premises, and progress requirements.

**Answered exercise:** a symbolic model proves that no unauthorized commit event occurs. The compiler emits that event only for some registered effect handlers. What is missing?

The observation and refinement boundary is incomplete. The absence of a modeled event does not establish the absence of an uninstrumented effect. The trusted compiler or monitor must connect every protected effect to the event semantics, and complete mediation must remain an explicit premise.

The strongest proposed NAZA theorem combines sound entropy admission, conserved action authority, and sustained recovery. Each diagnostic helps keep that combined goal from inheriting an unnoticed mismatch between its component statements.

## Appendix F / Research provenance: The first eleven roles in the research loop

Status: RESEARCH RECORD

The original theory exercise used 22 separately assigned roles. Later roles criticized and revised earlier notes. These were the first eleven assignments.

| Role | Assigned focus |
|---|---|
| 01 | Entropy accounting and extraction |
| 02 | Multi-assumption composition |
| 03 | Stochastic rotation control |
| 04 | Palette security types |
| 05 | Decoherence and private randomness |
| 06 | Bounded encrypted booklets |
| 07 | Post-compromise recovery |
| 08 | Threshold custody and refresh |
| 09 | Epoch witnesses and rollback |
| 10 | Constrained LLM synthesis |
| 11 | Traffic metadata and shaping |

These roles provided different questions, not independent experimental populations. Their shared conceptual and model background matters when interpreting agreement. A useful result from the loop was a corrected statement or a sharper counterexample, rather than a vote that the design was secure.

The foundational notes separated kinds of uncertainty and authority that were initially easy to combine in language. In particular, visible randomness, authenticated content, current state, and enforceable effects needed different definitions.

The book expands those distinctions into original exposition and worked examples. It does not treat an earlier draft note as a theorem. When a later review corrected an earlier formulation, the corrected contract governs the final synthesis.

## Appendix F / Research provenance: Critique, revision, and the final challenge

Status: RESEARCH RECORD

The remaining roles converted the initial topic studies into a more coherent research program.

| Role | Assigned focus |
|---|---|
| 12 | Intervention-indexed oracle |
| 13 | Entropy and decoherence critique |
| 14 | Composition and booklet critique |
| 15 | Lifecycle and witness critique |
| 16 | Revised quantum and oracle model |
| 17 | Revised typed booklet architecture |
| 18 | Revised recovery contract |
| 19 | Formal security obligations |
| 20 | Quantitative checks and evaluation |
| 21 | Novelty audit and priorities |
| 22 | Final synthesis challenge |

The revision roles were important because a correct statement in one note could become incorrect when attached to another. An independent-time exposure formula does not automatically evaluate incident-triggered stopping. A first fresh ratchet output does not establish protection for every later accepted message. A valid historical certificate does not establish current authorization.

The final challenge identified specific corrections to the root brief, including the distinction between smooth entropy and actual guessing probability, and an explicit key-nonce allocation invariant across crashes and replicas. Those corrections were incorporated into the foundation used for this book.

The word review here means structured internal analysis. No external cryptanalyst certified the construction, no physical future detector was demonstrated, and no formal checker established the proposed end-to-end theorem.

## Appendix F / Research provenance: Corrections that changed the architecture

Status: RESEARCH RECORD

Several revisions did more than improve wording. They changed what the proposed system would have to establish.

**Accepted entropy.** The source bound must describe the admitted branch, including public length and selection information. A smooth-min-entropy certificate cannot be compared directly with the actual guessing probability as if smoothing were absent. This correction changed the falsifier and the complete release budget.

**Atomic effects.** Complete authenticated booklet framing does not establish unique external effects. Durable reservations and a shared effect identity must cross the transaction boundary. This correction changed the system theorem from a message-acceptance statement to a committed-effect statement.

**Recovery cohorts.** New keys do not automatically protect delayed old traffic. The claim now names the session, direction, lineage, and acceptance policy. The recovery cut includes resource enforcement and independent credential repair where required.

**Signing horizons.** A limit on currently compromised machines is not necessarily a limit on all usable stolen signing credentials. The authority model must account for certificate lifetimes, accumulated exposures, and roster transitions.

**Intervention semantics.** A warning that predicts a dangerous wait branch is compatible with an action that prevents it. A perfect actual-outcome alarm combined with guaranteed prevention can produce an inconsistent toy specification. The oracle query therefore names its intervention.

**Physical uncertainty.** Local mixedness and private entropy are distinct. The decoherence example now identifies the adversary's accessible purification rather than treating noise as automatic secrecy.

These changes illustrate the value of a loop that preserves counterexamples. A design becomes stronger as a research object when it states a narrower, better-supported claim and identifies the work needed to extend it. The corrected scope is part of the contribution, not an inconvenience to hide.

## Appendix F / Research provenance: From a beautiful surface to an examinable claim

Status: EDITORIAL

![The authority surface concept](generated_images/exec-dcda41c9-2340-40da-baaa-8ac8bc9f5b5d.png)

The authority surface gives the research a recognizable visual language. Its layers suggest scoped instructions; its compartments suggest finite allowances; its enclosure suggests a shared authenticated context.

The technical questions remain beneath that surface. Does each committed action correspond to a unique accepted slot? Do descendants conserve the parent's budget? Does the resource reject a retired generation at the moment an effect commits? Which source model justifies the key material?

A productive next research result would answer one of those questions under an explicit model and then test its composition with the others. It would not need to claim an entirely new category of encryption to be valuable.

The book ends with primary references because the proposed architecture rests on established ingredients while leaving its own obligations visible. The visual ambition and the mathematical discipline are meant to support the same goal: a system whose claims can be understood, challenged, and revised.

# Primary references

**[S01] König, Renner, and Schaffner.** *The Operational Meaning of Min- and Max-Entropy*. https://arxiv.org/abs/0807.1338

**[S02] NIST.** *SP 800-90B: Entropy Sources Used for Random Bit Generation*. https://csrc.nist.gov/pubs/sp/800/90/b/final

**[S03] Tomamichel, Schaffner, Smith, and Renner.** *Leftover Hashing Against Quantum Side Information*. https://arxiv.org/pdf/1002.2436

**[S04] Denning.** *A Lattice Model of Secure Information Flow*. https://faculty.nps.edu/dedennin/publications/lattice76.pdf

**[S05] Birgisson et al..** *Macaroons: Cookies with Contextual Caveats for Decentralized Authorization in the Cloud*. https://research.google/pubs/macaroons-cookies-with-contextual-caveats-for-decentralized-authorization-in-the-cloud/

**[S06] IETF.** *RFC 9180: Hybrid Public Key Encryption*. https://www.rfc-editor.org/rfc/rfc9180.html

**[S07] Bindel et al..** *Hybrid Key Encapsulation Mechanisms and Authenticated Key Exchange*. https://www.douglas.stebila.ca/research/papers/PQCrypto-BBFGS19/

**[S08] Gallager.** *MIT 6.262 Lecture 11: Renewal Reward Processes*. https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/f3987f27eae61cd3ef84b1068f16073f_MIT6_262S11_lec11.pdf

**[S09] Signal.** *The Double Ratchet Algorithm*. https://signal.org/docs/specifications/doubleratchet/

**[S10] Signal.** *The ML-KEM Braid*. https://signal.org/docs/specifications/mlkembraid/

**[S11] Shamir.** *How to Share a Secret*. https://dspace.mit.edu/entities/publication/91c51bfc-5678-409c-80c5-44ce8fcdbadf

**[S12] Herzberg et al..** *Proactive Secret Sharing*. https://www.cs.cornell.edu/courses/cs754/2001fa/339.PDF

**[S13] Castro and Liskov.** *Practical Byzantine Fault Tolerance*. https://www.usenix.org/legacy/publications/library/proceedings/osdi99/full_papers/castro/castro_html/castro.html

**[S14] IETF.** *RFC 9162: Certificate Transparency Version 2.0*. https://www.rfc-editor.org/rfc/rfc9162.html

**[S15] Gilbert and Lynch.** *Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services*. https://www.comp.nus.edu.sg/~gilbert/pubs/BrewersConjecture-SigAct.pdf

**[S16] Zurek.** *Decoherence, Einselection, and the Quantum Origins of the Classical*. https://arxiv.org/abs/quant-ph/0105127

**[S17] Broadbent and Islam.** *Quantum Encryption with Certified Deletion*. https://arxiv.org/abs/1910.03551

**[S18] Alur et al..** *Syntax-Guided Synthesis*. https://www.microsoft.com/en-us/research/publication/syntax-guided-synthesis-2/

**[S19] Tamarin Prover.** *Limitations and Modeling Issues*. https://tamarin-prover.com/manual/master/book/014_limitations.html

Companion: [modeling issues](https://tamarin-prover.com/manual/master/book/010_modeling-issues.html), including existential traces.

**[S20] Piotrowska et al..** *The Loopix Anonymity System*. https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/piotrowska

**[S21] NIST.** *FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard*. https://csrc.nist.gov/pubs/fips/203/final

**[S22] NIST.** *FIPS 204: Module-Lattice-Based Digital Signature Standard*. https://csrc.nist.gov/pubs/fips/204/final

**[S23] NIST.** *FIPS 205: Stateless Hash-Based Digital Signature Standard*. https://csrc.nist.gov/pubs/fips/205/final

**[S24] NIST.** *SP 800-38D: Galois/Counter Mode and GMAC*. https://csrc.nist.gov/pubs/sp/800/38/d/final

**[S25] IETF.** *RFC 5116: An Interface and Algorithms for Authenticated Encryption*. https://www.rfc-editor.org/rfc/rfc5116.html

**[S26] IETF.** *RFC 5869: HMAC-based Extract-and-Expand Key Derivation Function*. https://www.rfc-editor.org/rfc/rfc5869.html

**[S27] IETF.** *RFC 8446: The Transport Layer Security Protocol Version 1.3*. https://www.rfc-editor.org/rfc/rfc8446.html

**[S28] IETF.** *RFC 4251: The Secure Shell Protocol Architecture*. https://www.rfc-editor.org/rfc/rfc4251.html

**[S29] IETF.** *RFC 4253: The Secure Shell Transport Layer Protocol*. https://www.rfc-editor.org/rfc/rfc4253.html

**[S30] IETF.** *RFC 4254: The Secure Shell Connection Protocol*. https://www.rfc-editor.org/rfc/rfc4254.html

**[S31] NIST.** *SP 800-57 Part 1 Revision 5: Recommendation for Key Management*. https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final

**[S32] NIST.** *SP 800-90A Revision 1: Deterministic Random Bit Generators*. https://csrc.nist.gov/pubs/sp/800/90/a/r1/final

**[S33] NIST.** *SP 800-56C Revision 2: Key-Derivation Methods in Key-Establishment Schemes*. https://csrc.nist.gov/pubs/sp/800/56/c/r2/final

**[S34] Tomamichel and Renner.** *A Uncertainty Relation for Smooth Entropies*. https://arxiv.org/abs/1009.2015

**[S35] Shor.** *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer*. https://arxiv.org/abs/quant-ph/9508027

**[S36] Grover.** *A Fast Quantum Mechanical Algorithm for Database Search*. https://arxiv.org/abs/quant-ph/9605043

**[S37] Lindblad.** *On the Generators of Quantum Dynamical Semigroups*. https://doi.org/10.1007/BF01608499

**[S38] Zhou, Schneider, and van Renesse.** *APSS: Proactive Secret Sharing in Asynchronous Systems*. https://www.cs.cornell.edu/fbs/publications/apssTISS.pdf

**[S39] Howard, Ramdas, McAuliffe, and Sekhon.** *Time-Uniform, Nonparametric, Nonasymptotic Confidence Sequences*. https://arxiv.org/abs/1810.08240

**[S40] Dupuis, Fawzi, and Renner.** *Entropy Accumulation*. https://arxiv.org/abs/1607.01796

**[C01] Pearl.** *Causal Inference in Statistics: An Overview*. https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf

**[C02] Brier.** *Verification of Forecasts Expressed in Terms of Probability*. https://journals.ametsoc.org/view/journals/mwre/78/1/1520-0493_1950_078_0001_vofeit_2_0_co_2.xml
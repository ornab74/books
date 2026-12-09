# NAZA Hypersimulator: theoretical security architecture

**Research date:** 9 December 2026.  
**Scope:** theories, equations, candidate innovations, adversarial critique, and proof obligations.  
**Review status:** completed 22-agent theory loop; final-review corrections incorporated.  
**Observation provenance:** no physical sensor measurements or incident evidence were supplied for this exercise. Numerical examples below are DERIVED from explicitly stated toy assumptions.

## Executive proposal

The strongest research direction is a system that binds five things together: certified private entropy, narrowly scoped authority, authenticated key epochs, recovery from transient compromise, and explicit evidence provenance. The palette becomes a typed policy interface. Booklets become consumable capabilities. LLMs search for designs and explanations while a fixed checker supplies the admission rules. A hypothetical future-risk oracle is a separately declared extension.

These are candidate integrations. No new primitive has been proved stronger than ML-KEM, ML-DSA, or AES. “Innovation” here means a proposed architecture or research question, not an established claim of scientific priority. Existing results are attributed; new guarantees are written as targets to prove or hypotheses to test.

The user's research sentence remains:

> signal high if key theft risk exists in our quantum simcaster futuretuned casting

The rest of this notebook gives that sentence explicit semantics without turning a simulated output into evidence about an actual server.

## 1. Contract, variables, and claims

We distinguish five statuses:

| Status | Meaning |
|---|---|
| ESTABLISHED | A result or mechanism supported by the cited literature |
| DERIVED | A deduction from the assumptions written here |
| PROPOSED | A candidate design that has not received an end-to-end proof |
| CONJECTURE | A specific claim awaiting proof or disconfirmation |
| ASSUMED-IMPOSSIBLE | An extra oracle capability granted only inside the counterfactual model |

These statuses are different from observation provenance. An input can be MEASURED, IMPORTED, SIMULATED, DERIVED, ASSUMED-IMPOSSIBLE, or UNKNOWN. “Measured” identifies an acquisition process; it does not automatically establish accuracy, independence, or truth. Authentication establishes a record's origin and integrity, not the truth of its contents.

The baseline adversary can observe and modify network traffic, obtain designated past state snapshots, correlate public metadata, and run quantum polynomial-time computation where the chosen cryptographic definition permits it. The exposure model must identify which keys, random coins, authentication credentials, and endpoint states are compromised. A claim about recovery additionally states when persistent access ends. Delivery, erasure, trusted storage, and clock assumptions are explicit.

The information-theoretic entropy statements optimize over unrestricted measurements on the specified side information \(E\). Computational resource restrictions apply to the separate cryptographic games. Certified deletion uses its source theorem's own adversary and accepted-event definition.

Let an epoch be an authenticated logical version, not merely a date. Let \(T_e\) be its public transcript; \(E\) the adversary's classical or quantum side information; \(P_e\) an authority policy; and \(L\) the duration for which a credential remains usable. Different mechanisms address different failure dimensions. We therefore evaluate a vector of confidentiality advantage, authentication advantage, authority violations, rollback violations, recovery latency, metadata leakage, and availability cost. Those quantities cannot be collapsed into an invented number of “hyper-encryption bits.”

## 2. Candidate A: an entropy admission ledger

### Established resource

For a classical raw block \(X\) and quantum side information \(E\), conditional min-entropy is operationally

\[
H_{\min}(X\mid E)=-\log_2 p_{\mathrm{guess}}(X\mid E).
\]

The guessing probability is optimized over all measurements on the specified \(E\). A uniform-looking sensor output can have zero private entropy if its complete value is copied into \(E\). [S1]

If a public algorithm or LLM produces \(Y=f(X,R,T)\), with sampling coins \(R\) and public context \(T\), then

\[
H_{\min}(Y\mid E,T)\leq H_{\min}(X,R\mid E,T).
\]

Guessing the full input permits guessing its image. Secret sampling coins can contribute their own entropy; an elaborate representation cannot create additional private uncertainty from already known inputs.

### Proposed admission object

For each raw block, the ledger records its origin, collection interval, correlation family, adversary-access model, lower-bound certificate, extractor-seed assumptions, transcript dependencies, security-error allocation, and whether its credited resource has already been consumed.

Two interfaces observing the same physical event share one credit. A hardware sensor and an LLM description of its readings are not two independent sources. Different brands or drivers do not prove independence either. Correlated sources need a joint bound rather than a sum of marginal estimates. NIST SP 800-90B provides entropy-source and health-test requirements; passing its tests does not by itself model arbitrary quantum side information. [S2]

Take a justified lower bound \(k\leq H_{\min}^{\varepsilon}(X\mid E,T)\), where \(T\) includes public admission information. For an independent uniform seed \(D\) and a two-universal hash producing \(\ell\) bits, a standard conservative formulation is

\[
d_{\mathrm{sec}}
=\frac12\left\|\rho_{KDET}-\tau_K\otimes\rho_{DET}\right\|_1
\leq 2\varepsilon+\frac12\,2^{(\ell-k)/2}.
\]

The bound assumes the stated admitted-state entropy premise. Estimation errors and conditioning on successful admission need their own analysis; they are not fixed by adding a confidence percentage to a report. [S3]

A convenient proposed release budget, for \(0<\eta<1\), is

\[
B=\max\!\left\{0,\left\lfloor k-2\log_2(1/\eta)\right\rfloor\right\},
\qquad
0<\ell\leq B.
\]

Under the preceding premises, the extraction term is at most \(\eta/2\). One extracted block can feed a separately justified key-derivation scheme; that does not re-credit its physical entropy.

**DERIVED toy example:** with \(k=512\) bits, zero smoothing for illustration, and \(\ell=256\), the displayed bound is at most \(2^{-129}\). This is arithmetic under a supplied entropy premise, not a measurement of a device.

The ledger also enforces maximum collection age and declared disclosure limits. Age is a policy condition, not a claim that entropy exponentially decays with time. An oracle warning may request fresh material or tighten permissions; it cannot increase the credited entropy.

### Selection, stopping, and variable output length

Let \(A\) denote admission and \(L_K\) the public key length. A variable-length proposal must justify a bound for each normalized accepted branch:

\[
k_\ell\le H_{\min}^{\varepsilon_\ell}
(X\mid E,T,A=1,L_K=\ell).
\]

Here \(T\) includes source selection, tests, stopping time, and prior disclosures. Draw the uniform extractor seed after selection, stopping, admission, and length are fixed; any seed reuse needs its own independence argument. A fixed-time confidence statement does not automatically survive repeated testing until success. Use a time-uniform certificate or a theorem for the selected stopping rule.

If \(\Delta_\ell\) denotes the trace-distance error on that branch, an alternative abort-weighted goal is

\[
\Pr(A=1)\sum_{\ell\ge1}
\Pr(L_K=\ell\mid A=1)\Delta_\ell
\le\eta_{\mathrm{ext}}.
\]

This does not promise the same conditional error for rare accepted branches. Report acceptance rates, public lengths, certification error, and extractor error separately. A conservative single-spend ledger can be relaxed only with a joint-output or residual-entropy argument; it is not a theorem that a raw block can never support more than one extraction.

**Research hypothesis:** joint certificates, explicit correlation families, and single-use crediting reduce unjustified entropy claims compared with per-device counters.

**Falsifier:** an admitted source model satisfying every declared premise violates its claimed smooth-min-entropy lower bound, or released output violates the stated trace-distance budget including smoothing and certification error. Raw guessing probability is the direct criterion only for the unsmoothed definition; it cannot be substituted unchanged for smooth entropy. Another decisive test uses two source interfaces returning the same underlying sample: separate credit must not be awarded.

## 3. Candidate B: a palette of authenticated permissions

A color is a visible alias for a semantic context

\[
c=(\mathrm{tenant},\mathrm{compartment},\mathrm{purpose},
e,\mathrm{policyDigest},\mathrm{schemaVersion}).
\]

The cryptographic object binds this descriptor. Changing an RGB value does not change the descriptor, permission, epoch, or key. Text and shape labels preserve accessibility.

There are two separate structures:

1. Authority describes which effects are permitted.
2. Information-flow policy describes where information may move.

Neither is a ranking of whether a claim is true. Denning's information-flow lattice is an established foundation, while the proposed palette integrates typed authority, provenance, and epoch rules. [S4]

For a finite universe of scoped effects, authority sets obey

\[
P'\preceq P\iff P'\subseteq P,\qquad
P_1\wedge P_2=P_1\cap P_2.
\]

A delegated grant may reduce effects, shorten expiry, narrow recipients, or lower budgets. An arbitrary holder cannot grant a union of rights merely because union exists mathematically. Capability attenuation has established precedents such as macaroons. [S5]

For message \(i\), define an injective, canonical associated-data encoding:

\[
A_i=\operatorname{Encode}
(v,\mathrm{suite},c,\mathrm{peers},\mathrm{direction},
i,H(\mathrm{grant}),H(\mathrm{provenance}),H(T_e)).
\]

\[
C_i=\operatorname{AEAD.Enc}(K_c,N_i,M_i,A_i).
\]

The application then checks

\[
\mathrm{Accept}_i=
\mathrm{AuthOK}_i\land
\mathrm{Authorized}_i\land
\mathrm{EpochAllowed}_i\land
\mathrm{Fresh}_i\land
\mathrm{SchemaExact}_i.
\]

A valid authentication tag alone does not supply the other predicates. Sensitive provenance should remain encrypted; even a public digest can disclose a low-entropy fact.

**Proposed innovation:** a palette compiler derives each action's effects from registered semantics, checks attenuation, and binds the resulting descriptor to both the transcript and encryption context. The display merely reflects that verified meaning.

**Conjectural property:** changing secrets outside a domain's authorized view should leave that domain's observations computationally indistinguishable, except for explicitly allowed leakage. Length, timing, errors, destinations, and declassification must be part of the observation model.

**Falsifier:** a repaint changes permission, an attenuated child gains an effect, or an authentic old-epoch object becomes usable after its epoch is retired.

## 4. Candidate C: booklets as consumable, bounded programs

An encrypted booklet contains formal action identifiers and constrained parameters. It is not a general shell script. It binds an issuer, recipient, execution domain, parent grant, epoch, expiry/cutoff, exact chunk count, total length, policy, and resource budget.

Let \(D\) be that canonical header. Chunk associated data binds \(H(D)\), its index, total count, and declared length. A final manifest commits to indexed ciphertexts:

\[
R=\operatorname{MerkleRoot}
\left(H(\mathrm{leafTag}\parallel\operatorname{Encode}(i,C_i))\right)_{i=0}^{n-1}.
\]

The final signature binds \(D\) and \(R\). The root is not inside the preliminary header used to create those ciphertexts, avoiding a circular dependency.

Merkle inclusion proves membership, not completeness. Acceptance requires every committed index exactly once, every authentication check, exact framing and aggregate length, and complete parsing before any action is admitted. AEAD message ordering and replay are application concerns; HPKE explicitly states important limits in this area. [S6]

For every actual AEAD encryption invocation, the \((K,N)\) pair must be unique across all chunks, directions, sessions, epochs, and crash recovery. Authenticate context and use a scheme with a justified key and nonce allocation rule; changing a label alone does not repair reuse. Retransmit stored ciphertext instead of encrypting it again under the same pair. If a crash leaves encryption-state consumption uncertain, abandon that context and establish a fresh one. This invariant must cover concurrent replicas as well as a single process. [S6]

The proposed effect and budget condition is

\[
\operatorname{effects}(B)\subseteq
P_{\mathrm{issuer}}\cap P_{\mathrm{local}},
\qquad
\sum_{a\in B}\operatorname{cost}(a)\leq \mathbf q.
\]

Costs are a vector with separately stated units: bytes, operations, accesses, or other bounded effects. Branches require conservative bounds or runtime metering. Copies share the parent grant's consumption state.

The desired one-use property is

\[
\operatorname{committedEffects}
(\mathrm{grant},\mathrm{booklet},\mathrm{action})\leq1.
\]

This requires a durable shared ledger and either a transaction including the external effect or an effect service honoring the same idempotency identity. Marking an action spent before its effect can lose work; marking it afterward can duplicate work after a crash. Cryptography cannot eliminate that transaction gap.

**Proposed innovation:** an affine booklet—authority that may be consumed at most once—whose permissions, budget, ciphertext commitment, and epoch are checked together. Fewer independently trusted execution paths make the target theorem narrower and more meaningful.

**Counterexample:** two replicas each see an unspent local grant and execute the same valid booklet. All cryptographic checks succeed, but the effect occurs twice.

**Proof target:** every committed effect is within the admitted grant, cumulative budget, and authorized epoch, assuming complete mediation, sound action semantics, appropriate cryptography, and linearizable durable consumption.

Chunking, padding, and larger booklets do not themselves increase AES key strength. Their potential value is bounded authority, explicit completeness, and controlled information release.

## 5. Candidate D: diverse assumptions with explicit common dependencies

A research suite can combine contributions from different assumption families. The combiner must be an exact construction with a matching theorem, not an arbitrary concatenation assigned a reassuring name. Published work studies robust KEM composition and hybrid authenticated key exchange under explicitly distinguished quantum-adversary models. [S7]

A canonical transcript should bind roles, identities, both offers, selected suite and parameters, epoch, manifest, public keys, encapsulations, and fresh challenge values:

\[
T=\operatorname{Encode}
(\mathrm{domain},v,\mathrm{roles},\mathrm{identities},
e,n_A,n_B,\mathrm{offers},\mathrm{selection},
\mathrm{manifest},\{(a_i,pk_i,ct_i)\}).
\]

Changing the primitive, rejection behavior, encoding, or negotiation rule can invalidate the imported proof. A proof in a classical random-oracle model does not automatically cover quantum queries; conversely, a standard-model quantum result should not be mislabeled as requiring a random oracle.

The following is a **proof target**, not a theorem established for NAZA:

\[
\operatorname{Adv}^{Q}_{\mathrm{AKE}}(A)
\leq
\min_i\!\left[
c_i\,\operatorname{Adv}^{Q}_{\mathrm{KEM}_i}(B_i)
+\epsilon_{\mathrm{comb},i}
\right]
+\epsilon_{\mathrm{auth}}+\epsilon_{\mathrm{binding}}.
\]

Every term, loss, freshness rule, and adversary interface needs a concrete definition. Requiring multiple enrolled signatures may preserve authentication when a surviving signature path remains secure, but identity enrollment, key use, fallback rules, and the composed verification game still require proof.

A simple correlation counterexample is

\[
S_1\gets U_\lambda,\quad S_2=S_1,\quad S_1\oplus S_2=0^\lambda.
\]

Marginally uniform components do not imply a secure combination.

The more useful architectural question is which failures are shared. For one illustrative fault tree,

\[
F_{\mathrm{system}}
=
F_{\mathrm{endpoint}}\lor F_{\mathrm{binding}}
\lor(F_1\land F_2).
\]

Adding cryptographic lanes does not remove the first two cuts. Separate libraries on one compromised host can still share the same decisive failure.

**Proposed innovation:** maintain a dependency graph connecting entropy providers, primitives, implementations, administrators, credentials, witnesses, and enforcement points. Candidate architectures are compared by their minimal failure cuts and recovery properties. Weighted cut costs are scenario heuristics; they are not cryptographic security-bit estimates.

**Falsifier:** an allegedly independent design has a single documented control path capable of exposing all of its required secrets or approving all required actions.

## 6. Candidate E: exposure-aware rotation and recovery

### 6.1 The daily randomizer has a calculable cost

**DERIVED, under an independent-arrival renewal model.** Let successive credential lifetimes be independent copies of positive random variable \(L\), with finite first and second moments. Sample a disclosure independently at a stationary calendar time. If the credential remains useful until its effective retirement, its expected remaining usefulness is

\[
\mathbb E[R]
=\frac{\mathbb E[L^2]}{2\mathbb E[L]}
=\frac{\mathbb E[L]}2+
\frac{\operatorname{Var}(L)}{2\mathbb E[L]}.
\]

This follows from length-biased sampling of renewal intervals [S8]. For equal average lifetime, adding random variation increases this particular exposure measure. This is an analytical result under a declared experiment, not a general argument against unpredictable scheduling.

For a daily independent high signal with probability \(p\), \(L=\Delta G\), where \(G\) is geometric on \(1,2,\ldots\) and \(\Delta=1\) day. Then

\[
\mathbb E[L]=\frac{\Delta}{p},
\qquad
\mathbb E[R]=\frac{\Delta(2-p)}{2p}.
\]

At \(p=0.1\), average lifetime is 10 days and expected residual usefulness is 9.5 days. Periodic retirement every 10 days gives 5 days under the same independent-time experiment.

A hard ceiling changes both moments. With \(L=\Delta\min(G,m)\) and \(q=1-p\),

\[
\mathbb E[L]=\Delta\sum_{k=1}^{m}q^{k-1},
\qquad
\mathbb E[L^2]=\Delta^2\sum_{k=1}^{m}(2k-1)q^{k-1}.
\]

For \(p=0.1,m=30,\Delta=1\) day, the mean becomes approximately 9.576 days and the residual approximately 8.172 days. A periodic schedule with the same mean gives approximately 4.788 days, assuming fractional-day execution. If both policies can act only at daily checks, a minimum-variance mixture of 9-day and 10-day intervals with 10-day frequency 0.576088 gives approximately 4.801 days at the same mean. These are synthetic parameter calculations. A disclosure occurring at the beginning of every epoch has a different sampling law.

A controller that reacts to disclosure also has a different sampling law. Immediate effective retirement at each detected disclosure could make residual usefulness at those detected disclosures zero even when interval lengths are random. The independent-time equation cannot be transferred to that adaptive policy.

### 6.2 Give the daily high signal an explicit decision problem

**PROPOSED.** Maintain a belief \(b_t\) over distinct states: healthy, individual traffic-key disclosure, root-state disclosure, authentication-credential disclosure, and persistent endpoint control. Observations have declared sensitivity, false-positive rate, delay, and trust provenance.

A finite-horizon policy can minimize

\[
V_t(b)=
\min_{a\in\mathcal A_{\mathrm{authorized}}}
\left[
c(b,a)+
\mathbb E\!\left[V_{t+1}(b')\mid b,a\right]
\right],
\]

where actions include waiting, ordinary rotation, re-establishment through an independent identity path, and endpoint recovery. Costs include expected compromised-state duration, operational interruption, bandwidth, and irreversible failures. The allowed-action set is determined by local authorization, not by a forecast's confidence.

For the finite-horizon form, specify terminal value \(V_H(b)=0\) when all relevant costs are already included through the horizon, or declare a separate terminal-loss function.

An objective for adaptive policies should evaluate the joint process directly:

\[
J(\pi)=
\mathbb E_\pi\!\left[
\int_0^H w(t)\,\mathbf1\{\text{protected state compromised at }t\}\,dt
+\sum_j c(a_j)
\right].
\]

The daily randomizer may select among already acceptable maintenance times. A separate age ceiling and admissibility constraints prevent an arbitrary long tail. Its security contribution, if any, must be measured against an adaptive adversary that can exploit timing; unpredictability alone does not establish an advantage.

**Research hypothesis:** a calibrated partially observed policy reduces this declared loss against fixed scheduling and capped random scheduling at matched cost. Poorly calibrated or adversarial observations can reverse the result.

### 6.3 Recovery means protection of a declared cohort

Existing ratchet designs distinguish evolution that protects older messages from fresh secret contributions that can restore future confidentiality after temporary exposure. Signal's published specifications include sparse post-quantum ratchets and ML-KEM Braid [S9, S10].

A new random value injected into a still-compromised endpoint does not establish recovery. Repeatedly hashing an exposed root with public data does not establish recovery. Refreshing shares of the same already-known secret does not make that secret unknown again.

**PROPOSED recovery contract.** Define which direction, message cohort, namespace, credential generation, and key lineage are protected. Recovery completes only after fresh authenticated establishment, installation, and enforcement of retirement at the relevant resource. Delayed messages using exposed cached keys must be excluded, rejected, or covered by an explicitly weaker legacy rule. The first fresh output is not automatically protection for every later accepted message.

Conditional bounded recovery requires bounded delivery, responsive honest parties, healthy endpoints, fresh entropy, an uncompromised authentication route, and functioning enforcement. If an adversary can withhold all necessary traffic indefinitely, a universal finite recovery deadline is unavailable.

## 7. Candidate F: distributed custody and witnessed retirement

### 7.1 Custody thresholds, approval quorums, and consensus are different

Shamir sharing represents a secret as \(f(0)\), where

\[
f_e(x)=S+\sum_{j=1}^{k_s-1}a_{e,j}x^j
\]

over a suitable finite field. Under the scheme's assumptions, fewer than \(k_s\) shares reveal no information about \(S\) [S11]. This concerns secret reconstruction. It does not establish freshness, authorization, or uniqueness of an operational decision.

Proactive refresh can preserve \(S\) while changing shares. Its security needs the selected protocol's complete model: private authenticated channels, appropriate verification, corruption limits, and erasure [S12]. A polynomial identity alone is not a proactive-security proof. In particular, \(k_s-1\) evaluations determine a degree-\((k_s-1)\) zero-constant mask; a claim that “one honest randomizer” is sufficient can be false under excessive transcript exposure.

Separate the reconstruction threshold \(k_s\) from approval quorum \(q_a\). For \(n\) approval authorities and at most \(b\) relevant corrupt signing identities, quorum intersection requires

\[
2q_a>n+b.
\]

Then two size-\(q_a\) sets intersect in more than \(b\) identities. Uniqueness additionally needs honest non-equivocation and durable state. Availability despite \(b\) withholding authorities requires \(q_a\le n-b\), giving \(n>3b\) for this construction. These are not general lower bounds for Shamir privacy.

The corruption bound must cover the whole interval in which competing signatures remain usable, including accumulated theft of old credentials and roster changes. A bound on currently compromised machines is insufficient. Proactive secret-share windows and signature-validity windows are separate obligations.

### 7.2 Give each kind of progress its own coordinate

**PROPOSED.** A state passport identifies

\[
v=(g_{\mathrm{credential}},
e_{\mathrm{secret}},
r_{\mathrm{roster}},
j_{\mathrm{receipt}}).
\]

A credential generation binds identities. A secret epoch binds key lineage. A roster version binds the eligible authorities. A receipt sequence binds the witnessed history. Advancing one coordinate does not silently advance the others.

Secret epochs are scoped by session and direction. The complete authenticated context therefore also includes session identifier \(s\), direction \(d\), namespace, and policy version; epoch 4 in one direction or session is not epoch 4 everywhere.

A passport commits to the namespace, versioned policy, predecessor, public-key commitments, and retirement boundary. It must not publish secrets, bearer capabilities, or hashes of low-entropy secrets. Checkpoint signatures establish authentic statements. Append-only consistency establishes a relation between histories. Neither alone establishes that a supplied checkpoint is the newest.

A consensus-backed witness service can order events under its stated model. The familiar \(n=3f+1,q=2f+1\) construction requires a complete protocol with locks, view changes, durable state, and corruption assumptions; collecting signatures is not the protocol [S13]. Merkle consistency proofs likewise have a limited, specified role [S14].

### 7.3 Retirement must reach the effect boundary

**PROPOSED safety target.** The protected resource enforces a generation fence atomically when a command's effect commits. A checked preauthorization can otherwise race with retirement and complete afterward.

\[
\operatorname{Commit}(x,t)
\Longrightarrow
\operatorname{Authorized}(x,t)
\land
\operatorname{GenerationAllowed}(x,t)
\land
\operatorname{FreshLineage}(x).
\]

This is a target conditional on complete mediation and the stated key-establishment model. It does not imply undoing an already completed disclosure.

A weaker lease-based policy may deliberately allow work authorized before retirement to complete until lease expiry. That is a different contract, requiring clock and lease assumptions. The brief does not call both contracts “instant revocation.”

Freshness requests need a nonce-bound, linearizable authorization operation, not a cached checkpoint with a new wrapper. During a partition, a client cannot always both accept work and know a remote retirement event has not occurred. Consistency and availability must be stated with their timing model [S15].

**Research hypothesis:** composition of typed action slots, witnessed generation fences, and explicit key-lineage rules can establish a single recovery theorem over all committed effects in a declared cohort. The theorem should identify the earliest justified recovery point and its availability premises.

**Falsifier:** a retired-generation command produces a protected effect after the claimed fence, while all theorem premises hold. A delayed old-key message accepted in the allegedly recovered cohort is another counterexample.

## 8. Candidate G: controlled quantum sources and unopened-key cancellation

### 8.1 More decoherence can mean less secret entropy

Consider a deliberately simple, completely specified physical model:

\[
\dot\rho=-\frac{i}{\hbar}[H,\rho]
+\frac{\gamma}{2}(Z\rho Z-\rho),
\qquad H=\frac{\hbar\omega}{2}Z.
\]

Here \(\gamma\ge0\) has units of inverse time and \(\omega\) radians per time. Off-diagonal entries satisfy

\[
\rho_{01}(t)=e^{-(\gamma+i\omega)t}\rho_{01}(0).
\]

Start with \(|+\rangle\). Give the adversary the full purifying environment. With \(r=e^{-\gamma t}\), the two environment states corresponding to a later \(Z\)-measurement have overlap magnitude \(r\). Binary state discrimination gives

\[
p_{\mathrm{guess}}(Z|E)
=\frac{1+\sqrt{1-r^2}}2,\qquad
H_{\min}(Z|E)=-\log_2p_{\mathrm{guess}}(Z|E).
\]

At the same time, local von Neumann entropy is

\[
S(\rho)=h_2\!\left(\frac{1+r}{2}\right).
\]

These equations describe one exact model, using the operational conditional-min-entropy framework [S1] and the distinction between local mixing and environmental information in decoherence theory [S16]. As \(\gamma t\) increases, local mixedness rises toward one bit while the adversary-conditioned secret entropy falls toward zero.

This does not say every noisy quantum device leaks its full environment. It demonstrates why the accessible environment must be specified. Source histograms and visible noise are insufficient evidence for secret entropy.

**PROPOSED innovation:** optimize certified secret bits per joule or per second using an adaptive measurement schedule, with a joint-source certificate that remains valid under its stopping rule. The interesting variable is certified conditional entropy, not raw output diversity. Compare against the best fixed schedule with the same soundness, hardware assumptions, testing cost, and seed accounting.

### 8.2 A physically grounded use of quantum information: cancel an unopened key

Quantum encryption with certified deletion is established research: a recipient of an appropriate quantum ciphertext can return a classical deletion certificate, with a security definition that considers disclosure of the decryption secret afterward [S17].

**PROPOSED integration:** place a fresh future-booklet key \(K_B\) inside such a quantum capsule. The recipient initially receives the unopened capsule. Its separate capsule decryption secret \(S\) remains withheld. Either release \(S\) to open it, or request cancellation and verify the deletion certificate before any disclosure of \(S\). Once opened, the unopened-cancellation claim no longer applies.

Preserve the original protocol's accepted-event security formulation. In a two-world experiment,

\[
\left|
\Pr_0(A_{\mathrm{del}}=1,G=1)
-\Pr_1(A_{\mathrm{del}}=1,G=1)
\right|\le\epsilon_{\mathrm{del}},
\]

where \(A_{\mathrm{del}}\) is certificate acceptance and \(G\) is the adversary's later output. This is not an unconditional guarantee following every rare accepted certificate. Conditioning requires separate probability accounting.

The open research problem is compositional: the future key may also be correlated with classical authenticated ciphertext, metadata, known plaintext, and extractor imperfections. Those resources must be included in the security experiment. Classical bulk encryption remains computational. The capsule theorem does not erase previously learned keys, plaintext, sender records, or other classical copies.

This proposal requires suitable quantum state preparation, delivery or an equivalent supported protocol, storage assumptions, measurement, and authenticated classical control. It is a theoretical research branch, not a claimed capability of an SSH connection or cloud virtual machine.

**Falsifier:** an adversary allowed by the exact composed experiment obtains an accepted deletion event and distinguishes the protected worlds beyond the declared budget. A recipient that was already given \(S\) is a deliberately excluded opened-capsule control, not evidence against the narrower unopened contract.

## 9. Candidate H: LLM-guided search with a frozen proof contract

Syntax-guided synthesis already separates a grammar of candidate programs from a logical correctness specification [S18]. Formal protocol tools also have specific modeling and verification limits [S19]. The proposed use of an LLM builds on those distinctions.

Let \(\mathcal G\) be a bounded grammar of approved constructors and registered actions. Let \(\mathcal K_0\) fix the adversary, compromise transitions, compiler, event insertion, policy semantics, observation map, and proof obligations before generation starts.

The LLM proposes \(P_i\in\mathcal G\). It may vary message ordering, bookkeeping, allowed scheduling, context bindings, and combinations that the grammar permits. It cannot change what “authorize,” “commit,” “expose,” or “recover” means. It cannot delete the event the checker uses to detect failure.

A proposed candidate-admission rule is

\[
\operatorname{Admit}(P_i)\iff
\left[\forall\phi\in\Phi,\ \operatorname{Check}(\mathcal K_0,P_i,\phi)=\mathrm{PASS}\right]
\land
\left[\forall w\in W,\ \exists\tau\in\operatorname{Traces}_{\mathcal K_0}(P_i):w(\tau)\right].
\]

The functionality witnesses \(W\) prevent selected vacuous designs, such as a protocol that never accepts anything. Existence of a useful trace is not universal liveness. A timeout, unknown result, or unfinished obligation does not count as a pass.

A counterexample-guided loop maintains

\[
\mathcal D_{i+1}=\mathcal D_i\cup\{\tau_i^{\mathrm{counterexample}}\},
\qquad
\mathcal K_{i+1}=\mathcal K_0.
\]

Each accepted proof is qualified by the model and contract digest. A symbolic result about ideal encryption is not a computational quantum-security proof, a proof of implementation refinement, or a measurement of physical leakage.

**PROPOSED innovation:** jointly search protocol structure and policy typing while keeping the complete observation and effect contract fixed. Use counterexamples to improve candidate generation; maintain a separate, predeclared held-out scenario set. Once exposed, a held-out scenario becomes a regression case.

One ambitious typed refinement target is

\[
f:C\hookrightarrow S_{\mathrm{accepted}},
\qquad
\operatorname{Eff}(x)\subseteq P_{\mathrm{grant}}\cap P_{\mathrm{local}},
\]

together with, componentwise for each parent grant,

\[
\mathbf{Spent}_g(t)+
\sum_{r\in F_g(t)}\mathbf{Reserved}_r(t)
\leq\mathbf Q_g.
\]

Here \(C\) is the set of committed action instances; \(S_{\mathrm{accepted}}\) contains completely accepted booklet slots; and \(F_g\) contains disjoint outstanding reservations. A copied booklet retains its slot identity. Creating a new child identifier cannot replenish its parent. An ambiguous crash retains its liability until durably resolved.

This target needs sound effect semantics, complete mediation, conservative metering, linearizable reservations, and atomic or durably idempotent external effects. Admission deduplication alone cannot prove at-most-once effects.

A precise palette invariance test is

\[
\operatorname{Sem}(\rho(\mathcal D),u)
=
\operatorname{Sem}(\mathcal D,u),
\]

for every display-color substitution \(\rho\), fixed semantic descriptors \(\mathcal D\), and identical canonical inputs and schedule \(u\). Pixel output is excluded from \(\operatorname{Sem}\); authorization and effect traces are included.

**Testable hypothesis:** at equal search and checker budgets, conservation-aware typing cuts duplication and budget violations reaching the checker by at least half compared with rights-only typing, while retaining independently validated useful candidates. The threshold and benchmark should be preregistered. It has not been tested here.

The 22-agent exercise performed for this brief is a structured literature, mathematics, and design critique. It did not execute the proposed frozen checker or prove a protocol.

## 10. Candidate I: action-indexed “futuretuned casting”

The exact scenario sentence is:

> signal high if key theft risk exists in our quantum simcaster futuretuned casting

Give it a defined event, horizon, and intervention. Let \(Y_h(a)=1\) mean a new unauthorized acquisition of an active key within horizon \(h\) under policy \(a\). Historical disclosure is a separate state variable. Fully specify policies such as wait, rotate, or recover the endpoint, including timing and enforcement coverage.

### Ordinary model

A feasible forecasting system estimates

\[
q_h(a\mid x)
=
\widehat{\Pr}_M
\!\left(Y_h(a)=1\mid x,D_{\mathrm{obs}}\right).
\]

This is a model-dependent estimate. Causal intervention probabilities need identification assumptions or an explicitly stipulated simulator; observational correlations alone do not establish them.

An independent daily random number \(U\) supplies no additional information about theft:

\[
U\perp Y_h(a)\mid D_{\mathrm{obs}}
\ \Longrightarrow\
I(Y_h(a);U\mid D_{\mathrm{obs}})=0.
\]

It can randomize a policy. It is not a detector under that independence assumption.

### Explicitly assumed-impossible extension

For the counterfactual research branch only, grant an oracle

\[
O_h(x,\operatorname{do}(a))
=
\Pr_{M_*}\!\left(Y_h(a)=1\mid x,u_*,\operatorname{do}(a)\right),
\]

where \(M_*\) and \(u_*\) are the stipulated true model and hidden state. The added capability is access to otherwise unavailable true hidden-state and intervention-branch information. It is an axiom, not something derived from quantum simulation, an LLM, or decoherence. Exact future-event readout requires a stronger deterministic or fully fixed exogenous-state version of this axiom.

A useful high signal concerns the no-intervention branch:

\[
H=\mathbf1\!\left\{O_h(x,\operatorname{do}(\mathrm{wait}))>\theta\right\}.
\]

Literal “risk exists” corresponds to \(\theta=0\). A positive threshold is a declared operational relaxation, not the same proposition.

The controller may then choose

\[
a^*=
\arg\min_{a\in\mathcal A_{\mathrm{authorized}}}
\left[c(a)+
L_{\mathrm{theft}}\,
O_h(x,\operatorname{do}(a))\right].
\]

A more complete loss can incorporate endpoint recovery, outages, and persistent compromise. The oracle does not enlarge \(\mathcal A_{\mathrm{authorized}}\), grant entropy credits, or override an epoch fence.

### Why branch semantics matter

A self-referential actual-outcome alarm can be inconsistent. In a toy world, let the alarm be \(O\), intervention \(A=O\), and successful prevention yield \(Y=1-A\). Requiring the same alarm to perfectly equal the actual outcome gives

\[
O=Y=1-O,
\]

which has no Boolean solution. The contradiction concerns these combined assumptions, not every possible forecasting problem.

A branch-indexed answer such as

\[
\bigl(Y_h(\mathrm{wait}),Y_h(\mathrm{rotate}),Y_h(\mathrm{recover})\bigr)
=(1,0,0)
\]

is coherent in a stipulated structural model. “High” says the waiting branch is dangerous; the chosen intervention can prevent that event.

Bind each answer to the snapshot digest, event definition, horizon, complete intervention, model version, and provenance. A stale or altered query cannot reuse the answer as if it referred to the new state. Derived decisions retain the provenance of the impossible oracle on which they depend.

### Noisy signal variant and value of information

A noisy readout is a different model from a perfect oracle. With assumed event prevalence \(\pi\), sensitivity \(s\), and specificity \(c\),

\[
\Pr(Y=1\mid H=1)
=
\frac{s\pi}{s\pi+(1-c)(1-\pi)}.
\]

At \(\pi=10^{-4}\) and \(s=c=0.99\), this is approximately \(0.980392\%\). Per million hypothetical cases, expected counts are 99 true positives and 9,999 false positives. These values illustrate an assumed population; they are not calibrated data about NAZA or a server.

For an observation \(Z\), the idealized value of information is

\[
V(Z\mid D)=
\min_a\mathbb E[L_a\mid D]
-
\mathbb E_Z\!\left[
\min_a\mathbb E[L_a\mid D,Z]\mid D
\right]\geq0.
\]

The inequality assumes a correct joint model, optimal decisions, unchanged available actions, and costless information. Acquisition costs, model error, or constrained decision procedures can eliminate the practical gain.

**PROPOSED innovation:** an intervention-indexed risk record coupled to a constrained policy and a null-signal ablation. Compare ordinary forecasts, shuffled signals, stipulated perfect information, and malicious outputs while holding the permitted actions and budget fixed. This measures the value of information inside the model. It does not validate physical future access.

## 11. Candidate J: a budget for observable traffic

Payload confidentiality does not automatically conceal timing, length, direction, endpoints, or activity. Systems such as Loopix explicitly address traffic-analysis resistance with a specified adversary and traffic mechanisms [S20].

Let \(S\) be an activity secret, \(Z\) declared public context, and \(Y_{1:H}\) the observable traffic transcript. A model-specific leakage measure is

\[
\mathcal L_H
=I(S;Y_{1:H}\mid Z)
=\sum_{t=1}^{H}I(S;Y_t\mid Y_{<t},Z).
\]

This distribution-dependent quantity is not differential privacy, and it does not model every observer. A destination correlated with the secret cannot be silently moved into \(Z\) to improve a score.

A binary counterexample is decisive. Send one perfectly padded encrypted cell if and only if activity bit \(S=1\). A passive observer learns the activity bit exactly. Payload encryption and equal message length do not repair the send/no-send signal.

**PROPOSED innovation:** make a declared metadata budget part of the same policy descriptor as authority and entropy. Evaluate fixed or randomized cover calendars, padding buckets, and batching against a bounded observer. Count start and stop events, overflow, reverse traffic, retries, and acknowledgement traffic.

For useful bytes \(U>0\), padding \(P\), cover traffic \(C\), and framing \(F\),

\[
\operatorname{Overhead}=\frac{P+C+F}{U}.
\]

The ratio is undefined during idle intervals; report absolute idle cost instead. For uniform arrivals relative to a slot interval \(\Delta\), a simple delay decomposition is

\[
\mathbb E[D]
=
\frac{\Delta}{2}+\mathbb E[Q]
+\Delta\,\mathbb E[n-1]+D_0,
\]

under explicitly specified queueing and service assumptions. Here \(Q\) is additional backlog waiting after the first eligible slot, \(n\ge1\) is the number of slots needed by the message, and \(D_0\) is residual service, propagation, and processing delay. Mean-rate headroom is necessary but not sufficient for a latency guarantee.

A research optimization is

\[
\min_{\pi}\sup_{M\in\mathcal M}
I_M(S;Y^\pi_{1:H}\mid Z)
\]

subject to delivery, bandwidth, latency-tail, and drop constraints. Those constraints prevent the degenerate solution of transmitting nothing.

**Falsifier:** an allowed observer extracts more information than the declared upper bound, or an omitted traffic feature distinguishes supposedly equivalent activities. A successful classifier can demonstrate a leakage lower bound; an unsuccessful classifier cannot establish the desired upper bound.

## 12. Three central theorem targets

These targets organize the proposed architecture. They are not results established by this brief.

| Target | Intended result | Necessary dependencies | Counterexample that would defeat it |
|---|---|---|---|
| A. Sound entropy admission | Released keys meet a declared conditional or abort-weighted distance bound | Joint source model, complete transcript, valid adaptive certificate, independent seed, extractor theorem, error accounting | An admissible selected source violates its smooth-entropy bound, or released output exceeds the complete trace-distance budget |
| B. Conserved booklet authority | Every committed action maps injectively to one accepted slot; effects and costs stay within current authority and parent budgets | Canonical framing, complete acceptance, sound typing, mediation, durable reservations, atomic or idempotent effects | Two replicas commit the same slot, or descendants exceed the parent budget, while all premises hold |
| C. Sustained recovery | Every protected effect after a recovery cut uses fresh authenticated lineage and permitted generations | Endpoint recovery, independent trust for stolen credentials, fresh inputs, applicable ratchet theorem, witness consensus, resource fencing | Delayed traffic using an exposed key causes an effect in the allegedly recovered cohort |

### Computational claims require a separate bridge

Define a quantum polynomial-time adversary, classical or quantum access to each oracle, enrolled identities, reveal interfaces, test-session freshness, and the exact leaked transcript. A standard distinguishability advantage has form

\[
\operatorname{Adv}^{\mathrm{conf}}_{\Pi,\mathcal A}
=
\left|
\Pr[\mathcal A(\operatorname{View}_0)=1]
-\Pr[\mathcal A(\operatorname{View}_1)=1]
\right|.
\]

The two views must specify what differs and which exposures are permitted. A confidentiality proof cannot silently exclude a leaked key while the operational claim promises to tolerate that leak.

Trace safety, cryptographic advantage, metadata mutual information, decision loss, and recovery-time probability remain distinct. Any bound adding primitive or protocol errors needs reductions and a defined experiment. It is not legitimate to add key lengths, subtract unrelated model scores, or multiply supposed independent failure probabilities without proving the premises.

### Availability needs its own theorem

Suppose recovery components have conditional completion bounds \(B_i\) and tail probabilities \(\delta_i\) under all relevant prior histories. A conservative target is

\[
\Pr\!\left[T_{\mathrm{recovery}}-\tau>\sum_i B_i
\mid\text{declared model premises}\right]
\le\sum_i\delta_i.
\]

This is a union-bound structure, not an independence claim. Each component bound still needs proof. Endpoint repair, credential replacement, ratchet progress, consensus, installation, and fencing all contribute. Eventual communication without a finite delivery premise does not establish a finite recovery bound.

### Coupled research objective

**PROPOSED.** Search for a Pareto frontier rather than a single “strength” score. A candidate's vector can include proved or conservatively bounded confidentiality error, authority violations, metadata leakage, recovery-time tail, traffic overhead, energy, and service interruption.

Only candidates meeting the frozen correctness contract enter that comparison. Improving one metric while breaking another is an explicit tradeoff. An oracle-conditioned result stays on the oracle branch of the frontier; it is not pooled with physical-model results.

The ambitious contribution would be a composition theorem tying entropy admission, conserved action authority, and sustained recovery into one precisely scoped system. The missing proof is the core research work.

## 13. Evaluation program and ranked innovations

### Four branches

| Branch | Inputs and controls | Question |
|---|---|---|
| Null | Best fixed admission and feasible scheduled rotation; absent or shuffled risk signals | Does the proposed complexity outperform a strong baseline? |
| Physical simulation | Explicit source correlations, environmental access, ordinary forecast errors, declared network model | Does the policy improve certified yield or loss under its physical assumptions? |
| Assumed-impossible oracle | Identical physical model and permitted actions, plus stipulated intervention-specific information | What is the conditional value of that added information? |
| Adversarial model | Source duplication, exposed environment, seed-dependent selection, stale forecasts, delayed old traffic, crashes and partitions | Which claimed invariant fails first under an allowed execution? |

The oracle branch's success cannot validate its extra axiom. Adversarial simulations can refute a claim; a finite collection without failures cannot prove negligible advantage.

### Quantitative examples reproduced

| Analytical example | Result | Assumptions that make it meaningful |
|---|---:|---|
| Independent daily high probability 0.1 | Mean interval 10 days; mean residual 9.5 days | Stationary independent-time disclosure; immediate effective retirement |
| Fixed 10-day schedule | Mean residual 5 days | Same disclosure and retirement experiment |
| Daily high 0.1, hard cap 30 days | Mean 9.576088 days; residual 8.171968 days | Geometric draws; same sampling model |
| Daily-only 9/10-day matched-mean mixture | Residual 4.800795 days | Long-interval probability 0.576088 |
| Dephasing at \(\gamma t=1\), full environmental access | Local entropy 0.900046 bits; private min-entropy 0.051494 bits | Initial \(|+\rangle\), later \(Z\)-measurement, specified pure dilation |
| Risk prevalence \(10^{-4}\), 99% sensitivity and specificity | Positive predictive value 0.980392% | Assumed population and calibrated conditional rates |

The accompanying figure plots exact analytical expressions. It contains no hardware measurements, incident detections, or empirical forecast performance.

Future simulations should distinguish sampling uncertainty from model uncertainty. Predeclare independent trial units, parameter ranges, held-out scenarios, admissible exposures, and loss functions. Report output-length and acceptance distributions for entropy, actual effect-commit traces for authority, and complete wire traffic for metadata.

### Five priorities

1. **Conserved authority booklets.** The most direct research target is an injective relationship from committed effects to accepted encrypted slots, combined with conservation of delegated budgets. Its potential benefit is narrower damage after a credential or workflow compromise. Its main burden is a distributed refinement proof.
2. **Recovery over committed effects.** Connect replacement credentials and fresh key lineage to actual resource fencing. The useful result would identify precisely when a declared cohort regains protection and what delayed legacy traffic remains excluded.
3. **Adaptive entropy admission.** Seek a net increase in certified private bits per joule or per second under joint-source and stopping guarantees. The comparison must use the best fixed schedule under equal soundness and cost.
4. **Intervention-indexed risk control.** Test the value of observations while preserving fixed authority constraints. An ordinary model can be studied independently of the impossible oracle. Causal assumptions, calibration, and adversarial signals are the difficult parts.
5. **Certified cancellation of unopened future-key capsules.** Explore a quantum functionality useful for pre-positioned but unreleased secrets. This has the greatest hardware and composition burden; its scope ends once the key has been legitimately opened or copied.

These rankings express research tractability and potential system benefit. They do not establish scientific priority or superiority over an existing primitive.

### Shortcuts rejected during critique

Display colors supply no new entropy by themselves. Local mixedness is not a measure of secrecy from an environment. Random rotation is not universally better than deterministic rotation. Multiple algorithms do not remove shared endpoint or administration failures. Valid signatures do not establish current state. A self-referential actual-outcome warning is not interchangeable with a branch-indexed counterfactual warning. Twenty-two related model agents do not constitute independent empirical replication.

## 14. Record of the 22-agent loop

Every numbered role below was assigned to a separately spawned research agent. Work ran in batches within the limit of three workers plus the coordinating agent. Later roles consumed earlier notes, and the coordinator incorporated revisions.

| Role | Assignment | Contribution to the loop |
|---:|---|---|
| 01 | Entropy and extraction | Conditional min-entropy, joint source credits, extractor budget |
| 02 | Cryptographic composition | Robust-combiner conditions and quantum adversary distinctions |
| 03 | Rotation control | Renewal exposure equations and adaptive-policy boundary |
| 04 | Palette semantics | Separate authority, information flow, and provenance |
| 05 | Decoherence | Exact environmental-information counterexample and deletion scope |
| 06 | Command booklets | Complete chunk acceptance, bounded actions, effect deduplication |
| 07 | Ratchets | Fresh-input recovery, delayed state, and transport costs |
| 08 | Threshold custody | Sharing versus approval; overlapping corruption windows |
| 09 | External witnesses | Consistency versus freshness; consensus and retirement |
| 10 | LLM search | Frozen contract, counterexample loop, nonvacuous functionality |
| 11 | Metadata | Observable traffic budget and shaping tradeoffs |
| 12 | Hypothetical oracle | Intervention-indexed semantics and self-reference counterexample |
| 13 | Entropy critic | Postselection, adaptive stopping, and acceptance-weighted claims |
| 14 | Composition critic | Primitive/protocol/refinement separation and conserved effects |
| 15 | Lifecycle critic | Exposure sampling, credential lifetimes, and effect-commit fencing |
| 16 | Quantum revision | Accepted-branch certificates and unopened-key cancellation |
| 17 | Palette revision | Injective action-slot mapping and conserved reservations |
| 18 | Lifecycle revision | Recovery cut spanning trust, lineage, and enforcement |
| 19 | Proof obligations | Three distinct theorem targets and explicit adversary interfaces |
| 20 | Quantitative evaluation | Recomputed values, figure check, matched daily-only baseline |
| 21 | Novelty audit | Ranked research questions and removed unsupported novelty claims |
| 22 | Final synthesis critic | Corrected smooth-entropy falsifiers and restored explicit nonce uniqueness; confirmed targeted revisions |

The loop provides structured internal critique. It does not substitute for external cryptanalysis, a formal proof, hardware characterization, or operational incident investigation.

## 15. Primary references

The links below support the established ingredients. Proposed integrations, deductions under stated toy models, and theorem targets are identified in the text.

- **[S1]** König, Renner, Schaffner, *The Operational Meaning of Min- and Max-Entropy*. https://arxiv.org/abs/0807.1338
- **[S2]** NIST, *SP 800-90B: Recommendation for the Entropy Sources Used for Random Bit Generation*. https://csrc.nist.gov/pubs/sp/800/90/b/final
- **[S3]** Tomamichel, Schaffner, Smith, Renner, *Leftover Hashing Against Quantum Side Information*. https://arxiv.org/pdf/1002.2436
- **[S4]** Denning, *A Lattice Model of Secure Information Flow*. https://faculty.nps.edu/dedennin/publications/lattice76.pdf
- **[S5]** Birgisson et al., *Macaroons: Cookies with Contextual Caveats for Decentralized Authorization in the Cloud*. https://research.google/pubs/macaroons-cookies-with-contextual-caveats-for-decentralized-authorization-in-the-cloud/
- **[S6]** IETF, *RFC 9180: Hybrid Public Key Encryption*. https://www.rfc-editor.org/rfc/rfc9180.html
- **[S7]** Bindel et al., *Hybrid Key Encapsulation Mechanisms and Authenticated Key Exchange*. https://www.douglas.stebila.ca/research/papers/PQCrypto-BBFGS19/
- **[S8]** Gallager, MIT 6.262 Lecture 11, *Renewal Reward Processes*. https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/f3987f27eae61cd3ef84b1068f16073f_MIT6_262S11_lec11.pdf
- **[S9]** Signal, *The Double Ratchet Algorithm*. https://signal.org/docs/specifications/doubleratchet/
- **[S10]** Signal, *The ML-KEM Braid*. https://signal.org/docs/specifications/mlkembraid/
- **[S11]** Shamir, *How to Share a Secret*. https://dspace.mit.edu/entities/publication/91c51bfc-5678-409c-80c5-44ce8fcdbadf
- **[S12]** Herzberg et al., *Proactive Secret Sharing, or: How to Cope With Perpetual Leakage*. https://www.cs.cornell.edu/courses/cs754/2001fa/339.PDF
- **[S13]** Castro and Liskov, *Practical Byzantine Fault Tolerance*. https://www.usenix.org/legacy/publications/library/proceedings/osdi99/full_papers/castro/castro_html/castro.html
- **[S14]** IETF, *RFC 9162: Certificate Transparency Version 2.0*. https://www.rfc-editor.org/rfc/rfc9162.html
- **[S15]** Gilbert and Lynch, *Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services*. https://www.comp.nus.edu.sg/~gilbert/pubs/BrewersConjecture-SigAct.pdf
- **[S16]** Zurek, *Decoherence, Einselection, and the Quantum Origins of the Classical*. https://arxiv.org/abs/quant-ph/0105127
- **[S17]** Broadbent and Islam, *Quantum Encryption with Certified Deletion*. https://arxiv.org/abs/1910.03551
- **[S18]** Alur et al., *Syntax-Guided Synthesis*. https://www.microsoft.com/en-us/research/publication/syntax-guided-synthesis-2/
- **[S19]** Tamarin Prover manual, *Modeling Issues* and *Limitations*. https://tamarin-prover.com/manual/master/book/010_modeling-issues.html ; https://tamarin-prover.com/manual/master/book/014_limitations.html
- **[S20]** Piotrowska et al., *The Loopix Anonymity System*. https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/piotrowska

## 16. Scope of completion

This deliverable is a research synthesis with explicit equations, proposed innovations, counterexamples, and a future evaluation program. The calculations and analytical figure were checked during the loop. No new encryption primitive, compositional security theorem, hardware capability, physical future-risk oracle, or production security outcome was demonstrated. No application code or production configuration was changed for this theory exercise.

The final critic's substantive corrections were incorporated and checked: smooth-entropy claims retain their smoothing and certification budgets; information-theoretic entropy and computational adversary models are distinguished; and each actual AEAD encryption invocation has an explicit unique key–nonce requirement across crashes and replicas.








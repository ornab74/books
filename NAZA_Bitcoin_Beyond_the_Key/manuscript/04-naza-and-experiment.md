# Part IV — NAZA, correlation experiments and authenticated evidence

## 19. The original NAZA system and the integration boundary

NAZA did not begin as a Bitcoin consensus implementation. Its pinned reference revision contains a secure LLM command-line application with a road-scanner flow, local model handling, system-aware scoring, optional PennyLane processing, encrypted history and a separate offline bingo simulator. The fork research examined the actual JSON export rather than assuming the interpretation in the application's promotional description. The inspected source revision was `65914e1a5f950f8a6b43811bfd54c792ce8c4cd1` [N1].

The road-scanner export contains exactly four top-level items: input, prompt, result and timestamp. The input contains location, road type, weather, traffic, obstacles and sensor notes. Its result is Low, Medium or High. The model normalization can default to Medium when no recognized label is found. The local timestamp is not a signed, timezone-qualified observation. The export does not contain a chain identifier, activation manifest, signed producer identity, model digest, explicit seed, or authenticated block-height expiry. These omissions are not defects in a simple road-risk export; they are reasons it cannot be treated as a Bitcoin security certificate without a new contract.

The source review also identified a distinction between encryption and data residency. NAZA encrypts model and database files using AES-GCM, with local key management. Plaintext temporary files exist during operations. The reviewer should not convert a claim of encrypted storage into a guarantee that plaintext never exists. Likewise, verifying a model-file hash before inference does not prove that an arbitrary exported JSON object came from that model.

### The adapter's deliberately small surface

The new Bitcoin adapter consumes the original export as data. It validates exact field sets, lengths, types, canonical result vocabulary and timestamp syntax. It records the exact source-file digest and digests of retained input/prompt content where appropriate. It adds chain context, subject, purpose, observation and expiry heights supplied by the caller. The adapter labels the original result as an unvalidated road-scanner label, not a calibrated compromise probability. Actual producer, model, revision, seed and backend remain unknown unless separately authenticated.

The key principle is non-inference. A missing field is not a question the adapter can answer by guessing. An unknown timezone remains unknown. The fact that a particular source revision was reviewed does not prove it was executed. A locally generated synthetic export is marked simulated. An advisory statement from a real export can still be wrong. These rules make the adapter less convenient than an arbitrary JSON wrapper, but much more useful for an auditable workflow.

### The reference simulator

The original NAZA repository includes a seeded bingo Monte Carlo module. It simulates uniformly shuffled 75-ball draws and cards under a specified win-pattern rule, estimates the fraction of trials satisfying the call limit, and assigns illustrative LOW/MEDIUM/HIGH buckets. It uses the ordinary deterministic Python random generator, not a cryptographic RNG. It does not establish a method for predicting a real draw. Its value to this research is methodological: a seeded simulation can be inspected and rerun. The Bitcoin lab does not import bingo functionality into consensus.

## 20. Nonlocality, decoherence and the proposed oracle

The recording introduces non-locality information theory and describes coherence/decoherence systems in terms of access to information and resistance to prediction. Standard quantum mechanics does allow correlations that cannot be reproduced by local hidden-variable models under the assumptions of Bell tests. That does not imply controllable faster-than-light signaling, access to arbitrary remote data, or communication between hypothetical alternate histories. Physical decoherence has a specific meaning: loss of observable phase coherence through interaction with an environment. The recording's use of the term is broader and speculative.

This project avoids conflating these meanings. It introduces an experiment engine whose physical-model branch is a calculation of ordinary correlation assumptions, not a physical apparatus. Its counterfactual oracle branch grants a declared additional correlation axiom. The label `ASSUMED-IMPOSSIBLE` is required by the record schema even when the oracle strength is zero. That label reminds the reader that the branch explores an assumption outside the ordinary physical baseline, not an observed ability to recover information.

### CHSH in a small classical sampler

Consider two hypothetical participants choosing binary settings x and y and receiving binary outcomes a and b. The correlation of a setting pair can be represented by the expectation of (-1) raised to a + b. A CHSH combination is E00 + E01 + E10 - E11. Under the usual local hidden-variable assumptions, its absolute bound is 2. Under quantum mechanics, the maximum is 2 times the square root of 2 for the appropriate observables. An idealized Popescu-Rohrlich box can attain 4 in a mathematical no-signaling correlation model. It is not a physically implemented resource in the project [Q1].

The lab's `oraclelab.py` specifies correlations E_xy = (-1)^(xy) q. Its null branch has q = 0. The ordinary physical-model branch uses q = v / sqrt(2), where v is visibility between zero and one. The oracle branch interpolates q = (1 - alpha) v / sqrt(2) + alpha. The parameters v and alpha are stored as bounded integer parts per million. Each branch calculates the expected CHSH value 4q. The classification compares the analytic expectation to the local and quantum bounds using exact integer inequalities instead of a rounded floating-point threshold.

The sampler is centralized. It sees both settings, draws a uniform bit a, then decides whether b matches a with probability (1 + E_xy)/2. This produces the chosen pair correlations and uniform expected marginals by construction. It is easy to simulate a mathematical distribution in software when the program is given both setting values; that is not a demonstration of separated physical measurement. The source comments make the distinction explicit.

## 21. Designing a falsifiable simulation

The experiment engine records its scenario identity, seed, shots per setting, visibility, oracle strength, sampler name, provenance and imported source context. The seed is limited to a bounded integer, and shots per setting to at most 100,000. The four outcome counts for each setting must be nonnegative integers that sum to the specified number of shots. The record contains analytic and sampled CHSH values and a classification. Numeric decimal results are canonical strings. The use of Decimal and specified rounding makes the comparison precise across the implemented profile.

A deliberate methodological choice is to restart the same pseudorandom seed for each branch. This is a common-random-numbers technique: the branches use paired draws, making comparisons between parameter choices less noisy in the illustrative experiment. It does not make the simulated bits secret. The implementation uses MT19937 through Python's `random.Random`, suitable here for deterministic sampling but not for production key material.

### An example with a declared assumption

Suppose v = 1 and alpha = 0. The null expectation is zero; the physical-model expectation is approximately 2.828427; the zero-strength oracle ablation is the same numerical value but retains its counterfactual provenance. If alpha = 0.5, the oracle expectation becomes 2 + sqrt(2), approximately 3.414214. That value exceeds the ordinary quantum bound because the additional axiom was specified to do so. It is not a surprise observation. The distinction can be tested by setting alpha to zero and observing that the numerical excess disappears while the provenance label remains.

Finite sample counts fluctuate. A sampled statistic can differ from its expectation, and a finite-sample estimate may cross a bound due to sampling error. For each setting with n independent product outcomes of mean E, the variance of its sample mean is (1-E^2)/n. For independent setting samples, the variance of the CHSH sum is the sum of these quantities. This approximate uncertainty calculation concerns the specified synthetic sampler; a genuine Bell experiment has further issues such as detection efficiency, setting choices and spacelike separation. The archived prototype does not establish those conditions.

### Record verification as a negative experiment

A verifier should reject an altered count, a changed source context, an unrecognized sampler, an incorrect analytic expectation, a missing limitation, or a relabeled oracle branch. The code validates the shape of the record and recomputes the deterministic sampled counts. A consistent forged record under a different declared seed is a new scenario, not the same observation. To identify an exact experiment, the caller needs its expected context and digest. These are powerful tests of software integrity; they are not experiments against private keys.

## 22. Anchoring an experiment without claiming scientific truth

The original laboratory commits a domain-separated digest of an experiment record in an `OP_RETURN` output and obtains a transaction inclusion proof from the local chain. The verifier checks the exact expected commitment, the transaction identity, the block header and proof, and whether the block is on the node's active chain. It does not treat an arbitrary transaction that happens to contain a similar string as a successful anchor.

This design makes it possible to publish a compact commitment without putting the entire record on-chain. The full record and the proof remain off-chain artifacts. A reader can recompute the digest of the exact canonical record and compare it to the commitment. A change to the record results in a different digest. An invalidated block can still contain the transaction in its historical block data, but the verifier should refuse an assertion that the transaction is currently included in the active chain. The original integration test invalidated an anchor block, observed refusal, restored the block and verified inclusion again.

The lesson is subtle but important. A chain proof authenticates inclusion under its specified chain context. It does not authenticate the method by which a record was produced, its scientific interpretation, the physical location of a sensor, or its claimed author. The verifier explicitly returns that the physical claim is unverified. The experiment's schema and reproduction procedure establish a different property: internal consistency under the stated assumptions.

### Two distinct commitment profiles

The first experiment anchor commits the canonical experiment digest under the lab's own domain. The later advisory certificate anchor uses a separate format: the four ASCII bytes `NZAR` followed by SHA-256 of the exact certificate-file bytes. That is a 36-byte payload in a zero-value output. The certificate's final newline matters because its hash covers the exact file. Do not substitute the digest of a parsed JSON object for the digest of the stored certificate unless the specification expressly calls for that representation.

The certificate that acknowledges a transaction's intent is placed in a separate commitment transaction. If the same transaction were modified to include a certificate committing to its own unsigned intent, the new output would change that intent, creating a circular relationship. The two-transaction approach avoids the cycle. It also means that the order, confirmation and finality of each transaction must be observed separately.

## 23. Reviewers, registries and hybrid certificates

The original road-risk export contains no public producer signature. A reviewer certificate supplies an independently defined authentication layer. Its body binds a specific evidence digest, context, purpose, signer registry, epoch, sequence and height interval. Each counted reviewer signs the same body under an Ed25519 key and an ML-DSA-65 key. The fixed demonstration registry has four distinct key pairs and requires three distinct reviewers. Repeating the same signature or the same reviewer identity cannot increase the count.

The verifier does not trust a registry just because it is packaged with the certificate. It receives a separately selected expected registry digest and context. It checks both signature algorithms for each accepted reviewer. It verifies the allowed context and inclusive height interval. Malformed or unknown fields, stale context, invalid signatures and insufficient quorum are refusals. The registry itself is a trust configuration. Replacement of that configuration is not a certificate-verification decision; it is a separate enrollment action.

### Disagreement and local state

The project separates stateless authentication from durable acceptance. A stateless verifier can authenticate a certificate repeatedly for the same expected context; this does not mean a state-changing workflow should consume the same statement twice. A SQLite-backed ledger records accepted bodies and sequence state. It rejects replay, stale sequence, and authenticated conflicting votes at the same scoped sequence. A verified conflict can quarantine the corresponding advisory epoch until a new trusted configuration is installed. An invalid signature cannot by itself cause quarantine, because an unauthenticated attacker could otherwise deny service by inventing a conflict.

Two quorums of three drawn from the same four-member registry have at least two common members. That intersection is useful for investigating equivocation, but it does not magically guarantee that a review statement is true. The quorum's security depends on the actual independence of those members, their signing practices, and the integrity of the registry. In the demonstration all reviewer keys are generated locally. The result tests distinct identities and real signature verification, not organisational independence.

### The authority boundary is the central result

A certificate can authenticate the fact that a threshold of enrolled keys signed a particular assertion. It confers no authority over ordinary transaction validity, activation, freezing, confiscation or recovery. A local application may use a certificate to decide whether to show a warning or pause an optional review workflow. The node still verifies transactions by deterministic consensus. The use of ML-DSA-65 in the certificate does not make an ECDSA or Schnorr wallet signature post-quantum.

This structure allows advanced advisory research to continue without turning an unvalidated model into an unaccountable governor of a monetary system. The exact evidence and certificate APIs in the reference part of the book show how this boundary is implemented and tested.

# Part II — Cryptography, entropy and the experimental surface

## 7. The limits of an algorithm swap

The migration from elliptic-curve cryptography to post-quantum cryptography changes the assumptions used to defend particular operations. It does not automatically change the assumptions of every application that uses those operations. A key encapsulation mechanism establishes a shared secret; a signature scheme authenticates a message; authenticated encryption uses a symmetric key to protect data. In a system whose wallet still verifies elliptic-curve signatures, replacing the administrative connection's key exchange with a lattice-based algorithm leaves the wallet's spending predicate unchanged.

The terminology matters because two distinct migrations occur in this project. The SSH fork narrows its key-exchange policy to supported hybrid schemes. The Palette PQ prototype uses ML-KEM-1024 to establish a secret for each encrypted booklet and requires two independently keyed signature families. The Bitcoin fork, by contrast, continues to use the inherited secp256k1 signatures with a new chain-bound digest. The NAZA advisory certificate adds a separate hybrid signature profile. These are different cryptographic transcripts.

NIST's August 2024 standards provide a stable baseline: FIPS 203 specifies ML-KEM, FIPS 204 specifies ML-DSA, and FIPS 205 specifies SLH-DSA [C1–C3]. Their security claims are based on stated mathematical assumptions and careful analysis. ML-KEM was derived from the Kyber submission; ML-DSA from Dilithium; SLH-DSA from SPHINCS+. The parameter sets are standardized rather than labels invented for this book. Selecting ML-KEM-1024 means selecting a particular parameter set, not proving a new cipher stronger than all other mechanisms.

### Quantum algorithms and the meaning of resistance

A future sufficiently capable fault-tolerant quantum computer would threaten the discrete-logarithm assumptions used by existing elliptic-curve public-key systems. Shor's algorithm establishes the theoretical importance of that threat. Its existence does not establish that a particular attacker can execute it against a particular key today. Practical resource costs, error correction, implementation, and available hardware are separate questions. Similarly, quantum search changes the analysis of exhaustive key search but does not mean every symmetric key can simply be read.

The research prototype does not implement a quantum cryptanalytic attack. It avoids claims that a recorded SSH session has already been decrypted by such a computer. Its motivation is proactive: choose algorithms for which currently understood quantum attacks do not invalidate the intended security assumptions, preserve the option to migrate later, and reduce avoidable plaintext exposure. That is a narrower and more useful goal than declaring the entire system immune to “quantum.”

### Hybrid mechanisms and the composition problem

In a carefully specified hybrid key exchange, more than one key-establishment mechanism contributes to the secret. The protocol must specify how their outputs and negotiation context are combined. A construction is not secure merely because two algorithm names appear in a configuration file. Downgrade prevention, transcript authentication, key derivation, validation of received inputs, and failure behaviour all matter. The OpenSSH work reuses the upstream implemented hybrid exchanges rather than inventing its own combiner.

Similarly, requiring two valid signatures is a composition rule. If the same canonical transcript must verify under two independently enrolled public keys, a forgery generally needs to defeat both verification conditions or exploit the common implementation or enrolment boundary. The strength is not the sum of the two parameter labels. One compromised endpoint that possesses both private keys may sign anything within its authority. A successful attack on the shared parser can be more important than the theoretical complexity of either primitive.

The design method used throughout this book is to begin with an established primitive and then describe what the surrounding protocol adds. The innovation is a verifiable separation of roles and failure conditions. Any future novel primitive needs a specification, independent security argument, test vectors, implementation analysis, and open cryptanalysis before it is entrusted with valuable assets.

## 8. Entropy is an adversary-relative quantity

The term entropy appears in NAZA's system scoring, the daily randomizer, the booklet padding, and the physical research proposals. Those uses must be separated. A source of secret random bits is useful only relative to what an adversary knows and can influence. A visually varied sequence need not be unpredictable. A deterministic pseudorandom sequence generated from a public seed may have excellent statistical properties while providing no secrecy at all.

For a discrete random variable X, the Shannon entropy measures average information. Min-entropy instead measures the probability of the most likely outcome: H_min(X) = -log2(max_x P(X=x)). If one outcome has probability one half, min-entropy is at most one bit, even if the other half of the distribution is spread over millions of possible values. Security analysis normally has to condition on information available to the adversary. A device that emits bits deterministically from publicly known state contributes no new secret uncertainty merely because the output looks complicated.

The original NAZA implementation maps CPU usage, memory usage, process count, load, and temperature into normalized features and then a pseudo-color vector. It includes a PennyLane simulation path and a deterministic classical approximation for fixed inputs. As documented by the source review [P1, `docs/NAZA_SOURCE_REVIEW.md`], these values are not measured secret entropy. Some are observable or influenceable. Some can be missing. An LLM uses the score to influence generation parameters; this is a model feature, not a cryptographic key generator.

### What an entropy device would have to establish

The recording proposes physical decoherence machines and information-processing surfaces. A defensible experimental entropy device would be specified by inputs, sampling mechanism, raw output, expected noise model, failure modes, adversary assumptions, health tests, conditioning function, and measured bounds. The NIST SP 800-90B guidance [C7] supplies a useful methodology for entropy sources. A physical mechanism is not required simply because a project uses the word quantum. A simulated quantum circuit is a calculation performed by ordinary software; its randomness comes from the simulator's source unless an actual device is used and evaluated.

A practical research program could first collect a raw signal with no application secrets involved. It would preserve unconditioned samples in a controlled environment, account for dependencies, check for stuck or biased behaviour, and compare observed statistics with a predeclared model. A conditioner can extract or compress entropy under appropriate assumptions; it cannot create information-theoretic secrecy from completely known deterministic inputs. The deployed key-generation path should continue to use the operating system's cryptographic random source until an alternative has been evaluated and integrated correctly.

### The difference between randomness and a decision rule

A daily rotation trigger can be useful even when its random draw is not a probability of attack. Randomizing routine rotation times may change an exposure window, but it may also increase operational complexity. The rotation implementation uses a private seed obtained from the OS, computes one domain-separated HMAC-SHA-512-based daily score per node, and uses a fixed threshold. It persists the decision rather than repeatedly sampling until the desired outcome appears. Actual SSH key generation remains independent.

The research question is then operational: how often does the controller rotate, how does it behave on interrupted connections, and what is the effect of a key-age backstop? Those questions can be answered with a known probability model and failure tests. They should not be converted into claims that an adversary has been detected. A random signal is deliberately labeled as such.

## 9. Hybrid public-key mechanisms and custody

The booklet protocol establishes a recipient-specific secret using ML-KEM-1024. The sender and recipient obtain the same shared secret through encapsulation and decapsulation under the enrolled recipient's key. The ciphertext that carries the encapsulation result can be public. The recipient's private decapsulation key is a high-value asset. If a later adversary obtains that retained key and has recorded the encapsulation ciphertexts, static-recipient booklets do not promise forward secrecy for those old objects.

A KEM is not a signature. A public recipient key can be available to any producer. A recipient may be able to decrypt a message that was sent by an untrusted producer. The booklet scheme therefore also requires an independently enrolled pair of producer verification keys. One is ML-DSA-87 and the other is SLH-DSA-SHA2-256s. Each signature covers the same complete ordered encrypted transcript with its own fixed signature context. If either required check fails, the booklet does not proceed to release.

### Separate the key roles

A practical design inventory should include at least five key classes. SSH host keys authenticate servers. SSH user keys authenticate clients. KEM recipient keys enable protected delivery to an application compartment. Producer signing keys authenticate encrypted booklets. Wallet keys satisfy spending scripts. Reviewer keys authenticate advisory statements. Even within this last class, a registry epoch and purpose define the role more precisely. A single private key must not be repurposed across incompatible algorithms or authority domains.

There is a tempting simplification in which all these keys are stored on the same administrator's computer. That simplifies recovery but weakens the claimed benefit of independent custody. In the laboratory, all demonstration keys may legitimately exist in one process because the purpose is to test the protocol. In a deployment, the claim that compromise of one compartment does not expose another depends on actual separate services, hardware, administrative accounts, or operational practices. Distinct byte strings alone do not establish those boundaries.

### Authentic enrolment is prior to secure messaging

A protocol cannot learn whom to trust from an unauthenticated message that merely asserts a new trusted key. The booklet's public fingerprints are computed under a contextual hash and compared to enrolled keys. The rotation controller independently pins the server host identity. The NAZA certificate verifier is supplied a separately trusted registry digest. These are all versions of the same design pattern: establish trust outside the object whose authenticity is in question.

If the verifier's enrolment database is compromised, the correct cryptographic algorithms can enforce the attacker's chosen policy perfectly. This is why replacement of an enrolment record must be treated as a new authority decision, not as an ordinary message update. The rotation controller refuses a changed host trust snapshot until a reviewed migration occurs. The chain manifest similarly binds a checkpoint and domain rather than accepting whatever activation context a remote file supplies.

In an advanced future system, custody diversity could be extended to hardware-backed signing and independently administered recipient services. A threshold or hybrid scheme should then specify whether it needs all components, any one, or a quorum. Its recovery mechanism must not silently bypass the very independence that the primary mechanism was meant to achieve. This is a design proposal, not an implemented property of the current demonstration.

## 10. Authenticated encryption and the chunked booklet

An authenticated-encryption scheme protects both the confidentiality and integrity of a plaintext under a secret key. It also authenticates associated data that may remain visible. AES-GCM is a widely used AEAD construction. Its safe use depends on avoiding nonce reuse under a key, choosing and enforcing appropriate bounds, and handling authentication failures without releasing unauthenticated plaintext [C4, C5]. The project uses it as an established component rather than modifying its round function.

The booklets proposed at the start of the research are not literal printed books. A booklet is an immutable encrypted object containing a typed job, an encrypted inner manifest, padding, and a list of authenticated ciphertext records. An outer header carries the suite version, recipient and producer identifiers, encapsulation ciphertext, salt, booklet identifier, record size, and padded record count. The receiver checks the format against a fixed profile; it does not choose algorithms based on an untrusted model's suggested palette.

The important design choice is to derive a separate AES key for each record from the KEM shared secret and the booklet context. Let S denote the encapsulated secret, H the complete header, and i a zero-based index. The implementation derives its per-record key with HKDF-SHA-512 using a fresh salt and a canonical info field that includes the SHA-512 of the encoded header and i. The 96-bit nonce contains four zero bytes followed by the big-endian 64-bit index. The associated data includes a separate record domain, the header, and the index. This construction relies on each derived key being used for one record in its context, and fresh sealing creates a fresh context. It is not an invitation to choose arbitrary nonces.

### Why the full header matters

If a record were authenticated without identifying its booklet and position, a receiver might accept an otherwise valid ciphertext in the wrong context. Binding the header and index into both derivation and authentication provides a clear rejection condition when records are moved or reordered. The two outer producer signatures authenticate the complete ordered ciphertext list, so an attacker cannot replace a record without invalidating the signed transcript. The prototype's negative tests go further: selected corrupt or reordered records are re-signed with valid disposable test signing keys. The receiver must then fail the record-authentication checks, not merely the outer signatures.

This distinction matters when testing layered cryptography. A failing signature can mask a failing AEAD tag. To demonstrate that an inner check is actually implemented, the test must get past the outer check under controlled test authority. This is not an attack on real keys; it is an essential use of synthetic fixtures.

### Complete release versus streaming

AES-GCM may authenticate individual records, but a typed job can have semantics that depend on the entire object. Returning a partly opened job before the manifest, expiry, operation, scope, and remaining records are validated can expose the application to partial execution or inconsistent interpretation. The core booklet module returns the complete job only after its cryptographic and policy checks. The acceptance adapter goes further and claims the receipt in durable local state before releasing the accepted job.

An immutable booklet can be retransmitted as exactly the same bytes. Changing plaintext requires a new seal operation and fresh cryptographic context. A transmission retry is not a new job, and the acceptance ledger must distinguish delivery attempts from accepted identities. This is why the project makes the booklet ID, recipient ID, and receipt relation explicit instead of using a filename or a color as the replay key.

## 11. Palette compartments: a color with a policy meaning

Color is a powerful visual language for operators. The original proposal imagined colorized encryption surfaces and pattern groupers. The project gives color a precise meaning: a compartment identifies a separately enrolled recipient, producer, allowed operation, scope, and policy version. It contributes no additional secret entropy. Cyan, amber, and violet are not rankings of cryptographic strength.

The demonstration uses cyan for telemetry, amber for stored reports, and violet for scan submissions. The same fixed cryptographic suite applies to all. The encrypted inner job must state its palette, operation, scope and payload. The receiver compares those fields to an operator-controlled policy after the authenticated data has been fully opened. A sender cannot change the palette name to grant itself access to a different recipient or a broader operation. The visible header carries contextual fingerprints, not a new policy supplied by the sender.

### The useful privacy benefit and the residual metadata

A compartment can reduce the impact of a stolen recipient key if it is truly independent. Suppose the telemetry key is compromised, but report storage uses a different private key on a different protected service. A correctly constructed message to the report service does not become decryptable merely because telemetry was compromised. That statement is conditional on the implementation, the enrollment, and the actual separation. It is much more precise than saying a color has “more encryption.”

Padding adds a second, different property. The inner object has a length prefix and uses random padding to fill a power-of-two record bucket. The allowed counts are 1, 2, 4, 8 and 16, with 4,096 plaintext bytes per record and a 16-byte authentication tag. For example, a 5,500-byte inner encoding plus its four-byte prefix needs two records; a 6,000-byte one uses the same bucket. An observer may not distinguish those lengths directly from the encrypted record layout. However, a 17,000-byte object requires an eight-record bucket, which reveals a coarser range. Timing, frequency, public recipient identifiers, signatures and traffic volume can also remain visible.

For a particular message size m including the manifest, the number of plaintext bytes reserved is 4,096 multiplied by the smallest allowed count whose capacity fits m + 4. The padding cost is that reserved capacity minus the actual length and prefix. Large signatures and hexadecimal encoding contribute further expansion. This overhead is an engineering tradeoff. A design that intentionally hides more length detail must spend more bandwidth or schedule dummy traffic, and each such change needs a measurable threat benefit.

### The interactive surface

The prototype includes an offline visual surface with synthetic content/padding blocks, compartment selection, and rejection scenarios. It displays recorded measurements separately from illustrative UI controls. Moving a slider does not rerun the cryptography. The standalone HTML uses content-security-policy hashes for its bundled assets and disables network connections. No browser rendering verification was recorded for the original implementation, so that part of usability remains a test target rather than a proven property.

The design lesson is that a visual control should make an invisible protocol boundary legible. An operator can see which compartment is selected and which policy applies, but the UI cannot override recipient enrollment or authorize a command. The same principle applies to a Bitcoin wallet: a red warning can explain a decision; it must not quietly create consensus authority.

## 12. The two-signature transcript and replay ledger

The Palette PQ wire format is intentionally restricted. It encodes a JSON object whose keys have a specified order, whose permitted fields are fixed, and whose numeric and structural bounds are enforced. The module rejects alternative encodings rather than normalizing arbitrary input after signature verification. It is a restricted canonical JSON profile, not an implementation of every feature of a general canonicalization standard.

The receiver verifies the faster ML-DSA signature before the larger hash-based signature. Both are mandatory. The same canonical transcript includes the domain label, entire header, and ordered ciphertext list. No producer-selected OR mode or optional signature field exists. A malicious producer cannot remove the second signature and negotiate a weaker profile. At a higher level, the receiver also compares the enrolled recipient and producer identifiers and checks the operation vocabulary and encrypted policy context.

### Authentication does not imply freshness

A valid immutable object can be delivered twice. If opening an object were treated as an instruction to execute its job immediately, the second delivery could repeat a state-changing operation. The core open function validates the object and returns a receipt; its own cryptographic correctness does not make it a replay cache. The separate acceptance layer uses a SQLite transaction and a uniqueness constraint for the recipient/booklet identity. Two independent workers racing to accept a receipt should yield exactly one successful claim. The capacity is bounded and fails closed instead of silently evicting old replay information.

A receipt must be claimed before release of the accepted job. That ordering prevents two workers from simultaneously seeing “not yet accepted” and then each acting. However, there is still a classic distributed transaction problem. If the process crashes after claiming a receipt but before performing the external side effect, the ledger may say accepted while the effect is absent. If it crashes after performing an effect but before recording its result, a retry may be uncertain. Exactly-once execution requires an idempotent operation, a transaction shared with the side effect, or an explicit recovery protocol. The prototype does not provide a generic executor.

A restored database snapshot can also forget accepted receipts. Durable local transactions protect against some crashes, not arbitrary state rollback. A future design could bind replay progress to independently stored epochs or protected monotonic state, but that introduces availability, recovery and trust questions. The current ledger's guarantee is limited to the surviving local database state.

### What the measurements tell us

One archived synthetic crypto run accepted three independently keyed compartment booklets and performed eight rejection checks. The broader focused suite passed 30 cases in its tested environment. A single run recorded sealing times of roughly 2.65 to 2.97 seconds, while opening and accepting took roughly 19.61 to 26.62 milliseconds. The SLH-DSA signature alone is 29,792 bytes in the selected parameter set; ML-DSA adds 4,627 bytes, before hexadecimal expansion. These measurements are useful engineering observations, not a general throughput benchmark.

In a terminal protocol where users type one keystroke at a time, that per-object signing overhead would be inappropriate. In an application that batches independently authorised reports or jobs, it may be acceptable under a specific latency and bandwidth budget. The project therefore keeps the booklet experiment above SSH rather than changing the SSH record protocol. The system benefits when the mechanisms are composed at the boundaries they were designed to protect.

## 13. LLMs as bounded proposal engines

The most tempting integration is to let a language model choose a key, algorithm, or command based on its interpretation of risk. That is not the model implemented in the booklet experiment. The model-facing brief contains a bounded list of allowed operation names and numeric scope slots. It does not include private keys, the payload, the actual scope names, key fingerprints, ciphertext, or an algorithm-selection interface. The adapter accepts a structured unsigned candidate; trusted local code attaches the payload and applies its own policy.

This distinction prevents an untrusted model response from becoming an authority decision merely by being fluent. A model may suggest that telemetry should be recorded. The local producer must still check that telemetry recording is an allowed operation, bind the selected scope, validate the payload schema, and create a valid signed encrypted object under the enrolled keys. The receiver independently authenticates and authorizes it. If the model returns a shell command, a new key, a nonce, or an unknown field, the restricted adapter rejects it rather than interpreting it as an extension of the protocol.

### Metadata is still data

Even a small model brief can disclose something. The set of allowed operations and number of scope slots may reveal structure about the application. A deployment should decide whether that metadata is appropriate for a local or remote model. The research demonstration makes no external model call, which avoids conflating adapter validation with the privacy properties of a particular provider. The original NAZA model is likewise not executed in the Bitcoin certificate scenarios.

A good local proposal API should be deterministic about what is accepted even if the model that generates suggestions is not deterministic. It can return a clear invalid-proposal result rather than asking the model to repair trust failures by guessing. The adapter should not retry generation until a preferred risk label appears. When a human explicitly authorizes an operation, the signature should bind the actual structured operation and context, not a general conversational promise.

### Evidence of usefulness

There is a plausible research role for LLMs in interpreting failure reports, organizing a checklist, drafting a test scenario, or proposing an operation from a small allowed set. To evaluate that role, one can compare model proposals against fixed expected cases, measure invalid output rates, assess sensitivity to prompt changes, and record whether the deterministic adapter refused inappropriate fields. These are ordinary experimental outcomes. They do not demonstrate that a model observes future events, accesses secrets through a nonlocal channel, or creates a stronger cryptographic primitive.

The architecture deliberately allows the model to improve without changing consensus. If a new model produces better advisory prose, the wallet's transaction bytes and the node's block predicate remain the same. If the model is absent, malformed, or unavailable, the user can still evaluate the local chain and the cryptographic rules. The separation makes AI assistance reversible: replace the model without redefining ownership.

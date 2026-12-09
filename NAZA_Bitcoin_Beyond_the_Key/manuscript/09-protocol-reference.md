# Part IX — Protocols and verification records

**Primary-source reference edition.** The following records are reproduced from the recovered 440-file Bitcoin laboratory checkpoint. Their section headings have been nested into this volume, and relative hyperlinks point to the pinned public source tree. Their historical language and reported observations are preserved; they are not newly executed experiments. The editorial lead-in before each record identifies its role. Use the narrative chapters for interpretation and the pinned code for definitive implementation details.


## A. NAZA export and evidence model

Read this source review as the boundary between the original risk-scanner application and the Bitcoin adapter. It gives the actual export fields and provenance choices; the later protocol implemented the adapter described here.

**Primary source:** [docs/NAZA_SOURCE_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/NAZA_SOURCE_REVIEW.md). Source SHA-256: `199229586d77d792a2ab470414f2578b599f461339c71b7cacffa03a2b82cf99`.

Reviewed 2026-12-09. Source inspection only: no installer, model, LLM, device collector, simulator, or original CLI was run.

### Exact source identity

- Public repository: https://github.com/ornab74/naza
- Pinned commit: `65914e1a5f950f8a6b43811bfd54c792ce8c4cd1`
- Tree: `8eeb4159f714e50ecf56fc125fc9893634eee570`
- Commit date returned by GitHub: 2026-11-02T07:25:14Z
- GitHub signature status: unsigned (`verified: false`, reason `unsigned`).
- Main implementation: https://github.com/ornab74/naza/blob/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1/main.py
- Main implementation blob: `7f906ace983ae0ee63aa15cc8a587b3ee52f3b2e`

Six selected reference files were fetched through the GitHub connector. Their Git blob identities were independently recomputed from fetched bytes and matched. The packaged [reference manifest](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/sources/naza-reference-manifest.json) lists paths, exact blob IDs, SHA-256 values, sizes and primary URLs. The selected original source files were retained in the separate review workspace; they are not bundled into this project's runtime or source archive. These identities are evidence about inspected source code; they are not proof that a particular export was produced by that revision.

This review informed the subsequently implemented independent adapter, hybrid review certificates, and native anchoring workflow. See [NAZA_CERTIFICATES.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/NAZA_CERTIFICATES.md) and [SPLIT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_PROTOCOL.md) for their implemented behavior and [VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/VALIDATION.md) for observed results. The proposed contract language below records the source-review rationale, rather than an outstanding claim that the adapter has yet to be built.

### Actual integration points

| Source area | Observed behavior | Implication for this project |
| --- | --- | --- |
| `road_scanner_flow`, JSON export | Emits `input`, `prompt`, `result`, and `timestamp`. Input contains six free-text scene fields; result is Low/Medium/High. | A clean adapter can consume this exact JSON shape as an advisory statement. The road-risk label has no defined Bitcoin network/security semantics. |
| Label normalization | First checks the first generated token; then substring checks; defaults to Medium when no recognized label appears. | An exported Medium does not prove confident classification. Do not assign it a consensus meaning or infer calibrated probability. |
| `collect_system_metrics` | Reads live CPU, memory, load, process count, temperature; missing temperature becomes zero. Core metric failure terminates. | Values differ by machine and time. The exported prompt contains rounded metric text, not a complete authenticated measurement record. |
| `_classical_entropic_score` | Quantizes RGB into a seed and uses a private `random.Random` instance with bounded added noise. | Repeatable for fixed inputs and implementation, but those inputs are live/local and floating-point. It is not secret-key randomness or remote sensing. |
| `pennylane_entropic_score` | Uses `default.qubit`, two wires, finite shots (default 256), no explicit seed; catches backend failures and falls back to the classical score. | The backend selection and stochastic output must be recorded externally if used in a reproducibility study. Rerunning this function is not a deterministic consensus check. |
| LLM loading/generation | Model SHA-256 constant is checked after decryption. Llama initialization and generation do not supply an explicit seed; nonzero temperature is used. | Source pinning alone does not make inference deterministic. The existing export does not identify model bytes, seed, backend or all generation settings. |
| `aes_encrypt` / `aes_decrypt` | AES-256-GCM, random 12-byte nonce, with `None` additional authenticated data. | Provides symmetric ciphertext authentication under the key; no chain, fork, subject or producer identity is bound by the existing envelope. |
| Key management | Random key or salt plus passphrase-derived key saved locally; PBKDF2-HMAC-SHA256 uses 200,000 iterations. | Do not reuse these local encryption keys as Bitcoin signing keys. No public producer signature or threshold authority is supplied. |
| Model and history storage | Plaintext temporary model/database files exist during operations and are subsequently encrypted/deleted. | README's broad plaintext wording should not be interpreted as zero plaintext exposure. The adapter does not open or reuse these files. |
| Requirements | Package versions pinned, no hash-locked resolution in the reviewed requirements file. | Dependency version pinning is useful but not complete artifact verification or reproducible execution. |

The README includes stronger interpretations and usage advice than these mechanics establish. This review uses the actual source behavior, not those interpretations, as the integration contract.

### Minimal adapter contract

The first adapter should accept a bounded UTF-8 JSON file whose exact top-level keys are `input`, `prompt`, `result`, and `timestamp`. Require exactly the six known input strings: `location`, `road_type`, `weather`, `traffic`, `obstacles`, `sensor_notes`. Require result to be exactly Low, Medium, or High. Reject duplicate keys, non-finite values, other structures, oversized fields, unknown keys and malformed timestamps rather than coercing them.

The upstream timestamp is a local wall-clock string without timezone. Preserve it as supplied, with timezone `UNKNOWN`; never silently relabel it UTC or use it as an activation clock. Digest the exact original export bytes, in addition to any canonical normalized representation, so the import remains attributable to an exact file.

A wrapper should include:

- Schema/version and purpose `advisory-evidence`.
- Expected chain ID, activation-manifest hash, fork checkpoint and subject digest.
- Observed/valid-until block heights with explicit bounds. These are adapter context, not fields asserted by the original NAZA export.
- Exact export SHA-256; input and prompt hashes where retaining plaintext is unnecessary.
- Result label with `IMPORTED` provenance and semantics `unvalidated road-scanner label`.
- Reviewed repository and source commit, distinctly named `adapter_reviewed_source_commit`.
- Actual producer identity, executed revision, model identity, seed and backend set to `UNKNOWN` unless separately supplied and authenticated. A code review pin must not be presented as proof of actual execution.
- Explicit `consensus_authority: false`, `spending_authority: false`, `physical_claim_verified: false`.

If the lab generates an example JSON payload, its origin must be labeled `SIMULATED` or `SYNTHETIC_FIXTURE`; it must not be passed off as actual NAZA model output. Parsing an arbitrary external file does not authenticate its producer. A future signature can authenticate who attests to bytes/context, but still cannot authenticate the truth of its assessment.

### Deterministic handling of missing or conflicting evidence

For ordinary Bitcoin-derived transaction/block validity, NAZA evidence is advisory and optional. Missing, stale, malformed, conflicting, or unknown-producer evidence cannot create or remove spending authority. Nodes do not invoke the model or device collector while validating blocks.

An application review workflow may deterministically report `unavailable`, `invalid`, `stale`, `conflict`, or `available`. Sorting complete evidence digests and preserving all signed statements avoids last-writer ambiguity. A conflict can request local human review; it is not a fork-choice, blacklist, confiscation or recovery rule. Independent engineers may sign a precisely versioned release manifest under a defined separate governance policy; that action has distinct semantics from a model label.

### Advanced mechanisms that belong outside the reviewed NAZA runtime

A stronger evidence envelope can bind chain ID, activation manifest, subject, producer, expiry and algorithm suite into a signature transcript and authenticated-encryption associated data. Such binding would be newly implemented by this project; existing NAZA AES envelopes do not provide it. Encryption alone is not transaction replay protection, and post-quantum encryption/KEMs do not replace transaction signatures.

For a history-preserving Bitcoin split, replay resistance must be enforced by deterministic transaction/consensus rules and signing domains after activation, including unsigned/anyone-can-spend cases. It cannot depend on NAZA returning Low/Medium/High, on device metrics, or on subjective quorum interpretation of a prompt. NAZA's useful role here is producing explicit contextual claims and retaining their provenance for engineering review.

### Scope and licensing

The reviewed source includes GNU GPL version 3 license text at https://github.com/ornab74/naza/blob/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1/LICENSE . Original source copies in the separate review workspace retain that file. This project's independently written JSON adapter does not import or bundle the NAZA application runtime, model dependencies, installers or local key handling. The source manifest and this review identify the original project and its license; they do not relicense that project.

The repository also contains an explicitly simulated bingo module; it is unrelated to Bitcoin validity or real prediction. It was inspected only to clarify that the pinned revision's latest commit concerns that offline module. No bingo functionality is needed in this fork integration.


## B. Hybrid advisory certificates

The operational contract for registries, dual signatures, freshness, conflicts and chain commitments. Authentication and authority are separate predicates.

**Primary source:** [docs/NAZA_CERTIFICATES.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/NAZA_CERTIFICATES.md). Source SHA-256: `033bd5735ee67a753522c6bba0da1e0086069e3e0a71c65218bd98fe27eb5d8c`.

### Implemented boundary

`naza_adapter.py` imports a bounded export matching the reviewed NAZA road-scanner JSON. `naza_attest.py` lets separately configured reviewer keys authenticate their review of that exact evidence digest. Both operate outside Bitcoin consensus. Neither can activate the fork, change fork choice, freeze inherited coins, or spend them. Native transaction rules do not consult NAZA, a model, a web service, or an engineer's live vote.

The application profile is experimental. It uses standardized signature algorithms through a pinned library; it is not a standardized hybrid blockchain protocol, a FIPS-validated module claim, or an independently audited release. Existing transaction spending keys remain Bitcoin's ECDSA/Schnorr keys.

### What the source actually supplies

The reviewed public repository is [ornab74/naza at 65914e1a5f950f8a6b43811bfd54c792ce8c4cd1](https://github.com/ornab74/naza/tree/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1). Its exported object contains `input`, `prompt`, `result`, and an unzoned local `timestamp`. The result is Low, Medium, or High under road-scanner semantics. A parser fallback can select Medium. The export does not carry a public producer signature, model hash, inference seed, backend identity, chain identifier, or expiration.

Live device inputs and inference are unsuitable as implicit deterministic block-validation inputs. The existing AES-GCM code uses no associated context data; encryption alone does not bind the export to a chain or identify a public producer. No original installer, device collector, model, or NAZA runtime was executed in this work. The independent adapter does not copy its GPL runtime into the node.

`docs/NAZA_SOURCE_REVIEW.md` contains the detailed source review; `sources/naza-reference-manifest.json` records the exact inspected file hashes and primary URLs.

### Evidence identity and provenance

The adapter hashes the exact original export bytes. It also records canonical input and prompt digests, the original local timestamp, the caller-declared source kind, and the inspected code revision. It omits plaintext location, sensor notes, and prompts from the wrapper.

The inspected revision is `adapter_reviewed_source_commit`. It is not relabeled as the revision that actually produced an export. Executed revision, model, backend, seed, producer identity, and timestamp timezone remain `UNKNOWN` until another evidence format can establish them.

A real supplied export receives `IMPORTED` provenance, not MEASURED. The included demonstration fixture is `SIMULATED`. A reviewer signature does not upgrade either label. The original NAZA producer remains unauthenticated even after a reviewer quorum signs the wrapper.

Every record binds exactly these context fields:

| Field | Purpose |
| --- | --- |
| `chain_id` | Select the history split's transaction-signing domain |
| `manifest_hash` | Bind the full immutable launch description |
| `activation_height` and `anchor_hash` | Identify the boundary and exact parent checkpoint |
| `subject_digest` | Identify the transaction, configuration, or review subject |
| `observed_height` and `expires_height` | Define the inclusive applicability interval |
| `purpose` | Separate activation-readiness, node-health, and research reports |

The declared road-risk label has no calibrated Bitcoin-threat interpretation. A future node-health adapter should ingest actual identified node telemetry under a different versioned schema rather than repurpose a road label.

### Hybrid reviewer profile

The implemented suite is `Ed25519+ML-DSA-65-BOTH/v1`. Each reviewer has a separate Ed25519 key and ML-DSA-65 key. Both signatures must verify over the same review body and reviewer identity. No fallback to one algorithm is permitted. ML-DSA also uses its explicit context-string interface.

The review body commits to the exact suite, evidence digest, complete context, registry digest, epoch, monotonically scoped sequence number, provenance, advisory decision, and fixed absence of consensus/spending authority. Allowed decisions are `ACKNOWLEDGE` and `REQUEST_REVIEW`. A reviewer signature authenticates this assertion; it does not declare the assertion true.

The registry fixes four distinct key pairs and a threshold of three. Reuse of either key component, duplicate identities, unsorted/unknown signatures, an unexpected registry digest, a changed epoch, or a changed suite is rejected. The verifier requires a **separately selected trusted registry digest** and expected context. Supplying a registry inside a package does not make it trusted by itself.

This is a signature quorum for advisory review. It is not a leader-election protocol, a complete Byzantine agreement implementation, or proof that four independent people operated the keys. The demonstration deliberately generates all four test key pairs in one local process and keeps the private keys in memory only. No private signing keys are saved in the delivered example bundle.

ML-DSA is standardized in [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final). This implementation uses the documented [cryptography 51.0.1 ML-DSA API](https://cryptography.io/en/51.0.1/hazmat/primitives/asymmetric/mldsa/) and [Ed25519 API](https://cryptography.io/en/51.0.1/hazmat/primitives/asymmetric/ed25519/). This combination does not add algorithm security levels arithmetically and does not make Bitcoin transaction signatures post-quantum.

### Freshness, conflicts, and failure behavior

A pure `verify_certificate` call authenticates an advisory certificate against an explicitly supplied registry, context, and current height. It does not consume a sequence. Stateful acceptance uses `ReplayLedger.accept` and a local SQLite database bound to the exact registry epoch.

The ledger records accepted body digests and per-reviewer/per-purpose sequence high-water marks. Re-signing the same body with fresh randomized signatures or another valid quorum cannot bypass its replay key. `BEGIN IMMEDIATE` serializes acceptance; the tests use two separate simultaneous SQLite connections and require exactly one acceptance.

Authenticated conflicting votes at the same reviewer/purpose/sequence cause persistent quarantine of that advisory epoch. Further acceptance fails until an operator explicitly installs a new trusted epoch and state. The implementation does not automatically rotate keys or let a certificate authorize its own replacement registry. Invalid signatures are rejected before they can quarantine the ledger.

| Condition | Implemented behavior | Effect on block validity |
| --- | --- | --- |
| No report | Operator lacks authenticated advisory evidence; import/verification cannot manufacture one | None |
| Malformed export or certificate | Reject schema/encoding/size/field error | None |
| Wrong chain, manifest, anchor, subject, purpose, or interval | `WRONG_CONTEXT` | None |
| Wrong registry or epoch | `UNTRUSTED_REGISTRY` | None |
| Before observation or after expiry | `OUTSIDE_INTERVAL` | None |
| Fewer than three valid distinct reviewers | Reject quorum | None |
| Either signature fails | `AUTHENTICATION_FAILED` | None |
| Same previously consumed review body | `REPLAY` | None |
| Older sequence | `STALE_SEQUENCE` | None |
| Valid conflicting signed votes | `CONFLICTING`; quarantine committed | None |
| Subsequent acceptance in quarantined epoch | `CONFLICTED_SCOPE` | None |
| Missing required crypto backend/version | Fail closed; no signature downgrade | None |

The supplied height is caller input. A real operator must obtain it from its own validated node and expected chain context. The library does not authenticate a remote height service.

Persistence was tested across normal restarts and concurrent local connections. This does not prove power-loss recovery, protection against restoring an old database, anti-rollback hardware, independent reviewer behavior, or resilience to compromised signing endpoints. A restored database can forget accepted sequences; production deployment would need an independently protected monotonic state/checkpoint policy.

### Meaning of the native chain anchor

The integrated native test commits `NZAR` followed by the SHA-256 of exact certificate file bytes, including the final newline, in a zero-value OP_RETURN output. The full certificate stays off-chain. Inclusion was checked by the fork node before and after reorganization, reindex and restart.

Inclusion and advisory acceptance remain separate. A valid transaction can commit an invalid, expired, replayed, or disputed certificate; full nodes do not interpret that certificate. The advisory verifier and its protected local state make that separate decision. The lab demo intentionally creates conflicting reviews in a disposable ledger to test quarantine; putting the original certificate on-chain does not undo that quarantine or create authority.

### Dependencies and execution

The tested environment pins `cryptography==51.0.1`, `cffi==2.1.1`, and `pycparser==3.12`. The selected Linux x86_64 wheels were hashed and matched against their version-specific PyPI HTTPS metadata before installation. `security-dependencies.json` preserves the selected wheel hashes, sizes, and metadata URLs. No pqcrypto package is used.

For the tested CPython 3.12 / Linux x86_64 environment:

```bash
python3 -m venv .work/security-env
.work/security-env/bin/python -m pip install --require-hashes -r requirements-security-linux-x86_64.lock
.work/security-env/bin/python naza_attest.py preflight
.work/security-env/bin/python -m unittest discover -s security_tests -v
```

The wheel-hash lock is platform-specific. `requirements-security.txt` records the same versions for other environments, whose wheel hashes and compatibility require separate verification. Runtime checks refuse mismatched package versions. The preflight performs actual signing/verification, tamper rejection for both algorithms, and an ML-DSA wrong-context check with fresh random lab keys.

Create and test a certificate bundle using an already-created split manifest:

```bash
.work/security-env/bin/python naza_attest.py demo --manifest manifest.json --output-dir .state/advisory-run-001
```

The demo's NAZA payload is visibly synthetic. Its cryptographic signatures and persistence checks are real. Its public output includes manifest, context, record, registry, certificate and report; keys are not written. Creating a certificate from a manifest does not independently establish that the checkpoint block exists. The native split test provides that separate evidence when the workflows are combined.

For an externally trusted registry digest:

```bash
.work/security-env/bin/python naza_attest.py verify --certificate certificate.json --record record.json --registry registry.json --context context.json --trusted-registry-digest <trusted-digest> --height <validated-height>
```

Use `accept` with `--ledger` for stateful replay checks. `--initialize-ledger` creates a new database exclusively and refuses to overwrite one. Subsequent accepts open the same state without that flag.

### Recovery authority

No engineer registry receives emergency keys for inherited coins. An owner could opt into separately specified recovery conditions, such as a precommitted recovery key and timelock, by moving its coins into an explicit script. That future wallet/consensus design is not implemented by these review certificates. A NAZA report can request operator review but cannot modify an owner's authorization conditions.


## C. History-preserving split

The complete native phase-two protocol reference. Consult this record for transaction serialization, signature domains, activation and the acceptance matrix.

**Primary source:** [docs/SPLIT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_PROTOCOL.md). Source SHA-256: `441130c88ccf42a81b900e9bcd1a199674cf922a4949379b89ccdd2b0b6aa954`.

### Status and scope

This document defines the next private-laboratory increment of Bitcoin Innovation Lab. The chosen chain mode is a **history-preserving split**: both branches validate the same block history and UTXO state before an explicit activation boundary, then apply different transaction rules. It is not a snapshot distribution or a new genesis.

**Implemented and exercised on actual private regtest nodes.** The isolated native split build completed successfully. Nine selected CTest suites passed, including seven new split cases. The native-only workflow passed 18 recorded checks, and the integrated NAZA workflow passed 20. The project also passed 113 standard-library Python checks and 24 separate tests using real hybrid cryptography. Exact results are in [native build validation](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/build-validation.json), [integrated report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/integrated-report.json), [Python test log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-python-tests.log), and [cryptographic test log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-crypto-tests.log). These results concern this new increment, separately from the earlier regtest prototype.

The native pilot is restricted to regtest. No public activation height, Bitcoin mainnet checkpoint, public chain identity, premine, airdrop, or monetary-policy change has been selected. The successful local common-prefix experiment establishes the exercised regtest behavior only. This document does not claim that actual Bitcoin mainnet history has been imported or validated.

### 1. Universe and authority contract

The physical baseline is conventional local computation, hashing, digital signatures, Bitcoin proof of work, and deterministic validation. NAZA outputs enter as identified reports with provenance. A model score or purported nonlocal observation is not authenticated physical evidence and confers no spending authority.

The authority allocation is:

| Role | Authority in this increment |
| --- | --- |
| Coin owner | Authorizes transactions through the inherited script's actual spending conditions, evaluated under the applicable signature domain |
| Full node | Independently applies the fixed activation manifest, transaction rules, and inherited proof-of-work fork choice |
| Miner | Proposes blocks; cannot waive the domain, checkpoint, signature, or monetary rules |
| NAZA adapter | Preserves the exact imported export digest and labels what is known, derived, or unknown |
| Evidence signer | Authenticates an explicitly scoped statement; cannot activate consensus, freeze balances, or spend coins by signing that statement |
| Evidence quorum | Provides a threshold advisory certificate; does not replace full-node validation or proof of work |
| Operator | May pause a local wallet workflow or investigate an alert; this does not change network consensus |

Live model execution, network requests, wall-clock judgments, and external services are excluded from consensus validation. A block's validity cannot depend on whether a particular operator can reach NAZA or agrees with a prediction.

### 2. Activation manifest and history

A launch manifest identifies:

- The parent network and its genesis hash.
- Activation height `H`, greater than zero.
- The exact parent checkpoint `F`, the hash of block `H - 1`.
- A fixed, nonzero 32-byte chain identity `C`.
- The serialization and signature-domain versions.
- The consensus rule document/source revision and configuration commitments used for this launch.

The private pilot exposes `-labsplitheight`, `-labsplitanchor`, and `-labsplitchainid`. They are regtest-only and all-or-none. Height is bounded to `1 <= H <= 2147483646` (`INT_MAX - 1`) in both the manifest and native configuration. An unconfigured node remains the baseline laboratory node. A partial or invalid configuration fails startup rather than guessing a network identity. The task-owned datadir marker binds the selected tuple and refuses a later mismatch.

The implemented manifest module is `split_manifest.py`, schema `bitcoin-innovation-lab/history-split-manifest/v1`. It fixes the parent network to regtest and the previously pinned upstream revision. It binds `H`, `F`, a 32-byte nonce, and the exact selected rule fields. A new nonce comes from `secrets.token_hex(32)` unless the caller supplies one for a reproducible scenario. The chain identity is the hexadecimal tagged-SHA256 digest of canonical base-manifest JSON excluding the `chain_id` field, with tag `BitcoinInnovationLab/HistorySplit/ChainID/v1`.

Canonical JSON uses sorted keys, compact separators, UTF-8, and no nonfinite values. The full manifest has its own digest: SHA-256 over the UTF-8 prefix `bitcoin-innovation-lab:history-split-manifest:v1`, followed by one NUL byte and then canonical full-manifest bytes. Strict validation rejects unknown fields, changed fixed rules, malformed values, and an inconsistent derived identity. The native process receives the resulting identity as its explicit configuration value.

The identity is fixed for the split. It is not a score, an automatically changing model identifier, or the hash of the activation block itself. Using the activation block hash to define a value committed inside that same block would introduce circular dependence. Manifest integrity also does not prove that the named anchor exists or that the parent history has been validated; those require actual node checks. The module's result explicitly keeps those claims false until independently established.

For a candidate block at height `h`:

| Context | Rule |
| --- | --- |
| `h < H` | Preserve original Bitcoin consensus behavior and transaction encoding. A split-domain transaction is forbidden. |
| `h == H` | The parent must be `F`. Every transaction, including coinbase, must carry domain `C`. |
| `h > H` | The ancestor at height `H - 1` must be `F`. Every transaction, including coinbase, must carry domain `C`. |
| Required ancestry unavailable | The node cannot establish this chain context; it must not accept the block on an external assertion. |
| Different ancestor at `H - 1` | The branch is invalid under this manifest, irrespective of its later work. |

The last condition is an explicit checkpoint choice. It is stronger than a synchronization hint. Within the permitted ancestry, the inherited proof-of-work chain-selection rule remains in force; engineer signatures do not rank tips.

The mempool evaluates the **next candidate height**. When the tip is `H - 1`, newly accepted transactions must be valid for height `H`. Crossing or disconnecting the boundary requires revalidation of affected mempool state. Historical blocks below `H` keep their original meaning after activation and during reindexing.

The implementation enforces the rule from `ConnectBlock`, as well as appropriate early contextual checks and mempool admission. In pinned Core, `-reindex-chainstate` does not rerun every contextual check. A rule implemented only in an early contextual function is insufficient. See [SPLIT_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_REVIEW.md).

### 3. Mandatory transaction envelope

The selected extended wire form is:

```text
version
00 marker
flags
vin
vout
optional script witnesses
32-byte split domain
locktime
```

The marker and flag are one byte each. Flag bit `0x01` indicates script witnesses. Flag bit `0x02` indicates the split domain. The domain follows witnesses when witnesses are present; otherwise it follows the outputs. Other flag bits remain invalid. A declared domain containing all zero bytes is invalid rather than an alternate encoding for an absent domain.

The field is named `split_domain` in the native transaction representation. Its `uint256` serialization defines the exact 32 wire bytes. Configuration/RPC hex uses Core's normal `uint256` display convention. Implementers must not silently equate displayed hex order with wire-byte order; nonuniform-byte serialization vectors are required.

**The domain is part of base transaction identity.** It remains present in `TX_NO_WITNESS` serialization and therefore in the txid. Removing script witnesses does not remove the domain. Witness-hash behavior must remain consistent for both transactions with script witnesses and those with only the domain extension.

This deliberately changes the base-identity semantics from simply adding ordinary witness metadata. [BIP144](https://github.com/bitcoin/bips/blob/master/bip-0144.mediawiki) describes Bitcoin's existing serialization and txid/wtxid distinction. The pinned baseline parser rejects remaining optional-data flags after processing witness bit `0x01`, so an unchanged domain-bearing fork transaction is not a valid baseline transaction encoding.

Every post-activation transaction includes the envelope, **including coinbase**. This ensures the rule also applies to coinbase-only blocks. Domain bytes count according to their base serialization; implementation must preserve correct weight, size, txid, witness-hash, Merkle-root, and outpoint calculations.

Legacy parsing is retained for pre-activation transactions and temporary zero-input raw/PSBT construction objects. Parser fallback must not reinterpret a malformed domain-bearing transaction as an accepted post-activation transaction. Zero-input construction objects are not consensus-valid spends.

### 4. Chain-bound signature digest

For a domain-bearing transaction, let `D_BTC` be the exact upstream signature digest for its signature version, script context, input, and sighash mode. The fork digest is:

```text
tag = "BitcoinInnovationLab/HistorySplit/Sig/v1"
D_fork = TaggedHash(tag, C_wire || sigversion_u8 || D_BTC_wire)
```

`TaggedHash` uses the existing tagged-SHA256 construction. The payload is 65 bytes: 32 chain-identity bytes, one signature-version byte, and the 32-byte upstream digest representation. The selected signature-version values match the pinned Core enum:

| Signature version | Byte |
| --- | --- |
| Legacy `BASE` | `0` |
| SegWit v0 `WITNESS_V0` | `1` |
| Taproot key path `TAPROOT` | `2` |
| Tapscript `TAPSCRIPT` | `3` |

Transactions without a domain continue using the exact upstream digest. Contextual consensus rules determine when an absent or present domain is permitted. The signature calculation itself does not consult a live network tip, external service, or model state.

An independent byte-order vector fixes the cross-language interpretation. With displayed chain identity `72ac0cbf6254aa893347d27393edeb10af28b14fc4184ae874be032192ac7850`, signature version `0`, and upstream digest `uint256::ONE` (wire `01` followed by 31 zero bytes), the resulting raw digest is `91c72a7629d4c06662f306203665860197dcb5e220bb27432675e5de1e7b2f05`. Its Core `GetHex()` display is `052f7b1edee575264327bb20e2b5dc97018665362006f36266c0d429762ac791`. This vector was calculated independently with Python's standard-library SHA-256 and its fixed expected value passed in the native split unit suite.

The wrapper applies to every upstream return path. This includes the cached ECDSA path, ordinary ECDSA computation, the legacy out-of-range `SIGHASH_SINGLE` return, and the separate Schnorr calculation. The pilot **preserves** upstream `SIGHASH_SINGLE` special-case semantics inside the chain-bound wrapper; it does not claim to repair that historical behavior or introduce a rejection rule for it. At and after activation the resulting checked signature is nevertheless bound to `C` and the signature version.

[BIP143](https://github.com/bitcoin/bips/blob/master/bip-0143.mediawiki), [BIP341](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki), and [BIP342](https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki) define the relevant upstream signing semantics. The wrapper retains their sighash choices within a new outer domain. It does not add an undocumented fork bit to Taproot's allowed sighash-type byte.

Wallet signing and verification use the same digest construction. The pilot exercised raw-transaction funding/signing with SegWit v0 and Taproot key-path wallets, in addition to an inherited legacy output spend. **Domain-bearing PSBT conversion is explicitly unsupported and rejected.** Historical PSBT parsing remains supported, including a tested zero-input construction-object round trip. A fork-aware PSBT format and external/hardware-wallet signing integration require a separate specification and tests. Internal regtest block generation is the pilot's mining workflow; `getblocktemplate` is explicitly refused for the configured split, and IPC is disabled.

This is replay-domain separation using existing signature algorithms. It is not a post-quantum spending signature scheme.

### 5. Replay guarantees and their boundary

The intended guarantees have two distinct layers:

1. **Encoding separation:** Bitcoin-format transactions lack the required post-activation domain, and unchanged fork transactions use an encoding rejected by the pinned Bitcoin parser. This applies even to unsigned transactions and coinbase.
2. **Required-signature separation:** where an inherited spending path actually checks an owner signature, a signature over one chain's digest cannot be reused merely by adding, removing, or re-encoding the envelope for the other chain.

Neither statement creates ownership protection for a script that does not require a checked signature. Inherited anyone-can-spend paths, unknown witness versions, committed `OP_SUCCESS` paths, and some future-key-type paths can succeed without ordinary signature verification. Such outputs remain independently spendable according to their actual conditions on both histories. [BIP342](https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki) specifies the relevant Tapscript extension mechanisms.

The protocol therefore does **not** claim universal semantic protection for inherited unsigned branches. Automatically forbidding them or assigning emergency owners would change spending authority and is not part of this pilot.

No UTXO namespace rewrite occurs at activation. Before `H`, inherited outputs retain their amount, script, and outpoint. After `H`, domain-bearing transaction identities naturally distinguish their newly created outputs. No balances are reassigned through NAZA reports or engineer certificates.

### 6. NAZA evidence adapter

The reviewed NAZA source is pinned to commit `65914e1a5f950f8a6b43811bfd54c792ce8c4cd1`, with the relevant implementation in [main.py](https://github.com/ornab74/naza/blob/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1/main.py). It is referenced rather than copied into this project.

The inspected export contains `input`, `prompt`, `result`, and `timestamp`. It does not itself contain an authenticated producer signature, inference revision, model hash, backend identity, or seed. Its timestamp is generated without an explicit timezone. The inspected finite-shot quantum simulator and model-generation paths do not establish reproducible consensus execution. These are source-inspection findings, not results from executing the original application.

The implemented clean adapter is `naza_adapter.py`, schema `bitcoin-innovation-lab/naza-evidence-v1`. It retains an exact digest of imported bytes and represents an imported report as `IMPORTED`; generated test fixtures are labeled `SIMULATED`. It records independently verified inspection metadata separately. The reviewed repository pin must not be presented as proof that a particular supplied export was generated by that revision. Unavailable export identity, model, backend, seed, producer, and timestamp timezone remain `UNKNOWN`.

Its context binds `chain_id`, `manifest_hash`, `activation_height`, `anchor_hash`, `subject_digest`, `observed_height`, `expires_height`, and `purpose`. The permitted purposes are `activation-readiness`, `node-health`, and `research`. APIs support construction, strict validation, canonical bytes, a digest, and comparison with a separately retained expected digest. Fifteen adapter tests passed within the final 113-check standard-library suite, separately from native consensus tests.

An imported score cannot activate the fork, select a block, override a script, freeze an inherited coin, or instruct the node to repair an alleged attack. It can support an advisory investigation linked to a concrete chain context.

### 7. Optional engineer evidence certificates

**Implemented in `naza_attest.py` and exercised with real signatures.** The application profile `Ed25519+ML-DSA-65-BOTH/v1` uses four configured reviewer key pairs and requires three distinct signers, each using both Ed25519 and ML-DSA-65 for the same review body and bound signer identity. The provider is pinned `cryptography==51.0.1`, with `cffi==2.1.1` and `pycparser==3.12`. It uses the provider's Ed25519 and MLDSA65 APIs. The ML-DSA context is exactly `BitcoinInnovationLab/NAZA/Review/v1`; the application signing prefix uses the same text followed by a NUL byte. Exact wheel hashes and provider checks are recorded with the dependency artifacts and demonstration report.

The demonstration generated the four key pairs locally in one process. It did not demonstrate four independent human engineers, and it did not execute the original NAZA model. The source payload is explicitly `SIMULATED`; the cryptographic signatures and verification are real. Private reviewer keys were not saved in the public bundle. This profile does not change Bitcoin's spending signatures, claim whole-chain post-quantum security, or claim a certified cryptographic module.

Both signature mechanisms must verify for a signer to count. An unavailable required provider or failed self-test does not silently downgrade the policy to one mechanism. Repeated signer identities are rejected rather than counted again. The registry identifies each public-key pair and its epoch; its digest must match a separately selected trusted value. Arbitrary signer-supplied registry material is not a trust root.

The signed statement binds, at minimum:

- Protocol/schema and certificate purpose.
- Chain identity and manifest digest.
- Parent checkpoint and declared chain observation.
- The exact subject/import digest.
- Registry identity and epoch.
- Scoped sequence number.
- Issuance and expiry heights under an explicit local chain view.

Verification combines cryptographic checks, exact context matching, height bounds, and durable replay state. The caller supplies the independently expected context and current height; the pure certificate verifier does not itself contact a node to establish them. It returns `AUTHENTICATED_ADVISORY` without consuming state. `ReplayLedger.accept` uses a SQLite transaction to consume an accepted body and returns `ACCEPTED_ADVISORY`. Signatures provide integrity and signer authentication. They do not prove that a model statement is true. A three-of-four certificate is an advisory attestation, not three-of-four control over the blockchain.

Malformed evidence is rejected. Wrong context, untrusted registry/epoch, wrong bound record, and an inapplicable height produce `WRONG_CONTEXT`, `UNTRUSTED_REGISTRY`, `WRONG_RECORD`, and `OUTSIDE_INTERVAL`. Insufficient quorum, unknown/repeated signers, and a failed required signature produce `INSUFFICIENT_QUORUM`, `INVALID_SIGNERS`, and `AUTHENTICATION_FAILED`.

Replay state is scoped to a trusted registry epoch, with sequence high-water marks per reviewer and purpose. An already consumed review body yields `REPLAY`; older sequences yield `STALE_SEQUENCE`. Authenticated conflicting bodies signed at the same reviewer/purpose/sequence yield `CONFLICTING` and quarantine the registry epoch. Subsequent acceptance in that scope yields `CONFLICTED_SCOPE`, requiring explicit operator review and a new trusted epoch. Missing evidence grants no acceptance or authority. Native consensus remains unchanged by every advisory outcome.

Durable replay tracking only holds while its trusted local state and registry assumptions hold. A plain local file or database does not itself establish rollback resistance against a restored disk snapshot or a compromised administrator. Any stronger claim needs an independently anchored monotonic state or an explicitly managed recovery procedure.

#### Actual certificate anchor on the split

The integrated native workflow used its actual activation manifest as the advisory context, generated the public synthetic-evidence/hybrid-certificate bundle, and computed SHA-256 over the **exact `certificate.json` file bytes, including the final newline**. This is a file commitment; it is distinct from the certificate module's domain-separated canonical body and record digests. Reformatting the certificate file changes this particular on-chain commitment.

The transaction carries a zero-value OP_RETURN with the 36-byte payload `b"NZAR" || certificate_file_sha256`. Its script is `6a24` followed by that payload. The spending transaction itself carries the mandatory fork envelope and uses the fork signature digest. The complete certificate stays off-chain.

In the recorded integrated run:

```text
Activation height: 104
Parent checkpoint at 103:
5669d46ab2e47b32047ce7f647d63be6b94d18ee00c8ebabf4b765c557486f43

Derived chain identity:
54112534cad82a8b2b60a9372fffb639b8c2a3de2608af5815fbe7f068652f67

Exact certificate-file SHA-256:
bf0fa270450089a635707d207802e76463ae692eb259838ba5caec95ca8d77ba

Anchor transaction:
3f830595d5d1f59dac15f3e60cd2d27f19ae27a97d7fa8d7043bcf899a507922

Containing block at 104:
1d8b6114900b4388a812005a18c5c7210b74b6706c17f4010eca491ad14b3abf
```

The native workflow checked exactly one matching zero-value output, current active-chain membership, and Core's transaction Merkle proof. The proof verified again after the exercised reorganization/restoration and `-reindex-chainstate` restart. The retained receipt is [examples/naza-split/native-anchor-receipt.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/naza-split/native-anchor-receipt.json). It belongs to this particular private test chain; a fresh run generates its own blocks, manifest, certificate and receipt.

The crypto sub-demo correctly reports that it does not establish anchor existence by itself. The surrounding native workflow supplies that separate chain observation. Neither layer verifies the physical truth of the synthetic payload or authenticates an original NAZA model producer.

### 8. Recovery policy

This increment adds no global recovery, freeze, clawback, or balance reassignment authority. Proposed recovery features are **future opt-in wallet policies**: owners precommit recovery keys, thresholds and timelocks in their spending conditions and can inspect those choices before funding.

NAZA may inform a local operator's decision to pause a signing workflow. An engineer certificate may document review. Neither substitutes for the owner-authorized script or creates a recovery path for existing coins.

### 9. Acceptance matrix

The following are protocol behavior examples. Actual executed coverage is identified in the validation section and reports; the matrix is not a claim that every possible script, parser, or network case has been exhaustively tested.

| Candidate or event | Expected outcome |
| --- | --- |
| Valid historical transaction in a block below `H` | Accept under original rules |
| Domain-bearing transaction below `H` | Reject |
| Bitcoin-format transaction at or above `H` | Reject: missing split domain |
| Correct domain, signature and ordinary transaction conditions | Accept |
| Another chain identity | Reject |
| All-zero domain encoded with flag `0x02` | Reject serialization |
| Unknown optional-data flag | Reject serialization |
| Unchanged fork transaction presented to the baseline parser | Reject serialization |
| Bitcoin owner signature wrapped in a fork envelope | Reject on a path requiring that checked signature |
| Fork owner signature reused after stripping its envelope | Reject on a path requiring that checked signature |
| Legacy out-of-range `SIGHASH_SINGLE` | Preserve its upstream inner digest, then apply the fork wrapper |
| Coinbase without the required post-activation domain | Reject block |
| Correct envelope but wrong `H - 1` ancestor | Reject block |
| Historical reindex below `H` | Preserve historical validity and hashes |
| Reindex at or after `H` | Reapply checkpoint/domain rules through `ConnectBlock` |
| Mempool evaluated at tip `H - 1` | Apply height-`H` rules |
| Disconnect through the activation boundary | Revalidate mempool against the new next height |
| Domain-bearing PSBT conversion | Explicit unsupported-operation failure |
| Inherited path without a required checked signature | Evaluate its actual script; no signature-based replay protection claim |
| Missing or conflicting NAZA evidence | Deterministic advisory status; no consensus or balance mutation |
| Evidence quorum asks to activate, freeze, or spend | No such authority exists in this protocol |

### 10. Executed validation and reproduction

| Layer | Observed result | Evidence |
| --- | --- | --- |
| Source and patches | Exact 27-path split lock verified; ordered baseline/delta patches verified; original baseline preserved | `split.lock.json`, native build validation |
| Native build | Completed, exit code zero | `docs/native-split/build-validation.json` and `build.log` |
| Selected CTest suites | Nine passed, zero failures/skips; includes seven new split cases | `docs/native-split/unit-results.xml` |
| Native-only scenario | Eighteen recorded checks passed | `docs/native-split/functional-report.json` |
| Native plus NAZA scenario | Twenty recorded checks passed, ending at height 105; all owned nodes stopped | `docs/native-split/integrated-report.json` |
| Standard-library Python suite | 113 passed | `docs/split-python-tests.log` |
| Real hybrid cryptographic/state tests | 24 passed | `docs/split-crypto-tests.log` |

The native scenario imports common historical regtest blocks, checks an inherited output's amount and script, activates at height 104, rejects old-domain and wrong-ancestor candidates, verifies both original-parser rejection and signature stripping/injection rejection, and confirms actual legacy, SegWit v0 and Taproot key-path spends. It also exercises mempool transitions, reorganization through activation, reindex, configuration marker failures, and explicit unsupported-operation refusals.

The nine native suites are `mempool_tests`, `miner_tests`, `psbt_tests`, `script_tests`, `serialize_tests`, `sighash_tests`, `labsplit_tests`, `transaction_tests`, and `txvalidationcache_tests`. The seven new split cases include serialization/identity, invalid envelopes, ECDSA modes/cache/SINGLE-one, Schnorr key/script digest modes, activation/anchor rules, domain PSBT refusal, and historical empty-input PSBT compatibility. Digest tests are distinguished from actual native wallet transfers; the functional scenario did not demonstrate every possible Tapscript spending program.

The private source workflow is reproducible through `splitctl.py`: `prepare`, `verify`, `build`, and `test`. Fresh preparation uses a verified local baseline and never resets or cleans it. The actual final checkout passed `python3 splitctl.py verify`. After building both the original baseline and split executables, the integrated command is:

```bash
python3 splitctl.py test --report .state/new-split-report.json --naza-python .work/security-env/bin/python
```

Choose a new report path. The interpreter must already contain the pinned advisory-signature dependencies. Omitting `--naza-python` runs the native-only scenario. The test wrapper requires a successful report and confirmed owned-node cleanup.

### 11. Release boundary

The recorded build and tests establish a working private prototype for the exercised scenarios. Public operation additionally requires complete historical replay validation, wallet and PSBT specifications, adversarial network and broader reorganization testing, independent consensus review, reproducible builds, signing-key trust, and chosen public activation parameters. The full upstream test suite and a public-chain launch were not performed.

Inheriting Bitcoin difficulty rules without enough participating hash power may affect liveness. Any changed difficulty schedule is a distinct consensus decision and is not hidden in this activation/replay specification. No network-performance, nonlocal-physics, or post-quantum monetary-security claim follows from a successful private laboratory run.


## D. Native split review

This engineering review identifies subtle consensus paths, serialization and replay issues. It records the conditions under which the private experiment was reviewed.

**Primary source:** [docs/SPLIT_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_REVIEW.md). Source SHA-256: `dfa15ee892dd07b6f552196626f07fddaf386e93e687ad2bd73ba02525cfb205`.

### Review status

The history-preserving split is implemented and exercised on private regtest nodes built from pinned Bitcoin Core revision `f0de87f040621468b956f01f526a43a010310501`. The native build completed successfully; nine selected CTest suites passed, including seven new split cases. The native-only functional scenario passed 18 recorded checks, and the integrated NAZA scenario passed 20. The project passed 113 standard-library Python checks and 24 separate tests using real hybrid cryptography. These are recorded outcomes for this increment, not projections from the earlier prototype. See the [build validation](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/build-validation.json), [native-only report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/functional-report.json), [integrated report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/integrated-report.json), [CTest results](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/unit-results.xml), [Python log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-python-tests.log), and [cryptographic log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-crypto-tests.log).

The selected protocol is documented in [SPLIT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_PROTOCOL.md). The review supports a bounded private-laboratory claim: mandatory transaction encoding separates raw replay, while chain-bound digests separate reuse of required owner signatures. It does not add authorization to inherited unsigned spending paths. This review and the selected tests are not an independent consensus audit, a full upstream test run, or validation of Bitcoin mainnet history.

### Findings and integration treatment

#### A. Historical and activation contexts are explicit

The native pilot uses fixed activation height `H`, exact parent checkpoint `F`, and nonzero domain `C`. Configuration is regtest-only and all-or-none. Both the manifest and native configuration accept `1 <= H <= 2147483646` (`INT_MAX - 1`). A persistent datadir marker refuses a changed activation tuple. The candidate block's height and ancestry decide the epoch; wall clock, model score, and evidence-service availability do not participate.

For `h < H`, the rule preserves upstream encoding and transaction behavior and forbids a split domain. At `h >= H`, it requires the checkpoint ancestry and exact domain on every transaction, including coinbase. The mempool evaluates the next candidate height rather than treating the current tip height as the transaction's execution height.

**Observed coverage and limits:** the new `activation_and_anchor` unit case passed. The native scenario exercised a shared historical prefix and inherited UTXO, rejected a premature tagged transaction, activated at height 104, rejected old-format transactions after activation, rejected an alternate ancestor and wrong configured anchor, and rejected partial or changed startup configuration. Manifest tests cover both accepted height endpoints and rejection above the bound. The regtest-only restriction was confirmed in source; no public network was contacted to test it.

#### B. Block connection and reindex use the rule

Pinned `src/validation.cpp` notes that `ConnectBlock` does not call every early contextual check, including on the `-reindex-chainstate` path. The patch therefore uses a shared checkpoint/domain helper in `ConnectBlock` as well as early contextual checks and mempool admission. The rule is not conditional on a live NAZA result or on whether ordinary script verification is optimized away.

**Observed coverage and limits:** source inspection confirmed placement before acceptance of the affected chain state. The native scenario accepted the valid split, restarted with `-reindex-chainstate`, and retained its valid tip and anchored transaction proof. This positive reindex result does not establish exhaustive rejection coverage for every possible malformed on-disk history or database failure.

#### C. The domain is committed by base identity

The pinned original parser rejects optional-data flags other than its supported witness bit. The fork adds flag `0x02` and a 32-byte domain, retains that domain in `TX_NO_WITNESS`, and therefore includes it in the txid. The zero value represents absence internally; explicitly encoding flag `0x02` with an all-zero domain is rejected.

Source review confirmed propagation through mutable and immutable transaction construction, equality, hashing, size calculation, wallet handling, and block assembly. The witness-hash path remains consistent when the extension is present without a script witness. Domain data is not discarded as ordinary witness-only metadata.

**Observed coverage and limits:** `base_serialization_and_identity` and `reject_null_and_unknown_envelopes` passed. Tests cover nonuniform domain bytes, identity changes, retained domain during no-witness serialization, and invalid envelope flags. The functional scenario passed the unchanged fork transaction to the actual original baseline daemon and observed parser rejection. The fixed independent byte-order/signature vector in the protocol document also passed in native code.

#### D. Every signature return path binds the domain

Pinned ECDSA `SignatureHash` has an early legacy `SIGHASH_SINGLE` return, a cached-midstate return, and a normal return. Taproot/Tapscript use a separate Schnorr calculation. The patch wraps all of these with:

```text
TaggedHash("BitcoinInnovationLab/HistorySplit/Sig/v1",
           chain_id_wire || uint8(SigVersion) || upstream_digest_wire)
```

The legacy SINGLE-one result is retained inside this wrapper. The patch does not repair its other historical semantics or introduce a special rejection rule. Transactions without a domain retain their upstream digest. Signing and verification share the selected construction.

**Observed coverage and limits:** `ecdsa_modes_cache_and_single_one` and `schnorr_key_and_script_modes` passed, including the supported sighash modes and cached/uncached ECDSA paths. The functional scenario rejected a Bitcoin signature after domain injection and a fork signature after envelope stripping. It confirmed an inherited legacy output spend and native raw-wallet SegWit v0 and Taproot key-path spends. Schnorr script-path coverage here is digest-level; the scenario did not execute every possible Tapscript program, annex, code-separator combination, or wallet path.

#### E. Cache inputs and independent context checks remain aligned

Pinned `CheckInputScripts` keys its full-script cache by wtxid and script flags, assuming relevant transaction context is committed by those values. The signature cache includes the final digest, public key, and signature. The patch commits its domain in transaction identity and enforces activation context independently rather than hiding chain state only inside a signature-cache decision.

**Observed coverage and limits:** source review confirmed the domain commitment and independent contextual checks. The selected `txvalidationcache_tests`, `sighash_tests`, and new cached-digest checks passed. Native activation and reorganization scenarios exercised incompatible transaction removal/revalidation. This is targeted coverage rather than an exhaustive audit of every cache lifetime or concurrent validation path.

#### F. Wallet, mempool and mining transitions agree in the pilot

The raw constructor, funder, signer, internal regtest block assembler, and validator use the applicable domain. Boundary crossings and disconnects remove or revalidate incompatible mempool entries. Internal regtest generation is supported; `getblocktemplate` is explicitly refused when the split is configured, and IPC is disabled in this build.

Domain-bearing PSBT conversion is explicitly rejected. The PSBT unsigned-transaction decoder first attempts complete domain-aware parsing, refuses a recognized domain, and retains a legacy-only fallback for historical zero-input construction objects. This prevents a supported construction object from being confused with the new envelope while avoiding accidental claims of external-signer support.

The wallet weight correction is present in `src/wallet/spend.cpp`: domain transactions add 34 base bytes (32 domain bytes plus marker/flags), or 136 weight units. Ordinary witness-marker overhead is added only when there is no split domain, avoiding a second charge for the same marker/flags. Coin selection likewise adds 34 bytes to its transaction size estimate.

**Observed coverage and limits:** actual raw funding/signing succeeded for SegWit v0 and Taproot key-path wallets. The native scenario exercised tagged coinbase/inherited spends, mempool clearing at activation, reorganization through the boundary, reindex, external-template refusal, and domain PSBT refusal. New unit cases `reject_domain_psbt_conversion` and `legacy_empty_input_psbt_roundtrip` passed. Fee accounting was confirmed in source and exercised by the funding workflow; no separate exact-feerate benchmark or hardware-wallet integration was performed.

#### G. Unsigned spending paths limit the replay guarantee

An inherited script can succeed without a checked owner signature. This includes ordinary unsigned branches and specified witness/Tapscript upgrade paths. An encoding rule prevents identical-byte replay but cannot prevent an independently constructed spend allowed by the original conditions.

The protocol consequently distinguishes byte replay, reuse of a checked owner signature, and independently permitted unsigned spends. It neither freezes these inherited outputs nor assigns engineer recovery keys. Future recovery remains an owner-selected policy requiring precommitted keys and timelocks; it is not implemented by this increment.

#### H. NAZA provenance remains separate from consensus authority

The inspected NAZA source is pinned to `65914e1a5f950f8a6b43811bfd54c792ce8c4cd1`. Its [main.py](https://github.com/ornab74/naza/blob/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1/main.py) exports `input`, `prompt`, `result`, and an unzoned timestamp. This export does not authenticate the producer, inference revision, model, backend, or seed. The pin establishes which source was inspected, not which source generated an arbitrary imported export.

The implemented clean adapter preserves the exact input-byte digest, distinguishes `IMPORTED` from `SIMULATED`, and retains unavailable identities as `UNKNOWN`. No original NAZA model was executed, and no original GPL implementation source was copied into this project. Native consensus does not call the adapter or consume a model score.

**Observed coverage and limits:** all 15 adapter tests passed within the aggregate 113-check Python suite. They include changed-byte commitments, strict export/context handling, separate expected-digest comparison, and provenance constraints. The integrated workflow used a `SIMULATED` payload. Neither parsing nor subsequent engineer signatures verify the physical truth of that payload.

#### I. Hybrid certificates have precise authority and replay-state boundaries

The implemented optional certificate profile requires three distinct reviewers from four configured key pairs. Each counted reviewer supplies both a valid Ed25519 signature and a valid ML-DSA-65 signature, using the pinned `cryptography==51.0.1` provider. The statement binds the chain/manifest/checkpoint/subject, purpose, trusted registry and epoch, sequence, height interval, and declared provenance. Duplicate signer identities are rejected. Provider failure does not silently select a weaker signature policy.

Pure verification returns `AUTHENTICATED_ADVISORY` without consuming replay state. `ReplayLedger.accept` uses a SQLite transaction and returns `ACCEPTED_ADVISORY` only after its state update. Body reuse produces `REPLAY`; high-water marks are maintained per reviewer and purpose. Authenticated same-sequence conflict produces `CONFLICTING`, persists quarantine of the registry epoch, and causes subsequent submissions to receive `CONFLICTED_SCOPE`. Operator selection of a new trusted epoch is explicit.

**Observed coverage and limits:** all 24 real cryptographic/state tests passed, including signature tampering, threshold/signers/context/interval checks, repeat and conflict behavior, restart persistence, required-provider failure, and a two-connection concurrency check in which exactly one acceptance succeeds. The integrated demonstration also observed the expected tamper, expiry, wrong-chain, replay, and quarantine statuses. The local database is not independently resistant to administrator compromise or disk-snapshot rollback. The demonstration generated its four key pairs in one process; it does not establish four independent human reviewers. Private reviewer keys were not retained in the public bundle.

#### J. The integrated certificate has an actual native-chain commitment

The integrated workflow derived its chain identity from the actual activation manifest, created its synthetic evidence and real hybrid certificate, and hashed the exact `certificate.json` bytes **including the final newline**. It placed `b"NZAR" || SHA256(certificate_file_bytes)` in a 36-byte, zero-value OP_RETURN payload in the signed inherited-output spend. This file hash is distinct from the certificate module's canonical record/body digests.

The recorded certificate-file hash is `bf0fa270450089a635707d207802e76463ae692eb259838ba5caec95ca8d77ba`. The containing transaction is `3f830595d5d1f59dac15f3e60cd2d27f19ae27a97d7fa8d7043bcf899a507922`, in private block 104. The workflow checked exactly one matching zero-value output, active-chain membership, and the native transaction Merkle proof. It verified the proof again after the exercised reorganization/restoration and reindex restart. Details and the chain-specific receipt are in [the protocol document](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_PROTOCOL.md) and [native-anchor-receipt.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/naza-split/native-anchor-receipt.json).

This establishes inclusion of particular bytes in the exercised private chain. The crypto sub-demo itself does not establish anchor existence; the surrounding node workflow supplies that observation separately. Neither a Merkle proof nor a valid signature confers spending authority or proves a nonlocal physical claim.

### Resolved integration findings

The initial read-only review identified three concrete integration issues that are resolved in the final source and evidence:

1. **Historical PSBT construction compatibility:** the bounded complete-parse/legacy-fallback behavior is present, and the new historical empty-input round-trip test passed alongside explicit domain PSBT refusal.
2. **Wallet size accounting:** the 32-byte domain plus mandatory marker/flags now count as 34 base bytes, without duplicated witness overhead. Coin selection includes the same extension, and actual raw wallet funding/signing passed.
3. **Activation-height bound:** the manifest and native parser now share `1..INT_MAX-1`; focused manifest boundary tests passed.

The independent fixed digest vector also passed in native code, supplying a check against accidentally reversing the displayed chain identity or expected digest bytes.

### Evidence ledger for this increment

| Item | Observed status and evidence |
| --- | --- |
| Pinned baseline/parser/cache review and authoritative BIP semantics | Source and primary-document inspection completed |
| Exact wire, signature tag, manifest and activation configuration | Implemented; protocol and patch agree |
| Source/patch identity | 27-path `split.lock.json` verified; ordered baseline and delta patches verified against upstream in an isolated temporary index |
| Original baseline | Preserved; existing baseline controller still reports the expected patched state |
| Native compilation | Successful, exit code zero; [build-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/build-validation.json) |
| Selected native CTest suites | Nine passed, zero failed/skipped; seven new split cases included; [unit-results.xml](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/unit-results.xml) |
| Native-only functional scenario | 18 recorded checks passed; [functional-report.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/functional-report.json) |
| Native plus NAZA functional scenario | 20 recorded checks passed; actual shared-prefix activation, inherited spends, replay rejection, certificate commitment and proof; [integrated-report.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/integrated-report.json) |
| Owned native processes | All stopped after both recorded scenarios |
| Aggregate Python suite | 113 passed, including 15 adapter, 14 manifest and 19 split-controller tests; [split-python-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-python-tests.log) |
| Hybrid cryptographic/state suite | 24 passed with real signatures; [split-crypto-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-crypto-tests.log) |
| Full upstream suite and Bitcoin mainnet historical validation | Not performed |
| Public launch parameters, signed public release, or deployment | Not selected/performed |

The nine selected CTest suites are `mempool_tests`, `miner_tests`, `psbt_tests`, `script_tests`, `serialize_tests`, `sighash_tests`, `labsplit_tests`, `transaction_tests`, and `txvalidationcache_tests`. The 18 native-only and 20 integrated counts are recorded checks within two substantially overlapping functional scenarios, not 38 independent test cases. The integrated count includes its aggregate completion check. Neither those counts nor the Python totals imply exhaustive validation of the consensus change.

The build log preserves earlier unsuccessful compile attempts as well as the final successful build. The source issues were corrected before the reported native test results. Final build status is recorded explicitly in the validation JSON; a historical error line in the aggregate log is not the final build outcome.

### Primary references

- Pinned Bitcoin Core source at `f0de87f040621468b956f01f526a43a010310501`: `src/primitives/transaction.h`, `src/primitives/transaction.cpp`, `src/script/interpreter.cpp`, `src/script/sigcache.cpp`, `src/validation.cpp`, `src/psbt.h`, and `src/wallet/spend.cpp`.
- [BIP144 — Segregated Witness peer services](https://github.com/bitcoin/bips/blob/master/bip-0144.mediawiki).
- [BIP143 — SegWit v0 signature verification](https://github.com/bitcoin/bips/blob/master/bip-0143.mediawiki).
- [BIP341 — Taproot spending rules](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki).
- [BIP342 — Tapscript](https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki).
- [Pinned NAZA implementation](https://github.com/ornab74/naza/blob/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1/main.py).


## E. Private PSBT protocol

This record defines the separate private container identity, activation context, reconstruction, and wallet handling. Read it with BIPs 174 and 370, not as an ordinary PSBT extension.

**Primary source:** [docs/PSBT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_PROTOCOL.md). Source SHA-256: `a41dc8a8cc44b13ede53b153a72730f797d947a28d51f15c5b2980ec6b6f9341`.

### Status and purpose

This document specifies the implemented wallet-workflow increment for the private history split. Its integrated private-wallet scenario, inherited activation/replay regression, ordinary upstream PSBT compatibility test, ten selected native unit suites and consolidated Python suites passed. Phase-2 execution reports remain historical evidence; current observations and coverage limits are recorded in [PSBT_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_REVIEW.md) and [VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/VALIDATION.md).

The profile carries the existing fork transaction domain through creation, updating, signing, combination, finalization and extraction. It adds no new spending authority and does not change the phase-2 block/transaction consensus rules. NAZA records remain advisory. The workflow is restricted to the configured private regtest split.

The format is a **private PSBT-derived dialect**, named Lab PSBT here. It deliberately uses different magic bytes from Bitcoin PSBT. Standard hardware wallets and third-party PSBT applications are not claimed to support it. Normal historical Bitcoin PSBT v0/v2 continues to use its existing format.

### Why an optional metadata field is insufficient

[BIP174](https://github.com/bitcoin/bips/blob/master/bip-0174.mediawiki) defines PSBT's maps and roles, requires old non-witness encoding for its v0 unsigned transaction, and requires unknown fields to pass through. [BIP370](https://github.com/bitcoin/bips/blob/master/bip-0370.mediawiki) defines v2 transaction reconstruction from separate fields. Neither mechanism assigns a mandatory fork domain to an unaware signer. [BIP371](https://github.com/bitcoin/bips/blob/master/bip-0371.mediawiki) supplies the Taproot field definitions reused by this profile.

For this project, the phase-2 domain affects base transaction identity and the signing digest. Treating that domain as optional information would allow an unaware implementation to reconstruct the wrong transaction. Distinct magic makes the different interpretation explicit and allows ordinary tools to refuse the file before signing.

### 1. Wire identity

The five magic bytes are:

```text
Lab PSBT:       6c 70 73 62 ff       ASCII "lpsb" followed by ff
Bitcoin PSBT:   70 73 62 74 ff       ASCII "psbt" followed by ff
```

Lab PSBT otherwise uses length-prefixed global, input and output maps derived from the upstream implementation. Binary files should use a distinct `.lpsbt` extension. RPC values may still be returned under a `psbt` key, but their decoded magic distinguishes the dialect. Base64 is a transport representation, not an authentication mechanism.

A standard-magic object must not contain this profile's recognized context field or a domain-bearing v0 unsigned transaction. A private-magic object must contain the exact required context, and its unsigned transaction must resolve to that nonzero domain. Replacing magic alone never converts either format into the other.

### 2. Mandatory global context

The context uses global proprietary type `0xFC`, with exactly:

| Key component | Encoding |
| --- | --- |
| Proprietary type | CompactSize `0xFC` |
| Identifier length | CompactSize `20`, encoded `0x14` |
| Identifier | The 20 ASCII bytes `BitcoinInnovationLab` |
| Subtype | CompactSize `1` |
| Additional key data | Empty |

The complete key, excluding its outer CompactSize length, is 23 bytes:

```text
fc14426974636f696e496e6e6f766174696f6e4c616201
```

The value is exactly 69 bytes:

| Offset | Length | Meaning |
| --- | --- | --- |
| 0 | 1 | Context format version, exactly `1` |
| 1 | 4 | Activation height H, unsigned little-endian |
| 5 | 32 | Checkpoint F at height H−1, Core uint256 wire order |
| 37 | 32 | Chain identity C, Core uint256 wire order |

H must be in `1..2147483646`; F and C must be nonzero. The 32 wire bytes are the reverse of the usual displayed hexadecimal bytes. Implementations must use a nonuniform-byte test vector so that a mistaken reversal cannot pass unnoticed.

Malformed lengths, a different context version, duplicate keys, extra key data for the recognized subtype, and unsupported values are rejected. A global proprietary field using this exact identifier with another subtype is also rejected. This namespace is private; its use is not a registered Bitcoin protocol assignment. Context fields are recognized protocol data, so conflict handling must never arbitrarily choose one value during a merge.

Other unknown fields retain the inherited pass-through semantics unless separately rejected by the profile's validation. A NAZA-related unknown field cannot create a valid context or authorize signing.

### 3. Context is a claim until matched to a trust source

The file identifies H, F and C. It does not prove that the checkpoint exists, that ancestry was validated, or that C was derived from the advertised full manifest. The private context does not contain the full manifest or an independent producer signature.

An offline inspector should compare the tuple to an independently selected manifest and derive C using `split_manifest.py`. A node-backed wallet compares the tuple to the operator's configured `-labsplitheight`, `-labsplitanchor` and `-labsplitchainid` values. Those configuration values are the native node's trust input; the node does not learn a new trusted chain from a received Lab PSBT.

The manifest convention binds the public meaning of C to the launch description, but a caller supplying arbitrary native configuration can reuse a chain ID incorrectly. The profile therefore compares all three tuple values instead of treating equal C alone as proof of equal launch context.

### 4. Unsigned transaction reconstruction

The native `PartiallySignedTransaction` object reconstructs transactions from its stored input/output data, including for v0. It must therefore retain the split context as first-class state. Storing a raw v0 transaction only during deserialization is insufficient.

For private v0:

- The global unsigned transaction uses the phase-2 base encoding and retains C.
- All input scriptSigs and witnesses are empty.
- The unsigned transaction's C must equal the required context's C.
- Malformed private encoding is not retried as historical encoding.

The selected profile also supports private v2:

- The version-2 global and per-input/per-output requirements remain enforced.
- The required split context supplies C when constructing the unsigned transaction.
- C participates in the reconstructed transaction identity used by combination.
- Creation or raw-transaction conversion into either supported version retains the complete context and domain.

Private v2 must never emit a standard-magic or domain-less substitute. Historical standard v0/v2 reconstruction and empty-input construction objects must remain compatible with their prior behavior. The supported-version selection is a protocol requirement; execution status is recorded separately in the review.

Copying, funding, signature precomputation, unique-ID generation, finalization and final extraction all use the same reconstructed C. The final network transaction uses the existing phase-2 encoding and signature digest; Lab PSBT adds no extra on-chain context field.

### 5. Native wallet policy and chain state

Pure parsing and decoding establish structure and displayed contents. They do not establish spending validity or current-chain eligibility. A workflow that holds signing keys must additionally check its trusted context before creating signatures.

For the selected native policy, private funding/signing/finalization requires:

1. A configured private regtest split.
2. Exact equality between the file's H/F/C and that configured tuple.
3. A next candidate block height at or after H.
4. Established active ancestry containing F at H−1.
5. The applicable inherited PSBT checks and output authorization conditions.

A node before the required ancestry is available cannot infer it from the file. Reorganization below the activation boundary or onto different checkpoint ancestry removes current eligibility until the required context is restored. The check is against the chain state observed at the operation's guard; it is not an atomic guarantee that the tip will remain unchanged through later funding, signing or broadcast. This wallet policy does not make a signature expire cryptographically; consensus admission and current-chain checks still govern broadcast.

Ordinary historical PSBTs remain decodable after activation. A split-configured signing workflow must not automatically sign a domain-less transaction for a post-activation next block. Automatic funding/creation must choose an explicit profile consistent with the intended current chain; a domain must not be silently added to an already signed transaction.

Read-only updater, analyzer or decoder results must be described separately from native signing authorization. The exact RPC coverage and any refused operations are recorded in the implementation review.

The implemented RPC division is:

| Operation | Context policy |
| --- | --- |
| `createpsbt`, `walletcreatefundedpsbt` | Select the private domain/context only when the configured next block is eligible; retain ordinary behavior before activation |
| `converttopsbt` | Raw transaction domain must match the currently eligible configured tuple; requested v0/v2 retains that context. Ordinary raw conversion after activation is refused |
| `walletprocesspsbt`, `descriptorprocesspsbt` | Check the configured tuple and current eligibility before processing, including requests with signing disabled |
| `utxoupdatepsbt` | Uses the same node-context guard as descriptor processing, even though the operation does not sign |
| `finalizepsbt` | Check the applicable native context before finalization/extraction |
| `decodepsbt`, `analyzepsbt` | Structural/read-only interpretation; do not claim current-chain authorization |
| `combinepsbt`, `joinpsbts` | Structural operation; exact context equality required before mutation, with no new authority learned from a file |
| `send`, `sendall`, `sendtoaddress`, `sendmany` | Explicitly refused when the private split is active; construct, fund and process a private PSBT instead |
| `bumpfee`, `psbtbumpfee` | Explicitly refused when the private split is active; automatic replacement construction is outside this increment |

There is no standalone `convertpsbtversion` RPC in the pinned implementation. Version selection for the supported creation/conversion operations is distinct from converting an already signed object to another protocol. Automatic-send refusals occur before funding or coin locking; a second guard remains at transaction completion. Private `walletprocesspsbt` signing through an external-signer wallet is explicitly refused. No hardware-wallet, GUI or generic wallet-interface compatibility is claimed. The phase-2 manual raw-transaction signing workflow remains separate; these new PSBT guards do not extend its policy surface.

### 6. Input evidence and fee interpretation

Legacy inputs require the full non-witness previous transaction for signing, with transaction ID and output-index checks. An inherited previous transaction can be domain-less. A supplied domain-bearing previous transaction must retain its domain when its txid is computed and must match C for this chain context. A standard-magic PSBT cannot carry such a domain-bearing previous transaction.

Witness outputs carry their value and script. If full previous-transaction and witness-output forms are both supplied, the referenced output must agree. Redeem-script and witness-script commitments must be checked. Taproot fields retain the appropriate upstream key, leaf and control-block constraints.

Partial signatures are checked against the transaction reconstructed with C. A valid signature over a different domain or altered output is not a valid Lab PSBT signature for the received transaction. An object with no available authentic UTXO data cannot establish a reliable fee or authorize a legacy signature. Offline data does not by itself prove that the coin is currently unspent; the validated node supplies that separate fact at admission.

The on-chain size and fee accounting remain the phase-2 accounting. Lab PSBT's own maps and 69-byte context are off-chain data, while the mandatory transaction domain remains part of base transaction weight.

### 7. Combination, joining and conversion

Combination merges information for the same transaction. It requires matching dialect, version where required by the upstream operation, reconstructed unsigned identity, and full split context. A difference in H or F must fail even if a caller improperly reused C and the unsigned transaction bytes happen to match. Perform these checks before changing either object.

The inherited v2 combine identity zeroes input sequences. It is therefore not a substitute for equality of the complete unsigned intent. Review the merged result's actual sequences and reconstructed bytes; an advisory bound to the earlier intent remains applicable only if the independently recomputed intent digest is unchanged.

Joining constructs a different transaction from multiple transactions. The selected implementation accepts only unsigned private v0 objects with exactly shared context. It refuses any input containing legacy partial signatures, final scriptSig or witness, Taproot key/script signatures, or MuSig2 public nonces/partial signatures. Version-2 joining remains refused by the inherited RPC. No join may take the first context and discard a conflicting second one. Recipient and input selection for the resulting new transaction require fresh review.

The supported raw-transaction conversion preserves the entire context and domain in either requested version. It follows the inherited conversion rules for signed input data; it is not a signed-PSBT version converter. Conversion to ordinary Bitcoin PSBT is not a display operation: it would change the signing/transaction meaning and must not occur implicitly.

Signing or finalizing a previously completed input is still subject to the profile's context checks. Existing final script fields are not a bypass around the intended wallet chain policy. For private objects, `FinalizePSBT` additionally verifies every resulting input against its supplied previous output after assembly; merely supplying a nonempty final field does not establish completeness. This script/signature verification does not establish that the previous output is currently unspent, that all transaction/block consensus conditions hold, or that the mempool will accept the result.

### 8. NAZA integration and authority

NAZA can review the exact funded transaction intent or the public Lab PSBT bytes under the existing certificate schema. Such a review must identify which bytes/digest it covers. Adding inputs, changing outputs, funding change, converting representations, or adding signatures can alter a file hash; evidence about a previous representation must not be relabeled as evidence about the new one.

The reviewer registry and hybrid certificates remain separate from transaction owner keys. A certificate, prediction, score or missing report cannot substitute for a required owner signature. The existing `NZAR` commitment remains an ordinary zero-value transaction output when used. Inclusion of its digest does not make its assessment a consensus rule.

### 9. Independent intent inspection

`psbt_review.py` is a separate, read-only parser for private v0/v2 intent. It requires an independently expected manifest digest, verifies that manifest's canonical chain-ID derivation, and compares the file's context to it. It reconstructs the unsigned base bytes, preserving real input sequences and C. Its `unsigned_intent_digest` binds those bytes and the canonical manifest hash. Its separate `subject_digest` binds the exact container bytes and manifest hash, so adding signatures changes the container subject even when the unsigned intent stays fixed. The PSBT v2 unique ID, which deliberately zeroes sequences, is reported separately and is not used as the unsigned intent identity.

The inspection profile limits an entire object to 8 MiB, each value to 4 MiB, interpreted scripts and keys to 10,000 bytes, inputs/outputs to 4,096 each, entries to 4,096 per map and 20,000 overall, and witness stacks to 10,000 items. It requires canonical CompactSize and base64 encodings. These are inspection limits, not new consensus rules or a claim that the native parser has identical resource limits. It also rejects the reserved laboratory namespace in input/output maps, where it cannot serve as a global context.

A full previous transaction establishes the amount/script's binding to the referenced txid, conditional on the transaction actually being valid and available in the intended chain. A witness-UTXO value alone is labeled unverified. The inspector computes a conditional fee only when every input has a matching full previous transaction. It does not infer a trustworthy fee from partial or witness-only data.

Success means the implemented, bounded structure and context checks passed. It does not mean that every PSBT field is semantically valid. Uninterpreted signing metadata is identified by type, size and hashes; signatures, public-key curve membership, scripts, ancestry, unspent status, consensus admission, recipient identity and ownership remain unverified. The tool has no signing, finalization, broadcast or consensus authority.

### 10. Required verification boundary

Before claiming a working workflow, exercise creation/funding, parsing, updating, signing, combination where supported, finalization, extraction, and actual native mempool/block acceptance. Include an inherited legacy output, SegWit v0 and Taproot key path, with scope stated separately for script-path support.

Negative cases must cover wrong magic/profile, missing or mismatched context, wrong expected chain, premature activation, conflicting tuple, malformed lengths, incorrect prior-transaction identity, inconsistent UTXO forms, and attempted standard-format conversion. Normal historical v0/v2 behavior must remain exercised. The review tracks observed tests without counting a written specification as execution.

The next public compatibility milestone still requires an independently reviewed format and signing-device implementation. This private profile creates an explicit, testable wallet boundary for the existing regtest fork.


## F. Fork-aware signing review

The focused source review identifies where ordinary wallet assumptions would lose the private context and how the implementation refuses incompatible paths.

**Primary source:** [docs/PSBT_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_REVIEW.md). Source SHA-256: `10e9bd23f2ddb4e7730cdd1c32430e2aa63f7df05b7d8324a412d709192fb32a`.

### Current status

The protocol contract in [PSBT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_PROTOCOL.md) was selected after inspecting the phase-2 native patch, the pinned upstream PSBT reconstruction/serialization code, and BIP174/370/371. The native source and independent intent parser received a focused read-only review. The integrated private-wallet scenario passed all 24 recorded checks, with owned-node cleanup confirmed. The inherited activation/replay scenario passed 20 checks, the ordinary upstream `rpc_psbt.py` compatibility test passed, and all ten selected native unit suites passed. The final consolidated suites passed 156 standard-library and 30 real cryptographic/state tests.

The phase-2 source archive was recovered using its retained receipt and SHA-256, and its packaged file manifest was checked before further work. Existing phase-2 patches, source lock and execution evidence are preserved. A new patch and validation record must distinguish this increment from those earlier results.

### A. Different magic is deliberate

The selected magic is `lpsb\xff`, not Bitcoin's `psbt\xff`. A fork domain changes both transaction identity and signature meaning. Unknown PSBT fields are designed to pass through unaware tools, so an optional private field with standard magic would not make those tools understand the fork.

This profile is consequently described as a private PSBT-derived dialect. The wire file is not claimed to be standard BIP174/370 interoperable. The original baseline executable should reject the private magic, and ordinary-magic input in the new node must refuse the recognized split context or domain-bearing v0 transaction.

### B. The domain must survive reconstruction

Pinned Core stores transaction fields inside `PartiallySignedTransaction` and reconstructs an unsigned transaction in `GetUnsignedTx()`, even when the incoming format is v0. Merely deleting phase-2's constructor refusal would drop the domain.

The inspected constructor, global-map parse, serialization, object copies, `GetUnsignedTx()`, `GetUniqueID()`, signature precomputation, finalization and extraction retain or validate the same first-class optional context. Reconstruction assigns C before returning the unsigned transaction. Private v0 parsing checks the embedded C; private v2 gets C from its mandatory context. The resulting txid and signature digest retain the phase-2 domain.

The selected implementation supports private v2 with mandatory context used during reconstruction. Ordinary historical v2 remains supported independently. No operation may silently downgrade private data to ordinary PSBT. Pinned Core has no standalone `convertpsbtversion` RPC; review the actual constructor and creation/conversion paths instead of inventing such an interface.

### C. Full tuple equality is stronger than equal transaction IDs

The required context identifies version1, height H, checkpoint F and chain ID C. The manifest convention derives C from a fixed launch description, but the native arguments can be supplied directly. Therefore equal C does not independently prove that two supplied H/F contexts match.

Combination/joining must compare all context fields before mutation, even if two unsigned transactions have the same txid. Received context is not a trust anchor: key-holding native workflows compare it to configured values and the appropriate validated ancestry.

The exact context key is global proprietary type `0xFC`, identifier `BitcoinInnovationLab`, subtype1 with no subkey data. The value has 69 bytes. Malformed recognition must fail rather than become an ordinary unknown field. Generic unknown-field pass-through does not apply to malformed variants of a protocol field the implementation recognizes.

### D. Parsing and current eligibility are different checks

An offline parser can show the requested tuple and check that C agrees with the unsigned transaction. It cannot establish the current chain, checkpoint existence or unspent status. Its output must keep those claims separate.

Native signing policy uses the configured regtest tuple, next block height and active checkpoint ancestry. The new helper is applied to wallet/descriptor processing and finalization. Descriptor processing and `utxoupdatepsbt` share the same guarded `ProcessPSBT` entry point. Creation/funding chooses the private context from the configured node state, and conversion requires the raw transaction to match it. Decoder/analyzer and structural combine/join operations intentionally remain independent of current-chain eligibility.

Read-only historic decoding can remain available. After activation a domain-less historical PSBT should not become a newly signed, currently eligible fork spend. Reorganization tests should confirm that the signing policy follows validated chain context instead of stale cached height.

### E. Prior transactions must retain their own identity

Inherited non-witness UTXOs can be domain-less, while later fork UTXOs carry C. Their hashes must be calculated from their actual serialization. A parser must not remove a previous transaction's domain before comparing its txid to the input outpoint.

Legacy signing requires a full previous transaction. If both witness and full UTXO forms are supplied, their referenced amount/script must agree. A missing, wrong, inconsistent or out-of-range previous output must not produce a supposedly valid signature. Fee display needs sufficient trustworthy input data and is not proof of current spendability.

### F. Mutation invalidates more than legacy partial signatures

Joining changes the unsigned transaction. The inspected implementation accepts unsigned v0 private objects only, checks full context equality, and refuses legacy partial/final fields, Taproot key/script signatures and MuSig2 nonce/partial-signature state. This avoids carrying signing state into a different transaction. The existing native v2 join refusal remains in place.

Version conversion can preserve intent when it reconstructs the same domain-bearing transaction. Conversion to standard magic or stripping context is a change of protocol and must be refused rather than marketed as compatibility.

### G. Findings resolved during source review

Two concrete policy gaps in the first implementation were reported to its owner and then checked in the revised source:

| Finding | Revised behavior observed in source |
| --- | --- |
| `sendtoaddress` and `sendmany` use `SendMoney`, bypassing the initially guarded `FinishTransaction` path | `SendMoney` now refuses an active private split before unlocking, constructing or committing a spend |
| Refusing `send`/`sendall` only in `FinishTransaction` occurs after funding or optional coin locking | Both RPCs now refuse at entry before funding/locking; the completion guard remains as a second check |

The source also explicitly refuses active-split `bumpfee`/`psbtbumpfee` and private external-signer wallet processing with signing requested. No external signing-device compatibility is claimed.

The private finalization path now verifies all resulting input scripts after assembly. This matters because receiving an existing final field is different from verifying it. A passing focused local unit case supplies an invalid final field against an unspendable synthetic previous output and requires incomplete extraction. The executed functional scenario separately confirmed that an invalid supplied final script cannot extract a complete transaction.

No further concrete defect was identified in this focused source pass. This statement is limited to the changed private-container, reconstruction, context-checking, combination/joining and specified wallet RPC paths; it is not an exhaustive review of Core.

### H. Independent parser review

The separate `psbt_review.py` parser was read against the native encoding and reconstruction. Its private v0/v2 domain byte order, v2 locktime selection, default sequences and sequence-zero PSBT identity match the inspected native paths. Its unsigned-intent digest includes actual sequences and the expected canonical manifest digest; it is distinct from both the PSBT unique ID and exact-container subject digest.

The expected manifest digest is mandatory at the API and CLI boundaries. The tool verifies manifest derivation and exact context equality, preserves previous-transaction domains when checking txids, and refuses inconsistent full/witness UTXO values. A conditional fee is available only if every input's supplied full previous transaction matches its txid. A witness-only amount remains an unverified claim.

The result makes no signature, current-chain, ownership or spending-authority claim. Signing metadata beyond its implemented checks remains explicitly opaque and bounded. The inspector's 8 MiB profile and rejection of misplaced laboratory namespace fields are stricter than native parsing in some areas; inspector success is not a native-acceptance guarantee and native acceptance is not proof the inspector supports that object.

The final consolidated test log includes 29 passing inspector cases. The executed native scenario produced nine public container vectors and compared their independently reconstructed transaction identities against the native implementation. Those vectors cover inherited legacy v0, funded/signed SegWit v0, funded/signed Taproot v2, combined multisig v0/v2, unsigned v0 join, and the separate v2 advisory anchor. A subsequent [fresh verification](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/independent-vector-validation.json) matched the retained reviews, checked binary/base64 agreement, and reverified the hybrid advisory over funded and signed forms. It used the recorded final height and did not rerun native nodes or full Merkle verification. These checks support the exercised cases, not equivalence for every possible container.

### Executed native workflow

The authoring run's report is packaged as [integrated-report.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/integrated-report.json), with its transcript in [integrated.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/integrated.log). All 24 recorded checks are true, `success` is true, and `cleanup.all_owned_nodes_stopped` is true. The count includes an aggregate completion marker and groups several assertions; it is not a count of 24 independent tests.

| Executed area | Observation |
| --- | --- |
| History and activation | Standard historical v0/v2 retained; exact next-height/checkpoint signing policy enforced |
| Owner workflow | Inherited legacy output spent; SegWit v0 and Taproot key-path funding, signing, extraction and native admission succeeded |
| Multiple owners | Separate local wallets supplied 2-of-2 multisig signatures; v0/v2 combination finalized and mined |
| Context failures | Wrong H/F/C, incompatible context, removed context and magic downgrade refused |
| Evidence and finalization | Contradictory UTXO metadata refused; invalid final field did not establish completeness |
| Join | Unsigned v0 context preserved; signed and mixed-context inputs refused |
| Chain transitions | Private signing became ineligible below activation; mined transactions and proofs survived restoration and reindex |
| Inspector | Nine native-produced vectors matched independently reconstructed transaction identities |
| NAZA | Real hybrid signatures acknowledged unchanged unsigned intent after owner signing; a separate private v2 transaction committed that certificate; proof checked after reindex |

The upstream [PSBT compatibility log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/upstream-rpc-psbt.log) ends with `Tests successful`. It ran the pinned `rpc_psbt.py` on ordinary unconfigured regtest, exercising historical PSBT workflows, metadata handling, descriptor processing and signature/script checks. This is targeted compatibility evidence, not a full upstream functional-suite result.

The ten selected native suites include `psbt_tests`, `psbt_wallet_tests` and the 12-case `labsplit_tests` suite. Five cases were newly added for private version round trips/identity, context/magic/namespace handling, context-atomic merge, previous-output evidence, and invalid final fields. Other selected suites cover scripts, serialization, signature hashes, transactions, validation caches, mempool and mining. Their [JUnit report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/unit-results.xml) records ten passes and no failures/skips; this is not the entire upstream suite.

The [inherited regression](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/phase2-regression-report.json) also passed on the phase-3 executable. It re-exercised the activation, ancestry, domain/replay, raw-wallet, mempool, reorganization, reindex and startup-tuple rules. Its former PSBT-refusal check was updated to require private conversion preserving context. The original phase-2 source and evidence remain preserved.

### I. Limits retained by design

- The new native guards protect the documented PSBT RPC workflow. The phase-2 manual raw signing path is unchanged, and generic C++ wallet/GUI interfaces are not claimed to enforce this new RPC policy.
- Active context is observed under the chain-state lock at the guard. The operation does not hold that lock through every later action. A reorganization can change eligibility afterward; signatures do not expire and broadcast still requires consensus/mempool validation.
- Full H/F/C equality prevents conflicting configured tuples from merging. It cannot authenticate how an operator selected a manifest or prevent an operator from supplying an incorrectly reused chain ID in native configuration.
- Unknown metadata passing through a container cannot supply authority. The private dialect's distinct magic is a compatibility boundary, not evidence of a signer's correctness.
- All native signing tests use local laboratory wallets. Script-path, hardware-wallet, external-signer, GUI, distributed signer and public-chain deployment coverage must not be inferred from a Taproot key-path or same-node multisig result.
- NAZA certificates remain advisory. No reviewer membership, model result or certificate replaces transaction-owner keys, and a mined digest establishes inclusion rather than the certificate's factual correctness.

### Focused acceptance matrix

| Area | Positive case | Required negative case |
| --- | --- | --- |
| Dialect | Private magic plus valid complete context | Standard magic with context/domain; private magic without context |
| Context encoding | Exact69-byte version1 H/F/C | Bad length/version, zero values, invalid height, extra recognized key data, duplicate key |
| Byte order | Nonuniform displayed/wire vector | Swapped bytes rejected against expected tuple |
| v0 reconstruction | Domain survives full serialize/parse/extract round trip | Context/embedded-domain mismatch; malformed private tx fallback |
| v2 reconstruction | Same C and transaction intent in selected v2 support | Missing context or silent standard-format conversion |
| History compatibility | Ordinary v0/v2 and zero-input construction objects | Domain smuggled into ordinary dialect |
| Native policy | Exact tuple with next-height activation and F present | Wrong C/H/F, preactivation, unavailable/wrong ancestry |
| UTXO data | Inherited and same-domain previous outputs | Wrong txid, vout bound, witness/full mismatch, wrong-domain previous tx |
| Ownership | Native legacy/SegWit/Taproot signature verifies | Different domain or changed output fails |
| Combine | Same unsigned transaction, compatible context | Mixed dialect/context or changed transaction |
| Join | Unsigned private v0 with exact shared context | Signed/final/Taproot/MuSig2 state; mixed context; v2 join |
| Conversion | Preserved private context and final transaction | Context stripping, unsupported version or silent downgrade |
| Finalization | Owner signatures produce verified extracted fork tx | Existing final fields used to bypass context or script verification |
| End to end | Native admission and mined confirmation | Original baseline refuses private profile/transaction |
| NAZA | Advisory digest identifies exact reviewed bytes | Certificate treated as owner signature or native authority |

These are review targets, not a count of executed tests. Final results must identify the actual suites/scenarios and their limitations.

### Primary references inspected

- [BIP174](https://github.com/bitcoin/bips/blob/master/bip-0174.mediawiki): maps, role separation, unknown-field handling and unsigned transaction requirements.
- [BIP370](https://github.com/bitcoin/bips/blob/master/bip-0370.mediawiki): v2 reconstruction, unique identity and version requirements.
- [BIP371](https://github.com/bitcoin/bips/blob/master/bip-0371.mediawiki): Taproot PSBT fields and UTXO behavior.
- [Pinned Core psbt.cpp](https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/src/psbt.cpp): constructor, reconstruction and merge behavior.
- [Pinned Core psbt.h](https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/src/psbt.h): serialization, global parsing and input/output map structure.

This is a local design/source review. It is not an independent public security audit, a hardware-wallet certification, or evidence of the recording's physical claims.


## G. Independent transaction inspector

The independent parser contract and CLI provide a second implementation of the relevant transaction and container relationships.

**Primary source:** [docs/PSBT_REVIEW_TOOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_REVIEW_TOOL.md). Source SHA-256: `d43f7a36fe7b1ebb0cdae717ef26f82431791147719f6618e798e83425639c11`.

`psbt_review.py` is an independent Python standard-library inspector for the
laboratory's private **LPSBT** dialect. It consumes bytes without changing them,
reconstructs the unsigned transaction, and checks the supplied activation context
against a separately expected manifest digest. It supports private versions 0
and 2.

The tool never signs, finalizes, broadcasts, creates keys, queries a node, or
executes a NAZA model. A successful report is an intent/context inspection. It
does not establish full native PSBT validity, valid signatures, live chain state,
input availability, recipient identity, or spending authority.

### Format and trust input

The required magic is `6c707362ff` (`lpsb` followed by `ff`). An ordinary Bitcoin
`psbt` container is refused; this tool does not upgrade it or attach a new domain.
The format uses the map structures described in [BIP174](https://github.com/bitcoin/bips/blob/master/bip-0174.mediawiki)
and [BIP370](https://github.com/bitcoin/bips/blob/master/bip-0370.mediawiki), with the
project's separately specified private magic, mandatory context, and fork
transaction serialization. It is not an interoperability claim for unchanged
Bitcoin wallets or signing devices.

The mandatory global proprietary key is:

```text
fc 14 <ASCII BitcoinInnovationLab> 01
```

Its 69-byte value is:

```text
profile_version_u8(1) || activation_height_u32le || anchor_uint256_wire || chain_id_uint256_wire
```

The inspector requires an expected manifest digest as a separate argument. It
validates the manifest through `split_manifest.py`, checks that digest, and
compares the complete height/anchor/chain tuple. This makes the caller's trust
choice explicit; the tool does not know whether that expected digest came from
a trusted operator. A manifest hashing correctly does not prove its checkpoint
exists or belongs to the active chain.

For version 0, the unsigned-transaction field must contain the exact private
domain-only base serialization, with empty scriptSigs and no script witnesses.
The transaction domain must match the global context. Version-2 global/input/
output fields are forbidden in version 0.

For version 2, the unsigned transaction is reconstructed from required global,
input and output fields, with the domain taken from the mandatory context. The
inspector independently implements required-locktime selection, default input
sequences, and the version-2 unique-ID sequence normalization. The ordinary
unsigned-transaction global field is forbidden in version 2. The reported
`unsigned_txid` and `psbt_unique_id` are distinct concepts: the version-2 unique
ID uses zero input sequences, whereas the transaction ID uses actual sequences.

### API

```python
from pathlib import Path
import psbt_review
import split_manifest

manifest = split_manifest.load_manifest(Path("manifest.json"))
report = psbt_review.review_base64(
    Path("candidate.lpsbt").read_bytes(),
    manifest,
    expected_manifest_digest=independently_selected_digest,
)
```

`review_binary(raw: bytes, manifest: dict, *, expected_manifest_digest: str)`
accepts the decoded binary container. `review_base64` accepts bytes or an ASCII
string. Base64 must be a canonical single line, optionally followed by one LF or
CRLF. Embedded whitespace, repeated line endings, noncanonical padding, and
ordinary PSBT magic are refused.

Both functions return the same JSON-serializable report for the same binary
container. Their failure type is `ReviewError`. Neither function writes files or
changes the supplied transaction.

### Command-line use

For base64 output from the native RPC workflow:

```bash
python3 psbt_review.py \
  --input candidate.lpsbt \
  --manifest manifest.json \
  --expected-manifest-digest <independently-trusted-manifest-digest> \
  --output review.json \
  --human
```

Use `--encoding binary` for decoded container bytes. Without `--human`, standard
output contains the complete JSON report. `--output` always writes JSON and
requires a new filename; it refuses existing outputs. Inputs and output path
components may not be symlinks. Output publication uses an exclusive atomic link,
with permissions `0600`, and does not alter input bytes. These checks are local
file-handling safeguards, not a general guarantee against a hostile administrator
or filesystem.

### What the report contains

| Field | Meaning |
| --- | --- |
| `context` | Profile version, activation height, exact parent anchor, chain identity and verified expected manifest hash |
| `container` | Private format/version, exact binary byte count and ordinary SHA-256 |
| `transaction.unsigned_base_hex` | Reconstructed unsigned fork transaction bytes with the domain retained |
| `transaction.unsigned_txid` | Double-SHA256 transaction identity in normal displayed byte order |
| `transaction.psbt_unique_id` | The version-specific PSBT combination identity, including zeroed sequences for version 2 |
| `transaction.inputs` | Outpoints, sequences, declared sighash fields and supplied previous-output value provenance |
| `transaction.outputs` | Exact amounts in satoshis, decimal BTC strings and script bytes; script-type hints confer no ownership meaning |
| `amounts` | Output total, sum of transaction-ID-bound supplied input amounts, and a conditional fee only when every input qualifies |
| `signing_metadata` | Counts of signature/final fields and version-2 modifiable flags; signatures remain unverified |
| `opaque_metadata` | Scope, type, key/value hashes and size for fields outside transaction-intent interpretation |
| `authority` | Explicitly false consensus, spending and NAZA-spending authority |
| `not_verified` | Remaining trust, signature, script, chain-state and metadata checks |

The `source_provenance` label is `IMPORTED`: the tool ingests the supplied
container. It does not authenticate who created the bytes, independently measure
their meaning, or classify a synthetic fixture as real-world evidence. The unit
fixtures are deliberately constructed test inputs.

Known signing fields receive bounded shape checks where implemented: lengths,
DER structure, Taproot signature length/type, derivation layout, and hash-preimage
consistency. Those checks do not perform public-key curve validation, signature
verification, Taproot path validation, or script execution. Other metadata is
retained in the source bytes and identified by hashes in the report, rather than
treated as an authenticated instruction. Native decoding and signing remain
separate checks.

### Fee provenance

For a supplied complete `non_witness_utxo`, the inspector parses the prior
transaction and recomputes its **non-witness transaction ID**, retaining any fork
domain in base serialization. The recomputed ID must match the input's referenced
transaction, the requested output index must exist, and a nonzero parent domain
must equal the current fork domain. Historical domain-less parents remain
eligible for this byte-consistency check.

If a `witness_utxo` is also supplied, its amount and script must exactly match
that referenced output. A contradiction is rejected. A standalone witness UTXO
has no complete transaction hash proof, so its amount is labeled
`UNVERIFIED_WITNESS_UTXO`. It cannot make a fee available.

Only when **every input value** is bound to a matching supplied previous
transaction does `fee_from_txid_bound_prevouts_sats` become an integer. Even then
it is conditional on chain and spend validity: a fabricated or already-spent
outpoint can have perfectly consistent transaction bytes. Otherwise the fee is
`null`; the tool does not turn a caller's witness-value assertion into an
authenticated fee. Empty drafts also have no fee result.

Amounts and aggregate output/input totals are bounded by the inherited money
range. Duplicate inputs, coinbase inputs in a wallet review, missing referenced
outputs, wrong-domain parents, inconsistent UTXOs, and negative fully derived
fees are rejected.

### Two distinct review digests

`subject_digest` binds the **exact binary container** and expected manifest hash:

```text
SHA256(
  "BitcoinInnovationLab/LPSBT/ReviewSubject/v1\0" ||
  bytes.fromhex(expected_manifest_digest) || exact_binary_container
)
```

Adding signatures, changing auxiliary metadata, or reordering map entries
changes this digest. It identifies the complete bytes inspected at that step.

`unsigned_intent_digest` binds the **stable unsigned transaction intent**:

```text
SHA256(
  "BitcoinInnovationLab/LPSBT/UnsignedIntent/v1\0" ||
  canonical_json({
    "manifest_hash": expected_manifest_digest,
    "unsigned_base_hex": reconstructed_unsigned_transaction.hex()
  })
)
```

Canonical JSON uses UTF-8, sorted keys, compact separators, and no nonfinite
values. The validated complete manifest hash binds height, checkpoint, chain
identity and the other manifest fields. Equivalent private v0/v2 representations
have the same unsigned-intent digest when their reconstructed transactions
match. Added owner signatures leave this digest unchanged.

An advisory certificate may use `unsigned_intent_digest` as its subject when it
is meant to survive signing. Such a certificate is scoped to the unsigned
transaction; it does not endorse every auxiliary field, key path, script branch,
or signature that may later appear. Use the exact-container subject when that
stronger byte binding is required. Neither digest is a signature or an authority
grant, and NAZA review never substitutes for owner authorization.

### Resource and validation scope

The independent inspection limits are intentionally smaller than a general
native PSBT implementation: 8 MiB per binary container, 4 MiB per map value or
embedded transaction, 10,000 bytes per key/script, 4096 inputs or outputs, 4096
entries per map, and 20,000 total map entries. They are application resource
limits, not new transaction consensus rules.

Every CompactSize encoding is checked for minimal form. Duplicate map keys,
unexpected singleton key data, unsupported private-context forms, reserved
namespace variants, missing separators/counts, truncated values and trailing
bytes are refused. Version-2 required locktime conflicts and unsupported
modifiable flag bits are refused. The inspector recognizes only versions 0 and
2. Reserved laboratory context keys appearing outside the global map are also
refused by this narrower inspection profile.

The focused test suite is:

```bash
python3 -m unittest discover -s tests -p 'test_psbt_review.py' -v
```

The focused run passed **29 tests**. They cover independent v0/v2 reconstruction,
identity and digest separation, fee provenance, previous-transaction domain and
witness stripping, malformed structures/context/version fields, locktime
selection, bounds, duplicate inputs, metadata limits, base64 canonicality and
exclusive CLI output.

A subsequent successful native workflow produced **nine actual vectors: five
private v0 and four private v2 containers**. During that run, every inspector
transaction ID and PSBT unique ID matched the native `decodepsbt` RPC result.
A separate pass re-read all nine binary/base64 pairs, checked their recorded
hashes, and reproduced every saved review exactly. Both funded/signed SegWit
and Taproot pairs retained their unsigned-intent digest while changing their
exact-container digest. Actual hybrid certificate verification also succeeded
against the funded and signed Taproot containers under the same expected
manifest, registry and advisory context.

The separate certificate commitment was checked against the exact certificate
file bytes, the receipt, and the zero-value `NZAR` output in the corresponding
native vector. The receipt's proof header hash matched its claimed block.
The native run had already checked full Merkle inclusion and active-chain
membership after reindexing; the independent re-read did not rerun nodes or
repeat full Merkle-proof verification. These boundaries and the exact hashes
are recorded in `independent-vector-validation.json` with the phase-3 native
evidence. The constructed unit fixtures and native vector observations remain
distinct kinds of evidence.


## H. Advisory binding to intent

The exact container identity and the unsigned-intent identity have different lifetimes. This record explains how the review certificate persists through signing.

**Primary source:** [docs/PSBT_ADVISORY.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_ADVISORY.md). Source SHA-256: `4f3d6ad4fd61b5d048c9c7195faf8329a4332017e3f6b5dab3b470384840aac8`.

### Purpose and authority

`psbt_advisory.py` connects the independent Lab PSBT inspector to the existing
hybrid advisory certificate implementation. A certificate acknowledges the
identity of an unsigned transaction under a separately selected split manifest.
It does not sign that transaction, approve recipients, validate balances, or
grant spending authority. The node's consensus rules do not consult it.

The demonstration uses the existing synthetic NAZA export fixture, explicitly
labeled `SIMULATED`. Actual Ed25519 and ML-DSA-65 review signatures are generated
with four fresh key pairs held in memory; three reviewers sign the body. This
does not execute the original NAZA model or establish independent human review.
The road-risk label in the fixture has no calibrated Bitcoin-security meaning.

### Two identities with different purposes

The independent inspector returns two domain-separated digests:

| Identity | Commits to | Behavior when a signature is added |
| --- | --- | --- |
| `subject_digest` | Exact private container bytes plus expected manifest digest | Changes when the container changes |
| `unsigned_intent_digest` | Canonical object containing expected complete-manifest digest and reconstructed unsigned base transaction bytes | Remains unchanged when the unsigned transaction is unchanged |

This binding profile uses **`unsigned_intent_digest`** as the NAZA context's
`subject_digest`. This intentional field mapping allows a certificate to remain
applicable after a signer adds a partial or final signature to the same intent.
Changing a recipient script, amount, input, sequence, locktime, transaction
version, chain identity, or manifest changes the intent digest. Equivalent
private v0 and v2 representations can have the same unsigned intent.

The separate review report retains the exact original container identity.
Opaque metadata is not approved by an unsigned-intent acknowledgement. Neither
digest authenticates the producer or proves the chosen manifest trustworthy.

### Verification contract

`verify_binding` requires the received private container, manifest, independently
expected manifest digest, certificate, record, registry, independently trusted
registry digest, complete expected context, and current height. It:

1. Parses the private container using the bounded independent inspector.
2. Matches H/F/C to the selected manifest and checks the expected full digest.
3. Reconstructs the unsigned transaction and derives its stable intent digest.
4. Requires the expected advisory context to name exactly that intent, manifest,
   activation height, anchor, chain identity, and `research` purpose.
5. Calls the existing hybrid verifier for both signatures, threshold, registry,
   epoch, context, and inclusive height interval.

Success is `AUTHENTICATED_INTENT_ADVISORY`. It explicitly reports false for
spending authority, consensus authority, transaction-signature verification,
chain-state verification, and sequence consumption. This is stateless
authentication. Applications needing durable acceptance must separately use the
existing advisory replay ledger with externally protected state; this command
does not silently create or reset that state.

The supplied height is an input. A node-backed workflow should obtain it from
its own validated chain. An offline supplied previous transaction may establish
a value's txid binding, but does not prove that the output is currently unspent.
The inspector's fee and signature limits remain in effect; see
[PSBT_REVIEW_TOOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_REVIEW_TOOL.md).

### Public demonstration output

The `demo` command writes a new, exclusive output directory containing:

- `manifest.json`, `context.json`, and `review.json`;
- `record.json`, `registry.json`, and `certificate.json`;
- `binding.json` and `report.json`.

The certificate includes only public reviewer identities and signatures. Private
keys are not written. The output directory and files are not overwritten. A
success report is written only after the public artifact writes succeed; on an
error, any public partial files are retained and a false-success report is
attempted without masking the original error.

For a binary private container and a separately selected manifest digest:

```bash
.work/security-env/bin/python psbt_advisory.py demo \
  --input funded.lpsbt --encoding binary \
  --manifest manifest.json --expected-manifest-digest EXPECTED_MANIFEST_DIGEST \
  --height 104 --expires-height 248 --output-dir .state/intent-advisory-001
```

Verification after another signer adds transaction signatures:

```bash
.work/security-env/bin/python psbt_advisory.py verify \
  --input signed.lpsbt --encoding binary \
  --manifest manifest.json --expected-manifest-digest EXPECTED_MANIFEST_DIGEST \
  --certificate .state/intent-advisory-001/certificate.json \
  --record .state/intent-advisory-001/record.json \
  --registry .state/intent-advisory-001/registry.json \
  --context .state/intent-advisory-001/context.json \
  --trusted-registry-digest TRUSTED_REGISTRY_DIGEST --height 104
```

The uppercase values are required inputs, not literal hashes. A generated demo
registry identifies its local test keys; a production application must select
trusted keys independently.

### On-chain commitment and circularity

An advisory can be committed using the existing `NZAR` payload followed by the
SHA-256 of the exact certificate file bytes, including its newline. The full
certificate remains off-chain.

For a certificate reviewing a particular transaction, use a **separate
transaction** to carry that certificate commitment. Requiring a transaction to
contain the hash of a certificate that itself commits to the same transaction
would create circular dependence. The new native functional workflow reviews a
funded private v2 transaction, verifies the advisory after owner signing, and
uses another private v2 spend to anchor the certificate. Execution results belong
in the current validation report rather than being inferred from this design.

Native chain inclusion and advisory authentication remain independent. A chain
can include a commitment to an invalid or disputed certificate. Proof of
inclusion neither upgrades the NAZA payload's provenance nor overrides reviewer
quarantine or the owner's spending conditions.


## I. Fee replacement protocol

The bounded wallet mutation profile and explicit trusted inputs. A fee proposal is not a mempool reservation or a consensus rule.

**Primary source:** [docs/FEE_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_PROTOCOL.md). Source SHA-256: `493e35d61585bcbd35d86df8a86f7706544d542aceab29b8db193e703d253fd4`.

### Purpose and scope

This increment supplies an explicit fee-increase proposal for the existing
history-preserving private regtest split. The selected operation returns a fresh
unsigned private PSBT. Owners inspect and sign the new transaction separately,
and normal native validation decides whether it can replace the original in the
current mempool. The original split's transaction/block rules and the private
PSBT wire format remain unchanged.

The specification below describes the selected bounded profile. It supersedes
the blanket private `psbtbumpfee` refusal in the historical phase-3
[PSBT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_PROTOCOL.md); automatic private `bumpfee` remains refused.
Execution status and the concrete source review are tracked separately in
[FEE_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_REVIEW.md) and [VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/VALIDATION.md). A written
requirement is not evidence that its test has passed.

The four distinct decisions are:

| Layer | Decision |
| --- | --- |
| Consensus | The existing owner scripts, transaction domain, activation/checkpoint and monetary rules determine validity. |
| Local replacement policy | The native node decides whether to remove an existing mempool transaction and accept a conflicting candidate. |
| Private wallet proposal policy | Construct only the narrowly permitted fee change described here, from an eligible original transaction. |
| Owner/advisory review | Inspect the new unsigned intent; owners authorize spending, while NAZA review signatures authenticate advisory statements only. |

Mempool replacement is not a consensus rule that instructs every node to choose
one unconfirmed transaction. Admission at one observation does not guarantee
relay, continued mempool presence, or mining. The current pinned upstream policy
uses full RBF and cluster/feerate-diagram checks. A transaction's lack of an
opt-in signal does not make it irrevocable. The private wallet restrictions here
are deliberately separate from that general node policy.

### 1. Trusted inputs

The native operation starts with an original transaction ID selected by the
caller. The transaction must be known to the wallet, unconfirmed and currently
in the node's mempool under the private profile. Existing descendant, conflicting
chain-spend and already-replaced checks remain applicable.

The native chain context comes from the operator's configured tuple:

- H: activation height;
- F: exact checkpoint at H−1;
- C: chain identity.

The native node must currently establish the required active ancestry and an
eligible next-block height. The original transaction's on-chain domain must
equal C. The original transaction stores C, not the complete H/F pair; the new
PSBT obtains its full context from the trusted node configuration. A received
file or advisory does not choose that configuration.

The caller explicitly selects an original output index to fund the fee increase.
The native wallet must recognize that output as its own. This is an explicit
choice of fee source, not proof that the output was historically intended as
change. A wallet can know a script without possessing every key needed to spend
it. The eventual owner signatures remain necessary.

For independent inspection, the caller separately supplies:

- the expected complete-manifest digest;
- the expected original unsigned-intent digest;
- the original output index permitted to fund the fee;
- a maximum additional fee in satoshis;
- a maximum total fee in satoshis.

The verifier must compare these independent expectations with the supplied
original and proposed containers. Merely computing a digest from an untrusted
original does not select a trustworthy original. The fee-source index and caps
are also caller policy inputs; the parser cannot infer the owner's preferences.

### 2. Native proposal contract

The supported operation is private `psbtbumpfee`, with private PSBT version 0 or
2 and the inherited default of 2. The private call requires explicit
`fee_rate` and `original_change_index`. It rejects an `outputs` override and
`replaceable=false` under this bounded profile. Ordinary unconfigured historical
RPC behavior remains separate.

The proposed transaction must preserve:

| Element | Required behavior |
| --- | --- |
| Chain domain and private context | Exact configured C and H/F/C context |
| Transaction version | Equal to the selected original |
| Locktime | Equal to the selected original |
| Inputs | Same count, outpoints and order |
| Input sequences | Equal to the selected original's actual sequences |
| Non-designated outputs | Same script bytes, amounts and relative order |
| Designated fee-source output | Same script and index if retained; amount reduced, or that exact output removed |
| Total fee | Strictly larger, within applicable native limits |
| Signature state | Fresh unsigned proposal; no copied owner signatures, final fields or signing-session nonce state |

No additional inputs are selected. The operation cannot redirect a recipient or
fund the increase from another output. Insufficient value in the designated
output is an error; this profile does not silently broaden coin selection.

The native fee estimator must account for the fork domain's base-serialization
weight. Fee rates are in satoshis per virtual byte, while the returned `origfee`
and `fee` fields retain the RPC's Bitcoin-denominated amount convention. Any
conversion must be exact decimal/integer arithmetic.

If a designated output would become dust under the relevant native policy, its
removal may absorb its remaining value into the fee. The actual resulting fee,
including any such absorbed value, remains subject to native limits and the
independent reviewer's additional-fee and total-fee caps. A requested fee rate is
not itself a universal cap on absolute cost.

The replacement must still satisfy the node's current fee and replacement
policy. Constructing an unsigned candidate does not reserve a mempool slot or
guarantee the later signed form will be accepted.

#### Signature and state handling

The operation constructs a new private container from the permitted unsigned
transaction and fills available solving/previous-output data without signing.
Old partial or final signatures, Taproot signatures and MuSig2 nonce/session
material are not transported into the proposal. A caller must collect owner
signatures through the existing guarded private PSBT workflow.

This is a workflow rule. Some general sighash modes deliberately leave portions
of a transaction uncommitted; the project does not claim that every possible old
signature is mathematically unusable for every possible changed transaction.
The supported proposal does not reuse them, and its changed unsigned intent
requires a fresh advisory acknowledgement.

The private constructor does not sign, broadcast, mark the original as replaced,
or grant a reviewer authority to do those things. `bumpfee` automatic
signing/broadcast remains outside this private path.

#### State observations and reorganization

The wallet synchronizes with the node before checking the original and active
context. The selected original must be observed in the current mempool. The
context and original's mempool presence are checked again before the private
proposal is returned.

These are observed-state guards. They do not hold chain/mempool state fixed
through later inspection, owner signing or broadcast. A block, eviction,
replacement, restart or reorganization can change eligibility immediately after
the operation. The owner workflow must use current native validation before
broadcast; the independent parser cannot supply that live state.

Requiring current mempool presence distinguishes this private operation from a
generic reconstruction of an evicted or never-broadcast wallet transaction.
It also avoids relying solely on wallet replacement metadata when a replacement
was broadcast separately through a raw-transaction RPC.

### 3. Independent proposal inspection

The independent inspector compares the original and candidate private containers
under the selected manifest. It uses reconstructed unsigned transaction bytes
with actual sequences, not the PSBT v2 combination identity that normalizes
sequences.

It establishes the structural relation between the two transactions, verifies
the expected original intent, and checks that only the permitted fee-source
output changed. If retained, the output must remain at the same index with the
same script. If removed, deleting precisely the designated original index must
produce the candidate's output list exactly. No output relocation or heuristic
change matching is supported. Duplicate output content does not authorize a
different index; the caller's exact index controls the comparison.

The candidate must be unsigned. Known partial/final signature fields, Taproot
signature fields and MuSig2 public nonce/partial-signature fields are refused.
Rejecting known signing state is not a promise that opaque proprietary metadata
cannot contain arbitrary bytes. Such metadata has no authorization role.

#### Fee evidence

The same ordered inputs permit the arithmetic difference between output totals
to describe the additional fee, conditional on those inputs being valid. Absolute
fees require evidence for the input amounts.

A supplied complete previous transaction is parsed and hashed; its non-witness
transaction identity must match the referenced outpoint, retaining any private
domain in base serialization. The output index must exist, and any supplied
witness-UTXO amount/script must agree. Supplied claims for the same outpoint must
also agree across the two containers.

For a complete fee-review result, every input value in both containers must be
backed by matching complete previous-transaction evidence in the supported
inspection profile.
Witness-only amounts remain unverified. Missing evidence produces an incomplete
fee result instead of approval based on asserted values. The actual total fee
and additional fee must each satisfy the caller's separate caps.

Even complete byte evidence does not prove a previous output is unspent or
valid in the current chain. It establishes the amount's binding to a named
transaction, conditional on chain and script validity. The inspection result
does not verify owner signatures, address ownership, checkpoint existence,
current mempool contents or consensus acceptance.

### 4. NAZA acknowledgements bind each new intent

A fee change alters unsigned transaction bytes and therefore the independent
unsigned-intent digest. The old intent certificate cannot authenticate the new
proposal under the existing advisory-binding verifier. Reusing the same H/F/C,
registry or recipient set does not preserve the old intent identity.

The workflow is:

1. Verify the selected original intent and inspect the fee proposal.
2. Create a fresh advisory context naming the candidate's unsigned-intent digest.
3. Authenticate a new hybrid certificate under an independently trusted registry.
4. Obtain owner transaction signatures and recheck the same candidate intent.
5. Apply current native admission checks and broadcast explicitly.

The fresh certificate authenticates the candidate's unsigned-intent identity.
It does not automatically attest the separate fee-comparison report, fee caps
or fee-source designation; those remain explicit independent review inputs.

The reviewer profile remains three of four distinct configured identities, each
using both Ed25519 and ML-DSA-65. The demonstration uses a clearly labeled
synthetic NAZA payload and real cryptographic signatures. Neither the old nor
new certificate grants spending, fee-selection, freezing, recovery or consensus
authority. The recorded original/replacement demonstration uses separately
generated local registries. It demonstrates the binding rules under each
supplied registry, not continuing membership of independent human reviewers.

Missing or conflicting advisory evidence has no effect on native transaction
validity. Stateless acknowledgement verification does not consume durable replay
state. Stateful acceptance, sequence reuse and authenticated conflict quarantine
belong to the existing separate advisory ledger.

An old certificate commitment can remain in chain history even after the
acknowledged transaction is replaced. That commitment still identifies its exact
certificate bytes; it does not automatically follow the replacement transaction.
A new certificate about the replacement requires its own separately identified
commitment if on-chain anchoring is desired. A transaction must not contain a
certificate hash that circularly commits to that same transaction's final bytes.

### 5. Deterministic outcomes

| Condition | Outcome under the selected private profile |
| --- | --- |
| Correct current original, eligible exact context, sufficient designated change and supported fee rate | Return a fresh unsigned private v0/v2 proposal; owner signing remains separate. |
| Original not in the wallet or not currently in the mempool | Refuse the private proposal. |
| Original is confirmed, chain-conflicted, already replaced or has a prohibited descendant | Refuse under the applicable native checks. |
| Original's C differs or required ancestry is unavailable | Refuse; do not attach a new trusted context to the old transaction. |
| `fee_rate` or `original_change_index` missing | Refuse the bounded private operation. |
| Fee-source index out of range or output not wallet-owned | Refuse. |
| Output override or unsupported replacement flag | Refuse. |
| Designated value cannot pay the increase within limits | Refuse without adding inputs or reducing another output. |
| Recipient script/amount/order, input, sequence, version, locktime or context changed outside the profile | Independent comparison rejects. |
| Candidate carries known signature/final/nonce state | Independent unsigned-proposal comparison rejects. |
| Caller-expected original intent or manifest digest differs | Independent comparison rejects. |
| Missing complete input-value evidence | Independent comparison reports incomplete fee evidence; no approval based on witness-only claims. |
| Additional or total fee exceeds the caller's cap | Independent review refuses the proposal under that cap. |
| Old NAZA certificate is applied to the new intent | Advisory binding fails. |
| Fresh certificate names the new intent and owner signatures are added without changing it | The acknowledgement remains bound to that intent. |
| Mempool or chain changes after the proposal | Re-evaluate current native eligibility; a previous proposal is not a reservation. |

### 6. Required execution evidence and current limits

The native scenario must demonstrate the original in the mempool, an unsigned
private proposal, explicit owner re-signing, removal of the original by actual
replacement admission, and mining of the replacement. It must cover private v0
and v2, exact H/F/C persistence, preservation of protected transaction fields,
and the rejection cases claimed by the implementation.

The cryptographic demonstration must show the old certificate failing against
the changed intent, a fresh certificate authenticating the proposal, and the
fresh acknowledgement surviving owner signing of that same intent. Reports
must distinguish real signatures from simulated source payloads and must not
claim independent human reviewers from local key generation.

Original ordinary `bumpfee`/`psbtbumpfee` behavior requires a separate compatibility
scenario on an unconfigured node. Earlier split/PSBT tests remain relevant
regressions, but their previous success does not count as new fee-workflow
execution.

The recorded phase-4 run exercised private v0 and v2 replacements, plus actual
two-input change deletion, and recorded 22 true check entries including the
aggregate marker. The updated phase-3 regression and ordinary upstream
`wallet_bumpfee.py` also passed on the new native source. Fresh offline inspection
rechecked 16 retained vectors and all three fee comparisons. The exact native
Taproot proposal remains separately available: it needs full previous-transaction
enrichment for complete offline fee review, and that enrichment preserves intent.
The complete build and 11 selected native suites also passed. The validation
record identifies the exact source, execution and packaging boundaries.

This remains a private regtest increment. It does not change consensus, enable
public deployment, add owner recovery, replace ECDSA/Schnorr spending signatures,
or supply hardware/external-signer support. An offline review can accept a
structurally valid zero-valued retained fee-source output while native dust or
other policy requires a different result; offline success is not admission.
Complete-input fee review, local
advisory authentication and native mempool admission are different evidence
boundaries.

### Primary references

- [Pinned Bitcoin Core fee-bump implementation](https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/src/wallet/feebumper.cpp): local source was inspected at this exact commit.
- [Pinned wallet RPC implementation](https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/src/wallet/rpc/spend.cpp): historical RPC options, result fields and unsigned-construction workflow.
- [Bitcoin Core 32.0 `psbtbumpfee` reference](https://bitcoincore.org/en/doc/32.0.0/rpc/wallet/psbtbumpfee/): public documentation of the upstream RPC; exact fork behavior is specified above and validated separately.
- [Pinned replacement-policy document](https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/doc/policy/mempool-replacements.md): local pinned source distinguishes node policy from wallet construction restrictions.
- [Current upstream replacement-policy document](https://github.com/bitcoin/bitcoin/blob/master/doc/policy/mempool-replacements.md): primary web reference checked alongside the pinned local document.
- [BIP370](https://github.com/bitcoin/bips/blob/master/bip-0370.mediawiki): version-2 transaction fields and unique identification; the actual-sequence intent remains distinct.


## J. Fee replacement review

The focused review documents the native and independent construction checks, evidence enrichment, and negative cases.

**Primary source:** [docs/FEE_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_REVIEW.md). Source SHA-256: `5662034283645f782f23d0ba3ba6bef027173ea57dba5ec810847e2aaf8e44a3`.

### Review status

Design, baseline source inspection and focused review of the native and
independent-inspector edits are complete. No concrete bypass was identified in
that focused pass. The native fee workflow, ordinary fee compatibility run,
updated private-PSBT regression and fresh independent vector comparisons have
passed. Their reports and source were inspected for the claims below. The
complete compiler build and 11 selected native unit suites also passed. They
remain distinct evidence gates in [VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/VALIDATION.md).

This review concerns the isolated fourth increment over the pinned three-patch
private PSBT source. Earlier source, patches and reports remain separate.

### Baseline findings that shaped the profile

The exact Bitcoin Core pin is
`f0de87f040621468b956f01f526a43a010310501` (v32.1). The existing private source
at phase 3 refuses active `bumpfee` and `psbtbumpfee` at the wallet RPC boundary.
The fourth patch replaces only the unsigned private `psbtbumpfee` refusal with
the bounded operation specified in [FEE_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_PROTOCOL.md).

Simply deleting that refusal would be incorrect: the historical fee-bump engine
copies coin control and creates a new transaction, but does not independently
populate the original private domain. The construction path must preserve or
explicitly reject the domain and then use the full active H/F/C context in the
new private container.

The existing upstream RPC already supports `psbt_version` 0 and 2, defaulting to
2. Its ordinary behavior must remain compatible. The private extension therefore
does not need a new version-selection API.

The general upstream fee constructor can infer change, accept output overrides,
add confirmed inputs, reconstruct sequences and choose anti-fee-sniping locktime.
Those are broader powers than the selected private fee-only proposal. The
private profile instead fixes the original version, locktime, ordered inputs
and sequences, forbids new inputs/output overrides and restricts funding to one
caller-designated wallet output. The designation is a caller choice; wallet
recognition does not prove historical change intent.

The original transaction's serialized domain is C. H/F come from trusted node
configuration and are not authenticated by an on-chain H/F field. A new received
file cannot supply that trust input.

The upstream PSBT path creates an unsigned container and does not run its
automatic commit/mark-replaced path. A separate `sendrawtransaction` replacement
therefore must not rely exclusively on a wallet `replaced_by` marker to decide
whether an old transaction is still current. The existing chain interface has
an `isInMempool(txid)` method. The private profile checks current original
presence and checks it again before returning, while documenting state races.

### Consensus, wallet and mempool boundary

The pinned replacement-policy document specifies full RBF and cluster-feerate
conditions. Its first two historical numbered restrictions are removed.
By contrast, the historical wallet fee constructor still conservatively selects
only confirmed additional inputs and rejects descendants. The new private
profile is narrower again: it selects no additional inputs at all.

These are different layers. The private wallet restrictions do not become new
consensus rules, and `replaceable=false` is not a general promise that a
transaction cannot be replaced by current nodes.

Active-context helpers observe a guarded chain snapshot. Separate mempool
queries observe mempool state. Rechecking before return reduces stale proposals
but does not keep either state fixed through later signing or broadcast. No
atomic reservation or signature-expiry property is claimed.

### Independent comparison and advisory boundary

The separate inspector must match a caller-selected manifest digest and original
unsigned-intent digest. The PSBT v2 unique ID deliberately normalizes sequences
and cannot substitute for the complete actual-sequence intent.

The proposed fee source and both fee caps are explicit policy inputs. A parser
cannot prove that a designated script belongs to the caller. It can verify the
allowed byte relation and provided amount evidence. Missing complete previous
transactions must remain incomplete, and supplied claims for the same outpoint
must not disagree across containers.

Known owner signatures, final fields and MuSig2 nonce/signature state are not
appropriate in an unsigned fee proposal. A new intent requires a new advisory;
the old certificate must fail the existing exact-intent binding. Generating a
fresh acknowledgement still grants neither owner-signing nor consensus powers.

### Reviewed native and independent implementation

The native fee engine checks equality of original and requested domains before
building a proposal. Private construction uses the original transaction version,
locktime, selected-input order and exact sequences, disables additional inputs,
and selects the explicit owned fee-source output. The completed unsigned result
is then compared against the original: every input outpoint/sequence and every
non-designated output must match, with only same-index amount reduction or exact
deletion permitted. The fee must increase. Original mempool presence is checked
before and after construction.

The RPC obtains the active context after wallet synchronization, retains the
automatic-signing refusal, constructs a fresh context-aware PSBT, fills it with
signing/finalization disabled for the private path, and checks the active context
and original mempool presence again. Known signatures and MuSig2 public nonce
state are refused before serialization. Version selection remains inherited
v0/v2 with default v2.

The independent `fee_review.py` reads each container through the existing bounded
parser, matches the separately expected manifest and original intent, and
compares actual transaction fields. Its output logic uses exact index retention
or exact deletion rather than heuristic change matching. It checks agreement of
same-outpoint supplied evidence across containers even if one amount is only a
witness assertion. Complete fees require full txid-bound evidence in both
containers; missing evidence returns `INCOMPLETE_FEE_EVIDENCE` with its policy
result false. Additional-fee and total-fee caps are distinct.

The inspector's `approved` compatibility field is explicitly limited to its
offline byte/evidence predicates; `passes_selected_review_policy` conveys the
same limited result. Every spending, owner, consensus and broadcast authority
flag is false. It neither authenticates an advisory nor decides live native
replacement eligibility.

This pass also checked that the native script extraction preserves raw scripts
through `CNoDestination`, and that reselecting inputs in the original order
preserves the intended ordering. A single-output self-payment uses the full
input value as the subtract-fee recipient base so that the existing fee is not
charged twice. This is source-review evidence; the recorded functional scenarios
exercise their stated cases rather than every possible output arrangement.

### Inspected execution evidence

| Gate | Observed result | Evidence |
| --- | --- | --- |
| Native build and selected units | Final compiler exit 0; all 11 CTest suites passed, including three fee-bumper cases with two new private guards | [Build record](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/build-validation.json), [unit log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/unit.log), [JUnit report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/unit-results.xml) |
| Integrated private fee workflow | 22 true check entries, including aggregate completion; owner-signed replacements admitted and mined | [Native report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/integrated-report.json), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/integrated.log) |
| Exact construction | SegWit v0 and Taproot v2 retain chosen change; two-input v0 deletes exactly index 1 while preserving input order, distinct sequences and locktime | Native report and retained [public vectors](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/fee-wallet/index.json) |
| Ordinary upstream fee compatibility | `wallet_bumpfee.py` exited 0 | [Result](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/upstream-wallet-bumpfee-result.json), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/upstream-wallet-bumpfee.log) |
| Private-PSBT regression on the new source | 24 true check entries including aggregate completion; current fee option refusal replaces the historical blanket refusal assertion | [Regression report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/psbt-regression-report.json), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/psbt-regression.log) |
| Independent public-byte recheck | 16 vectors, three complete fee comparisons, six funded/signed pairs and four real hybrid bindings passed | [Independent report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/independent-vector-validation.json) |
| Consolidated Python suites | 193 standard-library cases and 30 real cryptographic/state cases passed | [Suite results](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/fee-python-suite-results.json) |

The native fee run exercises missing fee/index, non-owned fee source, output
overrides, disallowed replacement flag, insufficient or over-limit fee, unchanged
protected fields, unsigned state, stale/confirmed originals and wrong/inactive
context. It separately observes actual replacement admission and mining, then
checks the resulting chain after reindex. All owned nodes were stopped. The two
new native unit cases address domain mismatch, missing private options and absent
original mempool presence. Both passed inside the three-case fee-bumper suite.
The two local test literals were corrected from `const` to `constexpr` after the
first build attempt failed; only test declarations changed, and hashes of the
daemon, CLI and utility used by the functionals remained identical afterward.

The three observed fee changes are 348→1,740 sat, 328→1,640 sat and 484→2,520 sat.
The last case uses original input vouts in order `[3, 2]`, sequences
`[0xfffffffc, 0xfffffffd]` and locktime 101. Its higher-fee request also refuses
insufficient designated change even when the wallet has other confirmed outputs.

The exact native RPC proposals are saved independently. The raw Taproot proposal
has witness-only input values; complete offline fee comparisons use containers
enriched with the known local funding transaction. The enrichment changes its
container bytes but preserves unsigned intent. The other native proposals
already have complete txid-bound input values. The offline recheck neither reruns
nodes nor independently establishes current UTXO state, owner-script validity or
the full Merkle proof.

The old intent advisory fails against the changed Taproot intent. The fresh
certificate verifies before and after owner signing, and a separate transaction
commits its exact bytes. The native scenario verifies the anchor's proof and
active-chain placement after reindex; the independent pass checks exact bytes,
one matching `NZAR` output and the recorded proof-header link. The original and
fresh certificates use separate generated demo registries. This does not prove
persistent independent human membership, model execution or any physical claim.

Fresh advisory authentication binds the replacement's unsigned-intent digest;
it does not automatically attest the independent fee-comparison report or caps.
The default ALL/DEFAULT owner-signature failures exercised by the native scenario
must not be generalized to all inherited sighash modes. No public-chain or
wallet-recovery authority follows from any of these observations.

This is a focused local source/design review, not a public security audit. The
execution record distinguishes reviewed requirements, native observations and
offline evidence and keeps remaining coverage gaps explicit.


## K. Independent fee reviewer

This record is an operator reference for selecting a trusted original and evaluating the replacement under explicit limits.

**Primary source:** [docs/FEE_REVIEW_TOOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_REVIEW_TOOL.md). Source SHA-256: `40af3602a6d52ba40775e6c07b9f7fd1505076e371948ab3d41c30dac180d29e`.

`fee_review.py` compares an independently selected original private PSBT with an
unsigned replacement proposal. It reuses the unchanged bounded
[`psbt_review.py` inspector](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_REVIEW_TOOL.md), then applies the narrower
`same-inputs-one-change/v1` comparison profile.

The helper is read-only. It never creates a transaction, selects coins, generates
keys, signs, contacts a node, executes scripts, broadcasts or executes NAZA. A
complete result means that the selected offline byte/evidence predicates passed.
It is not owner authorization or a claim of native mempool acceptance.

### Explicit trust inputs

The caller must independently select all of the following:

| Input | Purpose |
| --- | --- |
| Complete-manifest digest | Selects the intended H/F/C context and launch rules |
| Original unsigned-intent digest | Prevents a proposal sender from substituting both the original and replacement transaction being compared |
| Original change index | Identifies the one original output allowed to fund the fee increase |
| Maximum additional fee, in satoshis | Bounds the decrease in that selected output |
| Maximum total replacement fee, in satoshis | Separately bounds the new absolute fee when it is supported by supplied previous transactions |

The helper cannot authenticate how those values were chosen. In particular,
script shape, a PSBT derivation field, a matching address or an output's position
does not establish change ownership. The native wallet has its own ownership
check, while this offline tool records `change_ownership_verified: false`.
Selecting the wrong original change index is a caller trust error; the helper
must not guess a different one from a received proposal.

The original input is a private PSBT, which may already contain owner signature
or final fields. A signed raw network transaction is not a supported original
input to this helper. Its unsigned intent is reconstructed from the private
container rather than inferred from a raw transaction without its input evidence.

### The accepted comparison profile

Both containers must pass the underlying private v0/v2 inspector using the same
independently expected manifest digest. Their full H/F/C contexts must match.
An original v0 container and a replacement v2 container, or the reverse, are
eligible when their reconstructed transactions meet the remaining rules.

The comparison requires:

1. The original unsigned-intent digest equals the separately expected value.
2. Transaction version, actual locktime and chain identity remain unchanged.
3. Input outpoints, order and actual sequences remain exact. Adding, dropping or
   reordering inputs is outside this review profile.
4. The selected original change output is reduced at its **same index**, keeping
   its script exact, or is removed entirely.
5. Every other output keeps its amount and script. Positions stay exact when
   change remains; removal shifts later outputs down by one, preserving the
   recipients' relative order and multiplicities.
6. The output reduction is strictly positive and within the additional-fee cap.
7. The proposal has no known partial signatures, final script fields, Taproot
   signatures, MuSig2 public nonces or MuSig2 partial signatures.
8. The reconstructed replacement intent differs from the original intent.

There is no heuristic change matching. Equal script/value pairs at different
indexes do not permit changing an undeclared output. Retained change relocation,
output overrides, new recipients and coin selection that adds another input are
refused by this profile, even if a broader native transaction construction could
be valid.

Input/output counts must be nonempty for this comparison. The underlying parser
also rejects malformed encoding, wrong context, duplicate inputs, inconsistent
supplied previous transactions and out-of-range monetary amounts. It retains its
existing 8 MiB container bound and narrower structure limits; the helper does not
remove or expand those limits.

### Fee evidence and deterministic outcomes

For exactly the same inputs, the output reduction is the arithmetic additional
fee, conditional on the transactions being valid. It can be calculated without
knowing the absolute input values:

```text
additional_fee = original_output_total - replacement_output_total
               = original_selected_change - replacement_selected_change
```

The helper separately treats absolute fee values. A complete supplied previous
transaction is hashed by the independent parser and must match the input txid
and referenced output. Witness-only values remain unverified. Conflicting
previous-output claims in the two containers are rejected, including when one
or both claims are witness-only.

For a complete result, **each container** must carry full txid-bound input-value
evidence for every input. This profile does not silently borrow a full previous
transaction from the other container or join two partially supplied sets of
evidence. Missing evidence remains explicit even when a different application
could obtain the missing transactions from its own validated node.

| Outcome | Meaning | CLI exit |
| --- | --- | --- |
| `FEE_REPLACEMENT_REVIEWED` | Structure, selected comparison and both fee caps pass; each container has complete txid-bound input values | `0` |
| `INCOMPLETE_FEE_EVIDENCE` | The restricted comparison and additional-fee cap pass, but at least one container lacks a complete set of bound input values | `2` |
| `FeeReviewError` / refusal | Malformed context, substituted original, changed recipients/inputs, conflicting evidence, retained signing state, cap violation or another out-of-profile proposal | `1` |

An incomplete report has `passes_selected_review_policy: false` and
`approved: false`. Any unavailable absolute fee remains `null`; a total-fee cap
check remains `null` when the replacement's fee is unavailable. A known
replacement fee exceeding the cap is refused even if original evidence is
incomplete.

In a complete report, `approved: true` is explicitly scoped to these offline
predicates. Spending, consensus, owner-authorization and broadcast authority all
remain false. The computed absolute fees are conditional on chain and spend
validity. The inspector does not calculate a final signed virtual size, fee rate,
dust decision, incremental relay requirement or current replacement eligibility.
A zero-valued retained change output can satisfy the byte comparison while
native dust policy rejects it; native admission remains a separate requirement.

### API

```python
from pathlib import Path
import fee_review
import split_manifest

manifest = split_manifest.load_manifest(Path("manifest.json"))
result = fee_review.review_binary(
    Path("original.lpsbt").read_bytes(),
    Path("replacement.lpsbt").read_bytes(),
    manifest,
    expected_manifest_digest=trusted_manifest_digest,
    expected_original_intent_digest=trusted_original_intent,
    original_change_index=selected_change_index,
    maximum_additional_fee_sats=selected_additional_cap,
    maximum_total_fee_sats=selected_total_cap,
)
```

`review_base64` has the same arguments and accepts canonical single-line base64
strings or bytes, with at most one final LF or CRLF. Both forms produce the same
report for the same decoded containers. Fee caps must be actual positive
integers within the inherited money range; booleans, floats and strings are not
accepted as integer trust inputs.

The report includes original/replacement container identities, unsigned-intent
digests, unsigned transaction IDs, PSBT combination IDs, change details, fees,
checks, limitations and authority flags. Version-2 combination IDs normalize
input sequences in the inherited format and are not used as the original-intent
trust pin. Actual sequences participate in this comparison and the intent digest.

### Command-line use

From the project root, with independently selected values substituted for the
uppercase placeholders:

```bash
python3 fee_review.py \
  --original original.lpsbt \
  --replacement replacement.lpsbt \
  --encoding binary \
  --manifest manifest.json \
  --expected-manifest-digest TRUSTED_MANIFEST_DIGEST \
  --expected-original-intent-digest TRUSTED_ORIGINAL_INTENT \
  --original-change-index 1 \
  --max-additional-fee-sats 10000 \
  --max-total-fee-sats 20000 \
  --output fee-review.json \
  --human
```

The amounts and index above are illustrative inputs, not recommended fee
settings. `--output` writes JSON even with `--human`; standard output becomes a
short human-readable summary. An incomplete review still produces its explicit
report, then exits with code 2. Existing output files and symlinked input/output
path components are refused. Publication uses the inspector's exclusive atomic
file creation and mode `0600`. Neither input file is modified.

### Report identity and NAZA acknowledgement

The fee-review subject digest binds the exact original/replacement review
subjects and the selected policy, including both caps and the change index:

```text
SHA256(
  "BitcoinInnovationLab/LPSBT/FeeReview/v1\0" ||
  canonical_json({
    "original_review_subject": original_exact_container_review_subject,
    "replacement_review_subject": replacement_exact_container_review_subject,
    "policy": selected_policy
  })
)
```

The canonical JSON rules are UTF-8, sorted keys, compact separators and no
nonfinite numbers. This digest records what was compared and under which limits;
it does not itself authenticate a reviewer or an owner.

A genuine fee change changes the unsigned intent. A NAZA acknowledgement bound
to the selected original intent therefore does not apply to the replacement
intent. The report makes that relationship explicit but does not authenticate
any certificate. A fresh acknowledgement must pass the separate
[`psbt_advisory.py` binding verifier](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_ADVISORY.md) for the replacement intent.

The proposal profile removes or refuses existing signing state and uses a fresh
owner signing workflow. This is not a claim that every old Bitcoin signature
becomes cryptographically invalid: a signature's coverage still depends on its
actual sighash mode and spending conditions. The review creates no owner
signature, recovery key or replacement permission.

### Validation scope

The focused helper suite contains 24 tests covering v0/v2 representations,
trusted-original substitution, exact input/output preservation, duplicate output
indexes, removal, separate fee caps, full/partial/missing/conflicting input
evidence, unsigned proposal state, advisory-intent change, canonical base64 and
exclusive CLI behavior. These tests passed locally. Native integration and
retained-vector validation results are recorded separately in the current
milestone's execution evidence; this document does not infer them from the
helper's unit tests.

The successful native run retained 16 containers: ten v0 and six v2. A separate
pass freshly reconstructed every binary/base64 container and matched the saved
review, reran the three fee comparisons using their recorded original-intent
pins and caps, and checked six funded/signed intent pairs. The observed
conditional fees were 348 to 1,740 satoshis for the SegWit case, 328 to 1,640 for
Taproot, and 484 to 2,520 for the two-input change-removal case.

The exact native Taproot proposal lacked complete full-transaction evidence for
the offline fee calculation. Adding the validated funding-transaction bytes to
the separately retained review container changed its exact hash and preserved
its unsigned intent. The two native v0 proposals already carried complete input
evidence. This distinction is recorded rather than attributing the enriched
container's evidence to every native RPC response.

That independent pass also verified four real hybrid bindings, rejected the
original certificate for the changed replacement intent, and checked the exact
certificate-file hash, anchor output and proof-header linkage at the recorded
height 105. Current chain state, owner-script execution and the full Merkle proof
were not rerun by the offline pass; those checks belong to the native scenario.
See [independent vector validation](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/independent-vector-validation.json)
for exact source hashes and the complete evidence boundary.


## L. Owner-opt-in recovery protocol

This is the exact delayed recovery spending profile. The funding-relative delay and the absence of owner priority are intentional and must remain visible.

**Primary source:** [docs/RECOVERY_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/RECOVERY_PROTOCOL.md). Source SHA-256: `c79b683f3d590d63851f24e75da4898f22ff33a9fff400def1042a752c0f3498`.

### Status and scope

This phase adds an explicit owner-opt-in recovery profile to the existing private
history-preserving regtest split. It uses the already deployed SegWit v0,
Miniscript, `CHECKSEQUENCEVERIFY` and relative-locktime rules in the pinned
Bitcoin Core source. It introduces no fifth native patch, new opcode, new block
validity rule, genesis, monetary rule or reviewer privilege.

The profile, inspector and controller are implemented. The canonical native run
passed with 29 true check entries, and the current standard-library suite passed
227 tests. Independent post-run inspection rechecked 19 retained containers and
six proposal reviews. [VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/VALIDATION.md) identifies the actual records
and distinguishes current execution from preserved historical test results.

Earlier phase-specific protocols remain applicable: [SPLIT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_PROTOCOL.md)
defines activation and replay separation; [PSBT_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_PROTOCOL.md)
defines the private transaction containers; [FEE_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_PROTOCOL.md)
defines the separately bounded fee-replacement workflow.

### 1. The output that the owner chooses

The owner selects one immediate spending key `O`, three ordered recovery keys
`R1`, `R2`, `R3`, and a block delay `D`. The exact public descriptor profile is:

```text
wsh(or_i(pk(O),and_v(v:older(D),multi(2,R1,R2,R3))))
```

All four keys must be distinct, valid compressed secp256k1 public keys. Opposite
SEC parities of the same x coordinate also cannot occupy different roles: knowing
one of those private scalars supplies the other. This structural check still
cannot prove independent custody or rule out other related-key knowledge. The
ordering of the three recovery keys is explicit and preserved; the profile does
not silently sort them. `D` is an integer from 1 through 65,535, measured in
blocks. Time-based encodings, disabled relative locks, zero delay, extended keys,
wildcard derivation, arbitrary threshold values and arbitrary scripts are outside
this deliberately small profile.

The descriptor commits to a native P2WSH witness script with the following
operations. `VERIFY` is intentional: this is the script emitted by this exact
Miniscript expression, rather than a different equivalent template using `DROP`.

```text
IF
    <O> CHECKSIG
ELSE
    <D> CHECKSEQUENCEVERIFY VERIFY
    2 <R1> <R2> <R3> 3 CHECKMULTISIG
ENDIF
```

The script hash and scriptPubKey can be independently derived from these public
parameters and compared with the funding output. The policy document derives a
stable policy digest without embedding a chain identity. The review separately
requires the independently selected manifest and policy digests. Those digests
are application identities. The witness script and its address encode the keys
and delay; they do not themselves encode the fork identity or policy-document
digest. Existing fork transaction and signature domains supply chain separation.

#### Opt-in is an on-chain funding decision

The conditions govern only outputs that actually pay the selected witness-script
hash. Funding such an output is the owner's deliberate opt-in. An advisory
certificate, policy JSON file, imported descriptor or new software version cannot
retroactively add this recovery branch to another output. Existing inherited
coins keep their actual spending scripts until a valid owner-authorized
transaction moves them.

Two of the three recovery keys gain a real delayed spending right over the opted-in
output. Merely calling them recovery keys does not prove who holds them, how they
were generated or whether their custody is independent. Distinct public keys are
not evidence of distinct people.

### 2. Exact spending paths

#### Immediate owner path

The owner can spend by supplying a valid signature under `O` and selecting the
first branch. This branch contains no relative timelock. The bounded proposal
profile uses transaction version 2, locktime zero and input sequence
`0xfffffffd` for this path. These exact construction choices are application
restrictions; other transactions can satisfy the actual script under the
inherited consensus rules.

The final witness for this template has the owner signature, a minimal true
selector and the exact witness script. Native validation determines whether the
signature and complete transaction satisfy the current chain rules.

#### Delayed recovery path

The delayed path requires valid signatures corresponding to two distinct keys
from the committed recovery set, the false branch selector, and satisfaction of
both CSV and the transaction's relative locktime. The `CHECKMULTISIG` dummy stack
element must be empty under the inherited rules. The bounded proposal uses
version 2, locktime zero and sequence exactly `D` on its one input.

For an output confirmed at height `h`, the first candidate block satisfying this
block-based delay is:

```text
first_eligible_block_height = h + D
```

The mempool evaluates a transaction for the next candidate block. Thus at tip
height `h + D - 1`, the transaction can satisfy this particular relative-lock
condition for next-block inclusion. Other script, consensus and node-policy
conditions must still pass. Counting confirmations without stating the candidate
block height invites an off-by-one error.

The clock starts with the output's confirmation in the active chain. It does not
start when an owner loses a key, a NAZA result changes, a recovery request is
published, or an operator notices an incident. A block delay has no exact
wall-clock duration. An unconfirmed funding transaction does not establish a
past confirmation height.

#### No owner-loss detector or cancellation window

After maturity, the recovery quorum may spend even if the owner still controls
`O`. Both branches remain available. This design does not give the owner priority,
require recovery-key holders to prove loss, or create a separate challenge period
after a recovery attempt begins. Conflicting owner and recovery transactions
spend the same outpoint; native admission, mining and the selected chain determine
the outcome under the existing rules.

Before the recovery path matures, a valid owner spend can move the coin to new
conditions. Doing so requires an actual accepted transaction; local cancellation,
descriptor deletion or certificate revocation does not revoke an already funded
script. A new output receives its own confirmation age. Neither key rotation nor
renewal happens automatically.

### 3. Authority and authenticated inputs

| Actor or input | Authority in this profile |
| --- | --- |
| Owner key `O` | Immediate spending right for the opted-in output |
| Any two committed recovery keys | Delayed spending right once the script and relative-lock conditions are satisfied |
| Full nodes | Enforce the existing fork rules and inherited script/transaction conditions |
| Miners | Propose blocks under the inherited proof-of-work rules |
| Policy author or inspector | Describe and compare selected public parameters and transaction bytes |
| NAZA producer or advisory reviewer | Authenticate or discuss a scoped advisory statement under separately selected advisory keys |
| Imported descriptor | Inform wallet recognition and signing; importing it does not authorize a spend |

Recovery keys and advisory-reviewer keys have separate roles. A reviewer obtains
no recovery right merely by belonging to an advisory registry. Anyone appointed
to both roles has only the rights independently granted to each selected key.

The owner or reviewing application must select the expected manifest and policy
digest independently of the incoming proposal. Otherwise, an incoming package
could simply replace both the declared policy and the transaction. For a bounded
spend comparison, the expected outpoint, path, destination and maximum fee must
likewise be selected outside the proposal.

Missing owner or recovery signatures never acquire authority from a review
result. Missing advisory evidence has no transaction-validity effect. An invalid,
expired or conflicting advisory can be refused by its existing application
verifier without freezing the output or altering either spending branch.

#### Recovery-key membership and disagreement

Membership is the ordered set of three keys committed in the funded script. There
is no dynamic registry lookup, remote membership API or emergency engineer
override during consensus validation. Two keys can authorize a valid mature
recovery spend; one key cannot. A disagreement that prevents a quorum leaves
that branch unsatisfied. The owner branch retains its existing condition.

Changing the recovery membership or delay requires spending the output to a new
script using a currently valid branch. There is no separate administrative
recovery power over an output whose actual branches cannot be satisfied.

### 4. Private PSBT workflow and branch interpretation

The profile uses the existing `lpsb` private-container dialect in versions 0 and
2. The configured manifest context, fork signing domain and native eligibility
checks remain applicable. An ordinary PSBT reader or unchanged hardware signer
is not assumed to understand that dialect.

The native workflow imports the same public descriptor into a watch-only wallet
and matching partially private descriptors into the separate local signer
wallets. Each signer wallet receives only its own selected signing key for this
demonstration. The descriptor is fixed and imported inactive; there is no ranged
address-generation policy in this increment.

Native partial signing, combination and finalization are separate steps. The
recovery demonstration must use recovery-key signatures without supplying an
owner signature and must inspect the final witness selector. The owner example
must likewise inspect its actual selector. A native finalizer may choose the
smaller satisfiable owner branch when enough signing data for multiple branches
is present.

An unsigned transaction does not contain its final witness branch selector.
Consequently, an offline request labeled `recovery` is a selected construction
policy; it does not establish which branch will later appear in the final
witness. Sequence `D` is also compatible with an owner-branch spend after the
transaction-level relative lock matures. Actual witness interpretation and
signature validation belong to the native completed transaction.

#### Advisory binding remains an exact-intent statement

The existing NAZA advisory verifier binds an unsigned transaction intent under a
selected manifest and reviewer registry. That digest includes the actual
sequence, inputs and outputs, but it is not a signature over every accompanying
policy document, branch request, current-chain observation or fee-review report.

Owner/recovery signatures can be added without changing unsigned intent. The
existing advisory can then remain bound to that same intent. A changed
destination, fee or sequence changes the intent and requires its own matching
acknowledgement if the application wants one. An intent acknowledgement does not
prove the recovery path is mature, that an owner has lost access, or that a final
witness used the requested branch.

The demonstration's advisory payload must retain its actual provenance label.
Real hybrid reviewer signatures over `SIMULATED` data authenticate a scoped
test statement; they do not establish original-model execution, prediction
accuracy or physical nonlocal effects.

### 5. Evidence and deterministic refusal

The implemented offline inspector is a bounded parser and policy comparison tool.
Its proposal profile is a one-input, one-output sweep with transaction version 2,
locktime zero, the exact sequence for the selected branch, and a positive output
amount at the independently selected destination script. It requires the exact
policy witness script and refuses a redeem script, known signature/final fields,
MuSig2 nonce state, nonzero v2 transaction-modifiable flags, and a declared
sighash other than `SIGHASH_ALL`. An absent sighash declaration remains permitted.
Opaque metadata is retained and explicitly unverified.

A full
funding transaction whose computed transaction ID matches the selected outpoint
can establish the referenced script and amount as a byte-level relationship.
It does not establish active-chain inclusion, current unspent status or a funding
height. Witness-only UTXO assertions do not supply that same full-parent binding.

The inspector requires complete funding evidence for an approval. Missing full
parent data or witness-only value evidence produces `INCOMPLETE_RECOVERY_EVIDENCE`
with approval false and absolute fee unavailable. Contradictory full parent and
witness-output claims are refused. A complete review computes the conditional fee
and compares it with the independently selected positive integer maximum. It
does not estimate a fee rate or enforce native relay policy.

| Review result | CLI exit | Meaning |
| --- | ---: | --- |
| `RECOVERY_PROPOSAL_REVIEWED` | 0 | The restricted offline byte/evidence predicates passed |
| `INCOMPLETE_RECOVERY_EVIDENCE` | 2 | Required absolute-fee evidence is missing; approval is false |
| Refused policy or proposal | 1 | A parsing, trust, profile, script or fee-cap condition failed |

No result is a consensus approval or a signature. The report explicitly leaves
executed branch and maturity unverified, sets earliest recovery height to unknown,
and confers no spending, consensus, owner-authorization or broadcast authority.
It does not accept an unauthenticated claimed funding height and relabel it as
verified maturity.

#### Public helper interface

`recovery_policy.py` exposes `make_policy(owner_pubkey_hex,
recovery_pubkeys_hex, delay_blocks)`, `digest(policy)` and
`verify_policy(policy, expected_policy_digest)`. Public policy serialization is
strict and canonical for hashing. The generated descriptor has no checksum;
native descriptor tooling adds its checksum before import. No private key is
generated or used by the helper.

`review_binary` and `review_base64` receive the container, manifest and policy,
plus mandatory keyword arguments `expected_manifest_digest`,
`expected_policy_digest`, `expected_outpoint`, `destination_script_hex`,
`requested_branch` and `maximum_fee_sats`. The review subject binds the exact
underlying container review and all these selected predicates. The unsigned-intent
digest remains separately available for the existing advisory workflow.

The command-line `build` operation writes a new policy file from four public keys
and the selected delay. `review` requires those same explicit trust choices and
supports binary or canonical base64 containers. Output files are newly created;
existing files and symlink paths are refused by the existing file helpers.

| Case | Required outcome |
| --- | --- |
| Expected policy, outpoint, destination and fee limits match a structurally valid proposal | Report only the bounded predicates actually checked |
| Supplied policy or manifest differs from the independently selected digest | Refuse |
| Duplicate or invalid public key, unsupported delay, threshold or descriptor | Refuse the bounded policy |
| Funding output script differs from the derived P2WSH script | Refuse |
| Proposal changes selected input, destination or fee beyond its cap | Refuse |
| Missing required full funding transaction | Explicit incomplete evidence; no complete approval |
| Conflicting previous-output data | Refuse |
| Requested recovery sequence has disable/type flags, differs from `D`, or uses an unsupported transaction version | Refuse the bounded proposal |
| One recovery signature | Cannot satisfy the two-key native recovery branch |
| Valid recovery signatures before candidate height `h + D` | Native relative-lock rejection |
| Valid recovery signatures at or after candidate height `h + D` | Eligible for this timelock condition; other native checks still apply |
| No NAZA certificate | No change to script validity |
| A NAZA certificate with missing spending signatures | No spending authority is supplied |
| Owner and recovery parties propose conflicting spends after maturity | No administrative tie-break or owner-priority rule; existing node/chain rules apply |

### 6. Reorganizations and retained evidence

Maturity is a property of the observed active chain. A reorganization can move or
remove the funding confirmation, invalidate a spending block, or lower the
candidate height enough to make a formerly eligible recovery transaction
premature. The witness and advisory bytes do not change that fact.

The native test exercised rejection before maturity, admission at the boundary,
and loss/recovery of eligibility across a controlled local chain rollback. It
reconfirmed the same funding transaction at a later height, observed the new
boundary, and checked all five spending cases after reindex. These are observed
script/chain results in the private test, rather than a claim about any real-world
owner losing access.

Recorded heights, proofs and transaction IDs belong to the demonstration chain
at the observed moments. Offline revalidation of those files cannot establish
the current state of a running node. Raw run evidence and independent recomputed
reports should remain separate and retain their provenance.

### 7. Deliberate limits

This profile adds no post-quantum spending signature. Both the immediate and
delayed branches use inherited secp256k1 signing conditions. The separate
Ed25519/ML-DSA advisory profile does not replace those conditions or establish
whole-chain quantum resistance.

The profile also supplies no covenant restricting where a valid recovery quorum
may send coins, no automatic vault, no alert service, no owner-loss detector, no
independent-human custody guarantee, and no guaranteed cancellation period after
maturity. Destination restrictions in an offline reviewer are application
choices; the committed script itself permits any destination allowed by a valid
spending transaction and its signatures.

The executed environment remains private regtest. Public deployment, independent
custodian operations, hardware/external signing, mainnet-history replay, and
production backup/recovery procedures need separate specifications and evidence.

### 8. Observed implementation results

The canonical controller-driven run used the unchanged fee-stage binaries.
It funded five outputs at height 104 with delay six. Owner v0/v2 spends initially
confirmed at 105. Recovery v0/v2 spends failed for candidate height 109, passed
for 110 and were mined there. One signer and a duplicate of the same partial
remained insufficient; two different committed recovery signers completed the
recovery witnesses. Only one of the three possible two-key combinations was
exercised natively.

A pending third recovery spend left the mempool when the funding block was
invalidated. The same funding transaction reconfirmed at 105, moving recovery
eligibility to 111. All five spending cases were confirmed after reindex at final
height 112. A competing owner-signed alternative remained eligible after recovery
maturity but was not broadcast. Every exercised sweep paid 1,000 sat; that fixture
amount is not a recommended fee for another transaction or chain.

The public evidence retains 19 containers (six v0 and thirteen v2), six complete
proposal comparisons, and the separate intent certificate/commitment. Independent
post-run inspection rechecked six unsigned/signed intent pairs, three partial-key
combination groups, six raw sweep witness shapes and two actual hybrid advisory
bindings. It did not repeat native owner-script execution, current maturity or
full Merkle-proof verification; those results are attributed to the native run.

The 227 standard-library tests include 22 new policy and 12 controller cases.
Earlier 30 cryptographic unit/state tests and 11 native CTest suites remain
historical phase-4 results and were not rerun here. Fresh hybrid authentication
was exercised in the current native and independent post-run workflows. Exact
source/run identities and local proof receipts are in
[native-recovery/](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery), with portable examples under
[examples/recovery-wallet/](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/recovery-wallet).

### Primary technical references

- [BIP68](https://bips.dev/68/): block-based relative locktime and candidate-height calculation.
- [BIP112](https://bips.dev/112/): CSV checks and confirmation-relative spending paths.
- [Pinned Miniscript implementation](https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/src/script/miniscript.h): exact script construction and satisfaction.
- [Pinned wallet Miniscript tests](https://github.com/bitcoin/bitcoin/blob/f0de87f040621468b956f01f526a43a010310501/test/functional/wallet_miniscript.py): imported descriptors, partial signing and finalization.
- [Bitcoin Core `importdescriptors`](https://bitcoincore.org/en/doc/32.0.0/rpc/wallet/importdescriptors/): native descriptor import interface.
- [Bitcoin Core `walletprocesspsbt`](https://bitcoincore.org/en/doc/32.0.0/rpc/wallet/walletprocesspsbt/): separate update/sign/finalize controls.


## M. Recovery source review

The review records exact script and policy construction, distinction between requested and executed branch, and negative cases.

**Primary source:** [docs/RECOVERY_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/RECOVERY_REVIEW.md). Source SHA-256: `4414e52d81545ca021ece7da3f9868ba66ae0969c0887a2059d4d1e8a953554d`.

### Review status

Focused read-only review of the public policy inspector, controller and native
integration scenario is complete. The canonical controller-driven native run
passed, as did 227 standard-library tests and the independent retained-vector
verification. No unresolved actionable defect was identified within this review
scope. The result is attributed to the exact recorded sources and local evidence,
not a broader public consensus or custody audit.

The project retains the four existing native patches and the fee-stage source
lock. The recovery increment consists of an independent bounded policy inspector, an
isolated native integration scenario and a source/run controller.
No new opcode or consensus patch is required for the selected existing-script
profile.

### Selected profile and rationale

The public descriptor is:

```text
wsh(or_i(pk(OWNER),and_v(v:older(DELAY),multi(2,R1,R2,R3))))
```

It provides one immediate owner path and a two-of-three delayed recovery path.
The small fixed profile makes key roles, threshold, delay, script construction and
proposal comparison inspectable. P2WSH avoids introducing another signing
algorithm or an implicit Taproot internal-key path into this increment. The
existing native Miniscript implementation recognizes these fragments and the
pinned wallet tests exercise their import, signing and satisfaction components.

The native compiler emits CSV followed by `VERIFY` for `v:older`, so the
independent constructor must match those exact bytes. A script using `DROP` can
have similar spending semantics but has a different hash and is outside this
exact profile.

### Required authority distinctions

1. Funding the matching P2WSH output grants the committed recovery quorum a real
   delayed spending right. A policy declaration alone does not change coins.
2. Advisory reviewer membership and recovery-key membership are independent.
3. Distinct public keys do not prove distinct people or independent custody.
4. A destination and fee limit selected in a reviewer are not covenants in this
   script. A valid recovery quorum can sign other destinations under the actual
   script's conditions.
5. The owner retains the immediate branch after maturity, while the recovery
   quorum also gains a usable branch. There is no priority or new cancellation
   period for the owner.
6. The timelock measures confirmation age, not inactivity, loss, alert time or
   model output. Funding height `h` and block delay `D` give candidate height
   `h + D`; mempool eligibility is checked for the next block.

These facts should be stated next to any user-facing recovery claim. Calling the
profile a vault, a post-quantum wallet, or automatic lost-key recovery would imply
properties it does not provide.

### Implementation inspection

The following areas were reviewed in the implemented sources and observed
records. The table identifies the conditions inspected; [VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/VALIDATION.md)
separates offline checks from native execution and historical gates.

| Area | Reviewed condition |
| --- | --- |
| Policy parser | Exact schema, bounded types, no booleans accepted as integers, valid distinct compressed points, explicit recovery order, delay 1..65,535 |
| Deterministic identity | Stable canonical policy representation; independent manifest/policy expectations; descriptor/script derivation agree |
| Script consistency | Native generated script, independent generated script and actual funding script match |
| Proposal trust | Expected original outpoint, destination, branch and fee cap are independently supplied |
| Transaction profile | Private context, version, locktime, exact input/output count and branch-specific sequence checked |
| Evidence | Full parent txid binds selected amount/script; missing evidence stays incomplete; contradictory claims are refused |
| Signing state | An unsigned review does not silently approve existing signatures, final witness fields or opaque signing-state substitutions |
| Branch meaning | Requested branch is distinguished from the actual final witness selector |
| Native signing | Each test wallet contains only its own selected private signing key; partials combine without changing intent/context |
| Maturity | Before-boundary refusal and first-eligible-candidate acceptance use native mempool/block validation |
| Reorganization | Losing sufficient active-chain age removes eligibility; restoration and reindex are attributed to the exact run |
| Advisory | Certificate binds its actual unsigned intent; no assertion that it also attests policy, branch, age or fee cap |
| Authority flags | Offline reports supply no spending, freezing, consensus or native admission authority |
| Reproducibility | Existing native source lock/binary identity preserved; new harness/controller identities verified |
| Evidence publication | Public data only; no retained operational key material, cookies or wallet databases in the run bundle |

### Negative cases that matter

The core negative cases are unavailable quorum, early recovery, wrong sequence
flags or delay, substituted policy/manifest/outpoint/destination, conflicting
funding evidence, insufficient fee evidence, and actual maturity loss after a
local chain change. A test that merely changes a policy field and compares its
hash is not a substitute for proving native script or relative-lock refusal.

A one-key partial PSBT can legitimately contain a valid partial signature while
remaining incomplete. The test should distinguish that state from invalid
signature data. Conversely, finalization alone is not proof of maturity: it can
assemble a valid script satisfaction before the referenced output has reached
its required age. Native admission supplies the separate temporal check.

After the threshold is met, the final witness must be examined to establish that
the demonstrated transaction actually used the delayed branch. Merely setting a
relative sequence or asking the reviewer for `recovery` does not select that
branch on-chain.

### Execution and findings

The implemented helper uses the exact selected Miniscript script bytes, including
CSV followed by `VERIFY`; rejects invalid/duplicate/opposite-parity key roles;
requires explicit expected policy and manifest digests; and preserves the caller's
ordered keys. It requires exact outpoint, output script, branch-specific sequence,
version and locktime, with full-parent evidence for conditional fee approval.
Missing evidence stays incomplete and conflicting evidence is refused. Known
signature/final/nonce state is refused; opaque metadata remains explicitly
unverified. The CLI shares these trust inputs and refuses existing outputs.

The controller checks the exact 12-helper lock and preserved fee-stage source,
fixes native build/binary paths, refuses existing report companions, and compares
source and executable identities before/after the run. Its final result gate
requires six named reviews with matching policy, version and branch metadata,
false authority/maturity claims, exact observed maturity arithmetic, node cleanup,
and the requested advisory-to-recovery-intent binding.

The native harness demonstrated true owner and false recovery witness selectors,
incomplete single/duplicate partials, two different recovery signatures, refusal
before the candidate-height boundary, admission/mining at the boundary, and a
moved boundary after funding reconfirmation. Native version-one, short and
disabled-sequence variants reached CSV locktime refusal. The time-type variant
was refused at the earlier BIP68 gate; this is not claimed as observed CSV
type-check coverage. The owner's mature alternative was checked but not broadcast.

The canonical run recorded 29 true check entries and five spending cases
confirmed after reindex. The 227-test standard-library suite includes 22 policy
and 12 controller cases. Independent post-run inspection matched all 89 indexed
public files to the original run and rechecked 19 containers, six proposal
reviews, six unsigned/signed intent pairs, three partial-signature groups, six
raw sweep witness shapes and two real hybrid advisory bindings.

That post-run inspection checked the exact certificate hash, one matching
zero-value `NZAR` output and the recorded proof-header hash. It did not repeat
ECDSA script execution, active-chain/maturity checks or full Merkle verification;
those belong to the native run. Source paths and method are retained in
[native-recovery/independent-vector-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/independent-vector-validation.json).

Early harness development corrected its framework mining call and explicit
wallet reload after restart. These corrections changed no native code. The final
controller run used the sealed helper lock and unchanged phase-4 binaries. Earlier
30 cryptographic unit/state tests and 11 native suites remain historical phase-4
results, with fresh hybrid verification performed in the current workflows.

### Review limits

This is focused engineering review of a private development profile. It is not a
public consensus audit, independent multi-custodian operation, hardware-wallet
interoperability result or proof of cryptographic-module certification. Native
ECDSA spending, hybrid advisory authentication, offline byte comparison and live
chain admission establish different facts and must remain separately attributed.

See [RECOVERY_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/RECOVERY_PROTOCOL.md) for the exact selected semantics
and links to primary specifications and the pinned implementation.


## N. Independent recovery reviewer

The bounded one-input sweep review contract, public interface and evidence requirements are preserved here.

**Primary source:** [docs/RECOVERY_REVIEW_TOOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/RECOVERY_REVIEW_TOOL.md). Source SHA-256: `cbb83e04800e91137c87d70d5b5b9dd033a50eeadc27dcdbb9576b687e6aff60`.

`recovery_policy.py` constructs public policy data and reviews an unsigned private
PSBT against explicit caller selections. It uses the existing bounded parser in
`psbt_review.py`; that parser is unchanged. Python's standard library is sufficient.
The helper does not create private keys, sign, finalize, broadcast, query a node,
run NAZA or execute Bitcoin scripts.

### Supported policy

The fixed descriptor profile is:

```text
wsh(or_i(pk(OWNER),and_v(v:older(DELAY),multi(2,RECOVERY_1,RECOVERY_2,RECOVERY_3))))
```

It has one immediate owner branch and a delayed two-of-three recovery branch.
The owner must choose and fund this script explicitly. The helper changes no
existing UTXO and cannot grant authority over another output.

The public policy contains exactly these fields:

| Field | Required value or interpretation |
| --- | --- |
| `schema` | `bitcoin-innovation-lab/owner-recovery-policy/v1` |
| `profile` | `p2wsh-owner-or-delayed-2of3/v1` |
| `owner_pubkey_hex` | One compressed, lowercase SEC-encoded secp256k1 public key |
| `recovery_pubkeys_hex` | Exactly three public keys, preserving the caller's order |
| `recovery_threshold` | Integer `2` |
| `delay_blocks` | Integer from `1` through `65535` |
| `descriptor` | Exact derived descriptor, without a checksum |
| `witness_script_hex` | Exact minimally encoded script |
| `script_pubkey_hex` | Witness-v0 P2WSH commitment to that script |

The builder checks curve membership and canonical compressed encoding. Repeated
keys are refused, including opposite-parity compressed representations with the
same x coordinate: knowledge of one private scalar also gives its negation.
These structural checks do not establish independent key holders, unrelated key
generation, private-key possession or secure storage.

The exact script is:

```text
OP_IF
  <OWNER> OP_CHECKSIG
OP_ELSE
  <DELAY> OP_CHECKSEQUENCEVERIFY OP_VERIFY
  OP_2 <RECOVERY_1> <RECOVERY_2> <RECOVERY_3> OP_3 OP_CHECKMULTISIG
OP_ENDIF
```

`OP_VERIFY` matches the pinned native Miniscript compilation of `v:older`.
The delay uses minimal script-number encoding, including the dedicated opcodes
for values 1 through 16 and a sign-padding byte where required.

The policy digest is:

```text
SHA256(
  "BitcoinInnovationLab/OwnerRecovery/Policy/v1\0"
  || canonical_complete_policy_JSON
)
```

Canonical JSON uses sorted keys, compact separators, UTF-8 and no nonfinite
numbers. No self-digest field is embedded in the policy. Validation reconstructs
the descriptor and scripts from the keys and delay and refuses inconsistent,
missing or unknown fields. A native descriptor tool can add a descriptor checksum.

The policy script and P2WSH address do not include a chain identifier. The private
transaction context and existing fork-aware signature digest provide replay
separation. Each proposal review independently pins the full split manifest.

### Build a public policy

Supply public keys from the intended owner and recovery participants:

```bash
python3 recovery_policy.py build \
  --owner-pubkey "$OWNER_PUBKEY" \
  --recovery-pubkey "$RECOVERY_1_PUBKEY" \
  --recovery-pubkey "$RECOVERY_2_PUBKEY" \
  --recovery-pubkey "$RECOVERY_3_PUBKEY" \
  --delay-blocks 144 \
  --output owner-recovery-policy.json
```

The variables are placeholders for independently selected public keys. The
144-block delay illustrates the interface; it is not a recommended value for
another deployment. The output path must be new, and symlink paths are refused.
The file contains the policy. Standard output contains its digest, descriptor,
script commitment and output path.

Before funding, participants must check the exact script, key roles, threshold
and delay. Merely receiving a matching policy and digest from the same untrusted
sender does not establish that they are the owner's intended policy.

### Review an unsigned sweep

The review profile intentionally handles exactly one input and one positive-value
output, with no change output. The caller supplies the original outpoint, the
destination script and a maximum fee independently of the incoming proposal.

The required transaction fields are:

| Property | Constraint |
| --- | --- |
| Container | Private LPSBT v0 or v2, with full matching laboratory context |
| Transaction version | Exactly `2` |
| Locktime | Exactly `0` |
| Inputs | Exactly the caller-selected outpoint |
| Outputs | Exactly one positive-value output to the caller-selected script |
| Owner-profile sequence | Exactly `0xfffffffd` |
| Recovery-profile sequence | Exactly the policy's block delay |
| Witness script | Exact policy script, present in input metadata |
| Redeem script | Absent; this profile uses native P2WSH |
| Signing state | No known signatures, final fields or MuSig2 nonce/partial-signature state |
| Declared sighash | Absent or `SIGHASH_ALL` |
| PSBT v2 modifiable flags | Zero or absent |

Exact sequence matching refuses the relative-lock disable flag, the time-based
type flag, reserved high bits and alternate delay values in the recovery profile.
The helper does not impose these restrictions on other consensus-valid spending
workflows; they define this bounded proposal review.

```bash
python3 recovery_policy.py review \
  --input recovery-proposal.base64.txt \
  --manifest split-manifest.json \
  --expected-manifest-digest "$EXPECTED_MANIFEST_DIGEST" \
  --policy owner-recovery-policy.json \
  --expected-policy-digest "$EXPECTED_POLICY_DIGEST" \
  --expected-txid "$EXPECTED_FUNDING_TXID" \
  --expected-vout 0 \
  --destination-script "$EXPECTED_DESTINATION_SCRIPT_HEX" \
  --branch recovery \
  --max-fee-sats 2000 \
  --output recovery-review.json \
  --human
```

Every expected value is a caller selection. The sample output index and fee cap
must be replaced for the actual proposed spend. For raw private PSBT bytes, add
`--encoding binary`. The default accepts canonical single-line base64 and permits
one final LF or CRLF. A report output path must be new.

The helper API is:

```python
policy = recovery_policy.make_policy(owner_pubkey_hex, recovery_pubkeys_hex, delay_blocks)
policy_digest = recovery_policy.digest(policy)
recovery_policy.verify_policy(policy, independently_expected_policy_digest)

report = recovery_policy.review_binary(
    private_psbt_bytes,
    manifest,
    policy,
    expected_manifest_digest=independently_expected_manifest_digest,
    expected_policy_digest=independently_expected_policy_digest,
    expected_outpoint={"txid": selected_txid, "vout": selected_vout},
    destination_script_hex=selected_destination_script,
    requested_branch="recovery",
    maximum_fee_sats=selected_fee_cap,
)
```

`review_base64` accepts the same arguments with a string or bytes encoding in
place of raw PSBT bytes. Malformed or out-of-profile proposals raise
`RecoveryPolicyError`, a subclass of the existing parser's `ReviewError`.

### Missing and conflicting evidence

A full previous transaction must calculate to the selected input transaction ID,
contain the selected output and commit to the policy's P2WSH script. Its value
then supports a conditional fee calculation:

```text
conditional_fee = selected_previous_output_value - sweep_output_value
```

The fee must be nonnegative and no greater than the selected cap. The transaction
parser rejects an output total greater than the supplied full input value.

Witness-only previous-output metadata can be checked for consistency with the
policy script, but it does not independently bind the amount to the input's
transaction ID. The helper therefore never promotes that amount into a complete
fee review. A missing previous output also remains incomplete. The exact witness
script is required in all reviewed proposals.

| Situation | Result | CLI exit |
| --- | --- | ---: |
| Complete txid-bound previous output and all selected predicates pass | `RECOVERY_PROPOSAL_REVIEWED`; `approved=true` | `0` |
| Missing full previous transaction; supplied claims otherwise satisfy the profile | `INCOMPLETE_RECOVERY_EVIDENCE`; `approved=false`; absolute fee unavailable | `2` |
| Wrong trust pin, outpoint, script, destination, sequence, field shape or excessive fee | Refusal | `1` |
| Witness and full previous-output claims disagree | Refusal | `1` |

The review-subject digest binds the exact incoming container review subject and
all caller selections: manifest, policy, outpoint, destination, requested branch
and fee cap. Changing metadata or a selected cap changes that digest. The report
also retains the existing unsigned-intent digest, which stays unchanged when
only signing or other metadata changes.

Uninterpreted metadata is identified by the underlying parser and remains
unverified. Every exact container byte is bound to the review subject; metadata
is not treated as an additional spending condition or authority.

### Branch, maturity and authority limits

The requested branch is a review input. The unsigned transaction does not carry
the final witness selector. In particular, sequence `DELAY` permits both the
delayed recovery path and the immediate owner path. The final witness and native
script evaluation determine the executed path. This helper explicitly reports
`executed_branch_verified=false`.

The block-relative delay starts at the funding output's confirmation in the
currently active chain. It is not a waiting period that starts when a recovery
request or NAZA alert appears. After maturity, the committed recovery threshold
can spend even if the owner remains available; the owner and recovery group can
race to spend the same output. A reorganization can alter confirmation and
maturity. This offline helper has no authenticated chain observation and reports
no earliest recovery height or maturity determination.

`approved=true` means only that the restricted offline byte/evidence predicates
passed. It supplies no owner signature, recipient identity, unspent proof,
consensus authorization, mempool acceptance or broadcast permission.

The helper neither requires nor authenticates NAZA evidence. The existing NAZA
intent acknowledgement does not automatically cover this separate comparison's
branch selection or fee cap. Reviewer signatures cannot satisfy either spending
branch. Both branches use existing secp256k1 spending signatures; this policy
does not establish post-quantum spending security.

The native execution evidence and protocol specification document the separate
script, maturity and fork-context checks. This helper must not be used as their
substitute.


## O. Baseline validation record

Historical phase-one evidence: native build, test transfer, synthetic experiment anchor, and the three-node mesh.

**Primary source:** [docs/BASELINE_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/BASELINE_VALIDATION.md). Source SHA-256: `fc1b9ac693793b85536c83b34c41287ff7bafdbe0b04504b4770dbc946f57ff7`.

Recorded 2026-12-09. This report concerns the delivered private Bitcoin research prototype. Actual native executions are distinguished from offline tests and proposed future behavior.

### Executed results

| Check | Observed result | Evidence |
| --- | --- | --- |
| Recording retrieval | Original post resolved to its Space; full AAC recording downloaded, 2047.594667 seconds | `sources/recording-source.json` |
| Local transcription | 371 timestamped segments; 59 heuristic uncertainty flags; no human verification | `sources/recording.transcript.md`, `sources/recording.segments.json` |
| Official source | Complete v32.1 checkout at `f0de87f040621468b956f01f526a43a010310501`; exact expected patched state verified | `upstream.lock.json`, `native-build-validation.json` |
| Six-file patch | Exact fixture hashes, patch/reversal, and full-checkout verification succeeded | `tests/fixtures/upstream/`, source tests |
| Offline Python checks | **65 passed**, zero failures/skips | `docs/offline-tests.log`; breakdown below |
| Native configure/build | Full configured build exited **0** | `docs/native/native-build.log` |
| Targeted native unit suites | **6 of 6 passed**, zero failures/skips | `docs/native/native-unit.log`, `native-unit-results.xml` |
| Affected upstream functional tests | **4 of 4 passed**, zero failures/skips | `docs/native/native-functional.log`, `native-functional-results.csv` |
| Real wallet transfer | One test BTC delivered and confirmed; zero peers | `examples/native-anchor-validation.json` |
| Real record anchor | PSBT funded, signed, broadcast, mined, and inclusion verified at height 204 | `examples/anchor-receipt.json`, `native-anchor-validation.json` |
| Changed record/context | Altered record and wrong source/chain context rejected | `examples/native-anchor-validation.json` |
| Inactive block/restoration | Actual block invalidation caused verification failure; reconsideration restored successful verification | `examples/native-anchor-validation.json` |
| Final transaction chain guard | Final native transaction lookup reported active-chain membership | `examples/native-anchor-validation.json` |
| Three independent native nodes | Ring peers connected, three blocks relayed, all nodes agreed on height 3 and the same tip | `mesh-native-report.json` |
| Cleanup | Integration node stopped; all mesh processes stopped and mesh temporary directories removed | Both integration reports |
| Binary checkpoint copies | Three stripped copies passed version checks; stripped utility matched original chain parameters | `docs/native/native-checkpoint-validation.json` |

### Offline checks

The executed command was:

```bash
python3 -m unittest discover -s tests -v
```

The 65 tests comprise seven source-integrity/workflow checks, sixteen node-controller checks, eleven experiment-record checks, eleven anchor checks, thirteen mesh checks, and seven integration-cleanup checks. Controller tests use controlled subprocess/RPC substitutes; they are not counted as native executions.

They cover pinned source and patch integrity; refusal to overwrite unexpected work; task-owned state; symbolic links; loopback configuration; wrong-chain/peer rejection before mutation; initial cookie absence versus genuine authentication failure; descriptor-wallet requirements; bounded RPC calls; deterministic experiment replay; strict JSON/schema/provenance validation; external commitment mismatch; proof/block binding; exact zero-value output; active-chain and concurrent-reorganization rejection; mesh topology and ownership; and cleanup on failure.

Seven fault-injection tests were added after final review: timeout after an applied invalidation; restoration failure preserving the original error; failed shutdown with nonzero CLI exit; polling exhaustion; preexisting-node ownership; preservation of a primary test error; and confirmed shutdown after a lost stop response. The final complete offline suite passed in 0.215 seconds. Native application reports were recorded before these final cleanup-path changes; the successful application path was not rerun after that hardening.

### Native build and upstream tests

The build used Debian GNU/Linux 13 on x86_64, GCC 14.2.0, CMake 3.31.6, Boost 1.83.0 headers, SQLite 3.46.1, and glibc 2.41. CMake used `RelWithDebInfo`; GUI and IPC were disabled, and wallet support and tests were enabled. Compiler dependencies were provided locally. `native-build-validation.json` records package hashes and environment details. The build command was `python3 forkctl.py build --jobs 3`.

The selected native suites were **bip324_tests**, **blockencodings_tests**, **blockfilter_tests**, **flatfile_tests**, **net_tests**, and **serialize_tests**. All six passed with maximum parallelism two in 2.23 seconds wall time. The selected functional tests were **feature_loadblock.py**, **p2p_v2_transport.py**, **tool_utils.py**, and **tool_utxo_to_sqlite.py**. All four passed with maximum parallelism two in eight seconds wall time. Durations describe these runs only, not performance guarantees.

Equivalent selected-test commands after a normal source build are:

```bash
ctest --test-dir .work/bitcoin/build --output-on-failure -j 2 -R '^(bip324_tests|blockencodings_tests|blockfilter_tests|flatfile_tests|net_tests|serialize_tests)$'
python3 .work/bitcoin/build/test/functional/test_runner.py --jobs=2 feature_loadblock.py p2p_v2_transport.py tool_utils.py tool_utxo_to_sqlite.py
```

The original full source checkout was searched for affected magic-byte and port references; this was not a comprehensive audit of Bitcoin Core. Matching binary/text fixtures in the selected functional tests were exercised. Some generated upstream man pages and a generic configuration example still show the original P2P port; actual `bitcoin-util -regtest getchainparams` reports magic `b7c31de4` and default P2P port `28444`.

GitHub reported a valid signature on the annotated release tag. Independent local GPG verification with a separately trusted signing key was not performed. Commit/tag/object checks and file hashes establish the exact selected source under that trust boundary.

### Native application evidence

The final recorded application run started from an empty task-owned regtest chain. The transfer mined 101 maturity blocks and one confirmation, reaching height 102. The anchor then mined another 101 funding blocks and one confirmation, reaching height 204.

```text
Transfer txid:
863bcd1a5ccf0607859dc1e95040e4d9c4afddb80aab544b7a6b333efd6a0314

Record commitment:
5a73b945bc2bf45ef919224bdac5fb2918b60d0febfce322e05e722144656349

Anchor txid:
8cf6fc84decc7de22aec0633384f90972af17f6609e2dd4272a10a008541ef54

Anchor block:
1b78ae20711a076a451631168c49a242c65913761f53a9d92c683daa8f7e006b
```

Native verification checked the Merkle proof, proof header hash, exact output script/value, block height and active block hash. An additional final native verification exercised the transaction's `in_active_chain` guard. A different valid record was rejected against the receipt; a wrong context was rejected at record validation. The containing block was invalidated through local regtest RPC, causing `verifytxoutproof` to fail; after reconsideration the same receipt verified again. This tests active-chain behavior in one node, not network partition recovery or a new fork-choice rule.

The three-node mesh used fresh, separate node directories and explicit loopback connections. Each node reported the expected two peers and all converged to:

```text
Height: 3
Tip: 23c0972a9e08b3ab8e76ae2accf677293677b054761c7d079963013ad8fef1c5
```

The report retains the raw node/RPC observations with `IMPORTED` provenance and derived assessments with `DERIVED` provenance. Its 1.666-second elapsed time is one local run, not a throughput or scalability benchmark.

An earlier build-agent smoke harness completed start/status/demo/status/stop, then hit a transient RPC error in an immediate extra shutdown poll. That harness did not persist all in-memory command receipts. The limitation remains recorded in `docs/native/native-lab-smoke.json`. The later root integration report above separately preserves the complete successful transfer, anchor, invalidation/restoration, and stopped status. The earlier harness is not used as the sole evidence for these results.

### Binary checkpoint scope

The optional `bitcoin-innovation-lab-linux-x86_64.tar.gz` contains stripped copies of bitcoind, bitcoin-cli, and bitcoin-util plus license, build metadata, and checksums. Build-time RPATH/RUNPATH was removed from those copies. Original binaries used for native testing were unchanged. All copied binaries passed their version commands and the copied utility returned the same regtest parameters.

The checkpoint has no bundled shared runtime libraries and was tested only on the recorded host. The stripped daemon did not repeat the complete unit/functional/application suites after packaging; version startup and utility parameter checks were performed. It is an unsigned development build, not a reproducible signed release. Its archive hash and size are recorded in `docs/native/native-checkpoint-validation.json`.

### Not established by this work

The full upstream unit/functional suite, fuzz campaigns, hostile-network or multi-node partition/rejoin scenarios, cross-platform builds, mobile memory/performance targets, and a public-chain launch were not performed. No new public genesis, monetary policy, activation, replay protection, transaction authority, or consensus algorithm was implemented.

The experiment is a declared classical simulation. The chain commitment binds bytes and observed inclusion; it does not prove physical nonlocal access, private-key discovery, accurate predictions, producer identity, or post-quantum security. Existing Bitcoin Core regtest signature and consensus rules remain in force. These results support the tested local research workflow and no broader security claim.


## P. Activation validation record

Historical phase-two evidence. Counts in this record refer to its own executable and test increment.

**Primary source:** [docs/PHASE2_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PHASE2_VALIDATION.md). Source SHA-256: `7ee83bf50c86d1aead3ef125df1b0e3bd1e54cfa62dad36a0e44508d65ef76fb`.

Recorded 2026-12-09. This report concerns the completed private history-preserving split built from Bitcoin Core v32.1, commit `f0de87f040621468b956f01f526a43a010310501`. It supersedes the phase-1 overview for current status; the original results remain unchanged in [BASELINE_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/BASELINE_VALIDATION.md) and [baseline-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/baseline-validation.json).

### Observed results

| Check | Observed result | Evidence |
| --- | --- | --- |
| Source and patch identity | 27 locked source paths verified; ordered baseline and delta patches verified against pinned upstream; original baseline preserved | [split.lock.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/split.lock.json), [build-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/build-validation.json) |
| Native configure/build | Successful, final exit code **0** | [build-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/build-validation.json), [build.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/build.log) |
| Selected CTest suites | **9 passed**, zero failures/skips; includes **7 new split cases** | [unit-results.xml](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/unit-results.xml), [unit.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/unit.log) |
| Native-only functional scenario | **18 recorded checks passed** | [functional-report.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/functional-report.json) |
| Native plus NAZA functional scenario | **20 recorded checks passed** | [integrated-report.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/integrated-report.json) |
| Standard-library Python tests | **113 passed**, zero failures/skips | [split-python-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-python-tests.log) |
| Real cryptographic/state tests | **24 passed**, zero failures/skips | [split-crypto-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/split-crypto-tests.log) |
| Process cleanup | All owned nodes stopped in both recorded native scenarios | Both functional reports |

The 18 and 20 counts refer to checks within two substantially overlapping scenarios and include their aggregate completion marker. They are not 38 independent test cases. The 113 standard-library checks include the original 65 baseline tests plus 15 NAZA adapter, 14 manifest, and 19 split-controller tests. The separate 24-test suite uses actual Ed25519 and ML-DSA-65 signatures; it is not a simulated-signature substitute. These totals do not establish exhaustive correctness.

### Native source and build

The exact patch sequence is:

| Patch | SHA-256 |
| --- | --- |
| `patches/0001-private-regtest-transport.patch` | `a0228095ff965778ce276d789e51c8423c68235fbe7539fc2674ffdda8802216` |
| `patches/0002-history-split-lab.patch` | `9c3e3452dfcdcdb130e193ad6b9674cbcfe546227154d8ce54f1ad66b2eccb50` |

The upstream tag object is `94f59fa45ea443882655625f4a647608274453e2`. The build-validation artifact records the 27-path split lock hash, successful sequential application in an isolated temporary index, exact native executable hashes, and preservation of the original patched baseline. `python3 splitctl.py verify` also passed on the completed source checkout.

The recorded build used Linux x86_64/glibc 2.41, GCC 14.2.0, CMake 3.31.6, Boost 1.83.0, SQLite 3.46.1, and Python 3.12.16. GUI and IPC were disabled; wallet support and tests were enabled. The authoring build used three jobs, `RelWithDebInfo`, and `-O2 -g0`; these exact commands are retained in the build JSON. The reusable controller defaults to two jobs. It checks source identity and invokes existing tools without installing dependencies.

The aggregate build log intentionally retains earlier failed compilation attempts and the final successful build. The implementation issues were corrected before the reported native tests. The final outcome is the explicit zero exit code in the validation artifact. This was not a reproducible-build comparison or independent tag-signing-key verification.

### Native test coverage

The nine selected suites were `mempool_tests`, `miner_tests`, `psbt_tests`, `script_tests`, `serialize_tests`, `sighash_tests`, `labsplit_tests`, `transaction_tests`, and `txvalidationcache_tests`. The new suite's seven cases cover base serialization and identity; null/unknown envelope rejection; ECDSA modes, caches and legacy SINGLE-one; Schnorr key/script digest modes; activation and anchor; domain PSBT refusal; and historical empty-input PSBT compatibility.

The functional scenario imported a shared regtest block prefix into the original and split nodes and compared an inherited UTXO's outpoint, amount and script. It then exercised the selected activation boundary, rejected a tagged transaction before activation, cleared incompatible old mempool entries, rejected untagged transactions after activation, and confirmed tagged coinbase and inherited-output spends.

Both replay directions were exercised against the actual native implementations: the original daemon rejected unchanged fork encoding, and required-signature checks rejected Bitcoin-signature domain injection and fork-signature envelope stripping. Raw wallet funding/signing succeeded for SegWit v0 and Taproot key paths. Wrong ancestry and a wrong configured checkpoint were rejected. Reorganization through activation revalidated mempool state, and `-reindex-chainstate` retained the valid split. Partial or changed startup tuples were rejected. Domain PSBT conversion and external `getblocktemplate` were explicitly refused.

Source review confirmed the 34-base-byte wallet extension accounting and avoidance of duplicated witness-marker overhead. It also confirmed that both manifest and native height bounds are `1..2147483646`. Digest-level Tapscript tests are not a claim of every script-path wallet spend or all possible cache/parser combinations. Detailed findings and limits are in [SPLIT_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/SPLIT_REVIEW.md).

### Actual integrated chain and certificate

| Field | Recorded value |
| --- | --- |
| Activation height | `104` |
| Parent checkpoint at 103 | `5669d46ab2e47b32047ce7f647d63be6b94d18ee00c8ebabf4b765c557486f43` |
| Derived chain identity | `54112534cad82a8b2b60a9372fffb639b8c2a3de2608af5815fbe7f068652f67` |
| Exact certificate-file SHA-256 | `bf0fa270450089a635707d207802e76463ae692eb259838ba5caec95ca8d77ba` |
| Inherited-output spend / anchor txid | `3f830595d5d1f59dac15f3e60cd2d27f19ae27a97d7fa8d7043bcf899a507922` |
| Containing block at 104 | `1d8b6114900b4388a812005a18c5c7210b74b6706c17f4010eca491ad14b3abf` |
| Final height | `105` |
| Final tip | `035acd4d13626a0179b63c39bae271ff0ba5decc2a020187d6b664b50e518e1f` |

The native workflow supplied its actual activation manifest to the NAZA certificate demo. Its source payload is explicitly `SIMULATED`; the original NAZA model did not run. Four reviewer key pairs were created in one process, with three distinct configured reviewers signing both algorithms. This demonstrates real cryptographic authentication, not independent human review or scientific truth. Private reviewer keys were not written into the public bundle.

The commitment hashes **exact certificate file bytes, including the final newline**. The transaction contains exactly one zero-value OP_RETURN with the 36-byte payload `NZAR` followed by that hash. The native workflow verified the exact output, active-chain membership and Merkle proof, and verified the proof after reorganization/restoration and reindex. The retained [native-anchor-receipt.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/naza-split/native-anchor-receipt.json) and [public bundle](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/naza-split/README.md) belong to this chain; a fresh execution creates another chain and receipt.

Advisory verification and chain inclusion are different checks. The crypto sub-demo does not establish checkpoint existence by itself. Its native caller supplied the independently observed context. Conversely, a chain commitment does not declare the committed certificate valid or reverse advisory conflict quarantine.

### Cryptographic and state validation

The tested application profile is `Ed25519+ML-DSA-65-BOTH/v1`, with `cryptography==51.0.1`, `cffi==2.1.1` and `pycparser==3.12`. The selected wheel hashes and their version-specific metadata checks are in [security-dependencies.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/security-dependencies.json). The demonstrated signatures were 64 bytes for Ed25519 and 3309 bytes for ML-DSA-65. This is an experimental application profile using real algorithms, not a FIPS module certification or whole-chain post-quantum security claim.

The 24 tests cover both required signatures, trusted registry/epoch and context binding, quorum/signer constraints, malformed inputs, height intervals, repeated-body rejection, older sequences, persisted authenticated-conflict quarantine, failure-safe publication, and concurrent acceptance through two SQLite connections. The concurrency test required exactly one acceptance. The integrated demo additionally recorded rejection of each signature tamper, expiry and wrong-chain context, plus replay after restart and persistent quarantine.

Durability here covers normal local restarts and exercised concurrent connections. It does not establish power-loss recovery, protection against a restored old database, trusted hardware, independent operators, or uncompromised reviewer endpoints. Missing and conflicting evidence never changes native consensus or assigns spending authority.

### Reproduction commands

From the extracted project root, with the pinned upstream build dependencies already available:

```bash
python3 forkctl.py fetch
python3 forkctl.py patch
python3 forkctl.py build --jobs 2
python3 forkctl.py verify
python3 splitctl.py prepare
python3 splitctl.py build --jobs 2
python3 splitctl.py verify
python3 splitctl.py test --report .state/native-validation-001.json
```

The split controller selects the fixed built source paths; it does not accept `--bitcoind` or `--bitcoin-cli` overrides. Every report path must be new and inside the project. Omitting `--report` creates a unique destination. The exact low-level native test commands from the recorded runs are in [build-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-split/build-validation.json).

Equivalent selected-suite and Python commands are:

```bash
ctest --test-dir .work/bitcoin-split/build --output-on-failure -j 2 -R '^(mempool_tests|miner_tests|psbt_tests|script_tests|serialize_tests|sighash_tests|labsplit_tests|transaction_tests|txvalidationcache_tests)$'
python3 -m unittest discover -s tests -v
```

For the tested CPython 3.12 / Linux x86_64 security wheels:

```bash
python3 -m venv .work/security-env
.work/security-env/bin/python -m pip install --require-hashes -r requirements-security-linux-x86_64.lock
.work/security-env/bin/python naza_attest.py preflight
.work/security-env/bin/python -m unittest discover -s security_tests -v
python3 splitctl.py test --report .state/integrated-validation-001.json --naza-python .work/security-env/bin/python
```

These are reproduction instructions. Refreshing this documentation did not rerun or extend the recorded tests.

### Evidence boundaries

This increment was tested on private regtest history and test coins only. No actual Bitcoin mainnet history, public checkpoint, public launch, new genesis, monetary change, public mining or real-fund operation was performed. The original phase-1 six native suites, four affected upstream functional tests, single-node anchor and three-node mesh remain baseline evidence; they are not relabeled as execution of the phase-2 consensus change.

The optional-data flag `0x02` and new serialization/digest are private conventions, not standardized Bitcoin extensions. Exact-byte and checked-signature replay separation do not protect inherited signature-free branches from independently permitted spends. Domain PSBT, hardware-wallet and external mining integration remain unsupported; IPC is disabled. No exhaustive upstream suite, independent consensus audit, fuzz campaign, cross-platform release validation, large-network performance test, phone benchmark, original NAZA model run, independent human reviewer exercise, or nonlocal physical experiment was completed. Owner opt-in recovery remains future work.


## Q. Wallet validation record

Historical phase-three evidence for private PSBTs, compatibility, independent parsing and signed intent.

**Primary source:** [docs/PHASE3_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PHASE3_VALIDATION.md). Source SHA-256: `6ad98761c4bbf7f8ada2d9da462d49e044a5d6d8c897be1649d3420479c45293`.

Recorded 2026-12-09. This report covers the private wallet increment built on the history-preserving regtest split of Bitcoin Core v32.1, commit `f0de87f040621468b956f01f526a43a010310501`. The native build, integrated wallet scenario, inherited consensus regression, ordinary PSBT compatibility test, ten selected unit suites and final consolidated Python suites passed. These are completed gates for the declared private pilot, with the coverage limits described below.

Phase-2 results remain unchanged in [PHASE2_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PHASE2_VALIDATION.md) and [phase2-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/phase2-validation.json). Phase-1 results remain in [BASELINE_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/BASELINE_VALIDATION.md) and [baseline-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/baseline-validation.json). The earlier native runs are historical evidence, not new execution of the third patch.

### Observed results

| Check | Observed result | Evidence |
| --- | --- | --- |
| Private-wallet source review | First-class v0/v2 domain/context state, guarded RPCs, UTXO consistency, combine/join and finalization inspected; two automatic-send guard gaps corrected | [PSBT_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PSBT_REVIEW.md) |
| Exact source state | **33 locked paths** verified; original baseline/split stages preserved | [psbt.lock.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/psbt.lock.json), [build validation](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/build-validation.json) |
| Native complete build | Successful final exit code **0** | [build-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/build-validation.json), [build.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/build.log) |
| Selected native unit suites | **10 passed**, no failures/skips; 12 `labsplit_tests` cases, 5 added in phase 3 | [unit-results.xml](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/unit-results.xml), [unit.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/unit.log) |
| Native wallet plus NAZA intent workflow | **24 true recorded checks**, success true | [integrated-report.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/integrated-report.json), [integrated.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/integrated.log) |
| Inherited activation/replay regression on the phase-3 executable | **20 true recorded checks**, success true | [phase2-regression-report.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/phase2-regression-report.json), [phase2-regression.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/phase2-regression.log) |
| Ordinary upstream `rpc_psbt.py` | Successful targeted functional test on unconfigured regtest | [upstream-rpc-psbt.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/upstream-rpc-psbt.log) |
| Native container vectors | **9** public vectors; native identity comparison and fresh independent reconstruction passed | [wallet bundle](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/psbt-wallet), [vector report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/independent-vector-validation.json) |
| Standard-library Python tests | **156 passed**, no failures/skips | [psbt-python-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/psbt-python-tests.log) |
| Real cryptographic/state tests | **30 passed**, no failures/skips; actual Ed25519 and ML-DSA-65 signatures | [psbt-crypto-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/psbt-crypto-tests.log) |
| Process cleanup | Both recorded native scenarios confirm all owned nodes stopped | Their `cleanup` objects |

The 24 and 20 values count recorded checks inside two partially overlapping scenarios. Both include an aggregate completion marker; several checks group multiple assertions. They are not 44 independent test cases. Nine container comparisons, a selected CTest suite, one upstream functional script and one Python unit case are different evidence units and must not be added into a misleading aggregate total.

The standard-library total includes the retained 113 phase-2 cases, 29 independent inspector cases and 14 PSBT-controller cases. The separate real-signature suite retains 24 certificate/state cases and adds six intent-advisory cases. Recorded unittest runtimes were 10.457 seconds and 0.490 seconds; process wall times were 10.632 and 0.605 seconds. No skipped test is counted as a pass.

### Source and build identity

The first two patches and the phase-2 source lock remain unchanged. The selected third patch is `patches/0003-fork-aware-psbt.patch`, SHA-256 `1afe70623987e15204d0290687a7e0f83a0e591a1e8705e9e55031ad4201c870`. Its export was replay-checked against the exact phase-2 state and changes ten source/test paths. The new 33-path PSBT source lock retains the earlier stage identities and adds the final wallet state; its SHA-256 is `cfab262dae661973dac83a7d0b162eeebbb71891c3aeefcdf4353d1c4caef8d5`.

The three working trees are separate: original baseline, two-patch history split, and three-patch PSBT wallet increment. The controller refuses unexpected identities, altered patch bytes, staged/unrelated changes and unsafe paths. It does not reset or clean the earlier trees. The reviewed build boundary keeps GUI and IPC disabled, with wallet and tests enabled. Existing dependencies must already be installed; the controllers do not install them.

The source changes add a node-backed chain-interface snapshot for wallet RPCs, avoiding direct wallet dependency on internal node implementation symbols. The snapshot returns configured H/F/C plus next-height eligibility and ancestry under the chain-state lock. It does not hold chain state fixed through the rest of a signing operation. The protocol and review describe that distinction explicitly.

Executable hashes, source-lock digest, exact commands, dependency checks and the successful build status are recorded in [build-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/build-validation.json). The build used GCC 14.2.0, CMake 3.31.6, Boost 1.83.0, SQLite 3.46.1 and Python 3.12.16 on Linux x86_64/glibc 2.41. The final successful build took 512.825 seconds with three jobs. Its aggregate log retains earlier failed compiler/link attempts; missing RPC declarations and the wallet/node dependency boundary were corrected before successful validation.

The ordinary baseline executable was recovered byte-for-byte from the earlier checkpoint, rather than rebuilt in this turn, and its source stage was reverified. All phase-3 functional/unit tests used the original newly built executables. The companion binary archive contains stripped distribution copies with build RPATH/RUNPATH removed. All five copies passed loader/version/help checks; both packaged daemons passed isolated regtest startup, local RPC and shutdown checks with networking disabled, zero connections and wallets disabled. Those checks are not a second full functional-suite run. [The packaging record](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/packaging-validation.json) binds original/copy/archive hashes and states current-host runtime limits; shared libraries are not bundled. Source hashes are integrity records under the selected upstream trust boundary; independent local upstream-tag GPG verification, reproducible-build comparison and public release signing were not performed.

The ten selected suites were `mempool_tests`, `miner_tests`, `psbt_tests`, `psbt_wallet_tests`, `script_tests`, `serialize_tests`, `sighash_tests`, `labsplit_tests`, `transaction_tests` and `txvalidationcache_tests`. The twelve-case lab suite includes five newly added tests for private v0/v2 round trips and identity; context/magic/reserved namespace; atomic context checking before merge; full/witness funding-evidence consistency; and invalid final fields. All ten suite entries passed; this is not the full upstream test suite.

### Executed private wallet behavior

The integrated scenario starts from shared private regtest history and a manifest anchored at height 103, with activation at 104. It creates historical ordinary v0/v2 PSBTs before activation and checks that those remain recognizable. After the checkpoint is available, private creation chooses C from the configured node. Signing/finalization refuses a historical domain-less object and a node with the wrong checkpoint.

An inherited legacy output is signed through descriptor processing in a private v0 container, accepted by the native mempool and mined. The new wallet then funds and signs SegWit v0 and Taproot key-path private containers, combines available data, finalizes, submits and mines the resulting transactions. Domain-bearing raw transactions convert into either requested private version without losing C.

Two distinct local signer wallets each hold one key for 2-of-2 multisig. Each individual result remains incomplete; combining the signatures allows finalization and native admission for private v0 and v2. All signer wallets run on one local node. This demonstrates separate configured key ownership within the test, not distributed devices, independent administrators or hardware signers.

Negative checks exercise wrong H, F and C; removed context; a standard-magic downgrade; mixed-context combination; inconsistent full/witness UTXO metadata; signed or mixed-context joins; and a supplied invalid final script. Unsigned v0 joins retain the exact context. Active automatic `sendtoaddress` and `psbtbumpfee` paths refuse explicitly; other documented automatic-send and fee-bump guards were source-reviewed.

The scenario invalidates blocks through the activation boundary and confirms that private processing/finalization becomes ineligible. Restoring the branch recovers the intended tip. After `-reindex-chainstate`, all mined wallet transactions remain confirmed and both certificate inclusion proofs verify. The node's acceptance is separate from the inspector's structural and advisory checks.

### Historical compatibility and consensus regression

The pinned upstream `rpc_psbt.py` ran on ordinary unconfigured regtest and ended with `Tests successful`. Its log includes ordinary wallet funding, v0/v2 operations, unknown/proprietary metadata, descriptor processing, Taproot and MuSig2 metadata, incomplete-input behavior and script execution. This targeted compatibility run is not the complete upstream functional suite.

The inherited history-split scenario was also run against the phase-3 executable. It confirms the shared history/UTXO, preactivation domain rejection, activation mempool cleanup, postactivation mandatory domain, original-parser rejection of fork bytes, owner-signature domain separation, raw SegWit/Taproot wallet paths, wrong ancestry/checkpoint refusal, reorganization/reindex behavior and persistent startup tuple restrictions. Its old PSBT-refusal assertion was updated to require domain-preserving private conversion; the earlier two-patch test remains preserved separately. All 20 recorded checks passed and owned nodes stopped.

### Independent parser and public vectors

The public bundle contains nine binary `.lpsbt` objects, their base64 transports and JSON intent reviews, plus the actual manifest. They cover:

- Inherited legacy v0.
- Funded and signed SegWit v0.
- Funded and signed Taproot v2.
- Combined local multisig v0 and v2.
- Unsigned v0 join.
- Separate private v2 advisory-anchor spend.

The native workflow compared the inspector's reconstructed transaction identities with the native decoder/reconstruction. Source review also compared v2 locktime selection, default sequences, domain serialization and unique-ID normalization. The consolidated test log records 29 passing inspector cases. A separate [fresh vector check](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-psbt/independent-vector-validation.json) matched all nine retained reports, confirmed every binary/base64 pair, preserved unsigned intent across funded/signed pairs and reverified the real hybrid advisory over both Taproot forms.

That separate check used the recorded final height 105; it did not start fresh nodes, verify owner scripts or repeat full native Merkle validation. It did compare the proof header hash and recorded receipt/output identities. The native functional run performed the actual post-reindex active-chain and Merkle checks. The packaged raw reports retain original authoring paths verbatim; use the portable mappings in the build record and [wallet bundle](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/psbt-wallet) when reproducing elsewhere.

The inspection profile is deliberately bounded to 8 MiB and validates only its implemented structure, context and metadata shapes. It is not a full native PSBT, signature or consensus validator. Unknown semantics remain opaque; a container can require native checks beyond the inspector's support. Full previous transactions bind supplied values to txids, but do not establish current-chain existence or unspent status. Witness-only amounts remain unverified, and a conditional fee is withheld unless every input has matching full previous-transaction evidence.

### Actual intent advisory and separate anchor

| Field | Recorded value |
| --- | --- |
| Activation height | `104` |
| Checkpoint at 103 | `1e6654f3b2d682d2ed4d382f858c0434cfd85b743b76bf0cd7eb512600bac04b` |
| Chain identity | `f205edcf54be20e86f6c303c9f061cd9cbd9fc04802910aa4658472d5c5522bd` |
| Reviewed Taproot transaction | `61b28a562d27770c4fde86739043d10f71461dcd6989976a56cf16f491da5bea` |
| Unsigned-intent digest | `de915850700b8cc0e489765e7f38113a145fdc292d43fd60cf1061aaae30f6b6` |
| Exact intent-certificate file SHA-256 | `63656a44f35d7e414f11ac41eee96e70ca90c326f0ff507ea4c7776fdfd968d6` |
| Separate anchor transaction | `63c8606736ef4dc9d7842bb629e1fff46130018e5fbe4d55baa96e9805aa0f6c` |
| Containing block/final tip at 105 | `5e04ca809a76e75d6f7957b6225045d01b5f8c6300a4da27545b59cc38b00a0d` |

The advisory demo uses the existing **SIMULATED** NAZA fixture. Four fresh reviewer key pairs are held in memory, three sign, and every counted signer supplies actual Ed25519 and ML-DSA-65 signatures. The manifest digest, complete context and trusted registry digest are required by verification. The original NAZA model is not executed; independent human reviewers and physical predictive capabilities are not established.

The certificate acknowledges the unsigned-intent digest. The same advisory authenticated after owner signatures changed the exact container hash, because the transaction's unsigned bytes remained unchanged. Changing actual inputs, outputs, sequences, locktime, version, domain or manifest would change that intent. PSBT v2's sequence-normalized combine ID is not used as this advisory identity.

The certificate hash is committed in a different private v2 transaction, avoiding a circular requirement for a transaction to contain the hash of its own intent certificate. The zero-value output carries `NZAR` plus the SHA-256 of the certificate's exact file bytes, including its newline. After reorganization/restoration and reindex, the scenario checks the matching output, current active-chain inclusion and native Merkle proof. The [intent anchor receipt](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/psbt-wallet/intent-advisory/anchor-receipt.json) identifies this particular authoring chain.

This binding path reports `AUTHENTICATED_INTENT_ADVISORY`, with spending authority, consensus authority, transaction-signature verification, chain-state verification and sequence consumption all false. Durable advisory acceptance uses the separate existing replay ledger. The integrated legacy certificate demo also exercises that ledger; its stateful acceptance result is not silently assigned to the new stateless intent verifier.

### Reproduction

Run from the extracted `naza-psbt-wallet-lab/` directory with the pinned upstream build dependencies already available:

```bash
python3 forkctl.py fetch
python3 forkctl.py patch
python3 forkctl.py build --jobs 2
python3 forkctl.py verify
python3 splitctl.py prepare
python3 splitctl.py verify
python3 psbtctl.py prepare
python3 psbtctl.py build --jobs 2
python3 psbtctl.py verify
python3 psbtctl.py test --report .state/psbt-native-validation-001.json
python3 -m unittest discover -s tests -v
```

The controller uses the fixed verified source/build paths and the original baseline daemon. There are no binary override flags. A report destination must be new and inside the project; omitting it creates a unique destination. The controller requires all expected workflow markers, independent parser comparison and owned-node cleanup. Requesting NAZA also requires its specific successful advisory markers and report.

For the tested CPython 3.12 / Linux x86_64 security wheels:

```bash
python3 -m venv .work/security-env
.work/security-env/bin/python -m pip install --require-hashes -r requirements-security-linux-x86_64.lock
.work/security-env/bin/python naza_attest.py preflight
.work/security-env/bin/python -m unittest discover -s security_tests -v
python3 psbtctl.py test --report .state/psbt-naza-validation-001.json --naza-python .work/security-env/bin/python
```

The pinned dependency versions are `cryptography==51.0.1`, `cffi==2.1.1` and `pycparser==3.12`. Other platforms need separately verified compatible wheels. The algorithms are real, but this application profile is not a FIPS module certification or a post-quantum transaction-signature replacement. Exact low-level native commands belong in the build validation artifact.

### Evidence boundaries

This is a private regtest pilot using test coins. No public chain was launched, mainnet history imported, public checkpoint selected, monetary policy changed or real-fund transaction performed. The third patch changes wallet/container behavior; it does not grant NAZA outputs consensus power or change inherited owner scripts.

The private transaction flag and `lpsb` dialect are project conventions. Standard hardware wallets and third-party PSBT applications are not claimed to support them. Private v2 join, external signing, active automatic send/fee replacement, GUI/IPC integration and external mining remain outside the supported workflow. Tapscript has phase-2 digest-level coverage; exhaustive private script-path wallet integration was not performed.

No full upstream suite, broad fuzz campaign, independent consensus audit, reproducible release build, cross-platform release validation, phone benchmark, large-network/partition campaign, original-model execution, independently operated reviewer exercise or physical nonlocal experiment was completed. The new context guard observes a chain snapshot and does not guarantee that the tip stays fixed afterward. Signature-free inherited spend paths retain their earlier replay limitation. Owner opt-in recovery and protection of advisory state against administrator/snapshot rollback remain future work.


## R. Fee-stage validation record

Historical phase-four evidence for bounded replacements and advisory refresh. These native binaries were reused for recovery.

**Primary source:** [docs/PHASE4_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PHASE4_VALIDATION.md). Source SHA-256: `83e30c2bc28e12cbbc233c6bcb3f5ebb1ab63995c26ad5d66d60712e907e1f9b`.

Recorded 2026-12-09. This report concerns the fourth increment over Bitcoin Core v32.1, commit `f0de87f040621468b956f01f526a43a010310501`: unsigned private fee proposals, an independent same-inputs/one-change comparison, and refreshed intent acknowledgements. The native fee workflow, ordinary fee compatibility run, updated private-PSBT regression and fresh independent vector comparisons passed. The complete native build and 11 selected CTest suites passed. Consolidated suites passed 193 standard-library tests and 30 real cryptographic/state tests. Separate distribution-copy checks also passed. Source review is complete; requirements are not counted as executed tests.

The previous overview and execution summary are preserved byte-for-byte in [PHASE3_README.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PHASE3_README.md), [PHASE3_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PHASE3_VALIDATION.md) and [phase3-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/phase3-validation.json). Earlier split and baseline records remain historical. No previous successful run is relabeled as execution of the fourth patch.

### Current observations

| Layer | Current result | Evidence |
| --- | --- | --- |
| Native fee source review | Current domain, context, preservation, unsigned-state and stale-original checks inspected; no concrete bypass found in this focused pass | [FEE_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_REVIEW.md) |
| Independent comparison | 24 focused cases passed within the consolidated suite; exact selected-original/manifest/index/cap and incomplete-evidence behavior source-reviewed | [FEE_REVIEW_TOOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/FEE_REVIEW_TOOL.md), [Python log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/fee-python-tests.log) |
| Fee controller | 13 focused cases passed within the consolidated suite | [Python log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/fee-python-tests.log) |
| Complete native build | Final exit 0 after a test-only constant correction; functional binary hashes unchanged | [Build record](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/build-validation.json), [build log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/build.log), [binary comparison](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/functional-binaries-unchanged.json) |
| Selected native unit suites | **11 passed**, zero failed, 4.354 seconds | [JUnit report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/unit-results.xml), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/unit.log), [run result](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/unit-result.json) |
| Native private replacement/advisory scenario | **22 true check entries**, exit 0, 2.988 seconds process wall time | [Report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/integrated-report.json), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/integrated.log), [run result](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/integrated-result.json) |
| Ordinary fee RPC compatibility | Upstream `wallet_bumpfee.py` exited 0, 21.191 seconds | [Result](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/upstream-wallet-bumpfee-result.json), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/upstream-wallet-bumpfee.log) |
| Updated phase-3 private-PSBT regression | **24 true check entries**, exit 0, 2.333 seconds | [Report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/psbt-regression-report.json), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/psbt-regression.log) |
| Fresh independent vector comparison | **16 vectors**, **three fee comparisons**, six funded/signed pairs and four hybrid bindings passed | [Independent report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/independent-vector-validation.json) |
| Consolidated Python suite | **193 passed**, no failures/skips | [fee-python-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/fee-python-tests.log) |
| Real cryptographic/state suite | **30 passed**, no failures/skips | [fee-crypto-tests.log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/fee-crypto-tests.log) |
| Binary distribution copies | Loader/version/help checks and **two isolated startup/RPC/shutdown checks passed**; originals unchanged | [Packaging record](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/packaging-validation.json) |

The 193 Python cases comprise the retained 156 phase-3 cases plus 24 fee-inspector and 13 controller cases. The real-cryptography suite retains its 30 cases. Test runtimes were 20.767 seconds and 0.458 seconds; process wall times were 20.932 and 0.602 seconds. Commands are in [fee-python-suite-results.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/fee-python-suite-results.json).

Counts distinguish Python cases, CTest suite entries, native scenario check markers and retained artifact comparisons. These are not additive coverage units. Both native scenario totals include their aggregate completion marker; those markers are not additional independent behavioral tests. All owned nodes were stopped after the functional runs, and their temporary node directories were removed.

### Selected source and build boundary

The first three patches and the 33-path `psbt.lock.json` remain unchanged. A separately exported fourth patch, `patches/0004-private-psbt-fee-replacement.patch`, is applied after the exact private-PSBT stage in `.work/bitcoin-fee`. It changes or adds five native paths; the union lock covers 36 paths across upstream, baseline, split, PSBT and fee stages. All four patches replayed against the pinned commit in an isolated index, and controllers verified all four retained worktree stages. The completed [build record](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/build-validation.json) and [patch export](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/patch-export.json) retain those checks.

| Identity | Recorded value |
| --- | --- |
| Upstream commit | `f0de87f040621468b956f01f526a43a010310501` |
| Tag object | `94f59fa45ea443882655625f4a647608274453e2` |
| Fourth patch SHA-256, 42,341 bytes | `49a677350d09055ec6c610d3422163514e09fc91c2922e62aead54470c96fa0e` |
| `fee.lock.json` SHA-256 | `529004096313141fa9a9bee505c26e5dcfef545472e268a81a8cd97ffc6ace1f` |
| Preserved `psbt.lock.json` SHA-256 | `cfab262dae661973dac83a7d0b162eeebbb71891c3aeefcdf4353d1c4caef8d5` |

The new controller preserves `.work/bitcoin`, `.work/bitcoin-split` and `.work/bitcoin-psbt`. It checks exact tag/commit/patch/file identities, rejects staged/unrelated edits and unsafe paths, and refuses to reset or clean earlier work. GUI and IPC remain disabled; wallet and tests remain enabled. Build dependencies are supplied externally; the controller does not install them.

Native validation uses the fresh original fee binaries. The build environment was Linux x86_64, GCC 14.2.0, C++20, CMake 3.31.6, Boost 1.83.0 and SQLite 3.46.1. The selected dependency packages were checked against recorded exact hashes. The baseline comparison daemon was recovered byte-for-byte from a previously saved checkpoint, not rebuilt in this increment; its identity and source-stage verification are separate fields in the build record.

The distribution copies were stripped, and the fee daemon's authoring build RUNPATH was removed. Their loader/startup checks are not a repeated full functional run. Dependency hashes, commands and original/packaged executable identities are retained in the build and packaging records. No signed release, independent tag-signature verification or cross-platform reproducible-build claim is made.

The first complete-build attempt took 709.2 seconds and reached the new wallet unit tests, where it failed on two local `uint256` literals declared `const`. GCC 14 required `constexpr` for this constructor. The correction changed only those test declarations; the resumed build passed in 38.6 seconds, for 747.8 seconds combined compiler wall time. Production and functional-test source remained unchanged, and post-build hashes of `bitcoind`, `bitcoin-cli` and `bitcoin-util` exactly matched the binaries used for the successful scenarios. Both build attempts are retained.

The 11 selected native suites are `labsplit_tests`, `feebumper_tests`, `psbt_tests`, `psbt_wallet_tests`, `sighash_tests`, `transaction_tests`, `txvalidationcache_tests`, `serialize_tests`, `script_tests`, `mempool_tests` and `miner_tests`. They include 12 existing split cases and three fee-bumper cases, two of them new guards. The selected suites are not the complete upstream suite.

The binary checkpoint is `naza-fee-wallet-linux-x86_64.tar.gz`, 19,019,501 bytes, SHA-256 `823af9fe360b5a3127adeeadf9f2093cf923ddaa95dd8db3cf00ead2431aa68e`. Its 18 regular archive files and payload hashes were checked. Five packaged executables passed loader, version and help checks; both fee and recovered baseline daemons completed isolated regtest RPC startup/shutdown with networking and wallets disabled. All smoke nodes stopped and temporary data directories were removed. Original binaries were unchanged.

These copies are dynamically linked and were checked on the recorded Debian 13/glibc 2.41 x86_64 host, with `LD_LIBRARY_PATH` and `LD_PRELOAD` removed. Runtime libraries are not bundled, so this result does not establish execution on every Linux distribution. The [packaging record](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/packaging-validation.json) has SHA-256 `41e464ab4dc4927a0adbdb70fed433cf9b92c4ff100407b97c46beda2928a035`; it pins the unchanged [native build record](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/build-validation.json), SHA-256 `8a1eace022929bbb760da4407ea63e364bf5463893dc1e0d1f3bd71eea0f448d`.

### Observed native replacement behavior

The private RPC returns a fresh unsigned PSBT v0 or v2. It requires explicit fee rate and an original output index recognized by the wallet, current original mempool presence, exact matching transaction domain and eligible configured H/F/C. It refuses output overrides and `replaceable=false` in this private profile.

The proposed transaction preserves version, locktime, ordered inputs and actual sequences. It adds no inputs. The designated output is reduced at the same index or deleted exactly; every other amount/script remains unchanged and in relative order. A postcondition compares the constructed transaction before publication. Known signatures, final fields and nonce state are absent; automatic `bumpfee` signing/broadcast remains refused.

The targeted scenario demonstrated actual original mempool presence, owner signing of the new proposal, replacement admission, disappearance of the original and mining of all three replacements. Its negative cases include missing fee/index, incorrect context, ineligible state, insufficient/over-limit fee, non-owned fee source, output override, disallowed replacement flag, and stale/confirmed originals. The source does not claim all possible transactions are replaceable under every later node state.

| Case | Original fee | Replacement fee | Increase | Observed fee-source change |
| --- | ---: | ---: | ---: | --- |
| SegWit input, private v0 | 348 sat | 1,740 sat | 1,392 sat | Same script/index 1, amount reduced |
| Taproot input, private v2 | 328 sat | 1,640 sat | 1,312 sat | Same script/index 1, amount reduced |
| Two-input private v0 | 484 sat | 2,520 sat | 2,036 sat | Exactly index 1 removed |

The deletion case preserves input outpoints in vout order `[3, 2]`, sequences `[0xfffffffc, 0xfffffffd]`, and locktime 101. It separately refuses a fee request exceeding the designated output's capacity even though the wallet has other large confirmed outputs. This exercises the no-additional-input restriction rather than only a single-input example.

The recorded private chain activates at height 104 with checkpoint `53e498e55ea18f31c21b809ee6d0a543ad3f7e38ef02cb5ba65dd3b96384087e` and chain ID `0266ed9806cff3bf89edf1bfbd875684962fe0646315ce8e5a57d75635dad8d2`. Its replacement block/final tip is `71151d2272b9b639b4076617a6a444893b39d0ebf3e2b5135be51029bef19698` at height 105. These are local fixture values, not selected public launch parameters. Complete transaction identities and report bindings are in the native report and [public index](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/fee-wallet/index.json).

The updated phase-3 scenario re-executes the existing wallet/activation, context-refusal, multisig, advisory and reindex workflow on the fourth-stage daemon. Its historical blanket fee-proposal refusal assertion is updated to refusal when explicit fee/index options are missing. The upstream fee scenario runs without private split configuration to check ordinary `bumpfee`/`psbtbumpfee` compatibility.

Mempool replacement is separate from consensus. The pinned upstream policy uses full RBF and cluster-feerate criteria, while this wallet profile is intentionally narrower. Original/current-context guards are observations; later blocks, evictions or replacements can invalidate eligibility. The new RPC cannot reserve future admission.

### Independent fee comparison and evidence

The independent helper requires the caller's expected manifest digest, original unsigned-intent digest, permitted index, maximum additional fee and maximum total fee. It compares actual sequences and unsigned transaction bytes, not the sequence-normalized v2 combination identity. Retained output index or exact deletion is checked without heuristic change discovery.

The same-input output reduction determines a conditional additional fee. Complete absolute fee review requires matching full previous-transaction evidence in both containers. Conflicting supplied values/scripts reject even when one side is witness-only. Missing evidence yields `INCOMPLETE_FEE_EVIDENCE`; the policy result is false. Absolute and additional caps are checked separately.

The helper does not know whether a script belongs to the caller, whether an input is unspent, whether the original is in a mempool, or whether an owner signature is valid. Its `approved` field is explicitly limited to offline byte/evidence predicates. All spending, owner, consensus and broadcast authority flags remain false.

The public set retains 16 private vectors: 10 v0 and six v2. Exact native proposals are saved separately from the containers used for complete fee comparison. The raw native Taproot proposal contains witness-only UTXO evidence. The test adds the exact locally validated funding transaction as full previous-transaction evidence for the review/signing containers, asserting that unsigned intent remains identical. The two native v0 proposals already have full bound values. Complete offline fee results are not attributed to the untouched Taproot proposal.

The fresh independent pass reparsed binary and base64 forms, matched saved reviews, rechecked all three fee comparisons, and compared six funded/signed pairs for unchanged unsigned intent. It also performed four real hybrid intent-binding verifications at the native report's recorded height 105. That height is a retained observation, not a fresh RPC query. This pass does not rerun native nodes, owner-script checks, current UTXO/mempool eligibility or full Merkle-proof validation.

### Advisory refresh and its limits

A fee change produces a different unsigned-intent digest. The existing old certificate failed exact-intent binding on the Taproot replacement with `WRONG_CONTEXT`. A fresh certificate authenticated the candidate's intent and remained applicable after owner signing, with status `AUTHENTICATED_INTENT_ADVISORY`. It authenticates that intent identity; it does not automatically attest the separate comparison report, fee caps or historical fee-source designation.

The configured reviewer profile remains three distinct identities of four, with both Ed25519 and ML-DSA-65 per counted signer. The original and replacement demonstrations generate separate local registries; each certificate is checked under its explicitly supplied registry. The run does not establish continuing reviewer membership or a registry-rotation authorization. It uses a `SIMULATED` source payload with real review signatures and no saved private keys. The original NAZA model is not run. Local key generation is not independent human governance.

Clearing old signing/final/nonce state is part of the proposal workflow. The claim about the old certificate follows from the changed unsigned-intent identity; it is not a universal claim that every possible inherited owner sighash mode binds every changed output. Owners still authorize the replacement under its actual scripts.

Stateless advisory authentication does not consume durable sequence state. Existing replay/conflict acceptance remains a separate ledger. The native chain neither requires the acknowledgement nor interprets a score as a consensus condition. A prior certificate commitment remains evidence about its original bytes and does not automatically follow a replacement transaction.

The new certificate's exact file SHA-256 is `c20dd97729dd6c4dce1984edb5bf0fe941294f078c743b842ac6594b8d292c88`. A separate private transaction, `fe9071300e85e6a1a195bed13979c998415d914bc74c40871e3f78763727501c`, commits those bytes. The native scenario verifies the proof and active-chain anchor after activation-crossing reorganization/restoration and reindex. The independent pass verifies exact certificate bytes, one matching zero-value `NZAR` output and the recorded proof-header link; it does not repeat the full Merkle/native-chain verification. This separate anchor avoids a circular commitment inside the reviewed replacement.

### Reproduction

From the extracted `naza-fee-wallet-lab/` directory with the native dependencies installed:

```bash
python3 forkctl.py fetch
python3 forkctl.py patch
python3 forkctl.py build --jobs 2
python3 splitctl.py prepare
python3 psbtctl.py prepare
python3 feectl.py prepare
python3 feectl.py build --jobs 2
python3 feectl.py verify
python3 feectl.py test --report .state/fee-native-validation-001.json
python3 -m unittest discover -s tests -v
```

The controller has fixed verified source/build paths, including the original baseline daemon. Its new report destination must be inside the project. It requires named native checks, successful v0/v2 fee review with distinct intents, and shutdown of owned nodes. Requesting NAZA also requires old-certificate refusal and fresh signed-intent verification, linked to the same reviewed intent pair.

For the tested CPython 3.12/Linux x86_64 cryptographic dependencies:

```bash
python3 -m venv .work/security-env
.work/security-env/bin/python -m pip install --require-hashes -r requirements-security-linux-x86_64.lock
.work/security-env/bin/python naza_attest.py preflight
.work/security-env/bin/python -m unittest discover -s security_tests -v
python3 feectl.py test --report .state/fee-naza-validation-001.json --naza-python .work/security-env/bin/python
```

### Coverage boundaries

This is local private regtest development with test coins. Consensus and public monetary rules are unchanged by the fourth patch. Public launch, mainnet-history replay, hardware signing, automatic fee signing/broadcast, automatic sends, private v2 joins, GUI/IPC and external mining integration are outside this increment.

The focused review is not an independent public consensus audit. Complete upstream suites, broad fuzzing, public network/partition analysis, reproducible releases and cross-platform validation are not inferred from selected local gates. Owner recovery, post-quantum spending signatures, model accuracy, physical nonlocal effects and administrator-resistant advisory rollback protection remain separate work.


## S. Recovery validation record

The final archived lab evidence and the precise difference between current and inherited test results.

**Primary source:** [docs/VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/VALIDATION.md). Source SHA-256: `5efd0e1d3b078bacbdab09e476dd7f02056750cedee649fec1ba8d156056a629`.

### Current result

The phase-5 recovery profile passed the canonical controller-driven native run on the unchanged fee-stage binaries. The standard-library suite passed **227 tests**. The native run produced **29 true check entries**, **19 private transaction containers**, **six bounded proposal reviews**, and **five mined spending cases** still confirmed after reindex. All owned nodes stopped.

This increment introduces no native consensus patch and performs no new C++ build. It adds a public policy builder/inspector, a source/run controller and a native integration scenario. The four native patches, earlier locks and phase-4 evidence are preserved. [RECOVERY_PROTOCOL.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/RECOVERY_PROTOCOL.md) specifies the selected spending conditions; [RECOVERY_REVIEW.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/RECOVERY_REVIEW.md) records the focused implementation review.

### Evidence index

| Record | What it establishes |
| --- | --- |
| [Native integrated report](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/integrated-report.json) | Actual policies, transactions, native accept/refuse results, maturity observations, reorganization, reindex and cleanup |
| [Controller receipt](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/integrated-controller.json) | Selected command, helper/native source checks, exact executable identities and unchanged identities after the run |
| [Command](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/integrated-command.json), [result](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/integrated-result.json), [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/integrated.log) | Canonical wrapper invocation and process outcome |
| [Standard-library result](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/python-suite-result.json) and [log](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/python-tests.log) | Current 227-test result |
| [Independent post-run verification](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/independent-vector-validation.json) | Recomputed retained bytes, policy/proposal/intent relationships, raw witness shapes and real hybrid bindings |
| [Source verification](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/source-verification.json) | Preserved native source stages and recovery helper identity |
| [Phase-4 preservation](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-recovery/phase4-preservation.json) | Exact earlier overview, design, requirements and validation snapshots |
| [Public vectors](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/recovery-wallet/README.md) and [index](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/examples/recovery-wallet/index.json) | Exact retained public container/evidence bytes and portable entry points |

Independent post-run verification passed against all 89 indexed public files. It reparsed 19 containers (six v0, thirteen v2), matched six complete proposal reviews, compared six unsigned/signed intent pairs, checked three partial-key combination groups and six raw sweep witness shapes, and performed two real hybrid advisory bindings at recorded height 112. It also checked the exact certificate hash, one matching zero-value `NZAR` output and recorded block-header hash. It did not repeat ECDSA script execution, live-chain/maturity or full Merkle validation; those checks belong to the native run. The [verification method](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/integration/verify_recovery_vectors.py) is included for reproduction.

### Current checks and inherited checks

| Validation | Current phase result |
| --- | --- |
| Standard-library Python suite | **227 passed**: prior 193 plus 22 policy-inspector and 12 recovery-controller cases |
| Canonical controller-driven native recovery run | **Passed**, 29 true check entries including aggregate and two advisory entries |
| Current native execution time | Approximately 9.6 seconds including wrapper/source verification |
| Public private-PSBT containers | **19** retained and independently revalidated: six v0, thirteen v2 |
| Complete independent proposal reviews | **6**, recomputed in post-run verification |
| Independent intent/partial/witness checks | Six unsigned/signed pairs, three partial groups, six raw sweep shapes |
| Independently indexed public files | **89** exact matches to original run files |
| Actual owner/recovery spending cases | **5** confirmed on the final active chain after reindex |
| Mature owner alternative | Valid at the observed candidate height; **not broadcast** |
| Fresh hybrid advisory verification | Performed on unsigned and signed versions of one recovery intent; separate commitment verified after reindex |
| Prior cryptographic unit/state suite | **30 passed in phase 4**; not rerun here |
| Prior selected native CTest suites | **11 passed in phase 4**; not rerun here |

The source cryptographic modules and native code did not change. This distinction prevents historical results from being counted as fresh execution. Counts of suites, test cases, report markers, artifacts and transactions are different units. The selected native suites were never a claim that the entire upstream test suite passed.

### Source and executable identity

The upstream pin remains Bitcoin Core v32.1 at commit `f0de87f040621468b956f01f526a43a010310501`, tag object `94f59fa45ea443882655625f4a647608274453e2`. The existing `fee.lock.json` SHA-256 is `529004096313141fa9a9bee505c26e5dcfef545472e268a81a8cd97ffc6ace1f`.

The new recovery source lock binds 12 runtime helpers to that parent lock. Its SHA-256 is `498d7b9cc1541bcace41ae0bbdec6396b0c9c1acd02bc13b8b50118a57121103`. It adds no fifth patch and leaves the native stage named `fee`. The controller verifies the fixed helper set, preserved native sources, native test configuration, fixed binary paths and executable hashes before and after the scenario.

| Original executable used by the run | SHA-256 |
| --- | --- |
| Baseline `bitcoind` | `0e966f036e25c0e626acf4d17e908bce2aaa0e1803aa45a1aab751ad36557e97` |
| Fee-stage `bitcoind` | `cbaa298a20ac2ab223a85932da5671bbbbb2a0240ef545e3292037db738df33a` |
| Fee-stage `bitcoin-cli` | `6a643883509bbac47823d66b6349ea834e2b641307c9ff76ef3a595afee38d70` |
| Fee-stage `bitcoin-util` | `0a8e00aeb3db7309ca810730975aed8cadeb6839aea598020cdb24c99dbb617c` |

No native binary was rebuilt or transformed for this increment. The earlier optional binary checkpoint, `naza-fee-wallet-linux-x86_64.tar.gz`, remains 19,019,501 bytes with SHA-256 `823af9fe360b5a3127adeeadf9f2093cf923ddaa95dd8db3cf00ead2431aa68e`. Its stripping, loader/startup checks and runtime limits remain phase-4 evidence in [native-fee/packaging-validation.json](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/native-fee/packaging-validation.json). No new binary archive or cross-platform/reproducible-release claim is made.

### Actual spending and maturity observations

The canonical run opted five outputs of 800,000,000 sat each into the same public policy through an actual signed funding transaction. Funding initially confirmed at height 104; the selected block delay was six. The policy digest is `3d755ad3f50ad4fb5cf9ac2bfb5afe5f02ca0b0d49f370b21adb38d93ee2044a`.

| Case | Private version | Actual witness branch | Initial inclusion | Final inclusion after changed funding history | Fee |
| --- | ---: | --- | ---: | ---: | ---: |
| Owner | 0 | Owner | 105 | 106 | 1,000 sat |
| Owner | 2 | Owner | 105 | 106 | 1,000 sat |
| Recovery | 0 | Two recovery signatures | 110 | 111 | 1,000 sat |
| Recovery | 2 | Two recovery signatures | 110 | 111 | 1,000 sat |
| Reorganization recovery | 2 | Two recovery signatures | Pending before rollback | 111 | 1,000 sat |

The first two owner spends confirmed before recovery maturity. Each recovery signer wallet held one selected private key, with other descriptor keys public. Each individual partial and a duplicate combination of the same partial remained incomplete. Combining signatures from the first two recovery keys allowed native finalization. The demonstration does not exercise all three possible recovery-key pairs or establish independent human custody.

The native scenario inspected the final witness selectors and stack sizes. The owner examples used true (`01`) with three witness items; recovery examples used false (empty) with five. This establishes the actual demonstrated branch separately from the unsigned reviewer request.

At tip 108, both recovery transactions failed with `non-BIP68-final` for next-block inclusion at 109. At tip 109 they were admitted for inclusion at 110 and mined there. Version-one, too-short and disabled-sequence variants reached CSV and failed with a locktime error. The time-type variant failed earlier with `non-BIP68-final`; that result is not relabeled as an observed CSV type-check failure. Wrong transaction domain and wrong private-container activation context were also refused.

An owner-signed alternative spending the same outpoint as the v2 recovery case was independently reviewed and accepted by `testmempoolaccept` at tip 109. It was not broadcast. That observation demonstrates that owner eligibility persists once the delayed branch is also eligible; it does not test a mined race winner or assign the owner priority.

### Reorganization and reindex

The scenario queued a third recovery spend, the fifth exercised spending case, then invalidated the original funding block. The pending recovery transaction left the mempool. It mined an empty replacement block at 104 and reconfirmed the same funding transaction at 105. The funding txid stayed `e212cd5d54ae067e34dc80d342ce9a6f138cad21c1a2fe5b35c4f2232ceff179`; only its active-chain confirmation placement changed.

The new first eligible inclusion height was 111. At tip 109 the pending recovery was again refused; at tip 110 it passed. The three recovery transactions confirmed at 111, and the previously confirmed owner transactions were also present on the replacement active chain. After chainstate reindex, all five spending cases were confirmed. The final chain height was 112.

This is a controlled local invalidation/reconfirmation scenario. It is not a public network partition, proof-of-work competition benchmark, or demonstration that administrative observations cannot be rolled back.

### Advisory evidence

A fresh local three-of-four hybrid reviewer registry authenticated the recovery-v2 unsigned intent `1e659ac95b461bcb25b617fd27a038911b0d3cb6fa540e28befb08f322fb4db5`. Both its unsigned and recovery-signed containers verified as `AUTHENTICATED_INTENT_ADVISORY`.

The exact certificate-file SHA-256 is `c6f5ea618213627006c48dad16a95a2fca66482fc6cf4ba143fee9c5f1a249a0`. Separate transaction `c9b27fb9e390067c05cd066c762ad4c2f2fea43aeef6a7a72e4626100d5b498a` committed `NZAR` plus that hash in a zero-value output. The native run verified its exact output, active-chain membership and transaction proof after reindex.

Payload provenance is `SIMULATED`; cryptographic signatures are real. The original NAZA model was not executed. The certificate acknowledges the unsigned intent, not automatically the policy JSON, branch request, fee cap, owner loss or current maturity. It supplies no spending authority, and its stateless authentication does not consume durable replay-ledger state.

### Focused review and development corrections

Independent source review covered the policy parser, curve/role checks, exact script encoding, explicit trust pins, full-parent evidence and fee conditions, unsigned/final-state handling, subject binding and CLI boundaries. Controller review covered exact helper/source identity, fixed paths, no-overwrite destinations, post-run identities, required native evidence and authority limits. The native harness was reviewed for actual witness selection, off-by-one maturity, quorum incompleteness, reorganization, final active-chain checks and advisory separation.

Early development attempts corrected the inherited framework's `generateblock` invocation and the need to reload the recipient wallet after node restart. These were harness adjustments; no native source or binary changed. The canonical successful execution was run through the final controller after the source lock was sealed.

### Reproduction and limits

[README.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/README.md) gives reconstruction and controller commands. The report path must be new and inside the project. The source archive includes public vectors and exact reports; raw reports preserve authoring paths, with portable paths documented in their example/evidence indexes. No operational signer private keys, wallet databases or RPC cookies are included in the public run bundle.

The offline inspector establishes restricted byte/evidence relationships. It leaves maturity, active ancestry, unspent status, recipient identity, actual final branch, signatures and native admission unverified. Missing full parent data stays incomplete. Actual chain/script outcomes above are attributed to the native run.

This profile provides no post-quantum spending, inactivity detector, automatic key recovery, challenge window, recovery-destination covenant, custodian independence guarantee or public monetary security result. Hardware signing, mainnet-history validation, broader network operation, public release engineering and stronger recovery constructions remain separate work. [PHASE4_VALIDATION.md](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/docs/PHASE4_VALIDATION.md) preserves the preceding build/test and packaging record unchanged.

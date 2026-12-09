# Part XI — Glossary and source guide

## Glossary of the trust surface

**Active chain.** The currently selected chain under a node's validation and fork-choice rules. A transaction in an inactive block does not have an active-chain confirmation merely because its block data still exists.

**AEAD.** Authenticated encryption with associated data. It protects plaintext integrity and confidentiality under the key and authenticates specified associated data without encrypting that associated data.

**Advisory certificate.** An authenticated statement about a bounded subject and context. In this project it is separate from transaction validity and does not grant spending authority.

**Activation context (H, F, C).** H is the first private-rule height; F is the required block hash at H minus one; C is the nonzero 32-byte fork identity. The complete manifest also identifies the rule profile.

**Anchor.** A transaction commitment to bytes or a digest. Inclusion does not prove scientific truth or the accuracy of an advisory claim.

**Canonical encoding.** A deterministic restricted representation used to make digests and signature transcripts unambiguous. Rejecting duplicate or extra fields is part of some project profiles.

**Checkpoint.** An exact required ancestor block identity. The private split restricts candidate ancestry at its chosen checkpoint.

**CHSH.** A correlation statistic formed from four binary setting-pair expectations. The lab uses a synthetic model and labels its counterfactual branch explicitly.

**Chain domain.** A branch-specific identity included in the private transaction serialization and checked signature digest to separate authorization contexts.

**Commitment.** A digest-based binding to a specified byte representation. Its meaning depends on the representation and context being committed.

**Consensus.** Deterministic rules independently applied by validating nodes. It is distinct from local mempool policy, wallet approval, and advisory review.

**Counterfactual oracle.** A model with an explicitly granted mathematical correlation axiom. `ASSUMED-IMPOSSIBLE` is a required provenance label, not a claim of a physical device.

**CSPRNG.** A cryptographically secure pseudorandom number generator. The operating system supplies cryptographic randomness in this project; the deterministic simulation RNG is not a key source.

**Decapsulation.** The KEM operation that derives the shared secret using the recipient's private key and an encapsulation ciphertext.

**Decoherence.** In quantum physics, the loss of observable coherence through interactions with an environment. The recording uses a broader speculative term; no such physical protective apparatus was verified here.

**Domain separation.** Binding a function's input to a specific protocol, role or context so that a digest or signature is not accidentally interpreted as an authorization for a different purpose.

**Durability.** Preservation of state through specified failures, such as a process restart. Local durable state is not automatically resistant to restoration of an old snapshot.

**Entropy.** An uncertainty measure under a specified probability model and adversary knowledge. A color label or public seed is not necessarily secret entropy.

**Exact review subject.** An identity covering the full private transaction container and expected manifest. It changes when the container bytes change.

**Forward secrecy.** The property that specified past secrets remain protected after later long-term-key compromise, under the protocol's assumptions. The static-recipient booklet does not promise forward secrecy.

**Fork choice.** The rule by which a node selects among eligible histories. The private split retains inherited proof-of-work selection within the required checkpoint ancestry.

**HKDF.** A standardized HMAC-based extract-and-expand key derivation function. The booklet derives separately contextualized per-record keys with HKDF-SHA-512.

**Hybrid signature profile.** A profile requiring multiple signature verification conditions. Its security strengths cannot simply be added as numbers.

**Intent digest.** A binding to the reconstructed unsigned transaction and expected complete manifest. It can persist when owner signatures are added without changing intent.

**KEM.** A key encapsulation mechanism used to establish a shared secret; not a digital signature algorithm.

**Manifest.** A fixed representation of protocol or artifact identity and parameters. Trust in its expected digest must come from a separately selected source.

**Mempool.** A node's local set of unconfirmed transaction candidates. Admission is not confirmation and can change after reorganization or other policy events.

**ML-DSA.** NIST's module-lattice-based digital signature standard. The project uses ML-DSA-65 for advisory signatures, ML-DSA-87 for booklets, and OpenSSH's supported ML-DSA-44 hybrid signature profile in its optional stricter SSH/rotation configuration.

**ML-KEM.** NIST's module-lattice-based key encapsulation standard. The booklet uses ML-KEM-1024; the OpenSSH hybrid uses the upstream ML-KEM-768/X25519 exchange.

**NAZA.** The original local risk-scanner/LLM project. The Bitcoin adapter consumes its bounded export shape and does not execute its model in the integrated demonstrations.

**Nonce.** A value used according to a cryptographic scheme's uniqueness requirements. In AES-GCM, reuse under the same key can be catastrophic.

**Outpoint.** A previous transaction ID and output index identifying a particular output.

**Palette.** A visual and policy compartment identifier, not a security-bit ranking. Each booklet compartment can enroll a separate recipient key.

**PSBT.** Partially signed Bitcoin transaction data structure. The project's private `lpsb` container deliberately has different magic and a mandatory activation context.

**Quorum.** A required number of distinct enrolled identities. The advisory profile uses three of four; the opt-in recovery script uses two of three distinct recovery keys.

**Recovery maturity.** Earliest inclusion height satisfying the funding-relative block delay. Reconfirmation of the same funding transaction at a different height can change it.

**Regtest.** A private development chain mode supporting controlled local mining and testing. It is not a public Bitcoin mainnet split.

**Replay.** Reuse of a previously valid message, signature or operation in an unintended context or repeated acceptance. Different protocol layers require distinct replay defenses.

**SLH-DSA.** NIST's stateless hash-based digital signature standard. The booklet requires SLH-DSA-SHA2-256s alongside ML-DSA-87.

**Simcaster.** The project's research name for a simulated policy signal. The implemented daily draw is not a future observation or a calibrated key-theft detector.

**UTXO.** Unspent transaction output. Spending authority comes from the output's actual committed script conditions.

**Witness.** The data that satisfies a spending script in a witness program; for the recovery policy the branch selector in the final witness determines the executed branch.

## Source guide and reading list

### Primary project sources

**[P1] Native integration.** `ornab74/bitcoin`, commit `a22dc05892696254e11f26cea24a0c50c28eeec7`, branch `naza/native-regtest-32.1`. [Pinned repository tree](https://github.com/ornab74/bitcoin/tree/a22dc05892696254e11f26cea24a0c50c28eeec7). All technical reference records and source excerpts in this volume derive from the preserved checkpoint under `contrib/naza/bitcoin-lab/` unless otherwise noted. The review-only branch and [draft PR #1](https://github.com/ornab74/bitcoin/pull/1) preserve the source collection separately. The phase-five archive SHA-256 is `2ed5f8e276440a377bb47e12befcef5468f01f352e692fa015f5e88a022c76e9`.

**[P2] Bitcoin Core baseline.** Bitcoin Core v32.1, commit `f0de87f040621468b956f01f526a43a010310501`. [Upstream source](https://github.com/bitcoin/bitcoin/tree/f0de87f040621468b956f01f526a43a010310501). Native patch stage digests appear in the archived `fee.lock.json` and source atlas. The code reproduced in the reference uses the original source attribution and notices.

**[R1] Recording.** *Bitcoin an the future of cryptocurrency with Quantum*. [Original post](https://x.com/graylanj/status/2129783170790834206); [recorded Space](https://x.com/i/spaces/1evZRBJpkedoBm). Imported audio SHA-256 `eae531e8a9f24bf46e8d7ad9f075f9cdebe273c5221d9991a1f987c8c92790a3`. The source transcript was generated with automatic speech recognition and contains 371 timestamped segments, 59 marked uncertain. The book cites specific research themes rather than reprinting the transcript or its unverified personal allegations.

**[N1] NAZA reference.** [Pinned original source](https://github.com/ornab74/naza/tree/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1); [actual application](https://github.com/ornab74/naza/blob/65914e1a5f950f8a6b43811bfd54c792ce8c4cd1/main.py); preserved source review in P1. GNU GPL version 3 notices remain with the original project.

**[S1] PQ OpenSSH and Palette PQ.** [Roadscanner PR #14](https://github.com/ornab74/roadscanner/pull/14), source `b7c7513394694a4df44e156e6710dd36fc1ae01e`. [OpenSSH patch and validation](https://github.com/ornab74/bitcoin/tree/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/openssh). [Palette PQ research](https://github.com/ornab74/bitcoin/tree/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/palette-pq). Read the original guide and validation data for the exact implementation, including the JavaScript side-channel and custody limitations. [Original security workflow](https://github.com/ornab74/roadscanner/actions/runs/48228231954).

**[S2] Daily staged identity rotation.** [NAZA PR #8](https://github.com/ornab74/naza/pull/8), source `cda555bd99d41266518ddb4a532f3a56dc52a90b`. [Integrated rotation source](https://github.com/ornab74/bitcoin/tree/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/rotation). The implemented controller separates daily randomized policy from operator-reported evidence.

**[S3] Rotation validation.** [Recorded CI run](https://github.com/ornab74/naza/actions/runs/48237889191). The two selected jobs exercised the local controller/demo and native loopback authentication. This does not describe a production-node deployment.

### Cryptography standards and protocol references

**[C1]** NIST FIPS 203 (2024), [Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://csrc.nist.gov/pubs/fips/203/final).

**[C2]** NIST FIPS 204 (2024), [Module-Lattice-Based Digital Signature Standard](https://csrc.nist.gov/pubs/fips/204/final).

**[C3]** NIST FIPS 205 (2024), [Stateless Hash-Based Digital Signature Standard](https://csrc.nist.gov/pubs/fips/205/final).

**[C4]** Krawczyk and Eronen, RFC 5869 (2010), [HMAC-based Extract-and-Expand Key Derivation Function (HKDF)](https://www.rfc-editor.org/rfc/rfc5869).

**[C5]** McGrew, RFC 5116 (2008), [An Interface and Algorithms for Authenticated Encryption](https://www.rfc-editor.org/rfc/rfc5116).

**[C6]** NIST SP 800-38D (2007), [Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC](https://csrc.nist.gov/pubs/sp/800/38/d/final).

**[C7]** NIST SP 800-90B (2018), [Recommendation for the Entropy Sources Used for Random Bit Generation](https://csrc.nist.gov/pubs/sp/800/90/b/final).

**[C8]** OpenSSH, [Post-quantum cryptography guidance](https://www.openssh.org/pq.html); [10.6 release notes](https://www.openssh.org/txt/release-10.6); [Portable 10.6p2 release notes](https://www.openssh.org/txt/release-10.6p2). Consult the matching client and daemon manuals for supported policy names: [ssh_config](https://man.openbsd.org/ssh_config), [sshd_config](https://man.openbsd.org/sshd_config), [ssh-keygen](https://man.openbsd.org/ssh-keygen.1).

**[C9]** `@noble/post-quantum`, [library documentation and security notes](https://github.com/paulmillr/noble-post-quantum#security). The booklet is pinned to 0.7.1; upstream library and implementation assumptions are independent of the project design.

### Bitcoin specifications

**[B1]** BIP 68, [Relative lock-time using consensus-enforced sequence numbers](https://github.com/bitcoin/bips/blob/master/bip-0068.mediawiki).

**[B2]** BIP 112, [CHECKSEQUENCEVERIFY](https://github.com/bitcoin/bips/blob/master/bip-0112.mediawiki).

**[B3]** BIP 174, [Partially Signed Bitcoin Transaction Format](https://github.com/bitcoin/bips/blob/master/bip-0174.mediawiki).

**[B4]** BIP 370, [PSBT Version 2](https://github.com/bitcoin/bips/blob/master/bip-0370.mediawiki).

**[B5]** BIP 144, [Segregated Witness peer services](https://github.com/bitcoin/bips/blob/master/bip-0144.mediawiki).

**[B6]** BIP 340, [Schnorr Signatures for secp256k1](https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki); BIP 341, [Taproot spending rules](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki); BIP 342, [Tapscript](https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki).

**[B7]** [Bitcoin Improvement Proposals repository](https://github.com/bitcoin/bips). Public proposal status should be checked independently. Neither a proposal nor the private NAZA fork is a claim of network adoption.

### Correlation and experiment methodology

**[Q1]** IBM Quantum documentation, [CHSH inequality tutorial](https://quantum.cloud.ibm.com/docs/en/tutorials/chsh-inequality). This reference illustrates Bell-type correlations in ordinary quantum mechanics; it does not support remote key prediction. The centralized simulator's explicit counterfactual axiom is specified in P1 `oraclelab.py` and its tests.

### Notices

The accompanying source guide preserves repository and commit identities. Code excerpts in the source atlas are from the project checkpoint and upstream Bitcoin Core changes. Bitcoin Core's MIT license notice is included in the book's source package. The separately referenced NAZA and Roadscanner programs retain their own GNU GPL version 3 notices; Portable OpenSSH and third-party components retain their original licenses. The book does not relicense those programs. No physical device, secret key material, production wallet, model weights, or recording audio is distributed with this edition.

## The reviewer's final checklist

The trust-surface approach succeeds only when each claim can be tested against its own authority and evidence. Use this checklist to assess a new revision of the research, not to certify a production deployment.

| Surface | Question that must be answered |
|---|---|
| Consensus | Do two independent nodes agree on the required activation checkpoint, domain, and transaction validity? |
| Wallet | Does the signer review the exact intended recipients, amounts, fee, and branch context? |
| Recovery | Was authority granted by the owner in the funded script, and is maturity derived from the active chain? |
| Advisory | Does the certificate bind a bounded subject and trusted reviewer registry without acquiring spending authority? |
| Simulation | Are the seed, model, assumptions and provenance explicit, and are counterfactual results still labeled? |
| Encrypted booklet | Are recipient enrollment, the complete signed transcript, per-record authentication, policy and replay acceptance checked before release? |
| SSH | Is the actual fresh connection authenticated to the pinned host and negotiated under the selected algorithm policy? |
| Rotation | Can a lost response or restart resume the same transaction without losing the active identity? |
| Publication | Are source pins, test environment, actual observed results and known limitations preserved? |

**The boundary to retain:** evidence may change what an operator chooses to do. It does not silently change what a full node accepts, what a key authorizes, or what an experiment demonstrates. That is the organizing principle of the NAZA Bitcoin research edition.

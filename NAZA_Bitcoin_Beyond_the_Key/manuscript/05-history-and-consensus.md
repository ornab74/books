# Part V — Building a history-preserving Bitcoin split

## 24. Choosing a chain rather than just a program

A Bitcoin Core fork can mean at least three things. It can be a software fork that changes local tooling without changing consensus. It can define an independent blockchain with a new genesis. Or it can create a history-preserving split in which two sets of rules accept a common prefix and then diverge. The research chose the third form for its native experiment. That choice lets the laboratory exercise inherited UTXOs and transaction replay rather than avoiding them by constructing a new ledger from nothing.

In the first milestone the native changes were deliberately small: isolate regtest transport identifiers and matching test fixtures, start a private node, create test wallets, mine mature coinbase outputs, and execute a test transfer. A separate three-node mesh experiment connected independent local nodes in a ring and verified that they agreed on the same tip. This established a controllable development environment. It did not change Bitcoin mainnet or measure mobile-network performance.

The second milestone created a fixed activation context. The three values that determine its meaning are H, the activation height; F, the exact parent checkpoint at H minus one; and C, a nonzero 32-byte chain identity derived from the agreed manifest. The manifest also binds a fixed profile and source revision. The project persists the selected tuple in the node's data directory and refuses a restart that attempts to substitute changed or incomplete parameters for that existing data directory.

### An example of common history

Imagine two isolated nodes have the same block at height 103. Their common history includes a UTXO created in block 90. The laboratory configures a split at height 104 with block 103's hash as F. Before height 104, the ordinary inherited transaction rules apply. At height 104 and later, the private fork requires C in every transaction, including coinbase. The old branch continues to apply its own original transaction rules. Both can refer to the inherited output's original outpoint, but their post-activation spending transactions have different encodings and signing domains.

The inherited balance on each branch is not automatically transferable between branches. A user holding the required keys can potentially spend the inherited output separately in each branch under the applicable rules. A history-preserving split is not a bridge or a redemption promise. It also does not grant access to someone else's balances. The implementation's purpose is to study that distinction with disposable regtest coins, not to choose a public monetary schedule or market identity.

The exact checkpoint protects the selected common prefix. A later branch with more work but a different ancestor at the checkpoint cannot become the selected branch under this manifest. Above the allowed ancestor, inherited proof-of-work chain selection continues. The choice of checkpoint is consequently a consensus decision, not simply a performance setting. A public version would need a fixed and widely reviewable public activation specification. The private pilot leaves those parameters deliberately unset.

## 25. Activation must be enforced everywhere

It is not enough to check a new transaction rule in the wallet or mempool. A block may arrive without its transactions having passed through the local mempool. A node may reorganize to a competing branch, restart, reindex its chainstate, or rebuild from historical data. A consensus rule has to survive all relevant validation paths. The history-split patch therefore introduces checks around contextual block validation and connection, mempool admission at the next candidate height, internal mining and reorganization handling. Its accompanying regression tests exercise the selected paths.

Before activation, domain-bearing transactions are forbidden. At and after activation, a domain is mandatory and must equal C. The coinbase is not exempt. This last detail is valuable: if ordinary coinbase transactions were still allowed, an empty block might accidentally cross the activation boundary under an incomplete protocol. The exact parent checkpoint must also match. Missing parent context is not interpreted as consent to a new history.

### The height boundary and the mempool

A mempool evaluates candidates for potential inclusion in the next block. If the current tip is H minus one, the next candidate is at H, so post-activation rules apply to newly admitted candidates. If a reorganization moves the tip below that boundary, the appropriate rules change with the observed chain context. A wallet that constructs a transaction at one height cannot assume the candidate will still be valid at the time of broadcast. Its review should state the context at which it observed eligibility.

The native test selected activation at height 104. It proved that the new encoding was rejected before activation, ordinary post-activation transactions were rejected by the fork, and an incorrect ancestry was refused. It exercised spending an inherited output and a controlled reorganization across the boundary. Reindex and restart checks preserved the rules. This is a concrete result under a private configuration, not an assertion that actual Bitcoin mainnet historical blocks have been validated by the new program.

### Determinism is an invariant, not a preference

Suppose one validating node runs a NAZA model with different temperature settings, or another node cannot reach the model service. If block validity depended on the resulting risk label, the two nodes could disagree about an identical block. The same problem occurs with live system metrics, mutable configuration registries, and wall-clock interpretation. The implemented activation rule deliberately excludes those inputs. Its predicate is determined by the fixed manifest, block history, transaction data and inherited consensus rules.

That design permits researchers to add richer diagnostics without changing consensus. A local operator may decline to construct a transaction until a review is complete. Another operator may use no model at all. If both eventually receive the same block, they still apply the same rule. Any future change that puts additional authenticated evidence into consensus would need its own bounded deterministic format, fixed authority, activation and failure specification. It is not a change that can be introduced as a wallet setting.

## 26. Two forms of replay protection

A history-preserving split has a replay problem because the two branches share old output identities. If the same signed spending transaction is valid on both branches, broadcasting it to one may unintentionally authorize it on the other. The research implements two complementary separations: a mandatory branch-specific transaction encoding and a branch-specific digest for checked signatures.

The private format introduces an extension using transaction flag `0x02` in the pilot. The chain identity is part of base serialization, not just an extra witness field. It contributes to the transaction ID and weight. Removing witness data does not remove the domain. The pinned ordinary baseline rejects unchanged private transaction bytes. The activated fork rejects ordinary domain-less bytes. Before activation the fork rejects the new domain. Those are format-level checks.

A parser distinction by itself is insufficient because an attacker might reconstruct a transaction with the new encoding. If the underlying signature were still valid after the reconstruction, the old authorization could be reused. The fork therefore also binds its chain identity to the signature digest. Conceptually the profile computes a tagged SHA-256 hash over the chain identity, signature version, and upstream digest, using the domain `BitcoinInnovationLab/HistorySplit/Sig/v1`. The source preserves historical signing semantics outside the private domain and covers legacy, SegWit v0 and Taproot digest paths, including special returns and cached results. The actual code and tests are more authoritative than a simplified formula.

### An important exceptional case

A transaction can use a spending path that does not require a checked owner signature. Some inherited scripts intentionally allow anyone who satisfies a non-signature condition to spend. A new signature digest cannot protect a script that does not check a signature. The byte-level separator still prevents the exact same encoded private transaction from being parsed as an ordinary one, but an independently reconstructed spend may be permitted on both chains. No owner authorization was transferred in that case; the output's original conditions already allowed the spend. A claim of universal replay protection would overstate the guarantee.

The implication for an eventual public split is significant. A migration plan must inventory the inherited script types and unusual paths, not assume every coin is held by a conventional public-key address. It must also distinguish public-key exposure, signature verification, and txid identity. A safe migration plan cannot retroactively invent ownership conditions for inherited outputs without a new consensus decision that changes those outputs' meaning.

### The proof burden of a signing-domain patch

A good negative test starts with a valid baseline signed transaction, adds the private envelope without a new signature, and observes refusal. A complementary test starts with a valid fork-signed transaction and reconstructs it without the domain; its checked signature must not verify on the old branch. Further tests must preserve exact pre-activation hashes and exercise all relevant signature versions, including special hash modes. The research retains tests at both digest and native functional levels. The selected suites do not exhaustively prove that every path in every Bitcoin script is handled; independent consensus review remains essential.

## 27. Source locks and the native branch

The work is preserved as four staged patches against a pinned Bitcoin Core source revision. The first changes private transport identifiers. The second introduces the history-split context and native validation. The third provides fork-aware PSBT construction and signing. The fourth provides bounded private PSBT fee replacement. The recovery phase adds helper logic and a native scenario using existing script semantics; it does not create a fifth native patch.

The lock records the upstream SHA-256 for each affected source file and the expected result after each stage. This is stronger than relying on patch application's exit status alone. A patch can sometimes apply with offsets or on a similar tree. Checking the exact before and after file identities establishes which source bytes were produced. New files have an explicit absent upstream state. The consolidation branch imported the preserved research collection, then applied the four native patches directly to the selected source tree in a separate native branch. The 36 affected source files matched their locked staged digests.

### The distinction between two branches

The review branch `naza/research-consolidation` is based on the existing default branch and stores the complete research package under `contrib/naza/`. It preserves the patch files, tools, evidence and companion components without changing that branch's native consensus source. The branch `naza/native-regtest-32.1` starts from the pinned v32.1 baseline and applies those native patches. It includes the same research tree. This allows a reviewer to inspect both the archival specification and the actual modified C++ source.

The distinction avoids blindly applying a consensus patch to a different upstream revision. A later upstream source change might invalidate assumptions in a patch or require a fresh audit. A clean rebase should be its own engineering milestone with new source locks and rerun validation. There is no automatic guarantee that a correct patch for one version has the same behaviour on a later version.

### Reconstructing the laboratory safely

The lab source controllers are designed to create their own work directories and refuse unexpected modifications. A reader should start with a disposable checkout and run the offline tests before creating nodes. The commands in the archived reference distinguish the original baseline build, the split stage, the wallet stage and the fee stage. A native integration test uses isolated local regtest directories and disposable wallets. It is not necessary to start an ordinary mainnet node or use an existing wallet to understand the experiment.

A source lock verifies source bytes, not the behaviour of the compiler or system libraries. The original native builds were performed in a specified Linux environment, and selected binary copies received loader, RPC and shutdown checks. The consolidation did not rebuild those native binaries from scratch. The book's validation chapter separates those observations. A reviewer should reproduce the relevant native scenario on the intended environment and compare its result to the documented predicates.

## 28. A mesh is not a consensus shortcut

The recording's discussion of individual nodes and mesh networking motivates the first multi-node demonstration. It starts three private nodes, connects them in a ring, mines and synchronizes blocks, checks their tips and cleans up their processes. This is valuable because many single-process tests cannot reveal basic peer lifecycle errors, isolation mistakes, or assumptions about propagation. A successful three-node ring establishes that the specified local network can communicate and agree on the exercised chain.

It does not establish a decentralization metric for a public network. Three loopback processes on one computer share hardware, operating system and administrative control. They are separate processes, not independent economic participants. A ring can partition if a link fails; an untested topology may have other propagation properties. Proof-of-work competition, peer discovery, bandwidth, disk usage and resource limits require independent tests. The laboratory did not measure operation on a phone.

### Future network experiments

A useful next experiment would construct multiple private branches that descend from the allowed checkpoint, introduce a controlled partition and then reconnect the peers. It would compare each node's observed chain tip and work, mempool contents and applicable transaction context before and after reconnection. It would exercise invalid domains and incorrect checkpoint ancestry. It would preserve all node reports with exact configuration identities and use disposable test wallets. The output would distinguish peer connectivity from chain agreement.

The transport security components also need to be placed correctly in such an experiment. Administrative SSH controls the operator's connection to a machine. It is not the Bitcoin P2P transport used by full nodes to relay blocks and transactions. The native private-transport patch changes regtest network identifiers, not the cryptographic design of Bitcoin's peer protocol. The booklet system could carry a signed diagnostic report between separately enrolled services; it is not the consensus message format. A future mesh security proposal should specify which link is being protected, how peers are authenticated, what information remains public, and how a node can recover from failed connections.

The broader vision is a network whose participants can independently run and audit the code, not one that requires every participant to trust a remote prediction model. That vision is compatible with research into secure local tooling and well-defined review evidence. It remains distinct from claims about the physical information access proposed in the recording.

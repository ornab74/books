# Part III — Secure administration and the daily simcaster

## 14. OpenSSH as the transport foundation

Administrative SSH is a separate security boundary from Bitcoin peer-to-peer communication. The project began with the concern that a connection to a cloud node might be exposing information. The correct immediate objective is to verify the algorithms and identity on a fresh connection, not assume that a server is vulnerable solely because it calls itself OpenSSH. A version string does not show the negotiated algorithms, and an application's encrypted storage does not determine the algorithms used by a remote shell.

The Roadscanner fork is based on Portable OpenSSH 10.6p2, pinned to `d449e662b6b8b8cb20e852d8084c269af1c5e8f1`. It identifies itself as `OpenSSH_10.6p2-qrs0.1`. Its compiled defaults narrow the offered key exchanges to the supported ML-KEM-768/X25519 and SNTRUP761/X25519 hybrids, and the traffic cipher to AES-256-GCM. It retains the upstream primitive implementations, framing, authentication and random-number interfaces. The patch, original upstream pin, checksum and validation record live under `contrib/naza/openssh/` in the consolidated tree [S1].

Compiled defaults are not enforcement by themselves. A user or administrator may override defaults through configuration. The companion Python helper therefore supplies an explicit algorithm allowlist and deliberately bypasses inherited SSH configuration. It requires independently verified host-key material, disables connection multiplexing, inherited forwarding and local commands, and avoids password fallback. The `check` command requests a harmless remote `true`, parses bounded diagnostic evidence of the actual exchange, and refuses incomplete verification. The `connect` command selects the same policy for an interactive terminal. It does not claim to cover every SSH client feature.

### Establishing the peer before protecting the link

The host key authenticates the server. A network scan of a host's key only tells the operator what the responding endpoint offered; it does not by itself establish that the endpoint belongs to the intended administrator. The operator must obtain and verify the host public key through a separately trusted path, then enroll it in the dedicated known-hosts file. A changed key needs an explicit migration decision. Automatically trusting the first or latest key would weaken the protection precisely when a connection is being redirected.

The user identity is a different key. Its corresponding public key is enrolled by the server to authorize the user. A post-quantum key exchange can protect session secrecy while the server and user still authenticate with classical signatures. The optional stricter profile requires the supported `ssh-mldsa44-ed25519` hybrid signature type for host and user authentication. The daemon must actually require the authentication method; a permissive server accepting protocol `none` would not demonstrate hybrid public-key authentication. The helper's diagnostic path checks that authentication actually occurred.

### A measured rather than presumed improvement

The original native OpenSSH build ran 332 upstream in-memory key-exchange/rekey tests, 19 helper tests, and four isolated loopback cases. The latter included rejection of a classical-only peer and an incorrect host pin. Those results are historical evidence about the selected fork, not a new test of an arbitrary cloud machine. The source was copied into the Bitcoin project without installing a daemon or changing a production host. To evaluate a real connection, one must use the actual client, actual host policy, independently trusted host identity, and a new negotiated session. The practical problem is verification, not a banner that sounds more advanced.

## 15. Deploying policy without creating a lockout

A cryptographic migration can improve protection while making a server inaccessible if all its authorized clients are suddenly incompatible. The project treats deployment as a separate operational workflow. The test binaries can be built in an isolated directory and selected through `PATH`, leaving the system OpenSSH installation untouched. The example daemon fragment expresses the desired transport policy, but it is not a complete replacement for the distribution's daemon configuration. Administrators must preserve applicable account rules, multi-factor authentication, auditing, and sandboxing.

A client-side test begins with `python3 scripts/pq_ssh.py info` in the OpenSSH component's preserved layout. This reports local capabilities without attempting a network connection. Before connecting, prepare an independently verified known-hosts file and select the correct local identity. The diagnostic connection must be fresh; reusing an already-authenticated multiplexed connection would provide no evidence about a new negotiation. If the client or server does not support the required algorithms, the correct result is a refusal. Silently falling back to an algorithm outside the chosen profile would destroy the meaning of the policy.

On the daemon side, an administrator should inspect the effective configuration using the real daemon and applicable match rules. A valid fragment may be ineffective because of include order. Configuration parsing success and an effective policy listing are useful checks, but the decisive validation is a second fresh authenticated connection through the actual path. Retain an independent recovery method and an existing authorized session until the replacement path has been tested. If a cloud provider's normal console uses SSH, that console may also be affected by the policy; its separate recovery mechanism should be verified before changing the production service.

### A laboratory procedure

The reproducible build is a safe starting point. Clone the exact official Portable OpenSSH tag into a new source directory, check the expected commit, verify the supplied patch hash, and apply the patch only after a successful dry run. Build into an isolated directory. Run the focused helper tests and loopback validation. Inspect the new client's capabilities. This sequence does not require a real node, real SSH credential or publicly exposed service. A mismatch in the upstream revision or a failed patch must stop the procedure rather than trigger an unreviewed repair.

The original patch's source manifest records the upstream commit, tag object, downstream tree identity and patch digest. Those identifiers allow a later reviewer to reconstruct the same source. A binary compiled on another platform may have a different hash even from the same source; reproducible builds require additional controls over toolchain, dependencies and build environment. Do not confuse source identity with bit-for-bit binary reproducibility.

The research branch's helper does not inherit arbitrary bastions, MFA workflows, SSH agent forwarding or IDE integrations. For an organisation where those paths are required, a future adapter must preserve them. Weakening an existing second factor just to make the new policy work would be a regression. The general design lesson is to preserve existing protections unless a reviewed replacement explicitly supplies the same property.

## 16. The daily randomizer: policy rather than prediction

The user's simcaster proposal introduced a daily signal: if the randomizer returns HIGH, replace the node's authentication identity. The original research prompt is retained in the rotation controller:

> signal high if key theft risk exists in our quantum simcaster futuretuned casting

The implemented interpretation is deliberately bounded. It draws a private 32-byte seed from the operating system's cryptographic random source and derives a daily score for the exact configured node and local calendar date using domain-separated HMAC-SHA-512. Separately labeled cyan, amber, violet and silver channels describe the simulation. The channels are not independent physical entropy devices, and the score is never fed to `ssh-keygen`. The new authentication identity is generated by native OpenSSH independently of the simulator.

The score is an integer in the inclusive range 0 through 999,999. The example threshold is 900,000. Under an ideal uniform daily draw this would select approximately ten percent of days as HIGH. The controller persists the decision, so a restart or repeated invocation on the same day cannot reroll it. An explicit operator-reported risk can override a LOW score. The age backstop is 30 days, evaluated when the controller runs. The initial age is based on when the controller enrolled or first observed the bootstrap key, not an independent measurement of its original creation date.

### A quantitative interpretation

For a simplified independent Bernoulli model with daily HIGH probability p = 0.1, the probability of no HIGH result over n days is (1-p)^n. With no age backstop, the mean waiting time to the first HIGH is 1/p = 10 days. At n = 30, the probability of no randomized HIGH is 0.9^30, about 4.24 percent. A backstop at day 30 therefore bounds the planned interval under an ideal schedule. The expected waiting time for the truncated model is the sum of (1-p)^k for k from 0 to 29, which is about 9.58 days. These numbers are illustrative calculations about the rotation policy, not observed theft probabilities, estimates of adversary capabilities, or a guarantee when a scheduler misses runs.

A real deployment must account for unavailable nodes, interrupted rotation, explicit incident evidence, clock changes and failed authentication. The controller refuses backward clock movement and changed pinned policy rather than resampling. Its example timer evaluates at 03:15 America/New_York and is configured to catch up after downtime, not reconstruct every missed day's draw. A pending rotation is a transaction to resume, not a new policy decision to ignore.

### Why a randomized score cannot be evidence of key theft

If the draw is derived solely from a local seed, date and configured identifier, it does not measure the presence of an adversary. One can still select a randomized schedule for operational reasons, but the meaning must remain explicit. The implementation separates the random policy signal from operator-reported risk categories such as `key_exposure`, `revoked_key_use`, and `endpoint_integrity_alert`. The latter are declarations by the operator, not independently authenticated sensors. A high score following a report is an instruction to apply the local policy, not a scientific finding. This preserves the user's research idea without making an unsupported claim about future information access.

## 17. Key rotation as a recoverable transaction

The central challenge in remote identity replacement is not generating a new key. It is changing authority across two systems without assuming that a network response is reliable. Suppose a controller sends a request to append a candidate public key to the server's authorization file. The server may apply the request and then lose the connection before the controller receives confirmation. Retrying by creating a different key can leave multiple untracked authorizations. Replacing the old key first can leave no functioning identity. A recoverable state machine makes each step explicit.

The daily rotation controller records a transaction identifier and seven durable phases. `DECIDED` records the policy outcome. `KEY_STAGED` means a candidate identity is durably available. `REMOTE_ADDED` means its public key has been staged in the node's managed authorization. `NEW_KEY_VERIFIED` records a fresh candidate-authenticated connection. `ACTIVE_POINTER_COMMITTED` selects the candidate locally. `OLD_KEY_REMOVED` records retirement of the previous managed entry. `COMPLETE` follows another verified candidate connection.

The controller serializes local operations with a process lock and persists phases in SQLite. Each backend operation is associated with the transaction identity. Recovery reconciles the existing candidate rather than creating a new one after an uncertain response. Before local cutover, a failed verification keeps the previous identity selected. After cutover, a failed retirement keeps the new identity selected and retries retirement. There is no automatic rollback to an identity that may already have been removed on the node.

### Verifying the actual authenticated identity

A generic SSH success status does not prove which identity authenticated. The node helper uses the authentication information supplied by the daemon through `ExposeAuthInfo` and `SSH_USER_AUTH`. It compares the actual raw public key with the expected identity before accepting a protocol operation. A fresh challenge binds the response to the current request. The helper only manages the dedicated authorization file and refuses unexpected changes to its contents. Its forced command narrows the account to the rotation protocol. It does not grant a model or remote message arbitrary shell authority.

The controller also stores a private snapshot of the independently enrolled host-trust file. This avoids a gap in which the configured trust file changes after it was checked but before the SSH process uses it. Both configured and snapshot bytes must still match the enrolled digest. Trust migration is an explicit action. A different server identity is not accepted merely because it responds to a retry.

### The difference between retirement and eradication

Removing a managed public-key entry prevents that entry from authorizing new sessions under the tested daemon configuration. It does not terminate sessions already established. It does not remove duplicate authorizations in other files or services. It does not erase old private files, invalidate copied certificates or repair compromised local code. The current adapter retains old private files for controlled recovery. The local application must consult the committed active identity for each new connection rather than retain an old path forever.

This is why the test must distinguish authentication rejection from a helper command refusing a request. The original native loopback scenario verified two successive PQ identity rotations and rejection of the retired keys during SSH authentication. It also rejected the wrong host pin and a classical-only peer, and demonstrated a stable same-day decision across restart. The test used disposable local accounts and keys; it did not contact the user's cloud node. The original CI record is cited in [S3].

## 18. The proposed Hyperentropy research program

The current implementation uses standard cryptographic randomness and a reproducible policy sampler. What would it mean to advance the original entropy-generator concept without sacrificing this dependable baseline? A useful architecture begins with independent inputs, explicitly classified by security role. The operating system supplies secret randomness for actual keys. A laboratory device, if later provided, emits raw measurements for separate analysis. A simulator consumes a declared seed and model to create repeatable test data. A risk-policy controller consumes bounded authenticated signals and decides whether to stage a new identity. These channels must not be confused or automatically substituted for one another.

One proposed extension is a multi-compartment evidence aggregator. Each evidence source emits a record with identity, method, acquisition interval, schema and integrity metadata. The receiver validates the source and records whether its output is an observation, declaration, synthetic fixture, or simulation. A deterministic policy can then require a manual review, suspend an application operation, or initiate a preauthorized SSH rotation transaction. None of the sources can insert a secret key into the controller or select a cryptographic algorithm outside the approved profile.

### Experiments before security claims

An experimental conditioner could be evaluated with deliberately biased, stuck, correlated and adversarially controlled input streams. The evaluation should report the raw and conditioned distributions, the assumed adversary knowledge and the failure checks. A stream with a public pattern may produce a random-looking digest, but it does not become secret merely because the conditioner is cryptographic. A simulator that correctly predicts its own data should be credited with reproducibility rather than remote measurement.

A separate operational experiment can measure the consequences of the rotation policy. Compare fixed age schedules and randomized schedules under the same failure distribution. Record the fraction of days on which the node is unreachable, the mean time in each pending phase, the number of retries, and the number of successful cutovers. Measure whether applications actually follow the committed identity. Test rollback of local state, restoration from an old snapshot, and administrator recovery. These metrics describe a protective surface more concretely than a claim of “hyper-encryption.”

The envisioned future system is modular: a research module may be replaced when its assumptions change, while the native cryptography and authorization state machine remain independently inspectable. If a new entropy device is eventually validated, it should be introduced through a carefully reviewed random-source integration that preserves the required security properties even when a supplemental source fails. It should not be wired directly to Bitcoin signing keys on the basis of color or model output.

The proposal in this chapter is not implemented. The existing controller has a specific daily HMAC-derived policy and a tested staged rotation mechanism. The proposed evidence aggregation, physical entropy characterization and performance comparison are research milestones. This separation between future invention and present mechanism is what makes a credible engineering program possible.

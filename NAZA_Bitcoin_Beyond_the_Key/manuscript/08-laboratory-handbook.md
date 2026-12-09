# Part VIII — Laboratory handbook

## 39. A safe first checkout

This handbook is for disposable private test environments. Do not point its controllers at an existing wallet or production node. Do not use real funds, real wallet seeds, or production SSH credentials as fixtures. Start with the integrated native branch and inspect the research collection. The separate review branch preserves the same collection without applying the patches to its newer default-branch baseline.

```bash
git clone --branch naza/native-regtest-32.1 \
  https://github.com/ornab74/bitcoin.git
cd bitcoin/contrib/naza/bitcoin-lab
sha256sum -c MANIFEST.sha256
python3 -m unittest discover -s tests -v
```

The manifest identifies the 439 other files in the 440-file archival checkpoint; it is not intended to hash itself. A failed check is a reason to inspect the file and its source, not to regenerate the manifest until it passes. The source controllers have independent locks for the patch stack and runtime helpers. Keep the verification evidence for the exact checkout and the actual test environment.

For the original native build workflow, consult the retained `docs/BASELINE_README.md`, `docs/PHASE2_README.md`, `docs/PHASE3_README.md`, and `docs/PHASE4_README.md`. The pinned upstream build requires C++20, CMake, Boost and the wallet's SQLite development headers. The helper tools use Python 3.10 or later; the optional cryptographic environment is a separately hash-locked Linux x86-64/CPython profile. Platform versions and requirements can differ from the recorded environment. A copied unsigned binary checkpoint should not be treated as a signed production release.

### Lab A — Rebuild the source stages

The following is the recorded sequence for creating fresh source/build directories and reconstructing the fee stage. It is deliberately separate from the already-applied native GitHub tree. Use one disposable work environment per experiment and inspect the exact path selected by each controller.

```bash
python3 forkctl.py doctor
python3 forkctl.py fetch
python3 forkctl.py patch
python3 forkctl.py build --jobs 2
python3 forkctl.py verify
python3 splitctl.py prepare
python3 psbtctl.py prepare
python3 feectl.py prepare
python3 feectl.py build --jobs 2
python3 feectl.py verify
python3 recoveryctl.py verify
```

A source verification failure, unexpected edit or incomplete build is an explicit blocker. The recovery stage reuses the fee-stage binaries; it does not require a fifth native patch. The purpose of this lab is to reconstruct the expected source and check its identity, not to prove reproducible binary hashes on every operating system.

## 40. Experiment and mesh exercises

### Lab B — Inspect the correlation model

From the Bitcoin lab directory, create a new output path and generate an experiment with the standard-library simulator. Run `python3 oraclelab.py --help` and `python3 oraclelab.py simulate --help` to inspect the exact profile and optional parameters at the pinned revision. The simple recorded invocation is:

```bash
python3 oraclelab.py simulate --output experiment.json
```

The output is a simulated record, not an observation from a quantum device. Open it and identify the scenario, the three branches, the four settings per branch, the analytic and sampled CHSH values, the exact counts and the limitations. Verify that every setting count sums to the specified shots. Compare the null, ordinary-model and oracle branch assumptions. The program provides a verifier for the record and expected commitment; use the digest printed by your own run or the separately selected expected digest for a retained vector.

A negative control is to make a separate copy and alter one count while leaving the claimed sampled statistic unchanged. The parser should refuse inconsistent values. Another is to alter the oracle provenance. A third is to change the expected external digest without altering the record. These exercises test different predicates: internal consistency, required interpretation, and external identity. They do not test physical quantum correlations.

### Lab C — Exercise the native anchor and mesh

After building the baseline binaries, use the documented private-node integration controller. It creates owned regtest data directories, performs a test transfer, anchors an experiment, tests inclusion and invalidation, then attempts cleanup. The three-node mesh controller exercises a ring of separate loopback processes.

```bash
python3 integration_check.py --output-dir .state/integration-run-001
python3 meshctl.py demo \
  --bitcoind "$PWD/.work/bitcoin/build/bin/bitcoind" \
  --bitcoin-cli "$PWD/.work/bitcoin/build/bin/bitcoin-cli" \
  --output mesh-report.json
```

Use fresh report names on repeated runs. Inspect the exact executable paths, active-chain results, peer endpoints and shutdown status in the generated reports. Do not interpret a common chain tip as evidence of independently governed production nodes. The original run used loopback peers, not an internet deployment. A future experiment could deliberately partition and rejoin nodes, but that is not one of the recorded checks.

## 41. Transport and booklet exercises

### Lab D — Reproduce the PQ SSH profile

From the consolidated collection's `openssh/` directory, read `deploy/openssh/UPSTREAM.json`, `deploy/openssh/VALIDATION.md` and `docs/post-quantum-ssh.md`. The source tag is `V_10_6_P2`; the exact pinned upstream commit is `d449e662b6b8b8cb20e852d8084c269af1c5e8f1`. The patch SHA-256 recorded in the manifest is `11eb10bb9f7bd40286c4df98b1b8135c49a7f585f1f6a4a69230a36b966f04ec`. Verify these identities before applying the patch to a new clone. Do not overwrite a system client or reload a production daemon during this lab.

```bash
python3 scripts/pq_ssh.py info
python3 -m unittest discover -s tests -p test_pq_ssh.py -v
```

The isolated upstream build and loopback instructions are in the patch's `contrib/roadscanner-pq/README.md`. The original validation tested the selected algorithm policy, PQ signatures when provisioned, rejection of a wrong host pin, and rejection of a classical-only peer. Those are the desired negative controls. A live connection's check must use a separately verified host public key and actual server authentication policy. A network connection failure is not automatically evidence of a quantum attack.

### Lab E — Inspect the Palette PQ surface

From `palette-pq/` (not the Bitcoin lab directory), use the component's preserved package lock. The original experiment tested Node 24.22.3 and the built-in SQLite module. It uses the pinned `@noble/post-quantum` package and platform WebCrypto. Install the locked dependencies in an isolated checkout without lifecycle scripts, then run the exact focused tests and the synthetic demonstration.

```bash
(cd cloudflare && npm ci --ignore-scripts --no-audit --no-fund)
node --test tests/cloudflare-pq-booklets.test.mjs \
  tests/palette-ledger.test.mjs tests/palette-model-proposals.test.mjs
node research/palette-pq/demo.mjs
```

Review the standalone HTML surface in `research/palette-pq/surface-standalone.html`. The displayed measurements come from the archived synthetic crypto run. Its simulated controls are not live cryptographic operations. The demonstration's disposable keys must not be reused. Its operations are typed data proposals, not an arbitrary shell executor. The copied package also contains unrelated deployment script declarations; this laboratory does not execute them.

A useful independent calculation is to compare two inner-object lengths within one record bucket. Compute the reserved plaintext capacity, the sixteen-byte per-record tags, and the approximate hexadecimal expansion. Then identify which metadata the visible header and the timing of requests would still expose. This makes the threat model concrete without changing the cryptographic code.

## 42. Rotation and advisory exercises

### Lab F — Run the simcaster without remote access

From `rotation/`, execute the disposable standard-library demo and focused unit tests:

```bash
python3 naza_rotate.py demo
python3 -m unittest discover -s tests -p 'test_rotation_*.py' -v
```

The demo uses a simulated backend; it generates no actual SSH keys and makes no remote or model requests. Its fourteen assertions cover a HIGH-driven rotation, a stable daily decision, restart, failures on each side of cutover, recovery of the same transaction and an explicit operator report overriding a LOW draw. A passing simulation is not an authentication test. The separate native loopback test accepts the absolute build path of the pinned OpenSSH source. Its instructions are in the preserved `docs/DAILY_KEY_ROTATION.md`.

Observe what the controller does after a timeout. A retry should resume the same staged identity. Before cutover the old pointer remains active; after cutover an old-key retirement failure leaves the new identity selected. The fixture should not be mistaken for a real risk detector. In production, a separate dedicated account, independently enrolled host trust and reviewed server policy are necessary, and existing recovery paths must be preserved. Installing the example timer is not part of this lab.

### Lab G — Verify the certificate backend

From the Bitcoin lab directory, prepare the optional cryptographic environment using the pinned artifact hashes. The lock was created for the documented Linux x86-64/CPython environment. On other platforms inspect the required artifacts and create a reviewed compatible lock rather than disable hash verification.

```bash
python3 -m venv .work/security-env
.work/security-env/bin/python -m pip install \
  --require-hashes -r requirements-security-linux-x86_64.lock
.work/security-env/bin/python naza_attest.py preflight
.work/security-env/bin/python -m unittest discover -s security_tests -v
```

The preflight exercises the actual hybrid backend. The native scenarios with an optional `--naza-python` argument use this interpreter for the real signature operations. A simulated payload is still labeled simulated. A registry digest must be selected independently from the certificate's package. Compare stateless verification with durable acceptance; the former can be repeated, while the latter refuses a previously consumed body. An authenticated disagreement is not an instruction to spend or freeze an output.

## 43. Wallet, replacement and recovery exercises

### Lab H — Preserve unsigned intent

After preparing the appropriate native stage, run the documented wallet test through `psbtctl.py` and the optional cryptographic interpreter. The scenario creates disposable local wallets, private container versions 0 and 2, partial signatures and finalized spends. It verifies context, compares native and independent identifiers, and exercises a separate advisory anchor. The evidence files under `examples/psbt-wallet/` supply retained public examples for offline inspection. A reviewer should compare an unsigned container and its signed counterpart: their exact container identities differ, but the unsigned intent remains equal when the transaction has not changed.

```bash
python3 psbtctl.py test --report .state/psbt-run-001.json \
  --naza-python .work/security-env/bin/python
```

The archived examples and their README identify exact commands, expected manifest digests and input paths. These are better inputs than an arbitrary newly supplied file claiming to be the original. Test a copy with a changed output or context, and observe whether the expected-intent check fails. Do not ask an ordinary wallet or hardware signer to process the private magic as though it were standard PSBT.

### Lab I — Limit the fee-only mutation

Run `feectl.py test` on a fresh report path. The native profile creates a replacement only for an observed original mempool transaction and a selected change output. Inspect the three retained fee comparisons. Check that all input outpoints, sequences, version, locktime and recipient outputs are preserved, and that the fee increase comes only from the selected output. For the Taproot case, inspect the separately retained native witness-only PSBT and the full-parent review copy. Their intent identity should agree while their evidence sufficiency differs.

```bash
python3 feectl.py test --report .state/fee-run-001.json \
  --naza-python .work/security-env/bin/python
```

Compare the old and fresh advisory bindings. An old acknowledgement must not match the new unsigned intent. The fresh certificate does not necessarily bind the reviewer's fee cap; the review report and certificate have different purposes. These checks concern disposable local examples, not a recommendation to send or replace a public transaction.

### Lab J — Observe funding-relative recovery maturity

With the preserved fee-stage build, run the recovery controller. Its fixed scenario verifies the locked source, helpers, binaries and evidence, then creates fresh private nodes and exercises immediate and delayed spends. It creates no replacement native binary.

```bash
python3 recoveryctl.py verify
python3 recoveryctl.py test \
  --report .state/recovery-run-001.json \
  --naza-python .work/security-env/bin/python
```

Identify the original funding height, relative delay, earliest eligible block, and new funding confirmation after the controlled reorganization. Inspect the selected witness branch and compare it with the requested branch in the unsigned review. A single partial recovery signature must not complete the two-of-three branch, and duplicating that same partial must not count as a second signer. The mature owner alternative demonstrates retained eligibility rather than priority. The final active-chain and reindex checks establish the observed outcomes in this private run.

### What to write in a laboratory notebook

For every lab, record the source commit, manifest and helper identities, runtime, command, input digests, expected predicate, observed output, and any cleanup failure. Mark whether the evidence is a fresh observation or an archived result. A refused test is a result to investigate, not a problem to conceal by changing the expected digest. Retain public evidence only after reviewing it for secret material. The laboratory's purpose is to make claims smaller and more precise until someone else can reproduce them.

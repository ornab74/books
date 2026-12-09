# Part VI — Wallets, transaction intent and recovery

## 29. A transaction container is not a transaction

A partially signed transaction is a coordination artifact. It contains enough information for one or more wallets or signers to construct, inspect and contribute signatures to a proposed transaction. Ordinary PSBT version 0 carries an unsigned transaction in its global map. Version 2 reconstructs the unsigned transaction from separate global, input and output fields. The distinction matters in a fork whose base transaction includes a new chain identity. An unknown field that can be dropped or ignored by an ordinary tool is not sufficient protection if it changes the meaning of the signed bytes.

The project uses distinct private container magic, `lpsb` followed by `ff`, rather than ordinary `psbt` followed by `ff`. It requires an exact 69-byte context containing a profile version, activation height, checkpoint and chain identity. A normal tool that does not understand the private encoding should refuse it instead of silently reconstructing an ordinary Bitcoin transaction. The new format is a private convention inspired by the PSBT standards [B3, B4], not a registered Bitcoin PSBT extension.

The native wallet compares the full context with its trusted chain parameters. Comparing C alone would be weaker than comparing the whole activation tuple: the same claimed domain in a container with a different checkpoint or height is a contradictory context. The independent parser similarly requires the expected complete-manifest digest from outside the container. A received container cannot choose the trust anchor by packaging an apparently valid manifest.

### Reconstruction in both versions

For version 0, the embedded unsigned transaction must use the private domain and agree with the global context. For version 2, reconstruction of input outpoints, sequences, outputs, amounts, scripts, locktime and transaction version must preserve the same domain. Inputs may refer to inherited previous transactions that legitimately lack the new domain. The code must parse those previous transactions under their own encoding rather than retroactively adding the new one. Otherwise the computed previous transaction ID would change and fail to identify the actual outpoint.

Combination and conversion paths also require care. Two partial containers may contain signatures for the same transaction but contradictory metadata. Private combination checks matching context and transaction identity. Joining unsigned v0 objects creates a new intent; existing signatures or unsupported private v2 joins are refused in the bounded profile. Conversion that would lose the context is not allowed. These restrictions reduce convenience in exchange for a clear guarantee that the private signing domain is preserved.

The integrated scenario funded and mined native transactions through private versions 0 and 2, including two-of-two multisignature spends with separate local signing wallets. It tested conflicting context, incomplete final fields, contradictory input information, and ordinary PSBT compatibility on the baseline. External hardware signers have not been implemented. The private prefix is intended to prevent those tools from silently interpreting the wrong format, not to advertise compatibility with them.

## 30. What a signing interface must show

A signer needs an independent description of the intended transaction rather than a green indicator produced by the same program that wants it signed. The project implements an independent private-PSBT inspector. It parses the exact container, validates its profile and context, reconstructs the unsigned transaction, reports outpoints, output scripts, amounts, locktime and sequences, and computes identifiers. It checks consistency of prior transaction evidence and reports whether the absolute fee can be determined under the supplied evidence.

Two identifiers are especially important. The exact review subject binds the complete container bytes and expected manifest digest. The unsigned intent binds the reconstructed unsigned transaction bytes and the expected complete-manifest digest. Adding an owner signature changes the exact container identity, but need not change unsigned intent. Changing a recipient amount, script or input changes the unsigned intent. This gives a reviewer a precise object to acknowledge that survives the normal signing process but does not survive a modified payment.

### Complete UTXO evidence

A transaction fee is the sum of its input values minus the sum of its output values. Output values appear directly in the unsigned transaction. Input values must be obtained from the outputs being spent. A PSBT can include a complete previous transaction, a witness UTXO, or both. When a full previous transaction is present, the independent reader can reconstruct its transaction ID and verify that the referenced output has the asserted amount and script. If the full transaction and witness UTXO disagree, the reader rejects the contradiction. When only a witness UTXO is supplied, the bounded fee-review profile does not claim a verified absolute fee.

This does not mean witness UTXO data is invalid in ordinary wallet protocols. It means the independent reviewer has chosen a particular evidence requirement for its own assertion. A validated node may know the actual previous output from its chainstate. Enriching a review copy with the full previous transaction obtained from that node can satisfy the independent review without changing unsigned intent. The original RPC bytes and enriched review bytes must be retained separately so a reader can understand what each proves.

### Acknowledgement and owner signing

The integrated wallet workflow first creates a private Taproot transaction, independently reconstructs its intent, then obtains a simulated NAZA advisory body signed by the real hybrid review keys. After the owner signature is added, the verifier reconstructs the same unsigned intent and verifies the acknowledgement again. A separate transaction commits the certificate-file digest. The certificate's authority remains advisory; it is not a substitute for the native wallet signature. A user should be able to verify the actual payment even without a reviewer or model.

There is a further subtlety: an unsigned intent digest commits the unsigned transaction, but a Bitcoin signature may commit to different fields depending on its signature mode. The intent acknowledgement must not be mistaken for a proof that every supplied signature individually binds every output in the same way. The node evaluates the actual script and signature mode. The bounded review path describes a complete proposed intent and leaves cryptographic spending authority to the underlying rules.

## 31. The bounded fee-replacement profile

Fee replacement is a useful test of whether the wallet has a robust notion of intent. A transaction may be valid and yet remain unconfirmed because its fee is unattractive under current policy. A generic replacement mechanism might change input selection, sequence fields, change placement, recipient outputs or transaction metadata. In a workflow that depends on independent intent review, allowing arbitrary mutation makes it difficult to determine what the owner actually approved.

The private fee-stage implementation therefore defines a deliberately narrow profile. The caller selects a fee rate and a particular original output that the wallet controls and is authorized to reduce as change. The original transaction must be observed in the node's mempool. The replacement preserves version, locktime, input outpoints, input order, actual sequences, and all other outputs. It pays the increased fee by reducing or, when appropriate, removing the one selected output. It does not add other inputs when that change is insufficient. The result is an unsigned private PSBT v0 or v2 requiring new owner authorization.

### Worked fee accounting

Consider a synthetic original that spends 100,000 satoshis, sends 70,000 to a recipient and 29,500 to a selected change script. Its fee is 500 satoshis. A replacement increasing the fee to 1,500 satoshis can preserve the 70,000-satoshi payment and reduce change to 28,500. The added fee is 1,000. A proposed replacement that instead reduces the recipient amount by 1,000 violates the profile even though the total fee is identical. A replacement that adds a new wallet input also violates it. This is not a claim that such transactions are necessarily invalid under ordinary Bitcoin consensus; it is the narrower wallet-review contract.

An independent reviewer receives both original and replacement, plus the trusted manifest digest, independently selected original-intent digest, change index, maximum added fee, and maximum total fee. Without the original intent pin, a malicious party could provide a different original that makes the comparison appear consistent. Without full previous-output evidence, a complete fee approval is unavailable. The reviewer distinguishes incomplete evidence from a failed structural or limit check.

The recorded native cases illustrate the rule. The SegWit v0 private-container case raised the fee from 348 to 1,740 satoshis; the Taproot v2 case from 328 to 1,640; and the two-input v0 case from 484 to 2,520, removing selected change. The latter deliberately preserved nondefault sequences, input ordering and locktime. The replacement transactions displaced their originals from the local mempool and were mined. These are test-chain observations, not advice on what fee to pay on a public network.

### Reauthorization is not optional

The original acknowledgement is bound to the original unsigned intent. A fee increase changes outputs and hence the intent. The old certificate fails the expected context check for the replacement. The integrated scenario obtained a fresh certificate, verified it after owner signing, and committed its digest separately. That fresh certificate authenticates the replacement intent; it does not automatically authenticate the offline review's fee caps or its separate report. If those fields need explicit review authority, their exact digest must be included in a new well-defined certificate purpose.

The mempool condition is an observation, not a reservation. The original may confirm, be displaced, or become invalid before the replacement is signed. Submission still undergoes current node policy. This is why the implementation does not treat an old fee proposal or advisory result as a durable right to enter the mempool.

## 32. Owner-opt-in recovery: commit the authority before the loss

One of the most consequential ideas in the research is that a wallet should be able to respond to possible key exposure or loss without allowing a prediction model or engineer registry to seize inherited funds. The implemented recovery policy uses ordinary Bitcoin script conditions instead of a new global recovery power. The owner chooses the policy by funding an output with an immediate owner path and a delayed two-of-three recovery path.

The descriptor is:

```text
wsh(or_i(pk(OWNER),and_v(v:older(DELAY),multi(2,R1,R2,R3))))
```

The policy builder checks that the supplied public keys are correctly encoded and belong to the secp256k1 curve, that the roles are distinct, and that the delay is a supported positive block count between 1 and 65,535. It constructs the witness script and output script independently. The native descriptor-derived address and script matched the independent output in the demonstration.

The immediate branch requires a valid owner signature. The delayed branch requires two distinct precommitted recovery keys and satisfaction of the relative lock. The owner authorizes the recovery arrangement at the time of funding. Changing a later advisory registry cannot change the recovery keys committed into the output. Rotating this arrangement requires an authorized spend into a new output with a new policy.

### The precise risk of delayed recovery

A relative delay that starts at funding is not a cancellation period that begins after a recovery request. Once the delay expires, two recovery signers may spend the output without the owner's signature even if the owner is alive, active and using the wallet. The owner branch also remains available. The two branches can therefore produce conflicting valid candidate transactions after maturity. The prototype does not grant the owner priority or guarantee a later veto. A user deciding to fund such a policy must understand the actual power granted to the recovery quorum.

This is an important distinction between a model alert and an authority condition. The daily SSH randomizer may trigger local staged rotation because the administrator preauthorizes that bounded workflow. A HIGH score cannot make a Bitcoin recovery path mature sooner or identify a missing owner. The node evaluates the funding confirmation, transaction version, sequence, and script. The implementation does not permit the model to override them.

### Maturity follows active chain state

Under the block-based relative lock semantics used here, earliest inclusion is funding height plus delay. With funding height 104 and delay six, the recovery transaction may be included first at height 110. At tip 108 the next block is 109, too early. At tip 109 the next block is 110, eligible. Reorganization can change this relation without changing the funding transaction ID. The native scenario moved the same funding transaction from height 104 to 105. Its first eligible recovery inclusion moved to 111. The node evicted a pending recovery transaction while it was immature, then admitted it again at the new boundary.

The selected native test exercised both owner and recovery spends in private v0 and v2, duplicate partial signatures, wrong context and several invalid sequence variants. Five spending cases were confirmed on the final active chain after reindex. A competing mature owner alternative was accepted in an admission check but not broadcast or mined. The experiment shows both branches remain eligible; it does not establish who wins a race.

## 33. Recovery review and the actual witness

An unsigned transaction can indicate that its creator intends to use the delayed recovery branch. It does not yet prove which branch will be executed. The witness that satisfies the script selects the branch. A transaction with a recovery-compatible sequence can also carry a witness selecting the immediate owner branch. The independent recovery review therefore reports the requested branch and leaves actual branch execution unverified. The native scenario inspects the finalized witness separately and submits the transaction to the node's script engine.

The bounded independent review handles a one-input, one-positive-output sweep. The caller supplies trusted manifest digest, recovery-policy digest, expected outpoint, expected destination script, requested branch and maximum fee. The reviewer reconstructs the exact script, checks the previous output evidence and the transaction profile, verifies the selected sequence conditions, and computes the fee if the full previous transaction supports it. It does not decide whether the funding output is currently unspent or whether the active chain has reached maturity. Those require current validated chain context.

### A destination and a fee cap are not script restrictions

The funded script in the prototype does not itself restrict the destination of a future recovery transaction or impose a maximum fee. Such constraints are part of the offline review and signing workflow. If the recovery signers cooperate to create a different valid output, the current script does not force them to use the reviewed destination. The advisory certificate acknowledges the unsigned intent; it does not change the script. A future recovery construction that commits to particular destination rules, a cancellation window or additional constraints would require an explicit design and validation of those rules.

This separation is a useful defense against misleading UI. A wallet can display “review passed” and still owe the user a precise explanation of which conditions were checked. It should report when full previous-output evidence is absent, when the requested branch is not yet known to be mature, and when the signature set is incomplete. A positive review must not be described as confirmed spending authority.

The recovery demonstration also authenticated a NAZA acknowledgement for one private v2 recovery intent before and after signatures. The certificate was committed separately and inclusion checked after reindex. The report preserves the fact that its payload was simulated, that the reviewer signatures were real, and that the wallet branches still used secp256k1. The current milestone is owner-selected recovery, not native post-quantum spending.

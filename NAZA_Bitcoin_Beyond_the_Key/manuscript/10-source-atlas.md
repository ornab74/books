# Part X — Annotated source atlas

This appendix reproduces selected source modules and native patch files from the pinned research checkpoint. The introductory notes are editorial reading guides. Listings are unmodified apart from visual line wrapping; the linked source and SHA-256 provide the definitive bytes. A listing may rely on other files in the repository and is not necessarily a standalone program. Upstream Bitcoin Core notices are retained in the accompanying source package. Run only in a disposable private laboratory.


## Atlas 1. The correlation engine

The sampler, exact analytic classification, schema validation and canonical commitment together specify the research experiment. Examine the required provenance labels and the distinction between common-random-number simulation and actual observations.

**Source:** [oraclelab.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/oraclelab.py). SHA-256: `4ec282ec825a4c6017e621a90af7c6bde5878321d17f34ecb607911ea8d72d5c`. 371 source lines.

```python
#!/usr/bin/env python3
"""Synthetic, provenance-labeled CHSH experiment receipts for the local devnet.

This is a centralized classical sampler, not a physical Bell experiment, a
private-key inference method, a mining advantage, or a post-quantum security
proof. The oracle branch grants a declared PR-box correlation axiom. Its output
is always ASSUMED-IMPOSSIBLE, including the zero-strength ablation. Committing a
receipt on a blockchain establishes integrity/inclusion, not scientific truth.

Python 3.10+; standard library only. Numeric decimal results are strings. Seeded
randomness is for reproducible simulations and must never generate wallet keys.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
import hashlib
import hmac
import json
import os
from pathlib import Path
import random
import re
import sys
import tempfile
from typing import Any


SCHEMA = "bitcoin-innovation-lab/chsh-v1"
DOMAIN = b"bitcoin-innovation-lab:chsh-record:v1\0"
MAX_BYTES = 128 * 1024
MAX_SHOTS = 100_000
PPM = 1_000_000
SETTINGS = ("00", "01", "10", "11")
CONTEXT = {
    "chain": "regtest",
    "lab_id": "bitcoin-innovation-lab-v1",
    "recording_sha256": "eae531e8a9f24bf46e8d7ad9f075f9cdebe273c5221d9991a1f987c8c92790a3",
    "source_url": "https://x.com/i/spaces/1evZRBJpkedoBm",
    "source_provenance": "IMPORTED",
}
LIMITATIONS = [
    "Synthetic centralized joint sampling; no physical Bell experiment or spacelike separation.",
    "The oracle branch declares post_quantum_correlation; it is not a prediction of quantum theory.",
    "PR-box correlations do not themselves provide controllable faster-than-light communication.",
    "No real observation, private-key access, mining advantage, or cryptographic security proof is provided.",
    "A digest or chain inclusion authenticates neither the truth of a claim nor a measurement source.",
    "The recording hash identifies imported source bytes; its claims are not independently verified.",
]
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}\Z")
HEX_DIGEST = re.compile(r"[0-9a-f]{64}\Z")


class RecordError(ValueError):
    """Malformed, inconsistent, or mismatched experimental record."""


def _integer(value: Any, minimum: int, maximum: int, name: str) -> int:
    if type(value) is not int or not minimum <= value <= maximum:
        raise RecordError(f"{name} must be an integer in [{minimum}, {maximum}]")
    return value


def _keys(value: Any, keys: set[str], name: str) -> dict[str, Any]:
    if type(value) is not dict or set(value) != keys:
        raise RecordError(f"{name} has missing or unknown fields")
    return value


def _json_types(value: Any, depth: int = 0) -> None:
    if depth > 12:
        raise RecordError("Record nesting is too deep")
    if type(value) is dict:
        if len(value) > 32 or any(type(k) is not str for k in value):
            raise RecordError("Invalid object fields")
        for item in value.values():
            _json_types(item, depth + 1)
    elif type(value) is list:
        if len(value) > 32:
            raise RecordError("Record array is too large")
        for item in value:
            _json_types(item, depth + 1)
    elif type(value) is str:
        if len(value) > 1024:
            raise RecordError("Record string is too long")
    elif type(value) is int:
        if not -(2**63) <= value <= 2**63 - 1:
            raise RecordError("Record integer is out of bounds")
    else:
        raise RecordError("Only objects, lists, strings, and bounded integers are allowed")


def _decimal(value: Decimal) -> str:
    with localcontext() as ctx:
        ctx.prec = 50
        result = value.quantize(Decimal("0.000000000001"), rounding=ROUND_HALF_EVEN)
        # Normalize negative zero to one canonical representation.
        if result == 0:
            result = abs(result)
        return format(result, "f")


def _correlations(visibility_ppm: int, oracle_strength_ppm: int) -> dict[str, Decimal]:
    with localcontext() as ctx:
        ctx.prec = 50
        visibility = Decimal(visibility_ppm) / PPM
        strength = Decimal(oracle_strength_ppm) / PPM
        physical = visibility / Decimal(2).sqrt()
        return {"null": Decimal(0), "physical": physical,
                "oracle": (1 - strength) * physical + strength}


def _classification(visibility_ppm: int, oracle_strength_ppm: int) -> str:
    """Classify the analytic model using exact integer inequalities.

    With C=(P-A)V, its positive correlation magnitude is
    q=C/(P**2 sqrt(2)) + A/P. Squaring nonnegative sides avoids a
    rounded sqrt(2) misclassifying the physical maximum as post-quantum.
    """
    c = (PPM - oracle_strength_ppm) * visibility_ppm
    local_rhs = PPM**2 - 2 * oracle_strength_ppm * PPM
    if local_rhs >= 0 and 2 * c * c <= local_rhs * local_rhs:
        return "local-compatible"
    quantum_rhs = PPM**2 - c
    if 2 * (oracle_strength_ppm * PPM)**2 <= quantum_rhs * quantum_rhs:
        return "quantum-compatible"
    return "beyond-quantum-bound"


def _sampled_chsh(counts: dict[str, list[int]], shots: int) -> str:
    with localcontext() as ctx:
        ctx.prec = 50
        numerator = 0
        for setting in SETTINGS:
            n00, n01, n10, n11 = counts[setting]
            product_sum = n00 + n11 - n01 - n10
            numerator += -product_sum if setting == "11" else product_sum
        return _decimal(Decimal(numerator) / shots)


def _sample(seed: int, shots: int, q: Decimal) -> dict[str, list[int]]:
    """Sample uniform marginals with E_xy = (-1)**(x*y) q.

    All branches restart the same MT19937 seed, using common random draws for
    paired ablations. Probabilities use floor(p * 2**64); the discretization is
    smaller than 2**-64. These joint draws have access to both settings.
    """
    rng = random.Random(seed)
    counts: dict[str, list[int]] = {}
    with localcontext() as ctx:
        ctx.prec = 50
        for setting in SETTINGS:
            correlation = -q if setting == "11" else q
            threshold = int(((1 + correlation) / 2) * (2**64))
            outcome_counts = [0, 0, 0, 0]
            for _ in range(shots):
                a = rng.getrandbits(1)
                same = rng.getrandbits(64) < threshold
                b = a if same else 1 - a
                outcome_counts[2 * a + b] += 1
            counts[setting] = outcome_counts
    return counts


def _validate_scenario(scenario: Any) -> dict[str, Any]:
    scenario = _keys(scenario, {"scenario_id", "seed", "shots_per_setting", "visibility_ppm",
                               "oracle_strength_ppm", "provenance", "sampler"}, "scenario")
    if type(scenario["scenario_id"]) is not str or not IDENTIFIER.fullmatch(scenario["scenario_id"]):
        raise RecordError("scenario_id must be a bounded ASCII identifier")
    _integer(scenario["seed"], 0, 2**63 - 1, "seed")
    _integer(scenario["shots_per_setting"], 1, MAX_SHOTS, "shots_per_setting")
    _integer(scenario["visibility_ppm"], 0, PPM, "visibility_ppm")
    _integer(scenario["oracle_strength_ppm"], 0, PPM, "oracle_strength_ppm")
    if scenario["provenance"] != "SIMULATED":
        raise RecordError("Scenario parameters must remain SIMULATED")
    if scenario["sampler"] != "python-mt19937-getrandbits-v1/common-random-numbers":
        raise RecordError("Unknown sampler version")
    return scenario


def validate_record(record: Any) -> dict[str, Any]:
    _json_types(record)
    record = _keys(record, {"schema", "context", "scenario", "branches", "limitations"}, "record")
    if record["schema"] != SCHEMA:
        raise RecordError("Unknown record schema")
    if record["context"] != CONTEXT:
        raise RecordError("Unexpected chain, lab, or imported source context")
    if record["limitations"] != LIMITATIONS:
        raise RecordError("Required limitations must be preserved")
    scenario = _validate_scenario(record["scenario"])
    shots = scenario["shots_per_setting"]
    correlations = _correlations(scenario["visibility_ppm"], scenario["oracle_strength_ppm"])
    branches = _keys(record["branches"], {"null", "physical", "oracle"}, "branches")
    for name in ("null", "physical", "oracle"):
        branch = _keys(branches[name], {"provenance", "oracle_axioms", "expected_chsh",
                                      "sampled_chsh", "expected_classification", "counts"}, name)
        expected_provenance = "ASSUMED-IMPOSSIBLE" if name == "oracle" else "SIMULATED"
        if branch["provenance"] != expected_provenance:
            raise RecordError(f"{name} provenance cannot be relabeled")
        if branch["oracle_axioms"] != (["post_quantum_correlation"] if name == "oracle" else []):
            raise RecordError(f"{name} has missing or unauthorized oracle axioms")
        counts = _keys(branch["counts"], set(SETTINGS), f"{name}.counts")
        for setting, values in counts.items():
            if type(values) is not list or len(values) != 4:
                raise RecordError(f"{name}.{setting} requires four outcome counts")
            for n in values:
                _integer(n, 0, shots, "outcome count")
            if sum(values) != shots:
                raise RecordError(f"{name}.{setting} count total differs from shots")
        with localcontext() as ctx:
            ctx.prec = 50
            expected = correlations[name] * 4
        if branch["expected_chsh"] != _decimal(expected):
            raise RecordError(f"{name} expected CHSH is inconsistent")
        expected_classification = _classification(
            0 if name == "null" else scenario["visibility_ppm"],
            scenario["oracle_strength_ppm"] if name == "oracle" else 0)
        if branch["expected_classification"] != expected_classification:
            raise RecordError(f"{name} classification is inconsistent")
        if branch["sampled_chsh"] != _sampled_chsh(counts, shots):
            raise RecordError(f"{name} sampled CHSH is inconsistent with its counts")
        if counts != _sample(scenario["seed"], shots, correlations[name]):
            raise RecordError(f"{name} counts do not reproduce from the declared seed and model")
    return record


def canonical_bytes(record: dict[str, Any]) -> bytes:
    """Validate and replay the exact synthetic schema, then encode compact ASCII JSON."""
    validate_record(record)
    data = json.dumps(record, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")
    if len(data) > MAX_BYTES:
        raise RecordError("Record exceeds the 128 KiB bound")
    return data


def commitment(record: dict[str, Any]) -> str:
    """Return a domain-separated digest. A digest by itself is not authenticity."""
    return hashlib.sha256(DOMAIN + canonical_bytes(record)).hexdigest()


def verify_commitment(record: dict[str, Any], expected_commitment: str) -> str:
    if type(expected_commitment) is not str or not HEX_DIGEST.fullmatch(expected_commitment):
        raise RecordError("Expected commitment must be 64 lowercase hexadecimal characters")
    actual = commitment(record)
    if not hmac.compare_digest(actual, expected_commitment):
        raise RecordError("Record does not match the separately supplied expected commitment")
    return actual


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise RecordError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_numeric_constant(value: str) -> None:
    raise RecordError(f"JSON decimals and nonfinite values are forbidden: {value}")


def load_record(path: Path | str) -> dict[str, Any]:
    with Path(path).open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise RecordError("Record exceeds the 128 KiB bound")
    try:
        record = json.loads(data.decode("utf-8"), object_pairs_hook=_unique_object,
                            parse_float=_reject_numeric_constant,
                            parse_constant=_reject_numeric_constant)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise RecordError("Record is not valid bounded UTF-8 JSON") from exc
    return validate_record(record)


def make_record(scenario_id: str = "quantum-lab-001", seed: int = 7, shots: int = 4096,
                visibility_ppm: int = 930000, oracle_strength_ppm: int = 500000) -> dict[str, Any]:
    scenario = _validate_scenario({
        "scenario_id": scenario_id, "seed": seed, "shots_per_setting": shots,
        "visibility_ppm": visibility_ppm, "oracle_strength_ppm": oracle_strength_ppm,
        "provenance": "SIMULATED",
        "sampler": "python-mt19937-getrandbits-v1/common-random-numbers",
    })
    correlations = _correlations(visibility_ppm, oracle_strength_ppm)
    branches = {}
    for name in ("null", "physical", "oracle"):
        counts = _sample(seed, shots, correlations[name])
        with localcontext() as ctx:
            ctx.prec = 50
            expected = correlations[name] * 4
        branches[name] = {
            "provenance": "ASSUMED-IMPOSSIBLE" if name == "oracle" else "SIMULATED",
            "oracle_axioms": ["post_quantum_correlation"] if name == "oracle" else [],
            "expected_chsh": _decimal(expected),
            "sampled_chsh": _sampled_chsh(counts, shots),
            "expected_classification": _classification(
                0 if name == "null" else visibility_ppm,
                oracle_strength_ppm if name == "oracle" else 0),
            "counts": counts,
        }
    record = {"schema": SCHEMA, "context": dict(CONTEXT), "scenario": scenario,
              "branches": branches, "limitations": list(LIMITATIONS)}
    validate_record(record)
    return record


def write_record(path: Path | str, record: dict[str, Any], overwrite: bool = False) -> None:
    """Atomically publish a complete file; replacing one requires explicit opt-in."""
    destination = Path(path).absolute()
    if destination.is_symlink():
        raise RecordError("Refusing a symlinked output path")
    data = canonical_bytes(record) + b"\n"
    temporary: str | None = None
    try:
        with tempfile.NamedTemporaryFile(prefix=".oraclelab-", dir=destination.parent,
                                         delete=False) as handle:
            temporary = handle.name
            os.chmod(temporary, 0o600)
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        if overwrite:
            os.replace(temporary, destination)
        else:
            # A hard-link publish is atomic and fails if the destination exists.
            os.link(temporary, destination)
    finally:
        if temporary is not None:
            Path(temporary).unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    simulate = commands.add_parser("simulate", help="Create a synthetic experiment receipt")
    simulate.add_argument("--output", type=Path, required=True)
    simulate.add_argument("--scenario-id", default="quantum-lab-001")
    simulate.add_argument("--seed", type=int, default=7)
    simulate.add_argument("--shots", type=int, default=4096)
    simulate.add_argument("--visibility-ppm", type=int, default=930000)
    simulate.add_argument("--oracle-strength-ppm", type=int, default=500000)
    simulate.add_argument("--overwrite", action="store_true")
    verify = commands.add_parser("verify", help="Check structure and an optional external commitment")
    verify.add_argument("--input", type=Path, required=True)
    verify.add_argument("--expected-commitment")
    args = parser.parse_args(argv)
    try:
        if args.command == "simulate":
            record = make_record(args.scenario_id, args.seed, args.shots,
                                 args.visibility_ppm, args.oracle_strength_ppm)
            write_record(args.output, record, args.overwrite)
            result = {"created": str(args.output), "commitment": commitment(record),
                      "record_type": "synthetic experiment", "physical_evidence": False}
        else:
            record = load_record(args.input)
            digest = (verify_commitment(record, args.expected_commitment)
                      if args.expected_commitment is not None else commitment(record))
            result = {"valid_structure": True, "commitment": digest,
                      "external_commitment_verified": args.expected_commitment is not None,
                      "physical_evidence": False}
        print(json.dumps(result, indent=2))
        return 0
    except (RecordError, OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 2. Activation manifest

The manifest is the source of the private activation tuple. The implementation defines the canonical body, nonzero chain identity, checkpoint and profile, and verifies the expected digest. The external expected manifest is a trust input, not an untrusted file attribute.

**Source:** [split_manifest.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/split_manifest.py). SHA-256: `a46f09ea8060bc05289aae5a551e31fc30e69f312efb16def2b96b1f2367b6f6`. 262 source lines.

```python
#!/usr/bin/env python3
"""Deterministic manifests for the private regtest history-split laboratory.

A manifest names an activation height and parent anchor; its integrity does
not prove that the anchor exists or that parent history was validated. No
public-chain configuration or activation is performed by this module.

Manifest digest: SHA256(b"bitcoin-innovation-lab:history-split-manifest:v1\\0"
                       + canonical full manifest JSON).
Chain ID: BIP340-style tagged SHA256 of canonical base manifest JSON excluding
chain_id, with tag BitcoinInnovationLab/HistorySplit/ChainID/v1.

Python 3.10+; standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import secrets
import sys
import tempfile
from typing import Any


SCHEMA = "bitcoin-innovation-lab/history-split-manifest/v1"
NETWORK = "regtest"
PARENT_GENESIS = "0f9188f13cb7b2c71f2a335e3a4fc328bf5beb436012afca590b1a11466e2206"
UPSTREAM_COMMIT = "f0de87f040621468b956f01f526a43a010310501"
CHAIN_ID_TAG = "BitcoinInnovationLab/HistorySplit/ChainID/v1"
SIGNATURE_TAG = "BitcoinInnovationLab/HistorySplit/Sig/v1"
DIGEST_DOMAIN = b"bitcoin-innovation-lab:history-split-manifest:v1\0"
MAX_BYTES = 16 * 1024
# The native parser reserves INT_MAX; activation needs a representable successor.
MAX_HEIGHT = 2**31 - 2
HEX32 = re.compile(r"[0-9a-f]{64}\Z")
RULES = {
    "version": 1,
    "activation": "height-and-parent-anchor",
    "transaction_wire_flag": 2,
    "domain_in_base_serialization": True,
    "signature_tag": SIGNATURE_TAG,
    "inherited_utxos": "unchanged",
    "economics": "unchanged-parent-regtest",
    "proof_of_work": "unchanged-parent-regtest",
    "naza_authority": "advisory-only",
}
BASE_FIELDS = {"schema", "network", "parent_genesis", "upstream_commit",
               "activation_height", "anchor_hash", "nonce", "rules"}


class ManifestError(ValueError):
    """Malformed or inconsistent development manifest/signature context."""


def _object(value: Any, fields: set[str], name: str) -> dict:
    if type(value) is not dict or set(value) != fields or any(type(k) is not str for k in value):
        raise ManifestError(f"{name} has missing or unknown fields")
    return value


def _hash32(value: Any, name: str, *, nonzero: bool = False) -> str:
    if type(value) is not str or HEX32.fullmatch(value) is None:
        raise ManifestError(f"{name} must be 64 lowercase hexadecimal characters")
    if nonzero and value == "0" * 64:
        raise ManifestError(f"{name} must not be zero")
    return value


def _height(value: Any) -> int:
    if type(value) is not int or not 1 <= value <= MAX_HEIGHT:
        raise ManifestError(f"activation_height must be an integer in [1, {MAX_HEIGHT}]")
    return value


def _encoded(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def tagged_hash(tag: str, payload: bytes) -> bytes:
    """BIP340-style domain separation; this helper does not sign anything."""
    if type(tag) is not str or type(payload) is not bytes:
        raise ManifestError("tagged_hash requires a string tag and bytes payload")
    tag_digest = hashlib.sha256(tag.encode("utf-8")).digest()
    return hashlib.sha256(tag_digest + tag_digest + payload).digest()


def _chain_id(base: dict) -> str:
    return tagged_hash(CHAIN_ID_TAG, _encoded(base)).hex()


def make_manifest(activation_height: int, anchor_hash: str, *, nonce: str | None = None) -> dict:
    """Name a private split; a fresh CSPRNG nonce is used unless one is supplied."""
    _height(activation_height)
    _hash32(anchor_hash, "anchor_hash", nonzero=True)
    if nonce is None:
        nonce = secrets.token_hex(32)
    _hash32(nonce, "nonce")
    base = {"schema": SCHEMA, "network": NETWORK, "parent_genesis": PARENT_GENESIS,
            "upstream_commit": UPSTREAM_COMMIT, "activation_height": activation_height,
            "anchor_hash": anchor_hash, "nonce": nonce, "rules": dict(RULES)}
    manifest = {**base, "chain_id": _chain_id(base)}
    return validate_manifest(manifest)


def validate_manifest(manifest: dict) -> dict:
    _object(manifest, BASE_FIELDS | {"chain_id"}, "manifest")
    fixed = {"schema": SCHEMA, "network": NETWORK, "parent_genesis": PARENT_GENESIS,
             "upstream_commit": UPSTREAM_COMMIT}
    for name, expected in fixed.items():
        if type(manifest[name]) is not str or manifest[name] != expected:
            raise ManifestError(f"Unexpected {name}; this manifest supports only the pinned regtest laboratory")
    _height(manifest["activation_height"])
    _hash32(manifest["anchor_hash"], "anchor_hash", nonzero=True)
    _hash32(manifest["nonce"], "nonce")
    rules = _object(manifest["rules"], set(RULES), "rules")
    for name, expected in RULES.items():
        if type(rules[name]) is not type(expected) or rules[name] != expected:
            raise ManifestError(f"Unexpected rules.{name}; rule changes need a new schema")
    supplied = _hash32(manifest["chain_id"], "chain_id", nonzero=True)
    base = {name: value for name, value in manifest.items() if name != "chain_id"}
    if not hmac.compare_digest(supplied, _chain_id(base)):
        raise ManifestError("chain_id does not match the canonical base manifest")
    if len(_encoded(manifest)) > MAX_BYTES:
        raise ManifestError("Manifest exceeds its byte limit")
    return manifest


def canonical_bytes(manifest: dict) -> bytes:
    return _encoded(validate_manifest(manifest))


def digest(manifest: dict) -> str:
    return hashlib.sha256(DIGEST_DOMAIN + canonical_bytes(manifest)).hexdigest()


def native_args(manifest: dict) -> list[str]:
    validate_manifest(manifest)
    return ["-regtest=1", "-assumevalid=0",
            f"-labsplitheight={manifest['activation_height']}",
            f"-labsplitanchor={manifest['anchor_hash']}",
            f"-labsplitchainid={manifest['chain_id']}"]


def fork_signature_digest(chain_id: str | None, sigversion: int, upstream_digest: bytes) -> bytes:
    """Match native uint256 byte order and domain-wrap each signature version.

    sigversion: 0=BASE, 1=WITNESS_V0, 2=TAPROOT, 3=TAPSCRIPT.
    The caller supplies the existing 32-byte digest in native byte order.
    None preserves it. A zero chain ID is refused rather than confused with
    the native unset-domain sentinel.
    """
    if type(sigversion) is not int or sigversion not in (0, 1, 2, 3):
        raise ManifestError("sigversion must be an integer 0, 1, 2, or 3")
    if type(upstream_digest) is not bytes or len(upstream_digest) != 32:
        raise ManifestError("upstream_digest must contain exactly 32 bytes")
    if chain_id is None:
        return upstream_digest
    _hash32(chain_id, "chain_id", nonzero=True)
    return tagged_hash(SIGNATURE_TAG, bytes.fromhex(chain_id)[::-1] + bytes([sigversion]) + upstream_digest)


def _pairs(items: list[tuple[str, Any]]) -> dict:
    result = {}
    for key, value in items:
        if key in result:
            raise ManifestError("Duplicate JSON key")
        result[key] = value
    return result


def _number_forbidden(value: str) -> None:
    raise ManifestError("Floating-point and non-finite JSON values are not supported")


def _parse_integer(value: str) -> int:
    if len(value.lstrip("-")) > 10:
        raise ManifestError("JSON integer is too large")
    return int(value)


def load_manifest(path: Path) -> dict:
    path = Path(path)
    if path.is_symlink():
        raise ManifestError("Refusing a symlinked manifest input")
    with path.open("rb") as handle:
        raw = handle.read(MAX_BYTES + 1)
    if not 1 <= len(raw) <= MAX_BYTES:
        raise ManifestError("Manifest is empty or exceeds its byte limit")
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs,
                           parse_float=_number_forbidden, parse_constant=_number_forbidden,
                           parse_int=_parse_integer)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise ManifestError("Invalid bounded UTF-8 manifest JSON") from exc
    return validate_manifest(value)


def write_manifest(path: Path, manifest: dict) -> None:
    destination = Path(path).absolute()
    if destination.is_symlink():
        raise ManifestError("Refusing a symlinked manifest output")
    data = canonical_bytes(manifest) + b"\n"
    temporary: str | None = None
    try:
        with tempfile.NamedTemporaryFile(prefix=".split-manifest-", dir=destination.parent, delete=False) as handle:
            temporary = handle.name
            os.chmod(temporary, 0o600)
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.link(temporary, destination)
    finally:
        if temporary is not None:
            Path(temporary).unlink(missing_ok=True)


def verify_manifest(manifest: dict, expected_digest: str | None = None) -> dict:
    calculated = digest(manifest)
    if expected_digest is not None:
        _hash32(expected_digest, "expected_digest")
        if not hmac.compare_digest(calculated, expected_digest):
            raise ManifestError("Manifest does not match the independently expected digest")
    return {"valid_manifest": True, "digest": calculated, "chain_id": manifest["chain_id"],
            "external_digest_verified": expected_digest is not None,
            "anchor_existence_verified": False, "history_verified": False,
            "activation_performed": False, "native_args": native_args(manifest)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("create", help="Create a private split manifest without activating a chain")
    create.add_argument("--activation-height", "--height", type=int, required=True)
    create.add_argument("--anchor-hash", "--anchor", required=True)
    create.add_argument("--nonce")
    create.add_argument("--output", type=Path, required=True)
    check = commands.add_parser("verify", help="Verify manifest integrity and an optional external digest")
    check.add_argument("--manifest", "--input", type=Path, required=True)
    check.add_argument("--expected-digest")
    args = parser.parse_args(argv)
    try:
        if args.command == "create":
            manifest = make_manifest(args.activation_height, args.anchor_hash, nonce=args.nonce)
            write_manifest(args.output, manifest)
            result = {"created": str(args.output), **verify_manifest(manifest)}
        else:
            result = verify_manifest(load_manifest(args.manifest), args.expected_digest)
        print(json.dumps(result, indent=2))
        return 0
    except (ManifestError, OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 3. The NAZA export adapter

The adapter validates the exact reviewed export shape, binds imported bytes and context, and preserves unknown producer/model fields. Compare its schema with the archived source review in Part IX.

**Source:** [naza_adapter.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/naza_adapter.py). SHA-256: `102d849877db2fa4065db33b020d1dd34d05700d16cba3abb2d7db860924f5b5`. 344 source lines.

```python
#!/usr/bin/env python3
"""Import bounded NAZA exports as context-bound advisory evidence.

This independent adapter does not import or execute NAZA, its model, its device
collector, or its encryption code. A reviewed source revision identifies code
we inspected; it does not establish which code produced an input file. Export
hashes and an optional external digest establish byte consistency, not producer
identity, physical truth, Bitcoin validity, or spending authority.

Python 3.10+; standard library only.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from typing import Any


SCHEMA = "bitcoin-innovation-lab/naza-evidence-v1"
DOMAIN = b"bitcoin-innovation-lab:naza-evidence:v1\0"
REPOSITORY = "https://github.com/ornab74/naza"
REVIEWED_COMMIT = "65914e1a5f950f8a6b43811bfd54c792ce8c4cd1"
MAX_BYTES = 64 * 1024
MAX_RECORD_BYTES = 16 * 1024
MAX_INPUT_BYTES = 4096
MAX_PROMPT_BYTES = 32 * 1024
MAX_HEIGHT = 2**31 - 1
HEX = re.compile(r"[0-9a-f]{64}\Z")
TIMESTAMP = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}\Z")
INPUT_FIELDS = {"location", "road_type", "weather", "traffic", "obstacles", "sensor_notes"}
PURPOSES = {"activation-readiness", "node-health", "research"}
CONTEXT_FIELDS = {"chain_id", "manifest_hash", "activation_height", "anchor_hash",
                  "subject_digest", "observed_height", "expires_height", "purpose"}
SOURCE_FIELDS = {"source_kind", "format", "repository", "adapter_reviewed_source_commit",
                 "executed_source_commit", "model_identity", "backend", "inference_seed",
                 "producer_identity", "raw_sha256", "raw_bytes", "input_sha256",
                 "prompt_sha256", "timestamp_local", "timestamp_timezone", "provenance"}
SEMANTICS = "Unvalidated road-scanner label; no Bitcoin threat interpretation."
LIMITATIONS = [
    "Source kind is caller-declared; this adapter does not authenticate a producer.",
    "The reviewed source commit is not proof of the revision that produced this export.",
    "The original local timestamp has no timezone and is not an activation clock.",
    "An imported label is not a calibrated Bitcoin threat probability or physical measurement.",
    "This record cannot change consensus, fork choice, coin ownership, or spending authority.",
]


class AdapterError(ValueError):
    """Invalid export, evidence record, context, or independent comparison."""


def _object(value: Any, fields: set[str], name: str) -> dict:
    if type(value) is not dict or set(value) != fields or any(type(k) is not str for k in value):
        raise AdapterError(f"{name} has missing or unknown fields")
    return value


def _integer(value: Any, minimum: int, maximum: int, name: str) -> int:
    if type(value) is not int or not minimum <= value <= maximum:
        raise AdapterError(f"{name} must be an integer in [{minimum}, {maximum}]")
    return value


def _text(value: Any, maximum: int, name: str) -> str:
    if type(value) is not str:
        raise AdapterError(f"{name} must be a string")
    try:
        size = len(value.encode("utf-8"))
    except UnicodeEncodeError as exc:
        raise AdapterError(f"{name} is not valid Unicode text") from exc
    if not 1 <= size <= maximum or "\0" in value:
        raise AdapterError(f"{name} must contain 1..{maximum} UTF-8 bytes without NUL")
    return value


def _hash(value: Any, name: str) -> str:
    if type(value) is not str or HEX.fullmatch(value) is None:
        raise AdapterError(f"{name} must be 64 lowercase hexadecimal characters")
    return value


def _timestamp(value: Any) -> str:
    if type(value) is not str or TIMESTAMP.fullmatch(value) is None:
        raise AdapterError("timestamp must be an unzoned YYYY-MM-DD HH:MM:SS string")
    try:
        datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
    except ValueError as exc:
        raise AdapterError("timestamp is not a valid local calendar date/time") from exc
    return value


def _pairs(items: list[tuple[str, Any]]) -> dict:
    result: dict = {}
    for key, value in items:
        if key in result:
            raise AdapterError("Duplicate JSON key")
        result[key] = value
    return result


def _number_forbidden(value: str) -> None:
    raise AdapterError("JSON floats and non-finite values are not allowed")


def _parse_integer(value: str) -> int:
    if len(value.lstrip("-")) > 10:
        raise AdapterError("JSON integer is too large")
    return int(value)


def _json(raw: bytes, limit: int) -> dict:
    if type(raw) is not bytes or not 1 <= len(raw) <= limit:
        raise AdapterError(f"Input must contain 1..{limit} bytes")
    try:
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs,
                           parse_float=_number_forbidden, parse_constant=_number_forbidden,
                           parse_int=_parse_integer)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
        raise AdapterError("Invalid bounded UTF-8 JSON") from exc
    if type(value) is not dict:
        raise AdapterError("JSON root must be an object")
    return value


def _encoded(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def validate_context(context: dict) -> dict:
    _object(context, CONTEXT_FIELDS, "context")
    for name in ("chain_id", "manifest_hash", "anchor_hash", "subject_digest"):
        _hash(context[name], name)
    _integer(context["activation_height"], 1, MAX_HEIGHT, "activation_height")
    observed = _integer(context["observed_height"], 0, MAX_HEIGHT, "observed_height")
    _integer(context["expires_height"], observed, MAX_HEIGHT, "expires_height")
    if type(context["purpose"]) is not str or context["purpose"] not in PURPOSES:
        raise AdapterError("purpose is not supported")
    return context


def parse_export(raw: bytes) -> dict:
    export = _object(_json(raw, MAX_BYTES), {"input", "prompt", "result", "timestamp"}, "export")
    inputs = _object(export["input"], INPUT_FIELDS, "input")
    for name, value in inputs.items():
        _text(value, MAX_INPUT_BYTES, f"input.{name}")
    _text(export["prompt"], MAX_PROMPT_BYTES, "prompt")
    if type(export["result"]) is not str or export["result"] not in {"Low", "Medium", "High"}:
        raise AdapterError("result must be exactly Low, Medium, or High")
    _timestamp(export["timestamp"])
    return export


def build_record(raw: bytes, context: dict, *, source_kind: str = "imported") -> dict:
    """Build an advisory record; source_kind is a caller declaration, not attestation."""
    if type(source_kind) is not str or source_kind not in {"imported", "synthetic"}:
        raise AdapterError("source_kind must be imported or synthetic")
    validate_context(context)
    export = parse_export(raw)
    provenance = "IMPORTED" if source_kind == "imported" else "SIMULATED"
    record = {
        "schema": SCHEMA,
        "context": dict(context),
        "source": {
            "source_kind": source_kind,
            "format": "naza-road-scanner-json",
            "repository": REPOSITORY,
            "adapter_reviewed_source_commit": REVIEWED_COMMIT,
            "executed_source_commit": "UNKNOWN",
            "model_identity": "UNKNOWN",
            "backend": "UNKNOWN",
            "inference_seed": "UNKNOWN",
            "producer_identity": "UNKNOWN",
            "raw_sha256": hashlib.sha256(raw).hexdigest(),
            "raw_bytes": len(raw),
            "input_sha256": hashlib.sha256(_encoded(export["input"])).hexdigest(),
            "prompt_sha256": hashlib.sha256(export["prompt"].encode("utf-8")).hexdigest(),
            "timestamp_local": export["timestamp"],
            "timestamp_timezone": "UNKNOWN",
            "provenance": provenance,
        },
        "assessment": {"label": export["result"], "provenance": provenance, "semantics": SEMANTICS},
        "consensus_authority": False,
        "spending_authority": False,
        "physical_claim_verified": False,
        "limitations": list(LIMITATIONS),
    }
    return validate_record(record)


def validate_record(record: dict) -> dict:
    """Check structure/semantics only; original bytes or a trusted digest are separate."""
    _object(record, {"schema", "context", "source", "assessment", "consensus_authority",
                     "spending_authority", "physical_claim_verified", "limitations"}, "record")
    if record["schema"] != SCHEMA:
        raise AdapterError("Unknown evidence schema")
    validate_context(record["context"])
    source = _object(record["source"], SOURCE_FIELDS, "source")
    kind = source["source_kind"]
    if type(kind) is not str or kind not in {"imported", "synthetic"}:
        raise AdapterError("Invalid source_kind")
    provenance = "IMPORTED" if kind == "imported" else "SIMULATED"
    expected = {"format": "naza-road-scanner-json", "repository": REPOSITORY,
                "adapter_reviewed_source_commit": REVIEWED_COMMIT,
                "executed_source_commit": "UNKNOWN", "model_identity": "UNKNOWN",
                "backend": "UNKNOWN", "inference_seed": "UNKNOWN", "producer_identity": "UNKNOWN",
                "timestamp_timezone": "UNKNOWN", "provenance": provenance}
    for name, value in expected.items():
        if type(source[name]) is not str or source[name] != value:
            raise AdapterError(f"Unsupported or misrepresented source.{name}")
    for name in ("raw_sha256", "input_sha256", "prompt_sha256"):
        _hash(source[name], name)
    _integer(source["raw_bytes"], 1, MAX_BYTES, "raw_bytes")
    _timestamp(source["timestamp_local"])
    assessment = _object(record["assessment"], {"label", "provenance", "semantics"}, "assessment")
    if type(assessment["label"]) is not str or assessment["label"] not in {"Low", "Medium", "High"}:
        raise AdapterError("Invalid advisory label")
    if assessment["provenance"] != provenance or assessment["semantics"] != SEMANTICS:
        raise AdapterError("Advisory provenance or semantics cannot be changed")
    for name in ("consensus_authority", "spending_authority", "physical_claim_verified"):
        if record[name] is not False:
            raise AdapterError(f"{name} must remain false")
    if type(record["limitations"]) is not list or record["limitations"] != LIMITATIONS:
        raise AdapterError("Evidence limitations cannot be changed")
    if len(_encoded(record)) > MAX_RECORD_BYTES:
        raise AdapterError("Evidence record is too large")
    return record


def canonical_bytes(record: dict) -> bytes:
    return _encoded(validate_record(record))


def digest(record: dict) -> str:
    return hashlib.sha256(DOMAIN + canonical_bytes(record)).hexdigest()


def verify_record(record: dict, *, original: bytes | None = None,
                  expected_digest: str | None = None, expected_context: dict | None = None,
                  current_height: int | None = None) -> dict:
    """Report explicitly which independent comparisons were actually supplied."""
    validate_record(record)
    calculated = digest(record)
    if expected_digest is not None and not hmac.compare_digest(calculated, _hash(expected_digest, "expected_digest")):
        raise AdapterError("Record does not match the independently expected digest")
    if expected_context is not None and record["context"] != validate_context(expected_context):
        raise AdapterError("Record does not match the independently expected context")
    if original is not None:
        rebuilt = build_record(original, record["context"], source_kind=record["source"]["source_kind"])
        if not hmac.compare_digest(canonical_bytes(record), canonical_bytes(rebuilt)):
            raise AdapterError("Record does not match the exact original export bytes")
    if current_height is not None:
        height = _integer(current_height, 0, MAX_HEIGHT, "current_height")
        if not record["context"]["observed_height"] <= height <= record["context"]["expires_height"]:
            raise AdapterError("Record is outside its declared height window")
    return {"valid_structure": True, "digest": calculated,
            "original_bytes_verified": original is not None,
            "external_digest_verified": expected_digest is not None,
            "expected_context_verified": expected_context is not None,
            "height_window_verified": current_height is not None,
            "source_provenance": record["source"]["provenance"],
            "producer_authenticated": False, "physical_claim_verified": False,
            "consensus_authority": False, "spending_authority": False}


def _read(path: Path, limit: int) -> bytes:
    if path.is_symlink():
        raise AdapterError("Refusing a symlinked input path")
    with path.open("rb") as handle:
        raw = handle.read(limit + 1)
    if len(raw) > limit:
        raise AdapterError("Input file exceeds the byte limit")
    return raw


def load_record(path: Path) -> dict:
    return validate_record(_json(_read(Path(path), MAX_RECORD_BYTES), MAX_RECORD_BYTES))


def write_record(path: Path, record: dict) -> None:
    """Atomically publish a complete record without replacing an existing path."""
    destination = Path(path).absolute()
    if destination.is_symlink():
        raise AdapterError("Refusing a symlinked output path")
    data = canonical_bytes(record) + b"\n"
    temporary: str | None = None
    try:
        with tempfile.NamedTemporaryFile(prefix=".naza-record-", dir=destination.parent, delete=False) as handle:
            temporary = handle.name
            os.chmod(temporary, 0o600)
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.link(temporary, destination)
    finally:
        if temporary is not None:
            Path(temporary).unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    ingest = commands.add_parser("import", help="Wrap an explicit external or synthetic NAZA-format JSON export")
    ingest.add_argument("--input", type=Path, required=True)
    ingest.add_argument("--context", type=Path, required=True)
    ingest.add_argument("--output", type=Path, required=True)
    ingest.add_argument("--source-kind", choices=("imported", "synthetic"), default="imported")
    check = commands.add_parser("verify", help="Validate structure and optional independent comparisons")
    check.add_argument("--record", type=Path, required=True)
    check.add_argument("--original", type=Path)
    check.add_argument("--expected-digest")
    check.add_argument("--context", type=Path, help="Independently expected context")
    check.add_argument("--height", type=int)
    args = parser.parse_args(argv)
    try:
        context = (_json(_read(args.context, MAX_RECORD_BYTES), MAX_RECORD_BYTES)
                   if args.context is not None else None)
        if args.command == "import":
            record = build_record(_read(args.input, MAX_BYTES), context, source_kind=args.source_kind)
            write_record(args.output, record)
            result = {"created": str(args.output), **verify_record(record)}
        else:
            record = load_record(args.record)
            result = verify_record(record,
                                   original=_read(args.original, MAX_BYTES) if args.original is not None else None,
                                   expected_digest=args.expected_digest, expected_context=context,
                                   current_height=args.height)
        print(json.dumps(result, indent=2))
        return 0
    except (AdapterError, OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 4. Hybrid advisory certificates

Registry construction, signature bytes, verification, freshness and persistent replay state are all part of this module. The crypto backend is separately installed and tested; the demonstration generates disposable signers.

**Source:** [naza_attest.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/naza_attest.py). SHA-256: `fbaf23bd5f0020c473910180ff87c766375dfc6bc21a2950d3422d9803b0f018`. 571 source lines.

```python
#!/usr/bin/env python3
"""Experimental hybrid review certificates for NAZA advisory records.

Three of four explicitly trusted public-key pairs must sign identical bytes with
both Ed25519 and ML-DSA-65. Reviewers authenticate their review, not the original
NAZA producer or a physical claim. Certificates have no consensus/spend powers.
The SQLite ledger prevents repeat/out-of-order acceptance across normal restarts;
it cannot defeat an administrator restoring an old database or compromising keys.
"""
from __future__ import annotations

import argparse
import copy
from dataclasses import dataclass, field
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile
from typing import Any

import naza_adapter

SUITE = "Ed25519+ML-DSA-65-BOTH/v1"
REGISTRY_SCHEMA = "bitcoin-innovation-lab/naza-reviewer-registry/v1"
BODY_SCHEMA = "bitcoin-innovation-lab/naza-review-body/v1"
CERT_SCHEMA = "bitcoin-innovation-lab/naza-review-certificate/v1"
SIGN_DOMAIN = b"BitcoinInnovationLab/NAZA/Review/v1\0"
MLDSA_CONTEXT = b"BitcoinInnovationLab/NAZA/Review/v1"
PINNED_VERSIONS = {"cryptography": "51.0.1", "cffi": "2.1.1", "pycparser": "3.12"}
SCOPE_FIELDS = {"chain_id", "manifest_hash", "activation_height", "anchor_hash"}
DECISIONS = {"ACKNOWLEDGE", "REQUEST_REVIEW"}
HEX = re.compile(r"[0-9a-f]+\Z")
MAX_BYTES = 96 * 1024
MAX_SEQUENCE = 2**63 - 1


class EvidenceError(ValueError):
    def __init__(self, code: str, detail: str):
        self.code = code
        super().__init__(f"{code}: {detail}")


def _fail(code: str, detail: str):
    raise EvidenceError(code, detail)


def _object(value, fields, name):
    if type(value) is not dict or set(value) != set(fields):
        _fail("INVALID", f"Unexpected {name} fields")
    return value


def _integer(value, minimum, maximum, name):
    if type(value) is not int or not minimum <= value <= maximum:
        _fail("INVALID", f"Invalid {name}")
    return value


def _hex(value, size, name):
    if type(value) is not str or len(value) != size * 2 or HEX.fullmatch(value) is None:
        _fail("INVALID", f"Invalid {name} encoding or length")
    return bytes.fromhex(value)


def _canonical(value):
    try:
        raw = json.dumps(value, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
        raise EvidenceError("INVALID", "Invalid canonical JSON") from exc
    if len(raw) > MAX_BYTES:
        _fail("INVALID", "Object exceeds size limit")
    return raw


def _digest(label: bytes, value):
    return hashlib.sha256(label + b"\0" + _canonical(value)).hexdigest()


def _backend():
    try:
        for package, version in PINNED_VERSIONS.items():
            if importlib.metadata.version(package) != version:
                _fail("BACKEND_UNAVAILABLE", f"Use the pinned security environment ({package}=={version})")
        from cryptography.exceptions import InvalidSignature
        from cryptography.hazmat.primitives.asymmetric import ed25519, mldsa
        return ed25519, mldsa, InvalidSignature
    except (ImportError, importlib.metadata.PackageNotFoundError) as exc:
        raise EvidenceError("BACKEND_UNAVAILABLE", "Pinned hybrid signature backend unavailable") from exc


def preflight():
    ed, ml, invalid = _backend()
    from cryptography.hazmat.backends.openssl.backend import backend
    message = b"Isolated NAZA signature self-check; no user data"
    e, p = ed.Ed25519PrivateKey.generate(), ml.MLDSA65PrivateKey.generate()
    se, sp = e.sign(message), p.sign(message, MLDSA_CONTEXT)
    e.public_key().verify(se, message)
    p.public_key().verify(sp, message, MLDSA_CONTEXT)
    checks = 0
    for public, sig, context in [(e.public_key(), se, None), (p.public_key(), sp, MLDSA_CONTEXT)]:
        try:
            if context is None:
                public.verify(sig, message + b"changed")
            else:
                public.verify(sig, message + b"changed", context)
        except invalid:
            checks += 1
        else:
            _fail("BACKEND_UNAVAILABLE", "Tamper self-check unexpectedly accepted")
    try:
        p.public_key().verify(sp, message, b"different-context")
    except invalid:
        checks += 1
    else:
        _fail("BACKEND_UNAVAILABLE", "Context self-check unexpectedly accepted")
    return {"suite": SUITE, "versions": dict(PINNED_VERSIONS),
            "openssl": backend.openssl_version_text(), "round_trip": True,
            "negative_checks": checks, "ed25519_signature_bytes": len(se),
            "mldsa65_signature_bytes": len(sp), "experimental_profile": True,
            "fips_module_certification_claimed": False}


@dataclass(repr=False)
class LabSigner:
    """Ephemeral lab signing handles. Never serialized by the demo."""
    ed_private: Any = field(repr=False)
    ml_private: Any = field(repr=False)

    def public_member(self):
        pair = {"ed25519": self.ed_private.public_key().public_bytes_raw().hex(),
                "mldsa65": self.ml_private.public_key().public_bytes_raw().hex()}
        return {"member_id": _digest(b"BitcoinInnovationLab/NAZA/Reviewer/v1", pair), **pair}


def new_lab_signer():
    ed, ml, _ = _backend()
    return LabSigner(ed.Ed25519PrivateKey.generate(), ml.MLDSA65PrivateKey.generate())


def _scope(context):
    naza_adapter.validate_context(context)
    return {name: context[name] for name in sorted(SCOPE_FIELDS)}


def make_registry(members: list[dict], context: dict, *, epoch: int = 1):
    result = {"schema": REGISTRY_SCHEMA, "suite": SUITE, "scope": _scope(context),
              "epoch": epoch, "threshold": 3, "members": sorted(copy.deepcopy(members), key=lambda m: m["member_id"]),
              "authorization_scope": "advisory-review-only"}
    return validate_registry(result)


def validate_registry(registry):
    _object(registry, {"schema", "suite", "scope", "epoch", "threshold", "members", "authorization_scope"}, "registry")
    if registry["schema"] != REGISTRY_SCHEMA or registry["suite"] != SUITE or registry["authorization_scope"] != "advisory-review-only":
        _fail("INVALID", "Unknown registry suite or authority")
    _object(registry["scope"], SCOPE_FIELDS, "registry scope")
    for name in ("chain_id", "manifest_hash", "anchor_hash"):
        _hex(registry["scope"][name], 32, name)
    _integer(registry["scope"]["activation_height"], 1, 2**31 - 1, "activation_height")
    _integer(registry["epoch"], 1, 2**31 - 1, "epoch")
    if type(registry["threshold"]) is not int or registry["threshold"] != 3:
        _fail("INVALID", "This experimental profile requires threshold three")
    if type(registry["members"]) is not list or len(registry["members"]) != 4:
        _fail("INVALID", "This experimental profile requires four configured key pairs")
    ids, edkeys, mlkeys = [], set(), set()
    for member in registry["members"]:
        _object(member, {"member_id", "ed25519", "mldsa65"}, "member")
        _hex(member["member_id"], 32, "member_id")
        _hex(member["ed25519"], 32, "Ed25519 public key")
        _hex(member["mldsa65"], 1952, "ML-DSA-65 public key")
        expected = _digest(b"BitcoinInnovationLab/NAZA/Reviewer/v1", {k: member[k] for k in ("ed25519", "mldsa65")})
        if member["member_id"] != expected:
            _fail("INVALID", "Reviewer identifier does not bind the key pair")
        ids.append(member["member_id"])
        edkeys.add(member["ed25519"])
        mlkeys.add(member["mldsa65"])
    if ids != sorted(set(ids)) or len(edkeys) != 4 or len(mlkeys) != 4:
        _fail("INVALID", "Reviewer key components must be distinct and sorted")
    _canonical(registry)
    return registry


def registry_digest(registry):
    return _digest(b"BitcoinInnovationLab/NAZA/Registry/v1", validate_registry(registry))


def make_body(record, registry, *, sequence: int, decision: str = "ACKNOWLEDGE"):
    naza_adapter.validate_record(record)
    validate_registry(registry)
    if _scope(record["context"]) != registry["scope"]:
        _fail("WRONG_CONTEXT", "Record does not belong to the configured registry scope")
    body = {"schema": BODY_SCHEMA, "suite": SUITE, "context": copy.deepcopy(record["context"]),
            "record_digest": naza_adapter.digest(record), "registry_digest": registry_digest(registry),
            "epoch": registry["epoch"], "sequence": sequence, "decision": decision,
            "provenance": record["assessment"]["provenance"],
            "consensus_authority": False, "spending_authority": False, "physical_claim_verified": False}
    return validate_body(body)


def validate_body(body):
    _object(body, {"schema", "suite", "context", "record_digest", "registry_digest", "epoch", "sequence", "decision", "provenance", "consensus_authority", "spending_authority", "physical_claim_verified"}, "review body")
    if body["schema"] != BODY_SCHEMA or body["suite"] != SUITE:
        _fail("INVALID", "Unknown review schema or signature suite")
    naza_adapter.validate_context(body["context"])
    _hex(body["record_digest"], 32, "record_digest")
    _hex(body["registry_digest"], 32, "registry_digest")
    _integer(body["epoch"], 1, 2**31 - 1, "epoch")
    _integer(body["sequence"], 1, MAX_SEQUENCE, "sequence")
    if type(body["decision"]) is not str or body["decision"] not in DECISIONS:
        _fail("INVALID", "Unknown advisory review decision")
    if body["provenance"] not in ("IMPORTED", "SIMULATED"):
        _fail("INVALID", "Unsupported provenance")
    for name in ("consensus_authority", "spending_authority", "physical_claim_verified"):
        if body[name] is not False:
            _fail("INVALID", "Advisory certificates cannot acquire other authority")
    _canonical(body)
    return body


def _signing_bytes(body, member_id):
    validate_body(body)
    _hex(member_id, 32, "member_id")
    return SIGN_DOMAIN + _canonical({"body": body, "member_id": member_id})


def sign_body(body, signer: LabSigner):
    _backend()
    member_id = signer.public_member()["member_id"]
    message = _signing_bytes(body, member_id)
    return {"member_id": member_id, "ed25519_signature": signer.ed_private.sign(message).hex(),
            "mldsa65_signature": signer.ml_private.sign(message, MLDSA_CONTEXT).hex()}


def make_certificate(body, signatures):
    return {"schema": CERT_SCHEMA, "body": copy.deepcopy(validate_body(body)),
            "signatures": sorted(copy.deepcopy(signatures), key=lambda s: s["member_id"])}


def body_digest(body):
    return _digest(b"BitcoinInnovationLab/NAZA/ReviewBody/v1", validate_body(body))


def verify_certificate(certificate, record, registry, *, trusted_registry_digest: str,
                       expected_context: dict, current_height: int):
    """Authenticate a review against EXTERNALLY selected registry/context/height.

    This pure verifier does not consume a sequence; use ReplayLedger.accept for
    stateful freshness. Height is supplied by the caller, not network-verified.
    """
    _object(certificate, {"schema", "body", "signatures"}, "certificate")
    if certificate["schema"] != CERT_SCHEMA:
        _fail("INVALID", "Unknown certificate schema")
    _canonical(certificate)
    validate_registry(registry)
    _hex(trusted_registry_digest, 32, "trusted_registry_digest")
    actual_registry_digest = registry_digest(registry)
    if actual_registry_digest != trusted_registry_digest:
        _fail("UNTRUSTED_REGISTRY", "Registry does not match the separately trusted digest")
    naza_adapter.validate_context(expected_context)
    _integer(current_height, 0, 2**31 - 1, "current_height")
    naza_adapter.validate_record(record)
    body = validate_body(certificate["body"])
    if body["context"] != expected_context or record["context"] != expected_context or _scope(expected_context) != registry["scope"]:
        _fail("WRONG_CONTEXT", "Chain, manifest, checkpoint, subject, purpose, or interval differs")
    if body["registry_digest"] != actual_registry_digest or body["epoch"] != registry["epoch"]:
        _fail("UNTRUSTED_REGISTRY", "Review belongs to a different registry or epoch")
    if body["record_digest"] != naza_adapter.digest(record) or body["provenance"] != record["assessment"]["provenance"]:
        _fail("WRONG_RECORD", "Review does not bind this record and provenance")
    if not expected_context["observed_height"] <= current_height <= expected_context["expires_height"]:
        _fail("OUTSIDE_INTERVAL", "Review is not applicable at the supplied block height")
    signatures = certificate["signatures"]
    if type(signatures) is not list or not 3 <= len(signatures) <= 4:
        _fail("INSUFFICIENT_QUORUM", "Three distinct configured reviewers are required")
    members = {m["member_id"]: m for m in registry["members"]}
    ids = []
    ed, ml, invalid = _backend()
    for signature in signatures:
        _object(signature, {"member_id", "ed25519_signature", "mldsa65_signature"}, "signature")
        member_id = signature["member_id"]
        _hex(member_id, 32, "member_id")
        se = _hex(signature["ed25519_signature"], 64, "Ed25519 signature")
        sp = _hex(signature["mldsa65_signature"], 3309, "ML-DSA-65 signature")
        if member_id not in members or member_id in ids:
            _fail("INVALID_SIGNERS", "Unknown or repeated reviewer")
        ids.append(member_id)
        message = _signing_bytes(body, member_id)
        try:
            ed.Ed25519PublicKey.from_public_bytes(bytes.fromhex(members[member_id]["ed25519"])).verify(se, message)
            ml.MLDSA65PublicKey.from_public_bytes(bytes.fromhex(members[member_id]["mldsa65"])).verify(sp, message, MLDSA_CONTEXT)
        except (invalid, ValueError) as exc:
            raise EvidenceError("AUTHENTICATION_FAILED", "Required hybrid signature verification failed") from exc
    if ids != sorted(ids):
        _fail("INVALID_SIGNERS", "Signatures must use canonical reviewer order")
    return {"status": "AUTHENTICATED_ADVISORY", "suite": SUITE, "reviewer_key_quorum": len(ids),
            "configured_key_pairs": 4, "body_digest": body_digest(body), "registry_digest": actual_registry_digest,
            "record_digest": body["record_digest"], "decision": body["decision"], "provenance": body["provenance"],
            "original_producer_authenticated": False, "physical_claim_verified": False,
            "consensus_effect": "NONE", "spending_authority": False, "sequence_consumed": False}


class ReplayLedger:
    """Owned local anti-replay state, bound to one externally trusted key epoch."""
    def __init__(self, path: Path, registry: dict, *, trusted_registry_digest: str, create: bool = False):
        self.path = Path(path).absolute()
        self.registry = copy.deepcopy(validate_registry(registry))
        self.trusted_digest = trusted_registry_digest
        if registry_digest(registry) != _hex(trusted_registry_digest, 32, "trusted_registry_digest").hex():
            _fail("UNTRUSTED_REGISTRY", "Registry digest mismatch")
        if self.path.is_symlink() or any(p.is_symlink() for p in self.path.parents):
            _fail("STATE_ERROR", "Replay state cannot use symlinks")
        if create:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            fd = os.open(self.path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0), 0o600)
            os.close(fd)
        elif not self.path.is_file():
            _fail("STATE_ERROR", "Initialize a new replay ledger explicitly")
        self.db = sqlite3.connect(str(self.path), timeout=5, isolation_level=None)
        try:
            self.db.execute("PRAGMA trusted_schema=OFF")
            self.db.execute("PRAGMA synchronous=FULL")
            if create:
                self.db.executescript("BEGIN IMMEDIATE; CREATE TABLE meta (name TEXT PRIMARY KEY, value TEXT NOT NULL); CREATE TABLE accepted (body_digest TEXT PRIMARY KEY, certificate_digest TEXT NOT NULL, sequence INTEGER NOT NULL); CREATE TABLE votes (member_id TEXT NOT NULL, purpose TEXT NOT NULL, sequence INTEGER NOT NULL, body_digest TEXT NOT NULL, PRIMARY KEY(member_id,purpose,sequence)); CREATE TABLE highwater (member_id TEXT NOT NULL, purpose TEXT NOT NULL, sequence INTEGER NOT NULL, PRIMARY KEY(member_id,purpose)); CREATE TABLE conflicts (body_digest TEXT PRIMARY KEY, certificate_digest TEXT NOT NULL); COMMIT;")
                self.db.execute("BEGIN IMMEDIATE")
                self.db.executemany("INSERT INTO meta(name,value) VALUES (?,?)", [("schema", "naza-replay-ledger/v1"), ("registry_digest", trusted_registry_digest), ("quarantined", "false")])
                self.db.commit()
            if dict(self.db.execute("SELECT name,value FROM meta")) != {"schema": "naza-replay-ledger/v1", "registry_digest": trusted_registry_digest, "quarantined": self._quarantine()}:
                _fail("STATE_ERROR", "Replay ledger schema or registry scope differs")
        except Exception:
            self.db.close()
            raise

    def _quarantine(self):
        row = self.db.execute("SELECT value FROM meta WHERE name='quarantined'").fetchone()
        if row is None or row[0] not in ("true", "false"):
            _fail("STATE_ERROR", "Invalid quarantine state")
        return row[0]

    def close(self):
        self.db.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def accept(self, certificate, record, *, expected_context: dict, current_height: int):
        certificate, record, expected_context = copy.deepcopy((certificate, record, expected_context))
        result = verify_certificate(certificate, record, self.registry, trusted_registry_digest=self.trusted_digest,
                                    expected_context=expected_context, current_height=current_height)
        body = certificate["body"]
        digest = body_digest(body)
        certificate_digest = _digest(b"BitcoinInnovationLab/NAZA/Certificate/v1", certificate)
        purpose, sequence = body["context"]["purpose"], body["sequence"]
        ids = [s["member_id"] for s in certificate["signatures"]]
        self.db.execute("BEGIN IMMEDIATE")
        try:
            if self._quarantine() == "true":
                _fail("CONFLICTED_SCOPE", "Authenticated equivocation requires operator review and a new trusted epoch")
            if self.db.execute("SELECT 1 FROM accepted WHERE body_digest=?", (digest,)).fetchone():
                _fail("REPLAY", "Review body was already consumed")
            for member_id in ids:
                previous = self.db.execute("SELECT body_digest FROM votes WHERE member_id=? AND purpose=? AND sequence=?", (member_id, purpose, sequence)).fetchone()
                if previous is not None and previous[0] != digest:
                    self.db.execute("INSERT OR IGNORE INTO conflicts VALUES (?,?)", (digest, certificate_digest))
                    self.db.execute("UPDATE meta SET value='true' WHERE name='quarantined'")
                    self.db.commit()
                    _fail("CONFLICTING", "Authenticated reviewer equivocation; advisory epoch quarantined")
            for member_id in ids:
                previous = self.db.execute("SELECT sequence FROM highwater WHERE member_id=? AND purpose=?", (member_id, purpose)).fetchone()
                if previous is not None and sequence <= previous[0]:
                    _fail("STALE_SEQUENCE", "Review sequence is older than accepted state")
            self.db.execute("INSERT INTO accepted VALUES (?,?,?)", (digest, certificate_digest, sequence))
            for member_id in ids:
                self.db.execute("INSERT INTO votes VALUES (?,?,?,?)", (member_id, purpose, sequence, digest))
                self.db.execute("INSERT INTO highwater VALUES (?,?,?) ON CONFLICT(member_id,purpose) DO UPDATE SET sequence=excluded.sequence", (member_id, purpose, sequence))
            self.db.commit()
        except Exception:
            if self.db.in_transaction:
                self.db.rollback()
            raise
        return {**result, "status": "ACCEPTED_ADVISORY", "sequence_consumed": True,
                "durable_local_replay_check": True, "rollback_resistant_hardware": False}


def load_json(path: Path):
    path = Path(path)
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_BYTES:
        _fail("INVALID", "Invalid or oversized JSON file")
    def pairs(items):
        result = {}
        for k, v in items:
            if k in result:
                _fail("INVALID", "Duplicate JSON key")
            result[k] = v
        return result
    def bad_number(_):
        _fail("INVALID", "Floats/non-finite values are forbidden")
    def number(s):
        if len(s.lstrip("-")) > 19:
            _fail("INVALID", "Integer is too large")
        return int(s)
    try:
        with path.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            _fail("INVALID", "JSON exceeds the size limit")
        value = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                           parse_float=bad_number, parse_constant=bad_number, parse_int=number)
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise EvidenceError("INVALID", "Invalid bounded UTF-8 JSON") from exc
    _canonical(value)
    return value


def _write(path, value):
    path = Path(path)
    if path.is_symlink() or any(parent.is_symlink() for parent in path.absolute().parents):
        _fail("INVALID", "Output cannot use symlinks")
    data = _canonical(value) + b"\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".naza-review-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, path)
    finally:
        os.unlink(temporary)


def demo(output: Path, manifest: dict):
    import split_manifest
    split_manifest.validate_manifest(manifest)
    output = Path(output)
    if output.exists() or output.is_symlink():
        _fail("INVALID", "Choose a new demo output directory")
    output.mkdir(parents=True)
    report = {"scope": "Synthetic NAZA export; real cryptographic review signatures", "success": False,
              "original_naza_model_executed": False, "physical_claim_verified": False,
              "independent_human_reviewers_demonstrated": False, "private_keys_saved": False,
              "context_anchor_existence_verified_by_this_demo": False, "checks": {}}
    run_error = None
    try:
        report["backend"] = preflight()
        raw = (Path(__file__).resolve().parent / "examples/naza-synthetic-export.json").read_bytes()
        context = {"chain_id": manifest["chain_id"], "manifest_hash": split_manifest.digest(manifest),
                   "activation_height": manifest["activation_height"], "anchor_hash": manifest["anchor_hash"],
                   "subject_digest": hashlib.sha256(b"synthetic activation-readiness subject").hexdigest(),
                   "observed_height": manifest["activation_height"] - 1,
                   "expires_height": min(2**31 - 1, manifest["activation_height"] + 144), "purpose": "activation-readiness"}
        height = context["observed_height"]
        record = naza_adapter.build_record(raw, context, source_kind="synthetic")
        signers = [new_lab_signer() for _ in range(4)]
        registry = make_registry([s.public_member() for s in signers], context)
        trusted = registry_digest(registry)
        body = make_body(record, registry, sequence=1)
        cert = make_certificate(body, [sign_body(body, s) for s in signers[:3]])
        verify_kwargs = {"trusted_registry_digest": trusted, "expected_context": context, "current_height": height}
        report["verification"] = verify_certificate(cert, record, registry, **verify_kwargs)
        for name, field in [("ed25519_tamper_rejected", "ed25519_signature"), ("mldsa65_tamper_rejected", "mldsa65_signature")]:
            altered = copy.deepcopy(cert)
            data = bytearray.fromhex(altered["signatures"][0][field]); data[0] ^= 1
            altered["signatures"][0][field] = data.hex()
            try:
                verify_certificate(altered, record, registry, **verify_kwargs)
            except EvidenceError as exc:
                report["checks"][name] = exc.code
            else:
                raise AssertionError("Tampered signature accepted")
        wrong = dict(context, chain_id="00" * 32)
        try:
            verify_certificate(cert, record, registry, **{**verify_kwargs, "expected_context": wrong})
        except EvidenceError as exc:
            report["checks"]["wrong_chain_rejected"] = exc.code
        else:
            raise AssertionError("Wrong chain accepted")
        try:
            verify_certificate(cert, record, registry, **{**verify_kwargs, "current_height": context["expires_height"] + 1})
        except EvidenceError as exc:
            report["checks"]["expired_rejected"] = exc.code
        else:
            raise AssertionError("Expired certificate accepted")
        with tempfile.TemporaryDirectory(prefix="naza-review-ledger-") as tmp:
            state = Path(tmp) / "replay.sqlite3"
            with ReplayLedger(state, registry, trusted_registry_digest=trusted, create=True) as ledger:
                report["accepted"] = ledger.accept(cert, record, expected_context=context, current_height=height)
            with ReplayLedger(state, registry, trusted_registry_digest=trusted) as ledger:
                try:
                    ledger.accept(cert, record, expected_context=context, current_height=height)
                except EvidenceError as exc:
                    report["checks"]["replay_after_restart_rejected"] = exc.code
                else:
                    raise AssertionError("Replay accepted")
                conflict_body = make_body(record, registry, sequence=1, decision="REQUEST_REVIEW")
                conflict = make_certificate(conflict_body, [sign_body(conflict_body, s) for s in signers[1:]])
                try:
                    ledger.accept(conflict, record, expected_context=context, current_height=height)
                except EvidenceError as exc:
                    report["checks"]["authenticated_conflict_quarantined"] = exc.code
                else:
                    raise AssertionError("Conflicting review accepted")
                next_body = make_body(record, registry, sequence=2)
                next_cert = make_certificate(next_body, [sign_body(next_body, s) for s in signers[:3]])
                try:
                    ledger.accept(next_cert, record, expected_context=context, current_height=height)
                except EvidenceError as exc:
                    report["checks"]["quarantine_persists"] = exc.code
                else:
                    raise AssertionError("Quarantined epoch accepted")
        report["trusted_registry_digest"] = trusted
        for name, obj in [("manifest.json", manifest), ("context.json", context), ("record.json", record), ("registry.json", registry), ("certificate.json", cert)]:
            _write(output / name, obj)
        report["success"] = True
        return report
    except BaseException as exc:
        run_error = exc
        report["error"] = str(exc)
        raise
    finally:
        try:
            _write(output / "report.json", report)
        except Exception:
            if run_error is None:
                raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("preflight")
    d = sub.add_parser("demo")
    d.add_argument("--manifest", type=Path, required=True)
    d.add_argument("--output-dir", type=Path, required=True)
    for command in ("verify", "accept"):
        v = sub.add_parser(command)
        for name in ("certificate", "record", "registry", "context"):
            v.add_argument("--" + name, type=Path, required=True)
        v.add_argument("--trusted-registry-digest", required=True)
        v.add_argument("--height", type=int, required=True)
        if command == "accept":
            v.add_argument("--ledger", type=Path, required=True)
            v.add_argument("--initialize-ledger", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "preflight":
            result = preflight()
        elif args.command == "demo":
            result = demo(args.output_dir, load_json(args.manifest))
        else:
            cert, record, registry, context = [load_json(getattr(args, key)) for key in ("certificate", "record", "registry", "context")]
            if args.command == "verify":
                result = verify_certificate(cert, record, registry, trusted_registry_digest=args.trusted_registry_digest, expected_context=context, current_height=args.height)
            else:
                with ReplayLedger(args.ledger, registry, trusted_registry_digest=args.trusted_registry_digest, create=args.initialize_ledger) as ledger:
                    result = ledger.accept(cert, record, expected_context=context, current_height=args.height)
        print(json.dumps(result, indent=2))
        return 0
    except (EvidenceError, naza_adapter.AdapterError, OSError, sqlite3.Error, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 5. The independent PSBT inspector

This parser reconstructs the private unsigned transaction, validates context and input evidence, and emits two distinct identifiers. Review the bounded reader, canonical map rules, v0/v2 reconstruction, and the fee-evidence branches. It does not verify native script execution.

**Source:** [psbt_review.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/psbt_review.py). SHA-256: `197e1d655cea92b0318a02fe815c6f46c2874a545c04a332aeb6c4a2e2e26c3f`. 711 source lines.

```python
#!/usr/bin/env python3
"""Read-only intent inspection for the private LPSBT laboratory profile.

This tool does not sign, finalize, broadcast, execute scripts, or authenticate
chain state. It independently parses bounded v0/v2 transaction data and binds
the result to an externally expected split-manifest digest. Ordinary Bitcoin
PSBTs are deliberately refused. Other signing metadata is shape-checked where
implemented and otherwise identified as opaque; this is not a full PSBT or
consensus validator.
"""
from __future__ import annotations

import argparse
import base64
import binascii
import hashlib
import hmac
import json
import os
from pathlib import Path
import sys
import tempfile
from typing import Any

import split_manifest


SCHEMA = "bitcoin-innovation-lab/lpsbt-intent-review/v1"
MAGIC = b"lpsb\xff"
IDENTIFIER = b"BitcoinInnovationLab"
CONTEXT_KEY = b"\xfc\x14" + IDENTIFIER + b"\x01"
MAX_BYTES = 8 * 1024 * 1024
MAX_VALUE_BYTES = 4 * 1024 * 1024
MAX_KEY_BYTES = 10_000
MAX_SCRIPT_BYTES = 10_000
MAX_IO = 4096
MAX_MAP_ENTRIES = 4096
MAX_TOTAL_ENTRIES = 20_000
MAX_WITNESS_ITEMS = 10_000
MAX_MONEY = 21_000_000 * 100_000_000
LOCKTIME_THRESHOLD = 500_000_000
UINT32_MAX = 2**32 - 1
SUBJECT_DOMAIN = b"BitcoinInnovationLab/LPSBT/ReviewSubject/v1\0"
INTENT_DOMAIN = b"BitcoinInnovationLab/LPSBT/UnsignedIntent/v1\0"


class ReviewError(ValueError):
    """Bounded format, trust-context, or transaction-consistency failure."""


class Reader:
    def __init__(self, data: bytes):
        self.data = data
        self.offset = 0

    def take(self, length: int) -> bytes:
        if type(length) is not int or length < 0 or length > len(self.data) - self.offset:
            raise ReviewError("Truncated or invalid declared length")
        start = self.offset
        self.offset += length
        return self.data[start:self.offset]

    def uint(self, length: int) -> int:
        return int.from_bytes(self.take(length), "little")

    def compact(self, maximum: int = 2**64 - 1) -> int:
        first = self.uint(1)
        if first < 253:
            value = first
        else:
            length = {253: 2, 254: 4, 255: 8}[first]
            value = self.uint(length)
            if value < {253: 253, 254: 65536, 255: 2**32}[first]:
                raise ReviewError("Noncanonical CompactSize")
        if value > maximum:
            raise ReviewError("Declared count or length exceeds the inspection limit")
        return value

    def vector(self, maximum: int) -> bytes:
        return self.take(self.compact(maximum))

    def finish(self) -> None:
        if self.offset != len(self.data):
            raise ReviewError("Trailing bytes are not permitted")


def compact(value: int) -> bytes:
    if type(value) is not int or not 0 <= value <= 2**64 - 1:
        raise ReviewError("Invalid CompactSize value")
    if value < 253:
        return bytes([value])
    if value <= 65535:
        return b"\xfd" + value.to_bytes(2, "little")
    if value <= UINT32_MAX:
        return b"\xfe" + value.to_bytes(4, "little")
    return b"\xff" + value.to_bytes(8, "little")


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _txid(data: bytes) -> str:
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()[::-1].hex()


def _canonical(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def _money(raw: bytes) -> int:
    if len(raw) != 8:
        raise ReviewError("Amount must be exactly eight bytes")
    value = int.from_bytes(raw, "little", signed=True)
    if not 0 <= value <= MAX_MONEY:
        raise ReviewError("Amount is outside the inherited money range")
    return value


def _sum_money(values) -> int:
    total = sum(values)
    if not 0 <= total <= MAX_MONEY:
        raise ReviewError("Aggregate amount is outside the inherited money range")
    return total


def _u32(data: bytes) -> int:
    if len(data) != 4:
        raise ReviewError("Field must contain exactly four bytes")
    return int.from_bytes(data, "little")


def _count(data: bytes) -> int:
    reader = Reader(data)
    value = reader.compact(MAX_IO)
    reader.finish()
    return value


def _key_type(key: bytes) -> tuple[int, bytes]:
    reader = Reader(key)
    kind = reader.compact()
    return kind, reader.take(len(key) - reader.offset)


def _proprietary(keydata: bytes) -> tuple[bytes, int, bytes]:
    reader = Reader(keydata)
    identifier = reader.vector(MAX_KEY_BYTES)
    subtype = reader.compact()
    return identifier, subtype, reader.take(len(keydata) - reader.offset)


def _map(reader: Reader, budget: list[int], scope: str) -> dict[bytes, bytes]:
    fields: dict[bytes, bytes] = {}
    while True:
        length = reader.compact(MAX_KEY_BYTES)
        if length == 0:
            return fields
        key = reader.take(length)
        _key_type(key)
        if key in fields:
            raise ReviewError(f"Duplicate key in {scope}")
        budget[0] += 1
        if len(fields) >= MAX_MAP_ENTRIES or budget[0] > MAX_TOTAL_ENTRIES:
            raise ReviewError("Too many map entries")
        value = reader.vector(MAX_VALUE_BYTES)
        fields[key] = value


def _witness(data: bytes) -> None:
    reader = Reader(data)
    for _ in range(reader.compact(MAX_WITNESS_ITEMS)):
        reader.vector(MAX_VALUE_BYTES)
    reader.finish()


def _pubkey_shape(value: bytes) -> bool:
    return ((len(value) == 33 and value[0] in (2, 3))
            or (len(value) == 65 and value[0] == 4))


def _der_shape(signature: bytes) -> None:
    if not 9 <= len(signature) <= 73 or signature[0] != 0x30 or signature[1] != len(signature) - 3:
        raise ReviewError("Malformed DER signature metadata")
    if signature[2] != 2:
        raise ReviewError("Malformed DER R metadata")
    rlen = signature[3]
    if rlen == 0 or 5 + rlen >= len(signature):
        raise ReviewError("Malformed DER R length")
    if signature[4] & 0x80 or (rlen > 1 and signature[4] == 0 and not signature[5] & 0x80):
        raise ReviewError("Noncanonical DER R metadata")
    if signature[4 + rlen] != 2:
        raise ReviewError("Malformed DER S metadata")
    slen = signature[5 + rlen]
    if slen == 0 or rlen + slen + 7 != len(signature):
        raise ReviewError("Malformed DER S length")
    if signature[6 + rlen] & 0x80 or (slen > 1 and signature[6 + rlen] == 0 and not signature[7 + rlen] & 0x80):
        raise ReviewError("Noncanonical DER S metadata")
    if signature[-1] not in (1, 2, 3, 0x81, 0x82, 0x83):
        raise ReviewError("Unsupported ECDSA sighash byte in metadata")


def _tap_sig_shape(value: bytes) -> None:
    if len(value) not in (64, 65) or (len(value) == 65 and value[-1] not in (1, 2, 3, 0x81, 0x82, 0x83)):
        raise ReviewError("Malformed Taproot signature metadata")


def _derivation(value: bytes, *, taproot: bool = False) -> None:
    reader = Reader(value)
    if taproot:
        reader.take(32 * reader.compact(MAX_IO))
    remaining = len(value) - reader.offset
    if remaining < 4 or remaining % 4:
        raise ReviewError("Malformed key-origin metadata")


def _field_shapes(fields: dict[bytes, bytes], scope: str) -> list[dict]:
    """Validate interpreted shapes and identify all remaining opaque fields."""
    opaque = []
    singleton = {
        "global": {0, 2, 3, 4, 5, 6, 0xFB},
        "input": {0, 1, 3, 4, 5, 7, 8, 0x0E, 0x0F, 0x10, 0x11, 0x12, 0x13, 0x17, 0x18},
        "output": {0, 1, 3, 4, 5, 6},
    }[scope]
    for key, value in fields.items():
        kind, data = _key_type(key)
        if kind in singleton and data:
            raise ReviewError(f"Unexpected key data in {scope} field {kind}")
        understood = False
        if kind == 0xFC:
            identifier, subtype, extra = _proprietary(data)
            if identifier == IDENTIFIER:
                if scope != "global" or subtype != 1 or extra or key != CONTEXT_KEY:
                    raise ReviewError("Unsupported or misplaced reserved laboratory context key")
                understood = True
        if scope == "global":
            if kind in (2, 3, 0xFB):
                _u32(value)
                understood = True
            elif kind in (4, 5):
                _count(value)
                understood = True
            elif kind == 6:
                if len(value) != 1 or value[0] & ~7:
                    raise ReviewError("Unknown or malformed transaction-modifiable flags")
                understood = True
            elif kind == 1:
                if len(data) != 78:
                    raise ReviewError("Malformed global extended-public-key metadata")
                _derivation(value)
            elif kind == 0:
                understood = True
        elif scope == "input":
            if kind in (3, 0x0F, 0x10, 0x11, 0x12):
                _u32(value)
                understood = True
            elif kind in (0x0E, 0x17, 0x18):
                if len(value) != 32:
                    raise ReviewError("Malformed 32-byte input field")
                understood = kind == 0x0E
            elif kind in (4, 5, 7):
                if len(value) > MAX_SCRIPT_BYTES:
                    raise ReviewError("Script metadata exceeds the inspection limit")
            elif kind == 8:
                _witness(value)
            elif kind == 2:
                if not _pubkey_shape(data):
                    raise ReviewError("Malformed partial-signature public-key metadata")
                _der_shape(value)
            elif kind == 6:
                if not _pubkey_shape(data):
                    raise ReviewError("Malformed derivation public-key metadata")
                _derivation(value)
            elif kind == 0x13:
                _tap_sig_shape(value)
            elif kind == 0x14:
                if len(data) != 64:
                    raise ReviewError("Malformed Taproot script-signature key")
                _tap_sig_shape(value)
            elif kind == 0x15:
                if not 33 <= len(data) <= 33 + 32 * 128 or (len(data) - 33) % 32 or not value:
                    raise ReviewError("Malformed Taproot leaf/control-block metadata")
                if len(value) - 1 > MAX_SCRIPT_BYTES or value[-1] & 1 or (data[0] & 0xFE) != value[-1]:
                    raise ReviewError("Inconsistent Taproot leaf-version metadata")
            elif kind == 0x16:
                if len(data) != 32:
                    raise ReviewError("Malformed Taproot derivation key")
                _derivation(value, taproot=True)
            elif kind in (0x0A, 0x0B, 0x0C, 0x0D):
                expected_length = 20 if kind in (0x0A, 0x0C) else 32
                if len(data) != expected_length:
                    raise ReviewError("Malformed preimage key")
                try:
                    if kind == 0x0A:
                        calculated = hashlib.new("ripemd160", value).digest()
                    elif kind == 0x0B:
                        calculated = hashlib.sha256(value).digest()
                    elif kind == 0x0C:
                        calculated = hashlib.new("ripemd160", hashlib.sha256(value).digest()).digest()
                    else:
                        calculated = hashlib.sha256(hashlib.sha256(value).digest()).digest()
                except ValueError as exc:
                    raise ReviewError("Required preimage hash is unavailable") from exc
                if not hmac.compare_digest(calculated, data):
                    raise ReviewError("Preimage metadata does not match its hash")
            elif kind in (0, 1):
                understood = True
        else:
            if kind in (0, 1, 4):
                if len(value) > MAX_SCRIPT_BYTES:
                    raise ReviewError("Output script exceeds the inspection limit")
                understood = kind == 4
            elif kind == 2:
                if not _pubkey_shape(data):
                    raise ReviewError("Malformed output derivation key")
                _derivation(value)
            elif kind == 3:
                _money(value)
                understood = True
            elif kind == 5:
                if len(value) != 32:
                    raise ReviewError("Malformed output Taproot internal key")
            elif kind == 7:
                if len(data) != 32:
                    raise ReviewError("Malformed output Taproot derivation key")
                _derivation(value, taproot=True)
        if not understood:
            opaque.append({"type": kind, "key_sha256": _sha(key),
                           "value_bytes": len(value), "value_sha256": _sha(value)})
    return opaque


def _parse_output(reader: Reader) -> dict:
    amount = _money(reader.take(8))
    return {"amount_sats": amount, "script_pubkey": reader.vector(MAX_SCRIPT_BYTES)}


def _serialize_base(tx: dict, *, zero_sequences: bool = False) -> bytes:
    pieces = [tx["version"].to_bytes(4, "little")]
    domain = tx["domain"]
    if domain is not None:
        pieces.append(b"\x00\x02")
    pieces.append(compact(len(tx["inputs"])))
    for item in tx["inputs"]:
        script = item["script_sig"]
        pieces += [bytes.fromhex(item["txid"])[::-1], item["vout"].to_bytes(4, "little"),
                   compact(len(script)), script,
                   (0 if zero_sequences else item["sequence"]).to_bytes(4, "little")]
    pieces.append(compact(len(tx["outputs"])))
    for item in tx["outputs"]:
        script = item["script_pubkey"]
        pieces += [item["amount_sats"].to_bytes(8, "little"), compact(len(script)), script]
    if domain is not None:
        pieces.append(bytes.fromhex(domain)[::-1])
    pieces.append(tx["locktime"].to_bytes(4, "little"))
    return b"".join(pieces)


def _parse_transaction(raw: bytes, *, unsigned: bool) -> dict:
    if not raw or len(raw) > MAX_VALUE_BYTES:
        raise ReviewError("Transaction exceeds the inspection limit")
    reader = Reader(raw)
    version = reader.uint(4)
    count = reader.compact(MAX_IO)
    flags = 0
    if count == 0:
        flags = reader.uint(1)
        if flags not in (1, 2, 3):
            raise ReviewError("Invalid transaction marker or optional-data flags")
        count = reader.compact(MAX_IO)
    if unsigned and flags != 2:
        raise ReviewError("Private v0 unsigned transaction must have domain-only encoding")
    inputs = []
    for _ in range(count):
        item = {"txid": reader.take(32)[::-1].hex(), "vout": reader.uint(4),
                "script_sig": reader.vector(MAX_SCRIPT_BYTES), "sequence": reader.uint(4)}
        if unsigned and item["script_sig"]:
            raise ReviewError("Unsigned transaction has a scriptSig")
        inputs.append(item)
    outputs = [_parse_output(reader) for _ in range(reader.compact(MAX_IO))]
    _sum_money(item["amount_sats"] for item in outputs)
    if flags & 1:
        witness_present = False
        for _ in inputs:
            stack_count = reader.compact(MAX_WITNESS_ITEMS)
            witness_present |= stack_count > 0
            for _ in range(stack_count):
                reader.vector(MAX_VALUE_BYTES)
        if not witness_present:
            raise ReviewError("Superfluous witness encoding")
    domain = reader.take(32)[::-1].hex() if flags & 2 else None
    if domain == "00" * 32:
        raise ReviewError("Zero transaction domain")
    locktime = reader.uint(4)
    reader.finish()
    return {"version": version, "locktime": locktime, "domain": domain,
            "inputs": inputs, "outputs": outputs}


def _context(raw: bytes, manifest: dict) -> dict:
    if len(raw) != 69 or raw[0] != 1:
        raise ReviewError("Unsupported private context version or length")
    value = {"profile_version": 1, "activation_height": _u32(raw[1:5]),
             "anchor_hash": raw[5:37][::-1].hex(), "chain_id": raw[37:69][::-1].hex()}
    for name in ("activation_height", "anchor_hash", "chain_id"):
        if value[name] != manifest[name]:
            raise ReviewError(f"Private context {name} does not match the trusted manifest")
    return value


def _locktime(inputs: list[dict[bytes, bytes]], fallback: int) -> int:
    height_possible = time_possible = True
    heights, times = [], []
    for fields in inputs:
        time_value = _u32(fields[b"\x11"]) if b"\x11" in fields else None
        height_value = _u32(fields[b"\x12"]) if b"\x12" in fields else None
        if time_value is not None:
            if time_value < LOCKTIME_THRESHOLD:
                raise ReviewError("Required time locktime is below its threshold")
            times.append(time_value)
        if height_value is not None:
            if not 0 < height_value < LOCKTIME_THRESHOLD:
                raise ReviewError("Required height locktime is outside its range")
            heights.append(height_value)
        if time_value is not None and height_value is None:
            height_possible = False
        if height_value is not None and time_value is None:
            time_possible = False
    if not height_possible and not time_possible:
        raise ReviewError("Incompatible required locktime types")
    if height_possible and heights:
        return max(heights)
    if time_possible and times:
        return max(times)
    return fallback


def _script_type(script: bytes) -> str:
    if len(script) == 25 and script[:3] == b"\x76\xa9\x14" and script[-2:] == b"\x88\xac":
        return "p2pkh"
    if len(script) == 23 and script[:2] == b"\xa9\x14" and script[-1:] == b"\x87":
        return "p2sh"
    if len(script) == 22 and script[:2] == b"\x00\x14":
        return "p2wpkh"
    if len(script) == 34 and script[:2] == b"\x00\x20":
        return "p2wsh"
    if len(script) == 34 and script[:2] == b"\x51\x20":
        return "p2tr"
    if script[:1] == b"\x6a":
        return "op_return"
    if script == b"\x51":
        return "op_true"
    return "unclassified"


def _output_report(item: dict) -> dict:
    amount = item["amount_sats"]
    return {"amount_sats": amount, "amount_btc": f"{amount // 100_000_000}.{amount % 100_000_000:08d}",
            "script_pubkey_hex": item["script_pubkey"].hex(),
            "script_type_hint": _script_type(item["script_pubkey"])}


def review_binary(raw: bytes, manifest: dict, *, expected_manifest_digest: str) -> dict:
    """Inspect exact binary bytes against separately selected manifest trust.

    The digest argument is mandatory. Its source must be trusted independently;
    this function cannot establish how a caller chose it. A successful result is
    an intent/context review, not authorization or consensus validation.
    """
    if type(raw) is not bytes or not 5 <= len(raw) <= MAX_BYTES:
        raise ReviewError("Private PSBT must be bounded nonempty bytes")
    if type(expected_manifest_digest) is not str or not split_manifest.HEX32.fullmatch(expected_manifest_digest):
        raise ReviewError("An externally expected manifest digest is required")
    try:
        split_manifest.verify_manifest(manifest, expected_manifest_digest)
    except (split_manifest.ManifestError, TypeError, KeyError) as exc:
        raise ReviewError(f"Manifest verification failed: {exc}") from exc
    reader = Reader(raw)
    if reader.take(5) != MAGIC:
        raise ReviewError("Only the private lpsb magic is accepted; ordinary PSBTs are not upgraded")
    budget = [0]
    global_map = _map(reader, budget, "global")
    opaque = [{"scope": "global", **entry} for entry in _field_shapes(global_map, "global")]
    if CONTEXT_KEY not in global_map:
        raise ReviewError("Private PSBT has no mandatory laboratory context")
    context = _context(global_map[CONTEXT_KEY], manifest)
    context["manifest_hash"] = expected_manifest_digest
    version = _u32(global_map[b"\xfb"]) if b"\xfb" in global_map else 0
    if version not in (0, 2):
        raise ReviewError("Only private PSBT versions zero and two are supported")
    if version == 0:
        if b"\x00" not in global_map or any(bytes([kind]) in global_map for kind in range(2, 7)):
            raise ReviewError("Version zero requires an unsigned transaction and forbids version-two globals")
        tx = _parse_transaction(global_map[b"\x00"], unsigned=True)
        if tx["domain"] != context["chain_id"]:
            raise ReviewError("Unsigned transaction domain differs from the mandatory context")
        input_count, output_count = len(tx["inputs"]), len(tx["outputs"])
    else:
        if b"\x00" in global_map or any(key not in global_map for key in (b"\x02", b"\x04", b"\x05")):
            raise ReviewError("Version two requires transaction version/counts and forbids an unsigned-transaction field")
        input_count, output_count = _count(global_map[b"\x04"]), _count(global_map[b"\x05"])
        tx = {"version": _u32(global_map[b"\x02"]), "domain": context["chain_id"],
              "inputs": [], "outputs": []}
    inputs, outputs = [], []
    for scope, count, collection in (("input", input_count, inputs), ("output", output_count, outputs)):
        for index in range(count):
            fields = _map(reader, budget, f"{scope} {index}")
            opaque += [{"scope": scope, "index": index, **entry}
                       for entry in _field_shapes(fields, scope)]
            collection.append(fields)
    reader.finish()
    if version == 0:
        if any(any(bytes([kind]) in item for kind in range(0x0E, 0x13)) for item in inputs):
            raise ReviewError("Version-two input fields occur in version zero")
        if any(b"\x03" in item or b"\x04" in item for item in outputs):
            raise ReviewError("Version-two output fields occur in version zero")
    else:
        for fields in inputs:
            if b"\x0e" not in fields or b"\x0f" not in fields:
                raise ReviewError("Version-two input is missing its outpoint")
            tx["inputs"].append({"txid": fields[b"\x0e"][::-1].hex(), "vout": _u32(fields[b"\x0f"]),
                                  "script_sig": b"", "sequence": _u32(fields[b"\x10"]) if b"\x10" in fields else UINT32_MAX})
        for fields in outputs:
            if b"\x03" not in fields or b"\x04" not in fields:
                raise ReviewError("Version-two output is missing amount or script")
            tx["outputs"].append({"amount_sats": _money(fields[b"\x03"]), "script_pubkey": fields[b"\x04"]})
        fallback = _u32(global_map[b"\x03"]) if b"\x03" in global_map else 0
        tx["locktime"] = _locktime(inputs, fallback)
    outpoints = [(item["txid"], item["vout"]) for item in tx["inputs"]]
    if len(set(outpoints)) != len(outpoints):
        raise ReviewError("Duplicate transaction inputs")
    if any(txid == "00" * 32 and index == UINT32_MAX for txid, index in outpoints):
        raise ReviewError("Coinbase inputs are outside the wallet intent profile")
    output_total = _sum_money(item["amount_sats"] for item in tx["outputs"])
    input_reports, bound_amounts = [], []
    all_bound = bool(inputs)
    signatures, finalized = 0, 0
    for index, (item, fields) in enumerate(zip(tx["inputs"], inputs)):
        bound = None
        witness_claim = None
        if b"\x00" in fields:
            previous = _parse_transaction(fields[b"\x00"], unsigned=False)
            if not previous["inputs"]:
                raise ReviewError("A supplied prior transaction has no inputs")
            if previous["domain"] not in (None, context["chain_id"]):
                raise ReviewError("A supplied prior transaction has the wrong split domain")
            if _txid(_serialize_base(previous)) != item["txid"]:
                raise ReviewError("Supplied prior transaction does not match the input txid")
            if item["vout"] >= len(previous["outputs"]):
                raise ReviewError("Supplied prior transaction has no requested output")
            bound = previous["outputs"][item["vout"]]
        if b"\x01" in fields:
            utxo_reader = Reader(fields[b"\x01"])
            witness_claim = _parse_output(utxo_reader)
            utxo_reader.finish()
        if bound is not None and witness_claim is not None and bound != witness_claim:
            raise ReviewError("Witness and non-witness UTXO data disagree")
        selected = bound if bound is not None else witness_claim
        if bound is None:
            all_bound = False
        else:
            bound_amounts.append(bound["amount_sats"])
        claimed_types = [_key_type(key)[0] for key in fields]
        signatures += sum(kind in (2, 0x13, 0x14) for kind in claimed_types)
        finalized += int(7 in claimed_types or 8 in claimed_types)
        input_reports.append({"index": index, "txid": item["txid"], "vout": item["vout"],
                              "sequence": item["sequence"],
                              "supplied_prevout": None if selected is None else _output_report(selected),
                              "value_source": "TXID_BOUND_PREVIOUS_TRANSACTION" if bound is not None else
                              ("UNVERIFIED_WITNESS_UTXO" if witness_claim is not None else "UNAVAILABLE"),
                              "unspent_status_verified": False,
                              "declared_sighash": _u32(fields[b"\x03"]) if b"\x03" in fields else None})
    bound_total = _sum_money(bound_amounts)
    fee = bound_total - output_total if all_bound else None
    if fee is not None and fee < 0:
        raise ReviewError("Outputs exceed the txid-bound supplied input amounts")
    unsigned = _serialize_base(tx)
    unique = _serialize_base(tx, zero_sequences=version == 2)
    flags = global_map.get(b"\x06", b"\x00")[0]
    intent = {"manifest_hash": expected_manifest_digest, "unsigned_base_hex": unsigned.hex()}
    report = {
        "schema": SCHEMA, "source_provenance": "IMPORTED", "context": context,
        "container": {"format": "PRIVATE_LPSBT", "psbt_version": version,
                      "byte_length": len(raw), "sha256": _sha(raw)},
        "transaction": {"unsigned_txid": _txid(unsigned), "psbt_unique_id": _txid(unique),
                        "unsigned_base_hex": unsigned.hex(), "base_bytes": len(unsigned),
                        "version": tx["version"], "locktime": tx["locktime"], "chain_id": tx["domain"],
                        "inputs": input_reports,
                        "outputs": [{"index": index, **_output_report(item)} for index, item in enumerate(tx["outputs"])]},
        "amounts": {"output_total_sats": output_total, "txid_bound_input_total_sats": bound_total,
                    "all_input_values_bound_to_txids": all_bound,
                    "fee_from_txid_bound_prevouts_sats": fee,
                    "fee_is_conditional_on_chain_and_spend_validity": True},
        "signing_metadata": {"signature_entries": signatures, "inputs_with_final_fields": finalized,
                             "v2_modifiable_flags": flags if version == 2 else None,
                             "inputs_modifiable": bool(flags & 1), "outputs_modifiable": bool(flags & 2),
                             "has_sighash_single_flag": bool(flags & 4),
                             "signatures_verified": False},
        "opaque_metadata": opaque,
        "checks": {"expected_manifest_digest_matches": True, "context_matches_manifest": True,
                   "unsigned_domain_matches_context": True, "bounded_canonical_structure_parsed": True},
        "authority": {"spending_authority": False, "consensus_authority": False,
                      "naza_required_for_spending": False},
        "not_verified": ["manifest trust origin", "anchor existence and active ancestry", "input unspent status",
                         "signatures and public-key curve membership", "script execution", "consensus or mempool acceptance",
                         "opaque metadata semantics", "recipient identity or output ownership"],
        "subject_digest": hashlib.sha256(SUBJECT_DOMAIN + bytes.fromhex(expected_manifest_digest) + raw).hexdigest(),
        "unsigned_intent_digest": hashlib.sha256(INTENT_DOMAIN + _canonical(intent)).hexdigest(),
    }
    return report


def review_base64(encoded: str | bytes, manifest: dict, *, expected_manifest_digest: str) -> dict:
    """Decode canonical single-line base64, allowing one final LF or CRLF."""
    if type(encoded) is str:
        try:
            encoded = encoded.encode("ascii")
        except UnicodeEncodeError as exc:
            raise ReviewError("Base64 must be ASCII") from exc
    if type(encoded) is not bytes or len(encoded) > 4 * ((MAX_BYTES + 2) // 3) + 2:
        raise ReviewError("Base64 input exceeds its inspection limit")
    if encoded.endswith(b"\r\n"):
        encoded = encoded[:-2]
    elif encoded.endswith(b"\n"):
        encoded = encoded[:-1]
    try:
        raw = base64.b64decode(encoded, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise ReviewError("Invalid single-line base64") from exc
    if base64.b64encode(raw) != encoded:
        raise ReviewError("Noncanonical base64 encoding")
    return review_binary(raw, manifest, expected_manifest_digest=expected_manifest_digest)


def _safe_path(path: Path) -> Path:
    result = Path(os.path.abspath(path))
    for item in [*reversed(result.parents), result]:
        if item.is_symlink():
            raise ReviewError("Symlinked input or output paths are refused")
    return result


def _read(path: Path, maximum: int) -> bytes:
    path = _safe_path(path)
    with path.open("rb") as handle:
        data = handle.read(maximum + 1)
    if not data or len(data) > maximum:
        raise ReviewError("Input file is empty or exceeds its inspection limit")
    return data


def _write(path: Path, report: dict) -> None:
    destination = _safe_path(path)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(prefix=".lpsbt-review-", dir=destination.parent, delete=False) as handle:
            temporary = Path(handle.name)
            os.chmod(temporary, 0o600)
            handle.write(_canonical(report) + b"\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.link(temporary, destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def human_summary(report: dict) -> str:
    tx, amounts = report["transaction"], report["amounts"]
    lines = [f"Private LPSBT v{report['container']['psbt_version']} intent inspection",
             f"Chain: {report['context']['chain_id']}",
             f"Activation height: {report['context']['activation_height']}",
             f"Unsigned transaction: {tx['unsigned_txid']}",
             f"Locktime: {tx['locktime']}; inputs: {len(tx['inputs'])}; outputs: {len(tx['outputs'])}"]
    for item in tx["outputs"]:
        lines.append(f"Output {item['index']}: {item['amount_btc']} BTC; {item['script_type_hint']}; script {item['script_pubkey_hex']}")
    fee = amounts["fee_from_txid_bound_prevouts_sats"]
    lines.append("Fee: unavailable; not every input amount is bound to a supplied previous transaction" if fee is None
                 else f"Conditional fee from txid-bound previous transactions: {fee} sats")
    lines += [f"Exact-container review subject: {report['subject_digest']}",
              "Signatures, current chain state, recipient identity, and spending authority are not established."]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--encoding", choices=("base64", "binary"), default="base64")
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--expected-manifest-digest", required=True)
    parser.add_argument("--output", type=Path, help="Write a new JSON report; existing files are refused")
    parser.add_argument("--human", action="store_true", help="Print a concise human-readable summary")
    args = parser.parse_args(argv)
    try:
        manifest = split_manifest.load_manifest(_safe_path(args.manifest))
        maximum = MAX_BYTES if args.encoding == "binary" else 4 * ((MAX_BYTES + 2) // 3) + 2
        raw = _read(args.input, maximum)
        inspector = review_binary if args.encoding == "binary" else review_base64
        report = inspector(raw, manifest, expected_manifest_digest=args.expected_manifest_digest)
        if args.output is not None:
            _write(args.output, report)
        print(human_summary(report) if args.human else json.dumps(report, sort_keys=True, indent=2))
        return 0
    except (ReviewError, split_manifest.ManifestError, OSError) as exc:
        print(f"LPSBT inspection refused: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 6. Intent advisory adapter

Follow how the private transaction intent becomes the subject of a certificate, and how the expected subject is recomputed from a new signed container. A successful advisory verification cannot authorize spending.

**Source:** [psbt_advisory.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/psbt_advisory.py). SHA-256: `110d9e9ba18f3d4551b799f1ba24434f5abfd7053a3f97a7ac890f32b0cba05a`. 168 source lines.

```python
#!/usr/bin/env python3
"""Bind a hybrid NAZA advisory certificate to a private PSBT's unsigned intent.

The demo uses a visibly synthetic NAZA payload and ephemeral lab reviewer keys.
It does not sign the transaction, approve its recipients, validate chain state,
or authorize spending. Its subject survives adding transaction signatures but
changes with the trusted manifest or reconstructed unsigned transaction.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import naza_adapter
import naza_attest
import psbt_review
import split_manifest

SCHEMA = "bitcoin-innovation-lab/lpsbt-advisory-binding/v1"


def _review(raw: bytes, manifest: dict, expected_manifest_digest: str, encoding: str) -> dict:
    if encoding == "binary":
        return psbt_review.review_binary(raw, manifest, expected_manifest_digest=expected_manifest_digest)
    if encoding == "base64":
        return psbt_review.review_base64(raw, manifest, expected_manifest_digest=expected_manifest_digest)
    raise ValueError("Unsupported private PSBT transport encoding")


def verify_binding(raw: bytes, manifest: dict, *, encoding: str,
                   expected_manifest_digest: str, certificate: dict, record: dict,
                   registry: dict, trusted_registry_digest: str,
                   expected_context: dict, current_height: int) -> dict:
    """Verify an advisory against explicitly selected manifest/registry/context.

    This performs no ledger acceptance or RPC call. In particular, it does not
    establish whether the transaction is signed, valid, unspent, or mined.
    """
    review = _review(raw, manifest, expected_manifest_digest, encoding)
    naza_adapter.validate_context(expected_context)
    required = {"chain_id": manifest["chain_id"], "manifest_hash": expected_manifest_digest,
                "activation_height": manifest["activation_height"], "anchor_hash": manifest["anchor_hash"],
                "subject_digest": review["unsigned_intent_digest"], "purpose": "research"}
    if any(expected_context[name] != value for name, value in required.items()):
        raise naza_attest.EvidenceError("WRONG_CONTEXT", "Certificate context does not bind the reviewed unsigned intent")
    verified = naza_attest.verify_certificate(
        certificate, record, registry, trusted_registry_digest=trusted_registry_digest,
        expected_context=expected_context, current_height=current_height,
    )
    return {"schema": SCHEMA, "status": "AUTHENTICATED_INTENT_ADVISORY",
            "unsigned_intent_digest": review["unsigned_intent_digest"],
            "review_subject_digest": review["subject_digest"],
            "container_sha256": review["container"]["sha256"],
            "unsigned_txid": review["transaction"]["unsigned_txid"],
            "certificate_verification": verified,
            "transaction_signatures_verified": False, "chain_state_verified": False,
            "spending_authority": False, "consensus_authority": False,
            "sequence_consumed": False}


def demo(raw: bytes, manifest: dict, *, encoding: str, expected_manifest_digest: str,
         observed_height: int, expires_height: int, output: Path) -> dict:
    """Create public demonstration material; private reviewer keys stay in memory."""
    review = _review(raw, manifest, expected_manifest_digest, encoding)
    context = {"chain_id": manifest["chain_id"], "manifest_hash": expected_manifest_digest,
               "activation_height": manifest["activation_height"], "anchor_hash": manifest["anchor_hash"],
               "subject_digest": review["unsigned_intent_digest"], "purpose": "research",
               "observed_height": observed_height, "expires_height": expires_height}
    naza_adapter.validate_context(context)
    if observed_height < manifest["activation_height"] - 1:
        raise ValueError("This demo requires a declared observation at or after the parent checkpoint height")
    output = psbt_review._safe_path(Path(output))
    if output.exists():
        raise ValueError("Choose a new advisory output directory")
    # Exclusive directory creation protects pre-existing output. Individual
    # writes are also no-clobber. On failure partial PUBLIC files are retained.
    output.mkdir(parents=True, mode=0o700, exist_ok=False)
    report = {"schema": SCHEMA, "success": False,
              "scope": "Synthetic NAZA payload; real hybrid signatures acknowledging a parsed unsigned intent",
              "source_provenance": "SIMULATED", "original_naza_model_executed": False,
              "independent_human_reviewers_demonstrated": False,
              "private_keys_saved": False, "transaction_signed_by_this_demo": False,
              "chain_state_verified_by_this_demo": False, "physical_claim_verified": False,
              "spending_authority": False, "consensus_authority": False}
    original_error = None
    try:
        report["backend"] = naza_attest.preflight()
        source = (Path(__file__).resolve().parent / "examples/naza-synthetic-export.json").read_bytes()
        record = naza_adapter.build_record(source, context, source_kind="synthetic")
        signers = [naza_attest.new_lab_signer() for _ in range(4)]
        registry = naza_attest.make_registry([signer.public_member() for signer in signers], context)
        trusted = naza_attest.registry_digest(registry)
        body = naza_attest.make_body(record, registry, sequence=1, decision="ACKNOWLEDGE")
        certificate = naza_attest.make_certificate(body, [naza_attest.sign_body(body, signer) for signer in signers[:3]])
        verified = verify_binding(raw, manifest, encoding=encoding,
                                  expected_manifest_digest=expected_manifest_digest,
                                  certificate=certificate, record=record, registry=registry,
                                  trusted_registry_digest=trusted, expected_context=context,
                                  current_height=observed_height)
        report.update({"trusted_registry_digest": trusted, "unsigned_intent_digest": review["unsigned_intent_digest"],
                       "review_subject_digest": review["subject_digest"], "verification": verified})
        # The review may be larger than the bounded certificate schema. Its
        # size is indirectly bounded by the inspector's input/structure limits.
        psbt_review._write(output / "review.json", review)
        for name, value in [("manifest.json", manifest), ("context.json", context),
                            ("record.json", record), ("registry.json", registry),
                            ("certificate.json", certificate), ("binding.json", verified)]:
            naza_attest._write(output / name, value)
        report["success"] = True
        return report
    except BaseException as exc:
        original_error = exc
        report["error"] = str(exc)
        raise
    finally:
        try:
            naza_attest._write(output / "report.json", report)
        except Exception:
            if original_error is None:
                raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("demo", "verify"):
        sub = commands.add_parser(command)
        sub.add_argument("--input", type=Path, required=True)
        sub.add_argument("--encoding", choices=("binary", "base64"), default="base64")
        sub.add_argument("--manifest", type=Path, required=True)
        sub.add_argument("--expected-manifest-digest", required=True)
        sub.add_argument("--height", type=int, required=True)
        if command == "demo":
            sub.add_argument("--expires-height", type=int, required=True)
            sub.add_argument("--output-dir", type=Path, required=True)
        else:
            for name in ("certificate", "record", "registry", "context"):
                sub.add_argument("--" + name, type=Path, required=True)
            sub.add_argument("--trusted-registry-digest", required=True)
    args = parser.parse_args(argv)
    try:
        manifest = split_manifest.load_manifest(psbt_review._safe_path(args.manifest))
        maximum = psbt_review.MAX_BYTES if args.encoding == "binary" else 4 * ((psbt_review.MAX_BYTES + 2) // 3) + 2
        raw = psbt_review._read(args.input, maximum)
        if args.command == "demo":
            result = demo(raw, manifest, encoding=args.encoding,
                          expected_manifest_digest=args.expected_manifest_digest,
                          observed_height=args.height, expires_height=args.expires_height,
                          output=args.output_dir)
        else:
            supplied = {name: naza_attest.load_json(psbt_review._safe_path(getattr(args, name)))
                        for name in ("certificate", "record", "registry", "context")}
            result = verify_binding(raw, manifest, encoding=args.encoding,
                                    expected_manifest_digest=args.expected_manifest_digest,
                                    certificate=supplied["certificate"], record=supplied["record"],
                                    registry=supplied["registry"], trusted_registry_digest=args.trusted_registry_digest,
                                    expected_context=supplied["context"], current_height=args.height)
        print(json.dumps(result, sort_keys=True, indent=2))
        return 0
    except (ValueError, OSError) as exc:
        print(f"Lab PSBT advisory refused: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 7. Bounded fee comparison

The comparison constrains the version, locktime, inputs and recipient outputs, checks the selected change and distinguishes incomplete fee evidence from approval. The trusted original intent and selected fee limits are supplied independently.

**Source:** [fee_review.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/fee_review.py). SHA-256: `c12a8f9d308cb1d077c3ba33d348a64458247f8eee3dce9b337fe35f89ae9297`. 308 source lines.

```python
#!/usr/bin/env python3
"""Bounded, read-only comparison of a private PSBT fee replacement proposal.

The selected profile preserves version, locktime, ordered inputs/sequences and
all recipient outputs. Only one independently designated original change output
may be reduced or removed. Trust inputs and fee caps are explicit. This tool
does not establish output ownership, execute scripts, query chain state, sign,
broadcast, or decide native replacement policy.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
from pathlib import Path
import sys
from typing import Callable

import psbt_review
import split_manifest


SCHEMA = "bitcoin-innovation-lab/lpsbt-fee-review/v1"
PROFILE = "same-inputs-one-change/v1"
SUBJECT_DOMAIN = b"BitcoinInnovationLab/LPSBT/FeeReview/v1\0"
MAX_MONEY = psbt_review.MAX_MONEY


class FeeReviewError(psbt_review.ReviewError):
    """A malformed, conflicting or out-of-profile replacement proposal."""


def _positive_amount(value: int, name: str) -> int:
    if type(value) is not int or not 1 <= value <= MAX_MONEY:
        raise FeeReviewError(f"{name} must be an integer in 1..MAX_MONEY")
    return value


def _output(value: dict) -> tuple[int, str]:
    return value["amount_sats"], value["script_pubkey_hex"]


def _identity(report: dict) -> dict:
    return {
        "container": report["container"],
        "review_subject_digest": report["subject_digest"],
        "unsigned_intent_digest": report["unsigned_intent_digest"],
        "unsigned_txid": report["transaction"]["unsigned_txid"],
        "psbt_unique_id": report["transaction"]["psbt_unique_id"],
        "transaction_version": report["transaction"]["version"],
        "locktime": report["transaction"]["locktime"],
        "input_count": len(report["transaction"]["inputs"]),
        "output_count": len(report["transaction"]["outputs"]),
        "all_input_values_bound_to_txids": report["amounts"]["all_input_values_bound_to_txids"],
        "conditional_fee_sats": report["amounts"]["fee_from_txid_bound_prevouts_sats"],
    }


def _compare(original: dict, replacement: dict, *, expected_original_intent_digest: str,
             original_change_index: int, maximum_additional_fee_sats: int,
             maximum_total_fee_sats: int) -> dict:
    if (type(expected_original_intent_digest) is not str
            or not split_manifest.HEX32.fullmatch(expected_original_intent_digest)):
        raise FeeReviewError("An independently expected original unsigned-intent digest is required")
    if not hmac.compare_digest(original["unsigned_intent_digest"], expected_original_intent_digest):
        raise FeeReviewError("Original unsigned intent differs from the independently expected digest")
    _positive_amount(maximum_additional_fee_sats, "maximum_additional_fee_sats")
    _positive_amount(maximum_total_fee_sats, "maximum_total_fee_sats")
    if original["context"] != replacement["context"]:
        raise FeeReviewError("Original and replacement contexts differ")

    old_tx, new_tx = original["transaction"], replacement["transaction"]
    if not old_tx["inputs"] or not old_tx["outputs"] or not new_tx["outputs"]:
        raise FeeReviewError("The fee-review profile requires nonempty inputs and outputs")
    if type(original_change_index) is not int or not 0 <= original_change_index < len(old_tx["outputs"]):
        raise FeeReviewError("Original change index is outside the selected transaction")
    if (old_tx["version"], old_tx["locktime"], old_tx["chain_id"]) != (
            new_tx["version"], new_tx["locktime"], new_tx["chain_id"]):
        raise FeeReviewError("Transaction version, locktime and chain identity must remain unchanged")
    input_identity = lambda tx: [(i["txid"], i["vout"], i["sequence"]) for i in tx["inputs"]]
    if input_identity(old_tx) != input_identity(new_tx):
        raise FeeReviewError("Ordered input outpoints and sequences must remain unchanged; additional inputs are unsupported")

    # Independently inspected containers must not contradict each other about
    # the same prevout, even when one of the two amounts is only a witness claim.
    for old_input, new_input in zip(old_tx["inputs"], new_tx["inputs"]):
        old_value, new_value = old_input["supplied_prevout"], new_input["supplied_prevout"]
        if old_value is not None and new_value is not None and _output(old_value) != _output(new_value):
            raise FeeReviewError("Original and replacement supplied previous-output evidence disagree")

    metadata = replacement["signing_metadata"]
    nonce_or_musig_signature = any(
        item["scope"] == "input" and item["type"] in (0x1B, 0x1C)
        for item in replacement["opaque_metadata"])
    if metadata["signature_entries"] or metadata["inputs_with_final_fields"] or nonce_or_musig_signature:
        raise FeeReviewError("Replacement proposal must contain no signatures, final fields or MuSig2 nonce state")

    old_outputs = [_output(item) for item in old_tx["outputs"]]
    new_outputs = [_output(item) for item in new_tx["outputs"]]
    old_change = old_outputs[original_change_index]
    recipients = old_outputs[:original_change_index] + old_outputs[original_change_index + 1:]
    if len(new_outputs) == len(old_outputs) - 1:
        if new_outputs != recipients:
            raise FeeReviewError("Removing change must preserve every recipient amount, script and relative order")
        new_change_index, new_change_amount = None, 0
        removed = True
    elif len(new_outputs) == len(old_outputs):
        new_change_index = original_change_index
        new_change = new_outputs[new_change_index]
        if (new_outputs[:new_change_index] + new_outputs[new_change_index + 1:] != recipients
                or new_change[1] != old_change[1]):
            raise FeeReviewError("Only the designated change amount may change; recipient amounts, scripts and positions must remain exact")
        new_change_amount = new_change[0]
        removed = False
    else:
        raise FeeReviewError("Replacement may only retain or remove the one designated change output")
    additional_fee = old_change[0] - new_change_amount
    if additional_fee <= 0:
        raise FeeReviewError("Designated change must decrease and the conditional fee must increase")
    if additional_fee > maximum_additional_fee_sats:
        raise FeeReviewError("Additional fee exceeds the independently selected maximum")
    if additional_fee != original["amounts"]["output_total_sats"] - replacement["amounts"]["output_total_sats"]:
        raise FeeReviewError("Output conservation does not match the designated change reduction")
    if hmac.compare_digest(original["unsigned_intent_digest"], replacement["unsigned_intent_digest"]):
        raise FeeReviewError("A fee replacement must change the unsigned transaction intent")

    old_fee = original["amounts"]["fee_from_txid_bound_prevouts_sats"]
    new_fee = replacement["amounts"]["fee_from_txid_bound_prevouts_sats"]
    complete = old_fee is not None and new_fee is not None
    if new_fee is not None and new_fee > maximum_total_fee_sats:
        raise FeeReviewError("Total replacement fee exceeds the independently selected maximum")
    if complete and new_fee - old_fee != additional_fee:
        raise FeeReviewError("Txid-bound fee amounts disagree with the same-input output reduction")
    policy = {
        "profile": PROFILE,
        "expected_original_intent_digest": expected_original_intent_digest,
        "original_change_index": original_change_index,
        "maximum_additional_fee_sats": maximum_additional_fee_sats,
        "maximum_total_fee_sats": maximum_total_fee_sats,
        "change_selection_source": "INDEPENDENT_CALLER_SELECTION_REQUIRED",
        "change_ownership_verified": False,
    }
    subject = {
        "original_review_subject": original["subject_digest"],
        "replacement_review_subject": replacement["subject_digest"],
        "policy": policy,
    }
    canonical = json.dumps(subject, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()
    return {
        "schema": SCHEMA,
        "source_provenance": "IMPORTED",
        "status": "FEE_REPLACEMENT_REVIEWED" if complete else "INCOMPLETE_FEE_EVIDENCE",
        "passes_selected_review_policy": complete,
        "approved": complete,
        "approval_scope": "Restricted offline byte/evidence predicates only; no owner authorization",
        "context": original["context"],
        "policy": policy,
        "original": _identity(original),
        "replacement": _identity(replacement),
        "change": {
            "original_index": original_change_index,
            "replacement_index": new_change_index,
            "removed": removed,
            "script_pubkey_hex": old_change[1],
            "original_amount_sats": old_change[0],
            "replacement_amount_sats": new_change_amount,
            "recipient_outputs_preserved": len(recipients),
        },
        "fees": {
            "original_conditional_fee_sats": old_fee,
            "replacement_conditional_fee_sats": new_fee,
            "additional_fee_from_same_inputs_sats": additional_fee,
            "additional_fee_within_selected_cap": True,
            "total_fee_within_selected_cap": True if new_fee is not None else None,
            "complete_txid_bound_evidence_in_both_containers": complete,
            "conditional_on_chain_and_spend_validity": True,
            "fee_rate_evaluated": False,
        },
        "checks": {
            "trusted_manifest_and_original_intent_match": True,
            "exact_context_preserved": True,
            "version_and_locktime_preserved": True,
            "ordered_input_outpoints_and_sequences_preserved": True,
            "recipient_outputs_preserved": True,
            "only_selected_change_reduced_or_removed": True,
            "known_signature_final_and_nonce_fields_absent": True,
            "unsigned_intent_changed": True,
        },
        "advisory": {
            "original_intent_acknowledgement_applies_to_replacement": False,
            "fresh_acknowledgement_needed_for_replacement_intent": True,
            "any_certificate_authenticated_by_this_review": False,
        },
        "authority": {
            "spending_authority": False,
            "consensus_authority": False,
            "owner_authorization_supplied": False,
            "broadcast_authority": False,
        },
        "not_verified": [
            "independent origin of manifest, original intent, change selection and fee caps",
            "change ownership or recipient identity",
            "original transaction broadcast, confirmation or replacement status",
            "anchor existence, active ancestry and current chain height",
            "input unspent status and all consensus conditions",
            "owner signatures, script execution and opaque metadata semantics",
            "final signed size, fee rate and native mempool replacement policy",
            "advisory authentication, expiry and durable replay state",
        ],
        "subject_digest": hashlib.sha256(SUBJECT_DOMAIN + canonical).hexdigest(),
    }


def _review(inspector: Callable, original, replacement, manifest: dict, *,
            expected_manifest_digest: str, expected_original_intent_digest: str,
            original_change_index: int, maximum_additional_fee_sats: int,
            maximum_total_fee_sats: int) -> dict:
    reports = []
    for label, raw in (("Original", original), ("Replacement", replacement)):
        try:
            reports.append(inspector(raw, manifest, expected_manifest_digest=expected_manifest_digest))
        except psbt_review.ReviewError as exc:
            raise FeeReviewError(f"{label} inspection failed: {exc}") from exc
    return _compare(*reports, expected_original_intent_digest=expected_original_intent_digest,
                    original_change_index=original_change_index,
                    maximum_additional_fee_sats=maximum_additional_fee_sats,
                    maximum_total_fee_sats=maximum_total_fee_sats)


def review_binary(original: bytes, replacement: bytes, manifest: dict, *,
                  expected_manifest_digest: str, expected_original_intent_digest: str,
                  original_change_index: int, maximum_additional_fee_sats: int,
                  maximum_total_fee_sats: int) -> dict:
    """Compare private binary containers using explicit independent trust inputs."""
    return _review(psbt_review.review_binary, original, replacement, manifest,
                   expected_manifest_digest=expected_manifest_digest,
                   expected_original_intent_digest=expected_original_intent_digest,
                   original_change_index=original_change_index,
                   maximum_additional_fee_sats=maximum_additional_fee_sats,
                   maximum_total_fee_sats=maximum_total_fee_sats)


def review_base64(original: str | bytes, replacement: str | bytes, manifest: dict, *,
                  expected_manifest_digest: str, expected_original_intent_digest: str,
                  original_change_index: int, maximum_additional_fee_sats: int,
                  maximum_total_fee_sats: int) -> dict:
    """Compare canonical single-line base64 containers; one final LF/CRLF is allowed."""
    return _review(psbt_review.review_base64, original, replacement, manifest,
                   expected_manifest_digest=expected_manifest_digest,
                   expected_original_intent_digest=expected_original_intent_digest,
                   original_change_index=original_change_index,
                   maximum_additional_fee_sats=maximum_additional_fee_sats,
                   maximum_total_fee_sats=maximum_total_fee_sats)


def human_summary(report: dict) -> str:
    fees = report["fees"]
    return "\n".join([
        f"Private fee replacement review: {report['status']}",
        f"Selected original intent: {report['original']['unsigned_intent_digest']}",
        f"Replacement intent: {report['replacement']['unsigned_intent_digest']}",
        f"Recipient outputs preserved: {report['change']['recipient_outputs_preserved']}",
        f"Additional fee from same inputs: {fees['additional_fee_from_same_inputs_sats']} sats",
        "Absolute replacement fee: unavailable" if fees["replacement_conditional_fee_sats"] is None
        else f"Conditional replacement fee: {fees['replacement_conditional_fee_sats']} sats",
        "The original-intent advisory does not apply to the changed replacement intent.",
        "Owner authorization, change ownership, chain state, fee rate and native acceptance are not established.",
    ])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", type=Path, required=True)
    parser.add_argument("--replacement", type=Path, required=True)
    parser.add_argument("--encoding", choices=("base64", "binary"), default="base64")
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--expected-manifest-digest", required=True)
    parser.add_argument("--expected-original-intent-digest", required=True)
    parser.add_argument("--original-change-index", type=int, required=True)
    parser.add_argument("--max-additional-fee-sats", type=int, required=True)
    parser.add_argument("--max-total-fee-sats", type=int, required=True)
    parser.add_argument("--output", type=Path, help="Write a new JSON report; existing outputs are refused")
    parser.add_argument("--human", action="store_true")
    args = parser.parse_args(argv)
    try:
        manifest = split_manifest.load_manifest(psbt_review._safe_path(args.manifest))
        maximum = psbt_review.MAX_BYTES if args.encoding == "binary" else 4 * ((psbt_review.MAX_BYTES + 2) // 3) + 2
        original = psbt_review._read(args.original, maximum)
        replacement = psbt_review._read(args.replacement, maximum)
        inspector = review_binary if args.encoding == "binary" else review_base64
        report = inspector(original, replacement, manifest,
                           expected_manifest_digest=args.expected_manifest_digest,
                           expected_original_intent_digest=args.expected_original_intent_digest,
                           original_change_index=args.original_change_index,
                           maximum_additional_fee_sats=args.max_additional_fee_sats,
                           maximum_total_fee_sats=args.max_total_fee_sats)
        if args.output is not None:
            psbt_review._write(args.output, report)
        print(human_summary(report) if args.human else json.dumps(report, sort_keys=True, indent=2))
        return 0 if report["passes_selected_review_policy"] else 2
    except (FeeReviewError, psbt_review.ReviewError, split_manifest.ManifestError, OSError) as exc:
        print(f"Private fee review refused: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 8. Owner-opt-in recovery inspector

The independent policy builder checks public-key shapes, distinct roles, delay and script encoding. Its bounded sweep reviewer checks the caller-selected destination, fee cap and requested branch, not actual witness execution.

**Source:** [recovery_policy.py](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/recovery_policy.py). SHA-256: `7b779d88ffc57fa8c616e5d53c962318b6e413ab534a20b63cf1eb1a0f9dc3f9`. 402 source lines.

```python
#!/usr/bin/env python3
"""Build and inspect a bounded owner-opt-in P2WSH recovery policy.

The immediate owner branch and delayed two-of-three recovery branch use
existing Bitcoin script conditions. This module creates public policy data and
reviews unsigned private PSBT bytes. It does not generate private keys, sign,
execute scripts, query chain state, establish maturity or confer authority.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
from pathlib import Path
import re
import sys

import psbt_review
import split_manifest


POLICY_SCHEMA = "bitcoin-innovation-lab/owner-recovery-policy/v1"
REVIEW_SCHEMA = "bitcoin-innovation-lab/lpsbt-recovery-review/v1"
PROFILE = "p2wsh-owner-or-delayed-2of3/v1"
POLICY_DOMAIN = b"BitcoinInnovationLab/OwnerRecovery/Policy/v1\0"
REVIEW_DOMAIN = b"BitcoinInnovationLab/OwnerRecovery/Review/v1\0"
POLICY_MAX_BYTES = 16 * 1024
MAX_DELAY_BLOCKS = 65535
OWNER_SEQUENCE = 0xFFFFFFFD
SECP256K1_FIELD = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
POLICY_FIELDS = {"schema", "profile", "owner_pubkey_hex", "recovery_pubkeys_hex",
                 "recovery_threshold", "delay_blocks", "descriptor",
                 "witness_script_hex", "script_pubkey_hex"}


class RecoveryPolicyError(psbt_review.ReviewError):
    """Malformed policy, conflicting evidence, or unsupported proposal."""


def _canonical(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def _hash32(value: str, name: str) -> str:
    if type(value) is not str or split_manifest.HEX32.fullmatch(value) is None:
        raise RecoveryPolicyError(f"{name} must be 64 lowercase hexadecimal characters")
    return value


def _pubkey(value: str, name: str) -> bytes:
    if (type(value) is not str or len(value) != 66
            or re.fullmatch(r"0[23][0-9a-f]{64}", value) is None):
        raise RecoveryPolicyError(f"{name} must be a compressed lowercase SEC public key")
    raw = bytes.fromhex(value)
    x = int.from_bytes(raw[1:], "big")
    if x >= SECP256K1_FIELD:
        raise RecoveryPolicyError(f"{name} has a noncanonical secp256k1 coordinate")
    rhs = (pow(x, 3, SECP256K1_FIELD) + 7) % SECP256K1_FIELD
    y = pow(rhs, (SECP256K1_FIELD + 1) // 4, SECP256K1_FIELD)
    if pow(y, 2, SECP256K1_FIELD) != rhs:
        raise RecoveryPolicyError(f"{name} is not a secp256k1 curve point")
    if y == 0 and raw[0] == 3:
        raise RecoveryPolicyError(f"{name} has impossible secp256k1 parity")
    return raw


def _scriptnum_push(value: int) -> bytes:
    if value <= 16:
        return bytes([0x50 + value])
    result = value.to_bytes((value.bit_length() + 7) // 8, "little")
    if result[-1] & 0x80:
        result += b"\0"
    return bytes([len(result)]) + result


def make_policy(owner_pubkey_hex: str, recovery_pubkeys_hex: list[str],
                delay_blocks: int) -> dict:
    """Construct a public policy; preserve the supplied recovery-key order.

    The returned descriptor has no checksum. A native descriptor tool can add
    one. Delay is measured from the funding output's active-chain confirmation,
    not from a request, alert, elapsed wall time or period of owner inactivity.
    """
    owner = _pubkey(owner_pubkey_hex, "owner_pubkey_hex")
    if type(recovery_pubkeys_hex) is not list or len(recovery_pubkeys_hex) != 3:
        raise RecoveryPolicyError("Exactly three ordered recovery public keys are required")
    recovery = [_pubkey(value, f"recovery_pubkeys_hex[{index}]")
                for index, value in enumerate(recovery_pubkeys_hex)]
    if len(set([owner, *recovery])) != 4:
        raise RecoveryPolicyError("Owner and recovery public keys must be four distinct points")
    # Opposite SEC parities are distinct points but have the same private-key
    # knowledge: possession of d also reveals n-d. Keep roles independent at
    # this necessary structural level by disallowing duplicate x coordinates.
    if len({point[1:] for point in [owner, *recovery]}) != 4:
        raise RecoveryPolicyError("Opposite-parity versions of one key cannot occupy distinct roles")
    if type(delay_blocks) is not int or not 1 <= delay_blocks <= MAX_DELAY_BLOCKS:
        raise RecoveryPolicyError("delay_blocks must be an integer in 1..65535")
    script = (b"\x63\x21" + owner + b"\xac\x67" + _scriptnum_push(delay_blocks)
              + b"\xb2\x69\x52" + b"".join(b"\x21" + key for key in recovery)
              + b"\x53\xae\x68")
    descriptor = (f"wsh(or_i(pk({owner_pubkey_hex}),and_v(v:older({delay_blocks}),"
                  f"multi(2,{','.join(recovery_pubkeys_hex)}))))")
    return {
        "schema": POLICY_SCHEMA,
        "profile": PROFILE,
        "owner_pubkey_hex": owner_pubkey_hex,
        "recovery_pubkeys_hex": list(recovery_pubkeys_hex),
        "recovery_threshold": 2,
        "delay_blocks": delay_blocks,
        "descriptor": descriptor,
        "witness_script_hex": script.hex(),
        "script_pubkey_hex": (b"\x00\x20" + hashlib.sha256(script).digest()).hex(),
    }


def validate_policy(policy: dict) -> dict:
    if type(policy) is not dict or set(policy) != POLICY_FIELDS:
        raise RecoveryPolicyError("Policy has missing or unknown fields")
    expected = make_policy(policy["owner_pubkey_hex"], policy["recovery_pubkeys_hex"],
                           policy["delay_blocks"])
    if any(type(policy[key]) is not type(expected[key]) or policy[key] != expected[key]
           for key in POLICY_FIELDS):
        raise RecoveryPolicyError("Policy claims differ from the exact supported script and descriptor")
    if len(_canonical(policy)) > POLICY_MAX_BYTES:
        raise RecoveryPolicyError("Policy exceeds its byte limit")
    return expected


def digest(policy: dict) -> str:
    """Hash the complete canonical, validated policy in its own domain."""
    return hashlib.sha256(POLICY_DOMAIN + _canonical(validate_policy(policy))).hexdigest()


def verify_policy(policy: dict, expected_policy_digest: str) -> dict:
    _hash32(expected_policy_digest, "Independently expected policy digest")
    result = validate_policy(policy)
    if not hmac.compare_digest(digest(result), expected_policy_digest):
        raise RecoveryPolicyError("Policy differs from the independently expected digest")
    return result


def _unique_json(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise RecoveryPolicyError("Duplicate JSON object field")
        result[key] = value
    return result


def load_policy(path: Path) -> dict:
    try:
        policy = json.loads(psbt_review._read(path, POLICY_MAX_BYTES), object_pairs_hook=_unique_json)
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise RecoveryPolicyError("Policy must be valid UTF-8 JSON") from exc
    return validate_policy(policy)


def _outpoint(value: dict) -> dict:
    if type(value) is not dict or set(value) != {"txid", "vout"}:
        raise RecoveryPolicyError("An independently selected exact outpoint is required")
    _hash32(value["txid"], "Expected input txid")
    if type(value["vout"]) is not int or not 0 <= value["vout"] <= psbt_review.UINT32_MAX:
        raise RecoveryPolicyError("Expected input vout must be an unsigned 32-bit integer")
    return dict(value)


def _destination(value: str) -> str:
    if (type(value) is not str or not 2 <= len(value) <= 2 * psbt_review.MAX_SCRIPT_BYTES
            or len(value) % 2 or re.fullmatch(r"[0-9a-f]+", value) is None):
        raise RecoveryPolicyError("Destination must be a bounded nonempty lowercase script hex string")
    return value


def _input_map(raw: bytes) -> dict[bytes, bytes]:
    """Access the one input map after the complete parser validated its shape."""
    reader = psbt_review.Reader(raw)
    reader.take(5)
    budget = [0]
    psbt_review._map(reader, budget, "global")
    result = psbt_review._map(reader, budget, "input")
    psbt_review._map(reader, budget, "output")
    reader.finish()
    return result


def review_binary(raw: bytes, manifest: dict, policy: dict, *,
                  expected_manifest_digest: str, expected_policy_digest: str,
                  expected_outpoint: dict, destination_script_hex: str,
                  requested_branch: str, maximum_fee_sats: int) -> dict:
    """Review an unsigned one-input/one-output sweep against explicit pins.

    A requested recovery branch is compatible with the proposed sequence; it
    is not committed as the executed branch by an unsigned transaction. The
    final witness and native script evaluation determine which branch executes.
    """
    policy = verify_policy(policy, expected_policy_digest)
    outpoint = _outpoint(expected_outpoint)
    destination = _destination(destination_script_hex)
    if type(requested_branch) is not str or requested_branch not in ("owner", "recovery"):
        raise RecoveryPolicyError("requested_branch must be owner or recovery")
    if type(maximum_fee_sats) is not int or not 1 <= maximum_fee_sats <= psbt_review.MAX_MONEY:
        raise RecoveryPolicyError("maximum_fee_sats must be an integer in 1..MAX_MONEY")
    try:
        inspected = psbt_review.review_binary(raw, manifest,
                                             expected_manifest_digest=expected_manifest_digest)
    except psbt_review.ReviewError as exc:
        raise RecoveryPolicyError(f"Private PSBT inspection failed: {exc}") from exc
    tx = inspected["transaction"]
    if len(tx["inputs"]) != 1 or len(tx["outputs"]) != 1:
        raise RecoveryPolicyError("The sweep profile requires exactly one input and one output")
    if tx["version"] != 2 or tx["locktime"] != 0:
        raise RecoveryPolicyError("The sweep profile requires transaction version 2 and locktime 0")
    item = tx["inputs"][0]
    if (item["txid"], item["vout"]) != (outpoint["txid"], outpoint["vout"]):
        raise RecoveryPolicyError("Input differs from the independently selected outpoint")
    expected_sequence = OWNER_SEQUENCE if requested_branch == "owner" else policy["delay_blocks"]
    if item["sequence"] != expected_sequence:
        raise RecoveryPolicyError("Input sequence differs from the exact selected branch profile")
    recipient = tx["outputs"][0]
    if recipient["script_pubkey_hex"] != destination:
        raise RecoveryPolicyError("Output differs from the independently selected destination script")
    if recipient["amount_sats"] <= 0:
        raise RecoveryPolicyError("The sweep output must have positive value")

    metadata = inspected["signing_metadata"]
    fields = _input_map(raw)
    nonce_or_musig = any(psbt_review._key_type(key)[0] in (0x1B, 0x1C) for key in fields)
    if metadata["signature_entries"] or metadata["inputs_with_final_fields"] or nonce_or_musig:
        raise RecoveryPolicyError("Proposal must contain no signatures, final fields or MuSig2 nonce state")
    if metadata["v2_modifiable_flags"] not in (None, 0):
        raise RecoveryPolicyError("The bounded proposal forbids transaction-modifiable flags")
    if item["declared_sighash"] not in (None, 1):
        raise RecoveryPolicyError("A declared sighash must be SIGHASH_ALL for this profile")
    if b"\x04" in fields:
        raise RecoveryPolicyError("Native P2WSH proposals must not contain a redeem script")
    if fields.get(b"\x05") != bytes.fromhex(policy["witness_script_hex"]):
        raise RecoveryPolicyError("Exact policy witness script is required in the proposal")
    previous = item["supplied_prevout"]
    if previous is not None and previous["script_pubkey_hex"] != policy["script_pubkey_hex"]:
        raise RecoveryPolicyError("Supplied previous output does not commit the selected recovery policy")

    complete = item["value_source"] == "TXID_BOUND_PREVIOUS_TRANSACTION"
    fee = inspected["amounts"]["fee_from_txid_bound_prevouts_sats"]
    if complete != (fee is not None):
        raise RecoveryPolicyError("Inconsistent previous-output fee evidence")
    if fee is not None and fee > maximum_fee_sats:
        raise RecoveryPolicyError("Conditional total fee exceeds the independently selected maximum")
    selection = {
        "profile": PROFILE,
        "expected_policy_digest": expected_policy_digest,
        "expected_manifest_digest": expected_manifest_digest,
        "expected_outpoint": outpoint,
        "destination_script_hex": destination,
        "requested_branch": requested_branch,
        "maximum_fee_sats": maximum_fee_sats,
    }
    subject = {"container_review_subject": inspected["subject_digest"], "selection": selection}
    return {
        "schema": REVIEW_SCHEMA,
        "source_provenance": "IMPORTED",
        "status": "RECOVERY_PROPOSAL_REVIEWED" if complete else "INCOMPLETE_RECOVERY_EVIDENCE",
        "passes_selected_review_policy": complete,
        "approved": complete,
        "approval_scope": "Restricted offline byte/evidence predicates only; no spending authorization",
        "context": inspected["context"],
        "selection": selection,
        "policy": policy,
        "container": inspected["container"],
        "container_review_subject_digest": inspected["subject_digest"],
        "unsigned_intent_digest": inspected["unsigned_intent_digest"],
        "transaction": {"unsigned_txid": tx["unsigned_txid"], "version": tx["version"],
                        "locktime": tx["locktime"], "input": item, "output": recipient},
        "fees": {"conditional_fee_sats": fee,
                 "maximum_fee_sats": maximum_fee_sats,
                 "fee_within_selected_cap": True if complete else None,
                 "complete_txid_bound_previous_output": complete,
                 "conditional_on_chain_and_spend_validity": True,
                 "fee_rate_evaluated": False},
        "branch": {"requested": requested_branch,
                   "sequence_matches_selected_profile": True,
                   "executed_branch_verified": False,
                   "recovery_sequence_also_permits_owner_branch": requested_branch == "recovery",
                   "maturity_verified": False,
                   "earliest_recovery_block_height": None,
                   "delay_origin": "Funding output confirmation in the currently active chain",
                   "final_witness_and_native_evaluation_required": True},
        "checks": {"expected_manifest_and_policy_digests_match": True,
                   "exact_single_outpoint_and_destination_match": True,
                   "version_locktime_sequence_match_selected_profile": True,
                   "witness_script_matches_precommitted_policy": True,
                   "supplied_prevout_script_matches_policy": True if previous is not None else None,
                   "known_signature_final_and_nonce_fields_absent": True,
                   "declared_sighash_absent_or_all": True},
        "opaque_metadata": inspected["opaque_metadata"],
        "advisory": {"naza_required_for_spending": False,
                     "any_certificate_authenticated_by_this_review": False,
                     "intent_acknowledgement_automatically_covers_review_policy": False},
        "authority": {"spending_authority": False, "consensus_authority": False,
                      "owner_authorization_supplied": False, "broadcast_authority": False},
        "not_verified": [
            "independent origin of policy, manifest, outpoint, destination and fee limit",
            "private-key ownership, independence of people or intended recipient identity",
            "funding confirmation, active ancestry, relative maturity and current unspent status",
            "final witness branch, signatures, script execution and all consensus conditions",
            "final signed size, fee rate, mempool policy and later admission",
            "opaque metadata semantics or hardware/external signer support",
            "advisory truth, authentication, expiry or durable replay state",
        ],
        "subject_digest": hashlib.sha256(REVIEW_DOMAIN + _canonical(subject)).hexdigest(),
    }


def review_base64(encoded: str | bytes, manifest: dict, policy: dict, *,
                  expected_manifest_digest: str, expected_policy_digest: str,
                  expected_outpoint: dict, destination_script_hex: str,
                  requested_branch: str, maximum_fee_sats: int) -> dict:
    """Review canonical base64 using the same explicit trust inputs."""
    try:
        # Reuse the existing bounded canonical-base64 validator before decoding.
        psbt_review.review_base64(encoded, manifest,
                                  expected_manifest_digest=expected_manifest_digest)
    except psbt_review.ReviewError as exc:
        raise RecoveryPolicyError(f"Private PSBT inspection failed: {exc}") from exc
    return review_binary(base64.b64decode(encoded), manifest, policy,
                         expected_manifest_digest=expected_manifest_digest,
                         expected_policy_digest=expected_policy_digest,
                         expected_outpoint=expected_outpoint,
                         destination_script_hex=destination_script_hex,
                         requested_branch=requested_branch, maximum_fee_sats=maximum_fee_sats)


def human_summary(report: dict) -> str:
    fee = report["fees"]["conditional_fee_sats"]
    return "\n".join([
        f"Private recovery proposal review: {report['status']}",
        f"Policy digest: {report['selection']['expected_policy_digest']}",
        f"Requested branch: {report['selection']['requested_branch']}",
        f"Recovery delay: {report['policy']['delay_blocks']} blocks from funding confirmation",
        f"Unsigned intent: {report['unsigned_intent_digest']}",
        "Absolute fee: unavailable" if fee is None else f"Conditional absolute fee: {fee} sats",
        "Executed branch, maturity, owner authorization and current chain state are not established.",
        "NAZA evidence supplies no spending authority.",
    ])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="Write a new public policy from owner-selected keys")
    build.add_argument("--owner-pubkey", required=True)
    build.add_argument("--recovery-pubkey", action="append", required=True)
    build.add_argument("--delay-blocks", type=int, required=True)
    build.add_argument("--output", type=Path, required=True)
    review = commands.add_parser("review", help="Inspect a bounded unsigned private sweep proposal")
    review.add_argument("--input", type=Path, required=True)
    review.add_argument("--encoding", choices=("base64", "binary"), default="base64")
    review.add_argument("--manifest", type=Path, required=True)
    review.add_argument("--expected-manifest-digest", required=True)
    review.add_argument("--policy", type=Path, required=True)
    review.add_argument("--expected-policy-digest", required=True)
    review.add_argument("--expected-txid", required=True)
    review.add_argument("--expected-vout", type=int, required=True)
    review.add_argument("--destination-script", required=True)
    review.add_argument("--branch", choices=("owner", "recovery"), required=True)
    review.add_argument("--max-fee-sats", type=int, required=True)
    review.add_argument("--output", type=Path)
    review.add_argument("--human", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.command == "build":
            policy = make_policy(args.owner_pubkey, args.recovery_pubkey, args.delay_blocks)
            psbt_review._write(args.output, policy)
            print(json.dumps({"policy_digest": digest(policy), "descriptor": policy["descriptor"],
                              "script_pubkey_hex": policy["script_pubkey_hex"],
                              "policy_output": str(args.output)}, sort_keys=True, indent=2))
            return 0
        manifest = split_manifest.load_manifest(psbt_review._safe_path(args.manifest))
        policy = load_policy(args.policy)
        maximum = psbt_review.MAX_BYTES if args.encoding == "binary" else 4 * ((psbt_review.MAX_BYTES + 2) // 3) + 2
        raw = psbt_review._read(args.input, maximum)
        inspector = review_binary if args.encoding == "binary" else review_base64
        result = inspector(raw, manifest, policy,
                           expected_manifest_digest=args.expected_manifest_digest,
                           expected_policy_digest=args.expected_policy_digest,
                           expected_outpoint={"txid": args.expected_txid, "vout": args.expected_vout},
                           destination_script_hex=args.destination_script, requested_branch=args.branch,
                           maximum_fee_sats=args.max_fee_sats)
        if args.output is not None:
            psbt_review._write(args.output, result)
        print(human_summary(result) if args.human else json.dumps(result, sort_keys=True, indent=2))
        return 0 if result["passes_selected_review_policy"] else 2
    except (RecoveryPolicyError, psbt_review.ReviewError, split_manifest.ManifestError, OSError) as exc:
        print(f"Private recovery policy refused: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```


## Atlas 9. Native private-transport patch

This small baseline patch isolates the private transport identifiers and affected upstream fixtures. It leaves ordinary historical signing and monetary rules unchanged.

**Source:** [patches/0001-private-regtest-transport.patch](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/patches/0001-private-regtest-transport.patch). SHA-256: `a0228095ff965778ce276d789e51c8423c68235fbe7539fc2674ffdda8802216`. 77 source lines.

```diff
--- a/src/kernel/chainparams.cpp
+++ b/src/kernel/chainparams.cpp
@@ -617,11 +617,12 @@
         consensus.nMinimumChainWork = uint256{};
         consensus.defaultAssumeValid = uint256{};
 
-        pchMessageStart[0] = 0xfa;
-        pchMessageStart[1] = 0xbf;
-        pchMessageStart[2] = 0xb5;
-        pchMessageStart[3] = 0xda;
-        nDefaultPort = 18444;
+        // Private Innovation Lab transport identity; consensus remains regtest.
+        pchMessageStart[0] = 0xb7;
+        pchMessageStart[1] = 0xc3;
+        pchMessageStart[2] = 0x1d;
+        pchMessageStart[3] = 0xe4;
+        nDefaultPort = 28444;
         nPruneAfterHeight = opts.fastprune ? 100 : 1000;
         m_assumed_blockchain_size = 0;
         m_assumed_chain_state_size = 0;
--- a/test/functional/test_framework/messages.py
+++ b/test/functional/test_framework/messages.py
@@ -91,7 +91,7 @@
 MAGIC_BYTES = {
     "mainnet": b"\xf9\xbe\xb4\xd9",
     "testnet4": b"\x1c\x16\x3f\x28",
-    "regtest": b"\xfa\xbf\xb5\xda",
+    "regtest": b"\xb7\xc3\x1d\xe4",
     "signet": b"\x0a\x03\xcf\x40",
 }
 
--- a/test/functional/feature_loadblock.py
+++ b/test/functional/feature_loadblock.py
@@ -51,7 +51,7 @@
             cfg.write(f"host={node_url.hostname}\n")
             cfg.write(f"output_file={bootstrap_file}\n")
             cfg.write("max_height=100\n")
-            cfg.write("netmagic=fabfb5da\n")
+            cfg.write("netmagic=b7c31de4\n")
             cfg.write(f"input={blocks_dir}\n")
             cfg.write(f"genesis={genesis_block}\n")
             cfg.write(f"hashlist={hash_list.name}\n")
--- a/test/functional/data/util/getchainparams-regtest.json
+++ b/test/functional/data/util/getchainparams-regtest.json
@@ -7,8 +7,8 @@
     "limit": "7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
   },
   "net": {
-    "default_port": 18444,
-    "magic": "fabfb5da",
+    "default_port": 28444,
+    "magic": "b7c31de4",
     "dns_seeds": [
       "dummySeed.invalid."
     ]
--- a/contrib/utxo-tools/utxo_to_sqlite.py
+++ b/contrib/utxo-tools/utxo_to_sqlite.py
@@ -27,7 +27,7 @@
     b"\x0a\x03\xcf\x40": "Signet",
     b"\x0b\x11\x09\x07": "Testnet3",
     b"\x1c\x16\x3f\x28": "Testnet4",
-    b"\xfa\xbf\xb5\xda": "Regtest",
+    b"\xb7\xc3\x1d\xe4": "Regtest",
 }
 
 
--- a/contrib/linearize/example-linearize.cfg
+++ b/contrib/linearize/example-linearize.cfg
@@ -32,7 +32,7 @@
 #input=/home/example/.bitcoin/testnet3/blocks
 
 # regtest
-#netmagic=fabfb5da
+#netmagic=b7c31de4
 #genesis=0f9188f13cb7b2c71f2a335e3a4fc328bf5beb436012afca590b1a11466e2206
 #input=/home/example/.bitcoin/regtest/blocks
 
```


## Atlas 10. Native history-split patch

This is the actual phase-two source change. Locate the activation context, base transaction serialization, signature digest, mempool and block checks, internal mining and tests. Context lines are retained so reviewers can understand the changes relative to the pinned upstream source.

**Source:** [patches/0002-history-split-lab.patch](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/patches/0002-history-split-lab.patch). SHA-256: `9c3e3452dfcdcdb130e193ad6b9674cbcfe546227154d8ce54f1ad66b2eccb50`. 1224 source lines.

```diff
diff --git a/src/chainparams.cpp b/src/chainparams.cpp
index bab4384..68c7613 100644
--- a/src/chainparams.cpp
+++ b/src/chainparams.cpp
@@ -117,6 +117,23 @@ void ReadSigNetArgs(const ArgsManager& args, CChainParams::SigNetOptions& option
 
 void ReadRegTestArgs(const ArgsManager& args, CChainParams::RegTestOptions& options)
 {
+    const bool height_set = args.IsArgSet("-labsplitheight");
+    const bool anchor_set = args.IsArgSet("-labsplitanchor");
+    const bool domain_set = args.IsArgSet("-labsplitchainid");
+    if (height_set || anchor_set || domain_set) {
+        if (!(height_set && anchor_set && domain_set)) throw std::runtime_error("Lab split requires height, anchor, and chain ID together");
+        for (const auto* arg : {"-labsplitheight", "-labsplitanchor", "-labsplitchainid"}) {
+            if (args.GetArgs(arg).size() != 1) throw std::runtime_error("Lab split parameters must occur exactly once");
+        }
+        const auto height = ToIntegral<int32_t>(args.GetArg("-labsplitheight", ""));
+        const auto anchor = args.GetArg("-labsplitanchor", "");
+        const auto domain = args.GetArg("-labsplitchainid", "");
+        if (!height || *height < 1 || *height >= std::numeric_limits<int>::max()) throw std::runtime_error("Invalid lab split height");
+        if (anchor.size() != 64 || !IsHex(anchor) || domain.size() != 64 || !IsHex(domain)) throw std::runtime_error("Lab split hashes must be exactly 64 hex characters");
+        Consensus::LabSplitParams split{*height, uint256::FromHex(anchor).value(), uint256::FromHex(domain).value()};
+        if (split.anchor.IsNull() || split.chain_id.IsNull()) throw std::runtime_error("Lab split hashes must be nonzero");
+        options.lab_split = split;
+    }
     if (auto value = args.GetBoolArg("-fastprune")) options.fastprune = *value;
     if (HasTestOption(args, "bip94")) options.enforce_bip94 = true;
 
diff --git a/src/consensus/labsplit.h b/src/consensus/labsplit.h
new file mode 100644
index 0000000..5c123e0
--- /dev/null
+++ b/src/consensus/labsplit.h
@@ -0,0 +1,30 @@
+// Copyright (c) 2026 The Bitcoin Innovation Lab contributors
+// Distributed under the MIT software license, see the accompanying COPYING.
+#ifndef BITCOIN_CONSENSUS_LABSPLIT_H
+#define BITCOIN_CONSENSUS_LABSPLIT_H
+
+#include <chain.h>
+#include <consensus/params.h>
+#include <primitives/transaction.h>
+
+inline bool LabSplitActive(const Consensus::Params& params, int height)
+{
+    return params.lab_split && height >= params.lab_split->height;
+}
+
+inline bool LabSplitDomainValid(const CTransaction& tx, const Consensus::Params& params, int height)
+{
+    if (!LabSplitActive(params, height)) return tx.split_domain.IsNull();
+    return tx.split_domain == params.lab_split->chain_id;
+}
+
+inline bool LabSplitAncestorValid(const Consensus::Params& params, const CBlockIndex* prev)
+{
+    const int height = prev ? prev->nHeight + 1 : 0;
+    if (!LabSplitActive(params, height)) return true;
+    if (!prev) return false;
+    const CBlockIndex* anchor = prev->GetAncestor(params.lab_split->height - 1);
+    return anchor && anchor->GetBlockHash() == params.lab_split->anchor;
+}
+
+#endif // BITCOIN_CONSENSUS_LABSPLIT_H
diff --git a/src/consensus/params.h b/src/consensus/params.h
index 99096e0..65c28b3 100644
--- a/src/consensus/params.h
+++ b/src/consensus/params.h
@@ -14,6 +14,7 @@
 #include <cstdint>
 #include <limits>
 #include <map>
+#include <optional>
 #include <vector>
 
 namespace Consensus {
@@ -85,7 +86,14 @@ struct BIP9Deployment {
 /**
  * Parameters that influence chain consensus.
  */
+struct LabSplitParams {
+    int height;
+    uint256 anchor;
+    uint256 chain_id;
+};
+
 struct Params {
+    std::optional<LabSplitParams> lab_split;
     uint256 hashGenesisBlock;
     int nSubsidyHalvingInterval;
     /**
diff --git a/src/core_io.cpp b/src/core_io.cpp
index cbaf241..2d4b856 100644
--- a/src/core_io.cpp
+++ b/src/core_io.cpp
@@ -188,11 +188,23 @@ static bool DecodeTx(CMutableTransaction& tx, const std::vector<unsigned char>&
         return true;
     }
 
+    // Support the domain-bearing base form when a caller explicitly excludes witnesses.
+    if (try_no_witness && !try_witness) {
+        SpanReader ssData{tx_data};
+        try {
+            ssData >> TX_NO_WITNESS(tx_extended);
+            if (ssData.empty() && !tx_extended.split_domain.IsNull()) {
+                tx = std::move(tx_extended);
+                return true;
+            }
+        } catch (const std::exception&) {}
+    }
+
     // Try decoding with legacy serialization, and remember if the result successfully consumes the entire input.
     if (try_no_witness) {
         SpanReader ssData{tx_data};
         try {
-            ssData >> TX_NO_WITNESS(tx_legacy);
+            ssData >> TX_LEGACY_NO_WITNESS(tx_legacy);
             if (ssData.empty()) ok_legacy = true;
         } catch (const std::exception&) {
             // Fall through.
@@ -436,6 +448,7 @@ void TxToUniv(const CTransaction& tx, const uint256& block_hash, UniValue& entry
     entry.pushKV("txid", tx.GetHash().GetHex());
     entry.pushKV("hash", tx.GetWitnessHash().GetHex());
     entry.pushKV("version", tx.version);
+    if (!tx.split_domain.IsNull()) entry.pushKV("split_domain", tx.split_domain.GetHex());
     entry.pushKV("size", tx.ComputeTotalSize());
     entry.pushKV("vsize", (GetTransactionWeight(tx) + WITNESS_SCALE_FACTOR - 1) / WITNESS_SCALE_FACTOR);
     entry.pushKV("weight", GetTransactionWeight(tx));
diff --git a/src/init.cpp b/src/init.cpp
index f3b9ea1..9e335d1 100644
--- a/src/init.cpp
+++ b/src/init.cpp
@@ -499,6 +499,9 @@ void SetupServerArgs(ArgsManager& argsman, bool can_listen_ipc)
         "-choosedatadir", "-lang=<lang>", "-min", "-resetguisettings", "-splash", "-uiplatform"};
 
     argsman.AddArg("-version", "Print version and exit", ArgsManager::ALLOW_ANY, OptionsCategory::OPTIONS);
+    argsman.AddArg("-labsplitheight=<n>", "Private regtest split activation height (requires anchor and chain ID)", ArgsManager::ALLOW_ANY | ArgsManager::DEBUG_ONLY, OptionsCategory::DEBUG_TEST);
+    argsman.AddArg("-labsplitanchor=<hex>", "Private regtest split block hash at height H-1", ArgsManager::ALLOW_ANY | ArgsManager::DEBUG_ONLY, OptionsCategory::DEBUG_TEST);
+    argsman.AddArg("-labsplitchainid=<hex>", "Private regtest split 32-byte nonzero domain", ArgsManager::ALLOW_ANY | ArgsManager::DEBUG_ONLY, OptionsCategory::DEBUG_TEST);
 #if HAVE_SYSTEM
     argsman.AddArg("-alertnotify=<cmd>", "Execute command when an alert is raised (%s in cmd is replaced by message)", ArgsManager::ALLOW_ANY, OptionsCategory::OPTIONS);
 #endif
@@ -1182,6 +1185,11 @@ bool AppInitParameterInteraction(const ArgsManager& args)
         }
     }
 
+    if (chainparams.GetChainType() != ChainType::REGTEST &&
+        (args.IsArgSet("-labsplitheight") || args.IsArgSet("-labsplitanchor") || args.IsArgSet("-labsplitchainid"))) {
+        return InitError(Untranslated("Lab split options are restricted to regtest"));
+    }
+
     // Prevent setting deployment parameters on mainnet.
     if (chainparams.GetChainType() == ChainType::MAIN) {
         if (args.IsArgSet("-testactivationheight")) {
@@ -1264,6 +1272,37 @@ bool AppInitSanityChecks(const kernel::Context& kernel)
     return LockDirectories(true);
 }
 
+static bool CheckLabSplitMarker()
+{
+    const auto& split = Params().GetConsensus().lab_split;
+    const fs::path marker = gArgs.GetDataDirNet() / "labsplit-context";
+    try {
+        if (fs::is_symlink(marker)) return InitError(Untranslated("Lab split context marker cannot be a symlink"));
+        const std::string expected = split ? strprintf("history-split-v1\n%d\n%s\n%s\n", split->height, split->anchor.GetHex(), split->chain_id.GetHex()) : "disabled\n";
+        if (fs::exists(marker)) {
+            if (fs::file_size(marker) > 512) return InitError(Untranslated("Invalid lab split context marker"));
+            std::ifstream file{marker.std_path(), std::ios::binary};
+            const std::string saved{std::istreambuf_iterator<char>{file}, std::istreambuf_iterator<char>{}};
+            if (!file || saved != expected) return InitError(Untranslated("Lab split context differs from the datadir marker"));
+        } else if (split) {
+            if (fs::exists(gArgs.GetDataDirNet() / "chainstate") || fs::exists(gArgs.GetDataDirNet() / "blocks" / "index")) {
+                return InitError(Untranslated("First lab split startup requires a fresh datadir; import historical blocks afterward"));
+            }
+            const fs::path pending = gArgs.GetDataDirNet() / "labsplit-context.new";
+            if (fs::exists(pending) || fs::is_symlink(pending)) return InitError(Untranslated("Inspect existing lab split context temporary file"));
+            std::ofstream file{pending.std_path(), std::ios::binary | std::ios::trunc};
+            file << expected;
+            file.flush();
+            if (!file) return InitError(Untranslated("Could not write lab split context marker"));
+            file.close();
+            fs::rename(pending, marker);
+        }
+    } catch (const std::exception& e) {
+        return InitError(Untranslated(strprintf("Lab split context marker failure: %s", e.what())));
+    }
+    return true;
+}
+
 bool AppInitLockDirectories()
 {
     // After daemonization get the directory locks again and hold on to them until exit
@@ -1273,7 +1312,7 @@ bool AppInitLockDirectories()
         // Detailed error printed inside LockDirectory
         return false;
     }
-    return true;
+    return CheckLabSplitMarker();
 }
 
 bool AppInitInterfaces(NodeContext& node)
diff --git a/src/kernel/chainparams.cpp b/src/kernel/chainparams.cpp
index 010ca9f..ae413d5 100644
--- a/src/kernel/chainparams.cpp
+++ b/src/kernel/chainparams.cpp
@@ -589,6 +589,7 @@ class CRegTestParams : public CChainParams
 public:
     explicit CRegTestParams(const RegTestOptions& opts)
     {
+        consensus.lab_split = opts.lab_split;
         m_chain_type = ChainType::REGTEST;
         consensus.signet_blocks = false;
         consensus.signet_challenge.clear();
@@ -617,7 +618,7 @@ public:
         consensus.nMinimumChainWork = uint256{};
         consensus.defaultAssumeValid = uint256{};
 
-        // Private Innovation Lab transport identity; consensus remains regtest.
+        // Private Innovation Lab baseline and split modes share this transport identity.
         pchMessageStart[0] = 0xb7;
         pchMessageStart[1] = 0xc3;
         pchMessageStart[2] = 0x1d;
diff --git a/src/kernel/chainparams.h b/src/kernel/chainparams.h
index 2c85b8e..fd27eef 100644
--- a/src/kernel/chainparams.h
+++ b/src/kernel/chainparams.h
@@ -155,6 +155,7 @@ public:
      */
     struct RegTestOptions {
         DeploymentOptions dep_opts{};
+        std::optional<Consensus::LabSplitParams> lab_split;
         bool fastprune{false};
         bool enforce_bip94{false};
     };
diff --git a/src/node/miner.cpp b/src/node/miner.cpp
index 358df02..c1b8904 100644
--- a/src/node/miner.cpp
+++ b/src/node/miner.cpp
@@ -11,6 +11,7 @@
 #include <consensus/amount.h>
 #include <consensus/consensus.h>
 #include <consensus/merkle.h>
+#include <consensus/labsplit.h>
 #include <consensus/params.h>
 #include <consensus/tx_verify.h>
 #include <consensus/validation.h>
@@ -172,6 +173,9 @@ std::unique_ptr<CBlockTemplate> BlockAssembler::CreateNewBlock()
 
     // Create coinbase transaction.
     CMutableTransaction coinbaseTx;
+    if (LabSplitActive(chainparams.GetConsensus(), nHeight)) {
+        coinbaseTx.split_domain = chainparams.GetConsensus().lab_split->chain_id;
+    }
 
     // Construct coinbase transaction struct in parallel
     CoinbaseTx& coinbase_tx{pblocktemplate->m_coinbase_tx};
diff --git a/src/primitives/transaction.cpp b/src/primitives/transaction.cpp
index 894dfdc..8c5d0ea 100644
--- a/src/primitives/transaction.cpp
+++ b/src/primitives/transaction.cpp
@@ -64,7 +64,7 @@ std::string CTxOut::ToString() const
 }
 
 CMutableTransaction::CMutableTransaction() : version{CTransaction::CURRENT_VERSION}, nLockTime{0} {}
-CMutableTransaction::CMutableTransaction(const CTransaction& tx) : vin(tx.vin), vout(tx.vout), version{tx.version}, nLockTime{tx.nLockTime} {}
+CMutableTransaction::CMutableTransaction(const CTransaction& tx) : vin(tx.vin), vout(tx.vout), version{tx.version}, nLockTime{tx.nLockTime}, split_domain{tx.split_domain} {}
 
 Txid CMutableTransaction::GetHash() const
 {
@@ -92,8 +92,8 @@ Wtxid CTransaction::ComputeWitnessHash() const
     return Wtxid::FromUint256((HashWriter{} << TX_WITH_WITNESS(*this)).GetHash());
 }
 
-CTransaction::CTransaction(const CMutableTransaction& tx) : vin(tx.vin), vout(tx.vout), version{tx.version}, nLockTime{tx.nLockTime}, m_has_witness{ComputeHasWitness()}, hash{ComputeHash()}, m_witness_hash{ComputeWitnessHash()} {}
-CTransaction::CTransaction(CMutableTransaction&& tx) : vin(std::move(tx.vin)), vout(std::move(tx.vout)), version{tx.version}, nLockTime{tx.nLockTime}, m_has_witness{ComputeHasWitness()}, hash{ComputeHash()}, m_witness_hash{ComputeWitnessHash()} {}
+CTransaction::CTransaction(const CMutableTransaction& tx) : vin(tx.vin), vout(tx.vout), version{tx.version}, nLockTime{tx.nLockTime}, split_domain{tx.split_domain}, m_has_witness{ComputeHasWitness()}, hash{ComputeHash()}, m_witness_hash{ComputeWitnessHash()} {}
+CTransaction::CTransaction(CMutableTransaction&& tx) : vin(std::move(tx.vin)), vout(std::move(tx.vout)), version{tx.version}, nLockTime{tx.nLockTime}, split_domain{tx.split_domain}, m_has_witness{ComputeHasWitness()}, hash{ComputeHash()}, m_witness_hash{ComputeWitnessHash()} {}
 
 CAmount CTransaction::GetValueOut() const
 {
diff --git a/src/primitives/transaction.h b/src/primitives/transaction.h
index f1bd8fe..62e9e21 100644
--- a/src/primitives/transaction.h
+++ b/src/primitives/transaction.h
@@ -176,10 +176,13 @@ struct CMutableTransaction;
 
 struct TransactionSerParams {
     const bool allow_witness;
+    const bool allow_domain{true};
     SER_PARAMS_OPFUNC
 };
 inline constexpr TransactionSerParams TX_WITH_WITNESS{.allow_witness = true};
 inline constexpr TransactionSerParams TX_NO_WITNESS{.allow_witness = false};
+// Read incomplete legacy transactions without interpreting an empty vin as flags.
+inline constexpr TransactionSerParams TX_LEGACY_NO_WITNESS{.allow_witness = false, .allow_domain = false};
 
 /**
  * Basic transaction serialization format:
@@ -204,12 +207,13 @@ void UnserializeTransaction(TxType& tx, Stream& s, const TransactionSerParams& p
     const bool fAllowWitness = params.allow_witness;
 
     s >> tx.version;
+    tx.split_domain.SetNull();
     unsigned char flags = 0;
     tx.vin.clear();
     tx.vout.clear();
     /* Try to read the vin. In case the dummy is there, this will be read as an empty vector. */
     s >> tx.vin;
-    if (tx.vin.size() == 0 && fAllowWitness) {
+    if (tx.vin.size() == 0 && (fAllowWitness || params.allow_domain)) {
         /* We read a dummy or an empty vin. */
         s >> flags;
         if (flags != 0) {
@@ -231,6 +235,11 @@ void UnserializeTransaction(TxType& tx, Stream& s, const TransactionSerParams& p
             throw std::ios_base::failure("Superfluous witness record");
         }
     }
+    if ((flags & 2) && params.allow_domain) {
+        flags ^= 2;
+        s >> tx.split_domain;
+        if (tx.split_domain.IsNull()) throw std::ios_base::failure("Null lab split domain");
+    }
     if (flags) {
         /* Unknown flag in the serialization */
         throw std::ios_base::failure("Unknown transaction optional data");
@@ -245,6 +254,7 @@ void SerializeTransaction(const TxType& tx, Stream& s, const TransactionSerParam
 
     s << tx.version;
     unsigned char flags = 0;
+    if (!tx.split_domain.IsNull()) flags |= 2;
     // Consistency check
     if (fAllowWitness) {
         /* Check whether witnesses need to be serialized. */
@@ -265,6 +275,7 @@ void SerializeTransaction(const TxType& tx, Stream& s, const TransactionSerParam
             s << tx.vin[i].scriptWitness.stack;
         }
     }
+    if (flags & 2) s << tx.split_domain;
     s << tx.nLockTime;
 }
 
@@ -298,6 +309,7 @@ public:
     const std::vector<CTxOut> vout;
     const uint32_t version;
     const uint32_t nLockTime;
+    const uint256 split_domain;
 
 private:
     /** Memory only. */
@@ -353,6 +365,7 @@ public:
     {
         return nLockTime == other.nLockTime &&
             version == other.version &&
+            split_domain == other.split_domain &&
             vout == other.vout &&
             std::ranges::equal(vin, other.vin, [&opts](const CTxIn& self, const CTxIn& other) {
                 return self.prevout == other.prevout &&
@@ -374,6 +387,7 @@ struct CMutableTransaction
     std::vector<CTxOut> vout;
     uint32_t version;
     uint32_t nLockTime;
+    uint256 split_domain;
 
     explicit CMutableTransaction();
     explicit CMutableTransaction(const CTransaction& tx);
diff --git a/src/psbt.cpp b/src/psbt.cpp
index 51fb195..c590c5f 100644
--- a/src/psbt.cpp
+++ b/src/psbt.cpp
@@ -21,6 +21,7 @@ using common::PSBTError;
 PartiallySignedTransaction::PartiallySignedTransaction(const CMutableTransaction& tx, uint32_t version) : m_version(version)
 {
     assert(m_version == 0 || m_version == 2);
+    if (!tx.split_domain.IsNull()) throw std::ios_base::failure("Lab split domain PSBT conversion is unsupported; use the raw transaction workflow");
 
     tx_version = tx.version;
     fallback_locktime = tx.nLockTime;
diff --git a/src/psbt.h b/src/psbt.h
index 467dffb..c1e48ee 100644
--- a/src/psbt.h
+++ b/src/psbt.h
@@ -1398,7 +1398,20 @@ public:
                     ExpectedKeySize("Global Unsigned TX", key, 1);
                     // Set the stream to serialize with non-witness since this should always be non-witness
                     tx.emplace();
-                    UnserializeFromVector(s, TX_NO_WITNESS(*tx));
+                    std::vector<unsigned char> raw_unsigned;
+                    s >> raw_unsigned;
+                    bool decoded = false;
+                    try {
+                        SpanReader domain_reader{raw_unsigned};
+                        domain_reader >> TX_NO_WITNESS(*tx);
+                        decoded = domain_reader.empty();
+                    } catch (const std::ios_base::failure&) {}
+                    if (decoded && !tx->split_domain.IsNull()) throw std::ios_base::failure("Lab split domain PSBT conversion is unsupported");
+                    if (!decoded) {
+                        SpanReader legacy_reader{raw_unsigned};
+                        legacy_reader >> TX_LEGACY_NO_WITNESS(*tx);
+                        if (!legacy_reader.empty()) throw std::ios_base::failure("Unexpected unsigned transaction trailing data");
+                    }
                     // Make sure that all scriptSigs and scriptWitnesses are empty
                     for (const CTxIn& txin : tx->vin) {
                         if (!txin.scriptSig.empty() || !txin.scriptWitness.IsNull()) {
diff --git a/src/rpc/mining.cpp b/src/rpc/mining.cpp
index fac63f7..f62c991 100644
--- a/src/rpc/mining.cpp
+++ b/src/rpc/mining.cpp
@@ -739,6 +739,9 @@ static RPCMethod getblocktemplate()
 {
     NodeContext& node = EnsureAnyNodeContext(request.context);
     ChainstateManager& chainman = EnsureChainman(node);
+    if (chainman.GetConsensus().lab_split) {
+        throw JSONRPCError(RPC_MISC_ERROR, "Lab split getblocktemplate is unsupported; use internal regtest generation");
+    }
     Mining& miner = EnsureMining(node);
 
     std::string strMode = "template";
diff --git a/src/rpc/rawtransaction_util.cpp b/src/rpc/rawtransaction_util.cpp
index aa1a8e2..bf10037 100644
--- a/src/rpc/rawtransaction_util.cpp
+++ b/src/rpc/rawtransaction_util.cpp
@@ -424,6 +424,7 @@ std::vector<RPCResult> TxDoc(const TxDocOptions& opts)
         {RPCResult::Type::NUM, "vsize", "The virtual transaction size (differs from size for witness transactions)"},
         {RPCResult::Type::NUM, "weight", "The transaction's weight (between vsize*4-3 and vsize*4)"},
         {RPCResult::Type::NUM, "version", "The version"},
+        {RPCResult::Type::STR_HEX, "split_domain", /*optional=*/true, "Private history-split transaction domain"},
         {RPCResult::Type::NUM_TIME, "locktime", "The lock time"},
         {RPCResult::Type::ARR, "vin", "",
         {
diff --git a/src/script/interpreter.cpp b/src/script/interpreter.cpp
index 98b16ec..4b0f2c3 100644
--- a/src/script/interpreter.cpp
+++ b/src/script/interpreter.cpp
@@ -1489,6 +1489,13 @@ static bool HandleMissingData(MissingDataBehavior mdb)
     assert(!"Unknown MissingDataBehavior value");
 }
 
+template<typename T>
+static uint256 LabSplitSignatureHash(const T& tx, SigVersion sigversion, const uint256& base_hash)
+{
+    if (tx.split_domain.IsNull()) return base_hash;
+    return (TaggedHash("BitcoinInnovationLab/HistorySplit/Sig/v1") << tx.split_domain << static_cast<uint8_t>(sigversion) << base_hash).GetSHA256();
+}
+
 template<typename T>
 bool SignatureHashSchnorr(uint256& hash_out, ScriptExecutionData& execdata, const T& tx_to, uint32_t in_pos, uint8_t hash_type, SigVersion sigversion, const PrecomputedTransactionData& cache, MissingDataBehavior mdb)
 {
@@ -1575,7 +1582,7 @@ bool SignatureHashSchnorr(uint256& hash_out, ScriptExecutionData& execdata, cons
         ss << execdata.m_codeseparator_pos;
     }
 
-    hash_out = ss.GetSHA256();
+    hash_out = LabSplitSignatureHash(tx_to, sigversion, ss.GetSHA256());
     return true;
 }
 
@@ -1616,7 +1623,7 @@ uint256 SignatureHash(const CScript& scriptCode, const T& txTo, unsigned int nIn
         if ((nHashType & 0x1f) == SIGHASH_SINGLE) {
             if (nIn >= txTo.vout.size()) {
                 //  nOut out of range
-                return uint256::ONE;
+                return LabSplitSignatureHash(txTo, sigversion, uint256::ONE);
             }
         }
     }
@@ -1627,7 +1634,7 @@ uint256 SignatureHash(const CScript& scriptCode, const T& txTo, unsigned int nIn
     if (sighash_cache && sighash_cache->Load(nHashType, scriptCode, ss)) {
         // Add sighash type and hash.
         ss << nHashType;
-        return ss.GetHash();
+        return LabSplitSignatureHash(txTo, sigversion, ss.GetHash());
     }
 
     if (sigversion == SigVersion::WITNESS_V0) {
@@ -1683,7 +1690,7 @@ uint256 SignatureHash(const CScript& scriptCode, const T& txTo, unsigned int nIn
 
     // Add sighash type and hash.
     ss << nHashType;
-    return ss.GetHash();
+    return LabSplitSignatureHash(txTo, sigversion, ss.GetHash());
 }
 
 template <class T>
diff --git a/src/test/CMakeLists.txt b/src/test/CMakeLists.txt
index 5d75d70..89cfd08 100644
--- a/src/test/CMakeLists.txt
+++ b/src/test/CMakeLists.txt
@@ -103,6 +103,7 @@ add_executable(test_bitcoin
   serialize_tests.cpp
   settings_tests.cpp
   sighash_tests.cpp
+  labsplit_tests.cpp
   sigopcount_tests.cpp
   skiplist_tests.cpp
   sock_tests.cpp
diff --git a/src/test/labsplit_tests.cpp b/src/test/labsplit_tests.cpp
new file mode 100644
index 0000000..597182b
--- /dev/null
+++ b/src/test/labsplit_tests.cpp
@@ -0,0 +1,169 @@
+// Copyright (c) 2026 The Bitcoin Innovation Lab contributors
+// Distributed under the MIT software license, see the accompanying COPYING.
+#include <consensus/labsplit.h>
+#include <consensus/validation.h>
+#include <hash.h>
+#include <psbt.h>
+#include <script/interpreter.h>
+#include <script/script.h>
+#include <streams.h>
+#include <test/util/setup_common.h>
+#include <boost/test/unit_test.hpp>
+
+namespace {
+const uint256 DOMAIN{"72ac0cbf6254aa893347d27393edeb10af28b14fc4184ae874be032192ac7850"};
+CMutableTransaction ExampleTx()
+{
+    CMutableTransaction tx;
+    tx.vin.emplace_back(COutPoint{Txid::FromUint256(uint256::ONE), 0}, CScript{}, 0xfffffffe);
+    tx.vout.emplace_back(1000, CScript{} << OP_TRUE);
+    return tx;
+}
+uint256 ExpectedDomain(const uint256& base, SigVersion version)
+{
+    return (TaggedHash("BitcoinInnovationLab/HistorySplit/Sig/v1") << DOMAIN << static_cast<uint8_t>(version) << base).GetSHA256();
+}
+}
+
+BOOST_FIXTURE_TEST_SUITE(labsplit_tests, BasicTestingSetup)
+
+BOOST_AUTO_TEST_CASE(base_serialization_and_identity)
+{
+    CMutableTransaction plain = ExampleTx();
+    CMutableTransaction domain = plain;
+    domain.split_domain = DOMAIN;
+    for (const auto params : {TX_NO_WITNESS, TX_WITH_WITNESS}) {
+        DataStream stream;
+        stream << params(domain);
+        CMutableTransaction decoded;
+        stream >> params(decoded);
+        BOOST_CHECK(stream.empty());
+        BOOST_CHECK(decoded.split_domain == DOMAIN);
+        BOOST_CHECK(CTransaction(decoded).Equals(CTransaction(domain)));
+    }
+    const CTransaction immutable{domain};
+    BOOST_CHECK(immutable.GetHash() != CTransaction(plain).GetHash());
+    BOOST_CHECK(immutable.GetWitnessHash() != CTransaction(plain).GetWitnessHash());
+    BOOST_CHECK(CMutableTransaction(immutable).split_domain == DOMAIN);
+    BOOST_CHECK_EQUAL(GetTransactionWeight(immutable) - GetTransactionWeight(CTransaction(plain)), 34 * 4);
+    BOOST_CHECK(!immutable.Equals(CTransaction(plain)));
+}
+
+BOOST_AUTO_TEST_CASE(reject_null_and_unknown_envelopes)
+{
+    auto tx = ExampleTx();
+    tx.split_domain = DOMAIN;
+    DataStream encoded;
+    encoded << TX_WITH_WITNESS(tx);
+    std::vector<std::byte> bytes(encoded.begin(), encoded.end());
+    std::fill(bytes.end() - 36, bytes.end() - 4, std::byte{0});
+    SpanReader null_reader{bytes};
+    CMutableTransaction decoded;
+    BOOST_CHECK_THROW(null_reader >> TX_WITH_WITNESS(decoded), std::ios_base::failure);
+    bytes[5] = std::byte{4};
+    SpanReader unknown_reader{bytes};
+    BOOST_CHECK_THROW(unknown_reader >> TX_WITH_WITNESS(decoded), std::ios_base::failure);
+}
+
+BOOST_AUTO_TEST_CASE(ecdsa_modes_cache_and_single_one)
+{
+    const CScript script{CScript{} << OP_TRUE};
+    const auto plain = ExampleTx();
+    auto domain = plain;
+    domain.split_domain = DOMAIN;
+    for (const auto version : {SigVersion::BASE, SigVersion::WITNESS_V0}) {
+        for (const int hash_type : std::array<int, 6>{SIGHASH_ALL, SIGHASH_NONE, SIGHASH_SINGLE,
+                                   SIGHASH_ALL | SIGHASH_ANYONECANPAY,
+                                   SIGHASH_NONE | SIGHASH_ANYONECANPAY,
+                                   SIGHASH_SINGLE | SIGHASH_ANYONECANPAY}) {
+            const auto base = SignatureHash(script, plain, 0, hash_type, 2000, version);
+            SigHashCache cache;
+            const auto fork = SignatureHash(script, domain, 0, hash_type, 2000, version, nullptr, &cache);
+            BOOST_CHECK(fork == ExpectedDomain(base, version));
+            BOOST_CHECK(fork != base);
+            BOOST_CHECK(SignatureHash(script, domain, 0, hash_type, 2000, version, nullptr, &cache) == fork);
+        }
+    }
+    auto no_output = plain;
+    no_output.vout.clear();
+    BOOST_CHECK(SignatureHash(script, no_output, 0, SIGHASH_SINGLE, 2000, SigVersion::BASE) == uint256::ONE);
+    no_output.split_domain = DOMAIN;
+    BOOST_CHECK_EQUAL(ExpectedDomain(uint256::ONE, SigVersion::BASE).GetHex(), "052f7b1edee575264327bb20e2b5dc97018665362006f36266c0d429762ac791");
+    BOOST_CHECK(SignatureHash(script, no_output, 0, SIGHASH_SINGLE, 2000, SigVersion::BASE) == ExpectedDomain(uint256::ONE, SigVersion::BASE));
+}
+
+BOOST_AUTO_TEST_CASE(schnorr_key_and_script_modes)
+{
+    const auto plain = ExampleTx();
+    auto domain = plain;
+    domain.split_domain = DOMAIN;
+    PrecomputedTransactionData base_cache, domain_cache;
+    base_cache.Init(plain, {CTxOut{2000, CScript{} << OP_TRUE}}, true);
+    domain_cache.Init(domain, {CTxOut{2000, CScript{} << OP_TRUE}}, true);
+    for (const auto version : {SigVersion::TAPROOT, SigVersion::TAPSCRIPT}) {
+        for (const uint8_t hash_type : {0, 1, 2, 3, 0x81, 0x82, 0x83}) {
+            ScriptExecutionData execution;
+            execution.m_annex_init = true;
+            execution.m_annex_present = false;
+            execution.m_tapleaf_hash_init = true;
+            execution.m_tapleaf_hash = uint256::ONE;
+            execution.m_codeseparator_pos_init = true;
+            execution.m_codeseparator_pos = 0xffffffff;
+            uint256 base, fork;
+            BOOST_REQUIRE(SignatureHashSchnorr(base, execution, plain, 0, hash_type, version, base_cache, MissingDataBehavior::FAIL));
+            BOOST_REQUIRE(SignatureHashSchnorr(fork, execution, domain, 0, hash_type, version, domain_cache, MissingDataBehavior::FAIL));
+            BOOST_CHECK(fork == ExpectedDomain(base, version));
+            BOOST_CHECK(fork != base);
+        }
+    }
+}
+
+BOOST_AUTO_TEST_CASE(activation_and_anchor)
+{
+    auto plain = ExampleTx();
+    auto domain = plain;
+    domain.split_domain = DOMAIN;
+    Consensus::Params params{};
+    params.lab_split = Consensus::LabSplitParams{2, uint256::ONE, DOMAIN};
+    BOOST_CHECK(LabSplitDomainValid(CTransaction(plain), params, 1));
+    BOOST_CHECK(!LabSplitDomainValid(CTransaction(domain), params, 1));
+    BOOST_CHECK(!LabSplitDomainValid(CTransaction(plain), params, 2));
+    BOOST_CHECK(LabSplitDomainValid(CTransaction(domain), params, 2));
+    uint256 hash = uint256::ONE;
+    CBlockIndex anchor;
+    anchor.nHeight = 1;
+    anchor.phashBlock = &hash;
+    BOOST_CHECK(LabSplitAncestorValid(params, &anchor));
+    hash = DOMAIN;
+    BOOST_CHECK(!LabSplitAncestorValid(params, &anchor));
+    anchor.nHeight = 0;
+    BOOST_CHECK(LabSplitAncestorValid(params, &anchor));
+}
+
+BOOST_AUTO_TEST_CASE(reject_domain_psbt_conversion)
+{
+    auto tx = ExampleTx();
+    tx.split_domain = DOMAIN;
+    BOOST_CHECK_THROW(PartiallySignedTransaction(tx, 0), std::ios_base::failure);
+    BOOST_CHECK_THROW(PartiallySignedTransaction(tx, 2), std::ios_base::failure);
+}
+
+BOOST_AUTO_TEST_CASE(legacy_empty_input_psbt_roundtrip)
+{
+    for (const uint32_t version : {0, 2}) {
+        CMutableTransaction tx;
+        tx.vout.emplace_back(1000, CScript{} << OP_TRUE);
+        tx.vout.emplace_back(2000, CScript{} << OP_TRUE);
+        PartiallySignedTransaction original(tx, version);
+        DataStream stream;
+        stream << original;
+        PartiallySignedTransaction decoded(deserialize, stream);
+        BOOST_CHECK(stream.empty());
+        const auto restored = decoded.GetUnsignedTx();
+        BOOST_REQUIRE(restored.has_value());
+        BOOST_CHECK(CTransaction(*restored).Equals(CTransaction(tx)));
+        BOOST_CHECK(restored->split_domain.IsNull());
+    }
+}
+
+BOOST_AUTO_TEST_SUITE_END()
diff --git a/src/validation.cpp b/src/validation.cpp
index c85a3af..c0213e0 100644
--- a/src/validation.cpp
+++ b/src/validation.cpp
@@ -14,6 +14,7 @@
 #include <consensus/amount.h>
 #include <consensus/consensus.h>
 #include <consensus/merkle.h>
+#include <consensus/labsplit.h>
 #include <consensus/tx_check.h>
 #include <consensus/tx_verify.h>
 #include <consensus/validation.h>
@@ -353,6 +354,9 @@ void Chainstate::MaybeUpdateMempoolForReorg(
         AssertLockHeld(::cs_main);
         const CTransaction& tx = it->GetTx();
 
+        if (!LabSplitDomainValid(tx, m_chainman.GetConsensus(), m_chain.Height() + 1) ||
+            !LabSplitAncestorValid(m_chainman.GetConsensus(), m_chain.Tip())) return true;
+
         // The transaction must be final.
         if (!CheckFinalTxAtTip(*Assert(m_chain.Tip()), tx)) return true;
 
@@ -796,6 +800,14 @@ bool MemPoolAccept::PreChecks(ATMPArgs& args, Workspace& ws)
         return false; // state filled in by CheckTransaction
     }
 
+    const auto& split_params = m_active_chainstate.m_chainman.GetConsensus();
+    if (!LabSplitDomainValid(tx, split_params, m_active_chainstate.m_chain.Height() + 1)) {
+        return state.Invalid(TxValidationResult::TX_CONSENSUS, "bad-labsplit-domain");
+    }
+    if (!LabSplitAncestorValid(split_params, m_active_chainstate.m_chain.Tip())) {
+        return state.Invalid(TxValidationResult::TX_CONSENSUS, "bad-labsplit-anchor");
+    }
+
     // Coinbase is only valid in a block, not as a loose transaction
     if (tx.IsCoinBase())
         return state.Invalid(TxValidationResult::TX_CONSENSUS, "coinbase");
@@ -2327,6 +2339,16 @@ bool Chainstate::ConnectBlock(const CBlock& block, BlockValidationState& state,
         return false;
     }
 
+    // Re-enforce split rules during connection, including -reindex-chainstate.
+    if (!LabSplitAncestorValid(params.GetConsensus(), pindex->pprev)) {
+        return state.Invalid(BlockValidationResult::BLOCK_CONSENSUS, "bad-labsplit-anchor");
+    }
+    for (const auto& tx : block.vtx) {
+        if (!LabSplitDomainValid(*tx, params.GetConsensus(), pindex->nHeight)) {
+            return state.Invalid(BlockValidationResult::BLOCK_CONSENSUS, "bad-labsplit-domain");
+        }
+    }
+
     // verify that the view's current state corresponds to the previous block
     uint256 hashPrevBlock = pindex->pprev == nullptr ? uint256() : pindex->pprev->GetBlockHash();
     assert(hashPrevBlock == view.GetBestBlock());
@@ -3084,6 +3106,13 @@ bool Chainstate::ConnectTip(
     }
     // Update m_chain & related variables.
     m_chain.SetTip(*pindexNew);
+    if (m_mempool && m_chainman.GetConsensus().lab_split) {
+        // Activation can change next-block eligibility even without a reorg.
+        m_mempool->removeForReorg(m_chain, [&](CTxMemPool::txiter it) {
+            return !LabSplitDomainValid(it->GetTx(), m_chainman.GetConsensus(), m_chain.Height() + 1) ||
+                   !LabSplitAncestorValid(m_chainman.GetConsensus(), m_chain.Tip());
+        });
+    }
     m_chainman.UpdateIBDStatus();
     // Not fired while IBD is active. removeForBlock() above still runs.
     if (m_mempool && m_chainman.m_options.signals && !m_chainman.IsInitialBlockDownload()) {
@@ -4087,6 +4116,9 @@ arith_uint256 CalculateClaimedHeadersWork(std::span<const CBlockHeader> headers)
  */
 static bool ContextualCheckBlockHeader(const CBlockHeader& block, BlockValidationState& state, const ChainstateManager& chainman, const CBlockIndex* pindexPrev) EXCLUSIVE_LOCKS_REQUIRED(::cs_main)
 {
+    if (!LabSplitAncestorValid(chainman.GetConsensus(), pindexPrev)) {
+        return state.Invalid(BlockValidationResult::BLOCK_CONSENSUS, "bad-labsplit-anchor");
+    }
     AssertLockHeld(::cs_main);
     assert(pindexPrev != nullptr);
     const int nHeight = pindexPrev->nHeight + 1;
@@ -4137,6 +4169,14 @@ static bool ContextualCheckBlockHeader(const CBlockHeader& block, BlockValidatio
 static bool ContextualCheckBlock(const CBlock& block, BlockValidationState& state, const ChainstateManager& chainman, const CBlockIndex* pindexPrev)
 {
     const int nHeight = pindexPrev == nullptr ? 0 : pindexPrev->nHeight + 1;
+    if (!LabSplitAncestorValid(chainman.GetConsensus(), pindexPrev)) {
+        return state.Invalid(BlockValidationResult::BLOCK_CONSENSUS, "bad-labsplit-anchor");
+    }
+    for (const auto& tx : block.vtx) {
+        if (!LabSplitDomainValid(*tx, chainman.GetConsensus(), nHeight)) {
+            return state.Invalid(BlockValidationResult::BLOCK_CONSENSUS, "bad-labsplit-domain");
+        }
+    }
 
     // Enforce BIP113 (Median Time Past).
     bool enforce_locktime_median_time_past{false};
diff --git a/src/wallet/coincontrol.h b/src/wallet/coincontrol.h
index 0ed51f1..6d23bb5 100644
--- a/src/wallet/coincontrol.h
+++ b/src/wallet/coincontrol.h
@@ -113,6 +113,7 @@ public:
     FlatSigningProvider m_external_provider;
     //! Version
     uint32_t m_version = DEFAULT_WALLET_TX_VERSION;
+    uint256 m_split_domain;
     //! Locktime
     std::optional<uint32_t> m_locktime;
     //! Caps weight of resulting tx
diff --git a/src/wallet/spend.cpp b/src/wallet/spend.cpp
index cf5be44..a729034 100644
--- a/src/wallet/spend.cpp
+++ b/src/wallet/spend.cpp
@@ -152,8 +152,10 @@ TxSize CalculateMaximumSignedTxSize(const CTransaction &tx, const CWallet *walle
         if (desc) return IsSegwit(*desc);
         return false;
     });
-    // Segwit marker and flag
-    if (is_segwit) weight += 2;
+    // A split domain and its marker/flags are base bytes, including for witness transactions.
+    if (!tx.split_domain.IsNull()) weight += 34 * WITNESS_SCALE_FACTOR;
+    // An ordinary witness transaction discounts its marker and flag.
+    if (is_segwit && tx.split_domain.IsNull()) weight += 2;
 
     // Add the size of the transaction outputs.
     for (const auto& txo : tx.vout) weight += GetSerializeSize(txo) * WITNESS_SCALE_FACTOR;
@@ -1070,6 +1072,7 @@ static util::Result<CreatedTransactionResult> CreateTransactionInternal(
     CMutableTransaction txNew; // The resulting transaction that we make
 
     txNew.version = coin_control.m_version;
+    txNew.split_domain = coin_control.m_split_domain;
 
     CoinSelectionParams coin_selection_params{rng_fast}; // Parameters for coin selection, init with dummy
     coin_selection_params.m_avoid_partial_spends = coin_control.m_avoid_partial_spends;
@@ -1084,6 +1087,7 @@ static util::Result<CreatedTransactionResult> CreateTransactionInternal(
     coin_selection_params.m_long_term_feerate = wallet.m_consolidate_feerate;
     // Static vsize overhead + outputs vsize. 4 nVersion, 4 nLocktime, 1 input count, 1 witness overhead (dummy, flag, stack size)
     coin_selection_params.tx_noinputs_size = 10 + GetSizeOfCompactSize(vecSend.size()); // bytes for output count
+    if (!txNew.split_domain.IsNull()) coin_selection_params.tx_noinputs_size += 34;
 
     CAmount recipients_sum = 0;
     const OutputType change_type = wallet.TransactionChangeType(coin_control.m_change_type ? *coin_control.m_change_type : wallet.m_default_change_type, vecSend);
@@ -1504,6 +1508,7 @@ util::Result<CreatedTransactionResult> FundTransaction(CWallet& wallet, const CM
 
     // Set the user desired version
     coinControl.m_version = tx.version;
+    coinControl.m_split_domain = tx.split_domain;
 
     // Acquire the locks to prevent races to the new locked unspents between the
     // CreateTransaction call and LockCoin calls (when lockUnspents is true).
diff --git a/test/functional/feature_labsplit.py b/test/functional/feature_labsplit.py
new file mode 100644
index 0000000..38f488a
--- /dev/null
+++ b/test/functional/feature_labsplit.py
@@ -0,0 +1,266 @@
+#!/usr/bin/env python3
+# Copyright (c) 2026 The Bitcoin Innovation Lab contributors
+# Distributed under the MIT software license, see the accompanying COPYING.
+"""Exercise a history-preserving split using three owned loopback-only nodes.
+
+Node zero MUST be the original baseline daemon, supplied explicitly. Public
+networks, user wallets and production keys are outside this functional test.
+"""
+import json
+import sys
+import hashlib
+import subprocess
+from pathlib import Path
+
+from test_framework.address import address_to_scriptpubkey
+from test_framework.authproxy import JSONRPCException
+from test_framework.messages import CTransaction, CTxOut, COIN, tx_from_hex
+from test_framework.script import CScript, OP_RETURN
+from test_framework.test_framework import BitcoinTestFramework
+from test_framework.test_node import ErrorMatch
+from test_framework.util import assert_equal, assert_raises_rpc_error
+from test_framework.wallet import MiniWallet, MiniWalletMode
+
+
+HEIGHT = 104
+
+
+class LabSplitTest(BitcoinTestFramework):
+    def set_test_params(self):
+        self.num_nodes = 3
+        self.setup_clean_chain = True
+        self.common = ["-connect=0", "-dnsseed=0", "-discover=0", "-assumevalid=0", "-fallbackfee=0.0002"]
+        self.extra_args = [self.common[:] for _ in range(3)]
+        self.results = {"schema": 1, "scope": "actual isolated regtest history split", "checks": {}, "success": False}
+
+    def add_options(self, parser):
+        parser.add_argument("--baseline-bitcoind", required=True)
+        parser.add_argument("--report", required=True)
+        parser.add_argument("--project-root", required=True)
+        parser.add_argument("--naza-python")
+
+    def skip_test_if_missing_module(self):
+        self.skip_if_no_wallet()
+
+    def record(self, name, value=True):
+        self.results["checks"][name] = value
+        Path(self.options.report).write_text(json.dumps(self.results, indent=2) + "\n")
+
+    def setup_network(self):
+        self.add_nodes(self.num_nodes, self.extra_args)
+        self.nodes[0].args[0] = str(Path(self.options.baseline_bitcoind).resolve())
+        self.start_node(0)
+        self.base_wallet = MiniWallet(self.nodes[0], mode=MiniWalletMode.RAW_P2PK)
+        self.generate(self.base_wallet, HEIGHT - 1, sync_fun=self.no_op)
+        self.anchor = self.nodes[0].getblockhash(HEIGHT - 1)
+        sys.path.insert(0, str(Path(self.options.project_root).resolve(strict=True)))
+        from split_manifest import make_manifest
+        manifest = make_manifest(HEIGHT, self.anchor, nonce="31" * 32)
+        self.domain = manifest["chain_id"]
+        self.results["manifest"] = manifest
+        self.naza_payload = None
+        if self.options.naza_python:
+            report_path = Path(self.options.report)
+            manifest_path = report_path.with_name(report_path.stem + "-manifest.json")
+            bundle_path = report_path.with_name(report_path.stem + "-naza")
+            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
+            process = subprocess.run([self.options.naza_python,
+                                      str(Path(self.options.project_root) / "naza_attest.py"), "demo",
+                                      "--manifest", str(manifest_path), "--output-dir", str(bundle_path)],
+                                     check=True, capture_output=True, text=True, timeout=120)
+            crypto_report = json.loads((bundle_path / "report.json").read_text())
+            assert_equal(crypto_report["success"], True)
+            certificate_hash = hashlib.sha256((bundle_path / "certificate.json").read_bytes()).digest()
+            self.naza_payload = b"NZAR" + certificate_hash
+            self.results["naza"] = {"public_bundle": str(bundle_path), "certificate_sha256": certificate_hash.hex(),
+                                    "crypto_report": crypto_report, "source_provenance": "SIMULATED",
+                                    "physical_claim_verified": False}
+
+        self.split_args = self.common + [f"-labsplitheight={HEIGHT}", f"-labsplitanchor={self.anchor}", f"-labsplitchainid={self.domain}"]
+        self.wrong_args = self.common + [f"-labsplitheight={HEIGHT}", f"-labsplitanchor={'11' * 32}", f"-labsplitchainid={self.domain}"]
+        self.nodes[1].extra_args = self.split_args
+        self.nodes[2].extra_args = self.wrong_args
+        self.start_node(1)
+        self.start_node(2)
+        for height in range(1, HEIGHT - 1):
+            raw = self.nodes[0].getblock(self.nodes[0].getblockhash(height), 0)
+            assert_equal(self.nodes[1].submitblock(raw), None)
+            assert_equal(self.nodes[2].submitblock(raw), None)
+        self.results["activation"] = {"height": HEIGHT, "anchor": self.anchor, "chain_id": self.domain}
+        self.results["baseline_binary"] = str(Path(self.options.baseline_bitcoind).resolve())
+
+    def shutdown(self):
+        # This lab stops its owned nodes even if an assertion fails.
+        try:
+            self.stop_nodes()
+            self.results["cleanup"] = {"all_owned_nodes_stopped": all(not node.running for node in self.nodes)}
+        except Exception as exc:
+            self.results["success"] = False
+            self.results["cleanup"] = {"error": str(exc), "all_owned_nodes_stopped": False}
+            for node in self.nodes:
+                if node.process is not None and node.process.poll() is None:
+                    node.process.kill()
+                    node.process.wait(timeout=10)
+                    node.running = False
+        Path(self.options.report).write_text(json.dumps(self.results, indent=2) + "\n")
+        return super().shutdown()
+
+    def run_test(self):
+        base, split, wrong = self.nodes
+        self.log.info("Check inherited history and pre-activation mempool eligibility")
+        assert_equal(split.getblockcount(), HEIGHT - 2)
+        assert_equal(split.getbestblockhash(), base.getblockhash(HEIGHT - 2))
+        self.results["shared_prefix"] = {"height": HEIGHT - 2, "hash": split.getbestblockhash()}
+        first_coinbase = base.getblock(base.getblockhash(1), 2)["tx"][0]["txid"]
+        old_tx = self.base_wallet.create_self_transfer(utxo_to_spend=self.base_wallet.get_utxo(txid=first_coinbase, vout=0))["tx"]
+        old_hex = old_tx.serialize().hex()
+        outpoint = old_tx.vin[0].prevout
+        prior_coin = base.gettxout(f"{outpoint.hash:064x}", outpoint.n)
+        inherited_coin = split.gettxout(f"{outpoint.hash:064x}", outpoint.n)
+        assert_equal(prior_coin["value"], inherited_coin["value"])
+        assert_equal(prior_coin["scriptPubKey"], inherited_coin["scriptPubKey"])
+        self.results["inherited_utxo"] = {"txid": f"{outpoint.hash:064x}", "vout": outpoint.n, "value_btc": str(inherited_coin["value"]), "script": inherited_coin["scriptPubKey"]["hex"]}
+        assert_equal(split.testmempoolaccept([old_hex])[0]["allowed"], True)
+        injected = CTransaction(old_tx)
+        injected.split_domain = int(self.domain, 16)
+        assert_equal(split.testmempoolaccept([injected.serialize().hex()])[0]["reject-reason"], "bad-labsplit-domain")
+        split.sendrawtransaction(old_hex)
+        self.record("historical_prefix_and_inherited_utxo")
+        self.record("preactivation_tagged_transaction_rejected")
+
+        anchor_raw = base.getblock(self.anchor, 0)
+        assert_equal(split.submitblock(anchor_raw), None)
+        assert_equal(wrong.submitblock(anchor_raw), None)
+        assert_equal(split.getblockcount(), HEIGHT - 1)
+        assert_equal(split.getrawmempool(), [])
+        assert_equal(split.testmempoolaccept([old_hex])[0]["reject-reason"], "bad-labsplit-domain")
+        injection_result = split.testmempoolaccept([injected.serialize().hex()])[0]
+        assert_equal(injection_result["allowed"], False)
+        assert "script" in injection_result["reject-reason"], injection_result
+        self.record("activation_clears_old_mempool")
+        self.record("postactivation_untagged_rejected")
+        self.record("bitcoin_signature_domain_injection_rejected")
+        assert_raises_rpc_error(-1, "getblocktemplate is unsupported", split.getblocktemplate, {"rules": ["segwit"]})
+        self.record("external_template_refused")
+
+        split.createwallet("split_raw")
+        wallet = split.get_wallet_rpc("split_raw")
+        destinations = [wallet.getnewaddress("", "bech32"), wallet.getnewaddress("", "bech32m")]
+        fork_tx = CTransaction(old_tx)
+        fork_tx.split_domain = int(self.domain, 16)
+        original_value = fork_tx.vout[0].nValue
+        fork_tx.vout = [CTxOut(10 * COIN, address_to_scriptpubkey(destinations[0])), CTxOut(original_value - 10 * COIN, address_to_scriptpubkey(destinations[1]))]
+        if self.naza_payload is not None:
+            fork_tx.vout.append(CTxOut(0, CScript([OP_RETURN, self.naza_payload])))
+        self.base_wallet.sign_tx(fork_tx, fixed_length=False)
+        fork_hex = fork_tx.serialize().hex()
+        assert_equal(split.testmempoolaccept([fork_hex])[0]["allowed"], True)
+        assert_raises_rpc_error(-22, "TX decode failed", base.decoderawtransaction, fork_hex)
+        self.record("original_bitcoin_parser_rejects_fork_envelope")
+        stripped = CTransaction(fork_tx)
+        stripped.split_domain = 0
+        strip_result = base.testmempoolaccept([stripped.serialize().hex()])[0]
+        assert_equal(strip_result["allowed"], False)
+        assert "script" in strip_result["reject-reason"], strip_result
+        self.record("fork_signature_stripping_rejected")
+        fork_txid = split.sendrawtransaction(fork_hex)
+        fork_hash = self.generatetodescriptor(split, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)[0]
+        decoded_coinbase = split.getblock(fork_hash, 2)["tx"][0]
+        assert_equal(decoded_coinbase["split_domain"], self.domain)
+        assert_equal(split.getrawtransaction(fork_txid, True, fork_hash)["confirmations"], 1)
+        self.results["first_fork_block"] = fork_hash
+        self.results["inherited_coin_spend"] = fork_txid
+        self.record("native_fork_coinbase_and_inherited_spend")
+        if self.naza_payload is not None:
+            observed_tx = split.getrawtransaction(fork_txid, True, fork_hash)
+            expected_script = CScript([OP_RETURN, self.naza_payload]).hex()
+            assert_equal(sum(out["value"] == 0 and out["scriptPubKey"]["hex"] == expected_script for out in observed_tx["vout"]), 1)
+            assert_equal(observed_tx["in_active_chain"], True)
+            proof = split.gettxoutproof([fork_txid], fork_hash)
+            assert_equal(split.verifytxoutproof(proof), [fork_txid])
+            receipt = {"schema": "bitcoin-innovation-lab/naza-fork-anchor/v1", "chain_id": self.domain,
+                       "certificate_sha256": self.results["naza"]["certificate_sha256"],
+                       "txid": fork_txid, "blockhash": fork_hash, "height": HEIGHT,
+                       "script_pubkey": expected_script, "txoutproof": proof,
+                       "active_chain_verified": True, "physical_claim_verified": False}
+            receipt_path = Path(self.options.report).with_name(Path(self.options.report).stem + "-naza-receipt.json")
+            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
+            self.results["naza"]["anchor_receipt"] = str(receipt_path)
+            self.record("naza_hybrid_certificate_commitment_and_merkle_proof")
+
+
+        self.log.info("Exercise raw wallet funding and signing for SegWit v0 and Taproot")
+        signed_txids = []
+        for index, mode in enumerate(["segwit_v0", "taproot_keypath"]):
+            amount = 9 if index == 0 else 30
+            raw = wallet.createrawtransaction([{"txid": fork_txid, "vout": index}], {wallet.getnewaddress(): amount})
+            unsigned = tx_from_hex(raw)
+            unsigned.split_domain = int(self.domain, 16)
+            funded = wallet.fundrawtransaction(unsigned.serialize().hex(), {"add_inputs": False, "fee_rate": 1})
+            assert_equal(split.decoderawtransaction(funded["hex"])["split_domain"], self.domain)
+            assert_raises_rpc_error(-1, "PSBT conversion is unsupported", split.converttopsbt, funded["hex"])
+            signed = wallet.signrawtransactionwithwallet(funded["hex"])
+            assert_equal(signed["complete"], True)
+            assert_equal(split.testmempoolaccept([signed["hex"]])[0]["allowed"], True)
+            signed_txids.append(split.sendrawtransaction(signed["hex"]))
+            self.record(f"native_raw_wallet_{mode}")
+        self.record("psbt_domain_conversion_refused")
+        last_hash = self.generatetodescriptor(split, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)[0]
+        self.results["wallet_spends"] = signed_txids
+        self.results["final_block_before_reorg"] = last_hash
+
+        # The competing original branch is valid Bitcoin history but fails the pinned anchor.
+        base.invalidateblock(self.anchor)
+        alternate = self.generatetodescriptor(base, 2, "raw(51)", sync_fun=self.no_op)
+        assert alternate[0] != self.anchor
+        assert split.submitblock(base.getblock(alternate[0], 0)) in (None, "inconclusive")
+        assert_equal(split.getblockheader(alternate[0])["height"], HEIGHT - 1)
+        assert_equal(split.submitblock(base.getblock(alternate[1], 0)), "bad-labsplit-anchor")
+        self.results["rejected_competing_parent"] = alternate[0]
+        self.record("wrong_ancestor_branch_rejected")
+        try:
+            self.generatetodescriptor(wrong, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)
+        except JSONRPCException as exc:
+            assert "bad-labsplit-anchor" in exc.error["message"], exc.error
+        else:
+            raise AssertionError("Wrong-anchor node mined an activation block")
+        self.record("wrong_anchor_configuration_cannot_activate")
+
+        split.invalidateblock(fork_hash)
+        assert_equal(split.getblockcount(), HEIGHT - 1)
+        split.invalidateblock(self.anchor)
+        # Alternate pre-activation block may be selected; its next block is pinned out.
+        if split.getblockcount() == HEIGHT - 1:
+            split.invalidateblock(alternate[0])
+        assert_equal(split.getblockcount(), HEIGHT - 2)
+        assert_equal(split.getrawmempool(), [])
+        assert_equal(split.testmempoolaccept([fork_hex])[0]["reject-reason"], "bad-labsplit-domain")
+        assert_equal(split.testmempoolaccept([old_hex])[0]["allowed"], True)
+        split.reconsiderblock(self.anchor)
+        split.reconsiderblock(fork_hash)
+        assert_equal(split.getbestblockhash(), last_hash)
+        self.record("reorg_across_activation_revalidates_mempool")
+
+        self.restart_node(1, extra_args=self.split_args + ["-reindex-chainstate"])
+        self.wait_until(lambda: self.nodes[1].getbestblockhash() == last_hash)
+        self.record("reindex_chainstate_preserves_valid_split")
+        self.stop_node(1)
+        changed = [arg if not arg.startswith("-labsplitchainid=") else "-labsplitchainid=" + "22" * 32 for arg in self.split_args]
+        self.nodes[1].assert_start_raises_init_error(extra_args=changed, expected_msg="Lab split context differs", match=ErrorMatch.PARTIAL_REGEX)
+        self.nodes[1].assert_start_raises_init_error(extra_args=self.common, expected_msg="Lab split context differs", match=ErrorMatch.PARTIAL_REGEX)
+        self.nodes[1].assert_start_raises_init_error(extra_args=self.common + [f"-labsplitheight={HEIGHT}"], expected_msg="requires height, anchor, and chain ID together", match=ErrorMatch.PARTIAL_REGEX)
+        self.start_node(1, extra_args=self.split_args)
+        self.record("startup_tuple_changes_and_partial_config_rejected")
+        if self.naza_payload is not None:
+            assert_equal(self.nodes[1].verifytxoutproof(proof), [fork_txid])
+            self.record("naza_anchor_verified_after_reorg_and_reindex")
+
+        self.results["success"] = True
+        self.results["final_height"] = self.nodes[1].getblockcount()
+        self.results["final_tip"] = self.nodes[1].getbestblockhash()
+        self.results["limitations"] = ["Private regtest only; no Bitcoin mainnet history imported", "No external pool/IPC or domain PSBT support", "No universal semantic replay guarantee for inherited signature-free scripts"]
+        self.record("all_assertions_passed")
+
+
+if __name__ == "__main__":
+    LabSplitTest(__file__).main()
diff --git a/test/functional/test_framework/messages.py b/test/functional/test_framework/messages.py
index 1a31895..08f50a4 100755
--- a/test/functional/test_framework/messages.py
+++ b/test/functional/test_framework/messages.py
@@ -615,17 +615,19 @@ class CTxWitness:
 
 
 class CTransaction:
-    __slots__ = ("nLockTime", "version", "vin", "vout", "wit")
+    __slots__ = ("nLockTime", "version", "vin", "vout", "wit", "split_domain")
 
     def __init__(self, tx=None):
         if tx is None:
             self.version = 2
+            self.split_domain = 0
             self.vin = []
             self.vout = []
             self.wit = CTxWitness()
             self.nLockTime = 0
         else:
             self.version = tx.version
+            self.split_domain = tx.split_domain
             self.vin = copy.deepcopy(tx.vin)
             self.vout = copy.deepcopy(tx.vout)
             self.nLockTime = tx.nLockTime
@@ -644,24 +646,35 @@ class CTransaction:
                 self.vout = deser_vector(f, CTxOut)
         else:
             self.vout = deser_vector(f, CTxOut)
-        if flags != 0:
+        if flags & 1:
             self.wit.vtxinwit = [CTxInWitness() for _ in range(len(self.vin))]
             self.wit.deserialize(f)
+            if self.wit.is_null():
+                raise ValueError("Superfluous witness record")
         else:
             self.wit = CTxWitness()
+        self.split_domain = deser_uint256(f) if flags & 2 else 0
+        if flags & 2 and not self.split_domain:
+            raise ValueError("Null lab split domain")
+        if flags & ~3:
+            raise ValueError("Unknown transaction optional data")
         self.nLockTime = int.from_bytes(f.read(4), "little")
 
     def serialize_without_witness(self):
         r = b""
         r += self.version.to_bytes(4, "little")
+        if self.split_domain:
+            r += b"\x00\x02"
         r += ser_vector(self.vin)
         r += ser_vector(self.vout)
+        if self.split_domain:
+            r += ser_uint256(self.split_domain)
         r += self.nLockTime.to_bytes(4, "little")
         return r
 
     # Only serialize with witness when explicitly called for
     def serialize_with_witness(self):
-        flags = 0
+        flags = 2 if self.split_domain else 0
         if not self.wit.is_null():
             flags |= 1
         r = b""
@@ -679,6 +692,8 @@ class CTransaction:
                 for _ in range(len(self.wit.vtxinwit), len(self.vin)):
                     self.wit.vtxinwit.append(CTxInWitness())
             r += self.wit.serialize()
+        if self.split_domain:
+            r += ser_uint256(self.split_domain)
         r += self.nLockTime.to_bytes(4, "little")
         return r
 
diff --git a/test/functional/test_framework/script.py b/test/functional/test_framework/script.py
index fb16892..d5c6efa 100644
--- a/test/functional/test_framework/script.py
+++ b/test/functional/test_framework/script.py
@@ -641,6 +641,7 @@ def LegacySignatureMsg(script, txTo, inIdx, hashtype):
     if inIdx >= len(txTo.vin):
         return (None, "inIdx %d out of range (%d)" % (inIdx, len(txTo.vin)))
     txtmp = CTransaction(txTo)
+    txtmp.split_domain = 0  # The upstream legacy preimage excludes the envelope.
 
     for txin in txtmp.vin:
         txin.scriptSig = b''
@@ -678,7 +679,13 @@ def LegacySignatureMsg(script, txTo, inIdx, hashtype):
 
     return (s, None)
 
-def LegacySignatureHash(*args, **kwargs):
+def LabSplitSignatureHash(tx, version, base_hash):
+    if not tx.split_domain:
+        return base_hash
+    return TaggedHash("BitcoinInnovationLab/HistorySplit/Sig/v1", tx.split_domain.to_bytes(32, "little") + bytes([version]) + base_hash)
+
+
+def LegacySignatureHash(script, txTo, inIdx, hashtype):
     """Consensus-correct SignatureHash
 
     Returns (hash, err) to precisely match the consensus-critical behavior of
@@ -686,11 +693,8 @@ def LegacySignatureHash(*args, **kwargs):
     """
 
     HASH_ONE = b'\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
-    msg, err = LegacySignatureMsg(*args, **kwargs)
-    if msg is None:
-        return (HASH_ONE, err)
-    else:
-        return (hash256(msg), err)
+    msg, err = LegacySignatureMsg(script, txTo, inIdx, hashtype)
+    return (LabSplitSignatureHash(txTo, 0, HASH_ONE if msg is None else hash256(msg)), err)
 
 def sign_input_legacy(tx, input_index, input_scriptpubkey, privkey, sighash_type=SIGHASH_ALL):
     """Add legacy ECDSA signature for a given transaction input. Note that the signature
@@ -754,8 +758,8 @@ def SegwitV0SignatureMsg(script, txTo, inIdx, hashtype, amount):
     ss += hashtype.to_bytes(4, "little")
     return ss
 
-def SegwitV0SignatureHash(*args, **kwargs):
-    return hash256(SegwitV0SignatureMsg(*args, **kwargs))
+def SegwitV0SignatureHash(script, txTo, inIdx, hashtype, amount):
+    return LabSplitSignatureHash(txTo, 1, hash256(SegwitV0SignatureMsg(script, txTo, inIdx, hashtype, amount)))
 
 class TestFrameworkScript(unittest.TestCase):
     def test_bn2vch(self):
@@ -857,8 +861,9 @@ def TaprootSignatureMsg(txTo, spent_utxos, hash_type, input_index=0, *, scriptpa
     assert_equal(len(ss), 175 - (in_type == SIGHASH_ANYONECANPAY) * 49 - (out_type != SIGHASH_ALL and out_type != SIGHASH_SINGLE) * 32 + (annex is not None) * 32 + scriptpath * 37)
     return ss
 
-def TaprootSignatureHash(*args, **kwargs):
-    return TaggedHash("TapSighash", TaprootSignatureMsg(*args, **kwargs))
+def TaprootSignatureHash(txTo, spent_utxos, hash_type, input_index=0, **kwargs):
+    base = TaggedHash("TapSighash", TaprootSignatureMsg(txTo, spent_utxos, hash_type, input_index, **kwargs))
+    return LabSplitSignatureHash(txTo, 3 if kwargs.get("scriptpath", False) else 2, base)
 
 def taproot_tree_helper(scripts):
     if len(scripts) == 0:
```


## Atlas 11. Native fork-aware PSBT patch

The third patch extends the native parser/wallet to carry the private context through reconstruction, combination and signing. It adds native tests for incompatible context, UTXO evidence and final fields.

**Source:** [patches/0003-fork-aware-psbt.patch](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/patches/0003-fork-aware-psbt.patch). SHA-256: `1afe70623987e15204d0290687a7e0f83a0e591a1e8705e9e55031ad4201c870`. 1096 source lines.

```diff
diff --git a/src/interfaces/chain.h b/src/interfaces/chain.h
index 1ee433a02a6736bbac4468c67d73e4eeb5c85ec7..876a72720ba8f2a32650b4b56f8b0c4f15c3caed 100644
--- a/src/interfaces/chain.h
+++ b/src/interfaces/chain.h
@@ -34,6 +34,7 @@ enum class MemPoolRemovalReason;
 enum class RBFTransactionState;
 struct bilingual_str;
 struct CBlockLocator;
+struct LabSplitPSBTContext;
 namespace kernel {
 struct ChainstateRole;
 } // namespace kernel
@@ -389,6 +390,10 @@ public:
     //! restart.
     virtual bool hasAssumedValidChain() = 0;
 
+    //! Atomic private-regtest signing context snapshot. Not provided over IPC.
+    //! Returns false when this chain has no configured private split.
+    virtual bool getLabSplitPSBTContext(LabSplitPSBTContext& context, bool& active, bool& ancestry_valid) { return false; }
+
     //! Get internal node context. Useful for testing, but not
     //! accessible across processes.
     virtual node::NodeContext* context() { return nullptr; }
diff --git a/src/node/interfaces.cpp b/src/node/interfaces.cpp
index 14c74cc784557444d876e35015586a85aa48c2a1..fce7c9550155c9d7f13fe50389d5044b7de894ab 100644
--- a/src/node/interfaces.cpp
+++ b/src/node/interfaces.cpp
@@ -12,6 +12,7 @@
 #include <common/args.h>
 #include <common/settings.h>
 #include <consensus/amount.h>
+#include <consensus/labsplit.h>
 #include <consensus/merkle.h>
 #include <consensus/validation.h>
 #include <external_signer.h>
@@ -46,6 +47,7 @@
 #include <node/types.h>
 #include <node/warnings.h>
 #include <policy/feerate.h>
+#include <psbt.h>
 #include <policy/fees/estimator_man.h>
 #include <policy/policy.h>
 #include <policy/rbf.h>
@@ -561,6 +563,17 @@ class ChainImpl : public Chain
 {
 public:
     explicit ChainImpl(NodeContext& node) : m_node(node) {}
+    bool getLabSplitPSBTContext(LabSplitPSBTContext& context, bool& active, bool& ancestry_valid) override
+    {
+        LOCK(::cs_main);
+        const auto& params = chainman().GetConsensus();
+        if (!params.lab_split) return false;
+        const CBlockIndex* tip = chainman().ActiveChain().Tip();
+        active = LabSplitActive(params, tip ? tip->nHeight + 1 : 0);
+        ancestry_valid = LabSplitAncestorValid(params, tip);
+        context = LabSplitPSBTContext{1, static_cast<uint32_t>(params.lab_split->height), params.lab_split->anchor, params.lab_split->chain_id};
+        return true;
+    }
     std::optional<int> getHeight() override
     {
         const int height{WITH_LOCK(::cs_main, return chainman().ActiveChain().Height())};
diff --git a/src/psbt.cpp b/src/psbt.cpp
index c590c5f37c64087cec32474ea284b378a4184161..40060b0328f89a1c228e921f49088a31efa6ac54 100644
--- a/src/psbt.cpp
+++ b/src/psbt.cpp
@@ -18,10 +18,12 @@
 
 using common::PSBTError;
 
-PartiallySignedTransaction::PartiallySignedTransaction(const CMutableTransaction& tx, uint32_t version) : m_version(version)
+PartiallySignedTransaction::PartiallySignedTransaction(const CMutableTransaction& tx, uint32_t version, std::optional<LabSplitPSBTContext> lab_split) : m_version(version), m_lab_split(std::move(lab_split))
 {
     assert(m_version == 0 || m_version == 2);
-    if (!tx.split_domain.IsNull()) throw std::ios_base::failure("Lab split domain PSBT conversion is unsupported; use the raw transaction workflow");
+    if ((m_lab_split && !m_lab_split->IsValid()) || tx.split_domain != (m_lab_split ? m_lab_split->chain_id : uint256{})) {
+        throw std::ios_base::failure("Lab split transaction requires matching PSBT context");
+    }
 
     tx_version = tx.version;
     fallback_locktime = tx.nLockTime;
@@ -37,6 +39,18 @@ PartiallySignedTransaction::PartiallySignedTransaction(const CMutableTransaction
 
 bool PartiallySignedTransaction::Merge(const PartiallySignedTransaction& psbt)
 {
+    // Context must agree before merging even when different manifests reuse C.
+    if (m_lab_split != psbt.m_lab_split || !CheckLabSplitConsistency() || !psbt.CheckLabSplitConsistency()) return false;
+    if (m_lab_split) {
+        if (inputs.size() != psbt.inputs.size()) return false;
+        for (size_t i = 0; i < inputs.size(); ++i) {
+            const auto& a = inputs[i];
+            const auto& b = psbt.inputs[i];
+            if (!a.witness_utxo.IsNull() && !b.witness_utxo.IsNull() && a.witness_utxo != b.witness_utxo) return false;
+            if (a.non_witness_utxo && !b.witness_utxo.IsNull() && a.non_witness_utxo->vout[a.prev_out] != b.witness_utxo) return false;
+            if (b.non_witness_utxo && !a.witness_utxo.IsNull() && b.non_witness_utxo->vout[b.prev_out] != a.witness_utxo) return false;
+        }
+    }
     // Prohibited to merge two PSBTs over different transactions
     std::optional<Txid> this_id = GetUniqueID();
     std::optional<Txid> psbt_id = psbt.GetUniqueID();
@@ -120,7 +134,9 @@ std::optional<uint32_t> PartiallySignedTransaction::ComputeTimeLock() const
 
 std::optional<CMutableTransaction> PartiallySignedTransaction::GetUnsignedTx() const
 {
+    if (!CheckLabSplitConsistency()) return std::nullopt;
     CMutableTransaction mtx;
+    if (m_lab_split) mtx.split_domain = m_lab_split->chain_id;
     mtx.version = tx_version;
     std::optional<uint32_t> locktime = ComputeTimeLock();
     if (!locktime) {
@@ -144,6 +160,25 @@ std::optional<CMutableTransaction> PartiallySignedTransaction::GetUnsignedTx() c
     return mtx;
 }
 
+bool PartiallySignedTransaction::CheckLabSplitConsistency() const
+{
+    if (m_lab_split && !m_lab_split->IsValid()) return false;
+    for (const auto& entry : m_proprietary) {
+        if (entry.identifier == LAB_PSBT_IDENTIFIER || entry.key == LAB_PSBT_CONTEXT_KEY) return false;
+    }
+    if (unknown.contains(LAB_PSBT_CONTEXT_KEY)) return false;
+    for (const PSBTInput& input : inputs) {
+        if (!input.non_witness_utxo) continue;
+        const CTransaction& previous = *input.non_witness_utxo;
+        if (!previous.split_domain.IsNull() && (!m_lab_split || previous.split_domain != m_lab_split->chain_id)) return false;
+        if (m_lab_split) {
+            if (previous.GetHash() != input.prev_txid || input.prev_out >= previous.vout.size()) return false;
+            if (!input.witness_utxo.IsNull() && input.witness_utxo != previous.vout[input.prev_out]) return false;
+        }
+    }
+    return true;
+}
+
 std::optional<Txid> PartiallySignedTransaction::GetUniqueID() const
 {
     // Get the unsigned transaction
@@ -813,6 +848,11 @@ bool FinalizePSBT(PartiallySignedTransaction& psbtx)
         complete &= sign_result.has_value();
     }
 
+    // A supplied final field is not evidence of a valid fork signature.
+    if (psbtx.m_lab_split) {
+        for (unsigned int i = 0; i < psbtx.inputs.size(); ++i) complete &= PSBTInputSignedAndVerified(psbtx, i, &txdata);
+    }
+
     return complete;
 }
 
diff --git a/src/psbt.h b/src/psbt.h
index c1e48eea566bf40b748b1109eef6dc0635aafd96..d8d7883da2f34a93d2081f8c7302cc02f8c6dde5 100644
--- a/src/psbt.h
+++ b/src/psbt.h
@@ -31,6 +31,21 @@ using common::PSBTError;
 
 // Magic bytes
 inline constexpr uint8_t PSBT_MAGIC_BYTES[5] = {'p', 's', 'b', 't', 0xff};
+// Private regtest signing container; deliberately rejected by ordinary PSBT tools.
+inline constexpr uint8_t LAB_PSBT_MAGIC_BYTES[5] = {'l', 'p', 's', 'b', 0xff};
+inline const std::vector<unsigned char> LAB_PSBT_IDENTIFIER{'B','i','t','c','o','i','n','I','n','n','o','v','a','t','i','o','n','L','a','b'};
+inline const std::vector<unsigned char> LAB_PSBT_CONTEXT_KEY{0xfc, 20, 'B','i','t','c','o','i','n','I','n','n','o','v','a','t','i','o','n','L','a','b', 1};
+
+struct LabSplitPSBTContext {
+    uint8_t version{1};
+    uint32_t activation_height{0};
+    uint256 anchor;
+    uint256 chain_id;
+
+    bool IsValid() const { return version == 1 && activation_height >= 1 && activation_height <= 2147483646U && !anchor.IsNull() && !chain_id.IsNull(); }
+    bool operator==(const LabSplitPSBTContext&) const = default;
+    SERIALIZE_METHODS(LabSplitPSBTContext, obj) { READWRITE(obj.version, obj.activation_height, obj.anchor, obj.chain_id); }
+};
 
 // Global types
 inline constexpr uint8_t PSBT_GLOBAL_UNSIGNED_TX = 0x00;
@@ -1250,6 +1265,9 @@ public:
     std::map<std::vector<unsigned char>, std::vector<unsigned char>> unknown;
     std::set<PSBTProprietary> m_proprietary;
 
+    // Required for private lpsb containers; never an optional advisory field.
+    std::optional<LabSplitPSBTContext> m_lab_split;
+
     uint32_t tx_version;
     std::optional<uint32_t> fallback_locktime;
 
@@ -1266,13 +1284,16 @@ public:
     std::optional<uint32_t> ComputeTimeLock() const;
     std::optional<CMutableTransaction> GetUnsignedTx() const;
     std::optional<Txid> GetUniqueID() const;
-    explicit PartiallySignedTransaction(const CMutableTransaction& tx, uint32_t version = 2);
+    bool CheckLabSplitConsistency() const;
+    explicit PartiallySignedTransaction(const CMutableTransaction& tx, uint32_t version = 2, std::optional<LabSplitPSBTContext> lab_split = std::nullopt);
 
     template <typename Stream>
     inline void Serialize(Stream& s) const {
 
-        // magic bytes
-        s << PSBT_MAGIC_BYTES;
+        if (!CheckLabSplitConsistency()) throw std::ios_base::failure("Invalid lab split PSBT context or UTXO data");
+        // magic bytes: a private container cannot be emitted as standard PSBT.
+        if (m_lab_split) s << LAB_PSBT_MAGIC_BYTES;
+        else s << PSBT_MAGIC_BYTES;
 
         if (GetVersion() < 2) {
             // unsigned tx flag
@@ -1320,6 +1341,11 @@ public:
             SerializeToVector(s, *m_version);
         }
 
+        if (m_lab_split) {
+            s << LAB_PSBT_CONTEXT_KEY;
+            SerializeToVector(s, *m_lab_split);
+        }
+
         // Write proprietary things
         for (const auto& entry : m_proprietary) {
             s << entry.key;
@@ -1351,7 +1377,8 @@ public:
         // Read the magic bytes
         uint8_t magic[5];
         s >> magic;
-        if (!std::equal(magic, magic + 5, PSBT_MAGIC_BYTES)) {
+        const bool private_format = std::equal(magic, magic + 5, LAB_PSBT_MAGIC_BYTES);
+        if (!private_format && !std::equal(magic, magic + 5, PSBT_MAGIC_BYTES)) {
             throw std::ios_base::failure("Invalid PSBT magic bytes");
         }
 
@@ -1401,12 +1428,19 @@ public:
                     std::vector<unsigned char> raw_unsigned;
                     s >> raw_unsigned;
                     bool decoded = false;
-                    try {
+                    if (private_format) {
                         SpanReader domain_reader{raw_unsigned};
                         domain_reader >> TX_NO_WITNESS(*tx);
-                        decoded = domain_reader.empty();
-                    } catch (const std::ios_base::failure&) {}
-                    if (decoded && !tx->split_domain.IsNull()) throw std::ios_base::failure("Lab split domain PSBT conversion is unsupported");
+                        if (!domain_reader.empty() || tx->split_domain.IsNull()) throw std::ios_base::failure("Private PSBT requires an exact domain unsigned transaction");
+                        decoded = true;
+                    } else {
+                        try {
+                            SpanReader domain_reader{raw_unsigned};
+                            domain_reader >> TX_NO_WITNESS(*tx);
+                            decoded = domain_reader.empty();
+                        } catch (const std::ios_base::failure&) {}
+                        if (decoded && !tx->split_domain.IsNull()) throw std::ios_base::failure("Standard PSBT cannot carry a lab split domain");
+                    }
                     if (!decoded) {
                         SpanReader legacy_reader{raw_unsigned};
                         legacy_reader >> TX_LEGACY_NO_WITNESS(*tx);
@@ -1507,7 +1541,17 @@ public:
                     this_prop.key = key;
 
                     s >> this_prop.value;
-                    m_proprietary.insert(this_prop);
+                    if (this_prop.identifier == LAB_PSBT_IDENTIFIER) {
+                        if (!private_format) throw std::ios_base::failure("Standard PSBT cannot carry lab split context");
+                        if (key != LAB_PSBT_CONTEXT_KEY || this_prop.subtype != 1 || !skey.empty() || m_lab_split) throw std::ios_base::failure("Invalid lab split PSBT context key");
+                        if (this_prop.value.size() != 69) throw std::ios_base::failure("Invalid lab split PSBT context length");
+                        SpanReader value_reader{this_prop.value};
+                        m_lab_split.emplace();
+                        value_reader >> *m_lab_split;
+                        if (!value_reader.empty() || !m_lab_split->IsValid()) throw std::ios_base::failure("Invalid lab split PSBT context");
+                    } else {
+                        m_proprietary.insert(this_prop);
+                    }
                     break;
                 }
                 // Unknown stuff
@@ -1524,6 +1568,9 @@ public:
             throw std::ios_base::failure("Separator is missing at the end of the global map");
         }
 
+        if (private_format != m_lab_split.has_value()) throw std::ios_base::failure("Private PSBT requires lab split context");
+        if (tx && tx->split_domain != (m_lab_split ? m_lab_split->chain_id : uint256{})) throw std::ios_base::failure("PSBT unsigned transaction domain differs from context");
+
         const uint32_t psbt_ver = GetVersion();
 
         // Check PSBT version constraints
@@ -1624,6 +1671,7 @@ public:
         if (outputs.size() != output_count) {
             throw std::ios_base::failure("Outputs provided does not match the number of outputs in transaction.");
         }
+        if (!CheckLabSplitConsistency()) throw std::ios_base::failure("Invalid lab split PSBT context or UTXO data");
     }
 
     template <typename Stream>
diff --git a/src/rpc/labsplit_psbt.h b/src/rpc/labsplit_psbt.h
new file mode 100644
index 0000000000000000000000000000000000000000..9c04f0aa3527b614c4a5cc493ef056f4b7180101
--- /dev/null
+++ b/src/rpc/labsplit_psbt.h
@@ -0,0 +1,49 @@
+// Copyright (c) 2026 The Bitcoin Innovation Lab contributors
+// Distributed under the MIT software license, see the accompanying COPYING.
+#ifndef BITCOIN_RPC_LABSPLIT_PSBT_H
+#define BITCOIN_RPC_LABSPLIT_PSBT_H
+
+#include <consensus/labsplit.h>
+#include <interfaces/chain.h>
+#include <node/context.h>
+#include <psbt.h>
+#include <rpc/protocol.h>
+#include <rpc/server_util.h>
+#include <rpc/util.h>
+#include <validation.h>
+
+/** Local wallet policy at the observed next-block height, not a consensus rule. */
+inline std::optional<LabSplitPSBTContext> ActiveLabSplitPSBTContext(const node::NodeContext& node)
+{
+    ChainstateManager& chainman = EnsureChainman(node);
+    LOCK(cs_main);
+    const auto& params = chainman.GetConsensus();
+    const CBlockIndex* tip = chainman.ActiveChain().Tip();
+    const int next_height = tip ? tip->nHeight + 1 : 0;
+    if (!LabSplitActive(params, next_height)) return std::nullopt;
+    if (!LabSplitAncestorValid(params, tip)) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split PSBT ancestry is not established");
+    return LabSplitPSBTContext{1, static_cast<uint32_t>(params.lab_split->height), params.lab_split->anchor, params.lab_split->chain_id};
+}
+
+inline std::optional<LabSplitPSBTContext> ActiveLabSplitPSBTContext(interfaces::Chain& chain)
+{
+    LabSplitPSBTContext context;
+    bool active{false}, ancestry_valid{false};
+    if (!chain.getLabSplitPSBTContext(context, active, ancestry_valid) || !active) return std::nullopt;
+    if (!ancestry_valid) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split PSBT ancestry is not established");
+    return context;
+}
+
+inline void CheckActiveLabSplitPSBT(const PartiallySignedTransaction& psbt, const node::NodeContext& node)
+{
+    if (!psbt.CheckLabSplitConsistency()) throw JSONRPCError(RPC_INVALID_PARAMETER, "Invalid lab split PSBT context or UTXO data");
+    if (psbt.m_lab_split != ActiveLabSplitPSBTContext(node)) throw JSONRPCError(RPC_INVALID_PARAMETER, "PSBT context differs from the active lab split signing context");
+}
+
+inline void CheckActiveLabSplitPSBT(const PartiallySignedTransaction& psbt, interfaces::Chain& chain)
+{
+    if (!psbt.CheckLabSplitConsistency()) throw JSONRPCError(RPC_INVALID_PARAMETER, "Invalid lab split PSBT context or UTXO data");
+    if (psbt.m_lab_split != ActiveLabSplitPSBTContext(chain)) throw JSONRPCError(RPC_INVALID_PARAMETER, "PSBT context differs from the active lab split signing context");
+}
+
+#endif // BITCOIN_RPC_LABSPLIT_PSBT_H
diff --git a/src/rpc/rawtransaction.cpp b/src/rpc/rawtransaction.cpp
index 97b10cc7041ec9bd2695841e3153b9cd282f23ad..057720c37d69508b2cc8c330a87ba82abee70cb2 100644
--- a/src/rpc/rawtransaction.cpp
+++ b/src/rpc/rawtransaction.cpp
@@ -31,6 +31,7 @@
 #include <pubkey.h>
 #include <random.h>
 #include <rpc/protocol.h>
+#include <rpc/labsplit_psbt.h>
 #include <rpc/rawtransaction_util.h>
 #include <rpc/request.h>
 #include <rpc/server.h>
@@ -162,6 +163,7 @@ PartiallySignedTransaction ProcessPSBT(const std::string& psbt_string, const std
 
     if (g_txindex) g_txindex->BlockUntilSyncedToCurrentChain();
     const NodeContext& node = EnsureAnyNodeContext(context);
+    CheckActiveLabSplitPSBT(psbtx, node);
 
     // If we can't find the corresponding full transaction for all of our inputs,
     // this will be used to find just the utxos for the segwit inputs for which
@@ -1102,6 +1104,15 @@ static RPCMethod decodepsbt()
                         {RPCResult::Type::BOOL, "outputs_modifiable", /* optional */ true, "Whether outputs can be modified"},
                         {RPCResult::Type::BOOL, "has_sighash_single", /* optional */ true, "Whether this PSBT has SIGHASH_SINGLE inputs"},
                         {RPCResult::Type::NUM, "psbt_version", /* optional */ true, "The PSBT version number. Not to be confused with the unsigned transaction version"},
+                        {RPCResult::Type::OBJ, "lab_split", /*optional=*/true, "Private lpsb signing context; inspection does not establish active-chain validity",
+                        {
+                            {RPCResult::Type::NUM, "version", "Private context format version"},
+                            {RPCResult::Type::NUM, "activation_height", "Configured activation height"},
+                            {RPCResult::Type::STR_HEX, "anchor_hash", "Required parent checkpoint"},
+                            {RPCResult::Type::STR_HEX, "chain_id", "Transaction signing domain"},
+                        }},
+                        {RPCResult::Type::STR_HEX, "unsigned_txid", /*optional=*/true, "Private container reconstructed unsigned transaction ID"},
+                        {RPCResult::Type::STR_HEX, "psbt_unique_id", /*optional=*/true, "Private container unique ID under its PSBT version"},
                         {RPCResult::Type::ARR, "proprietary", "The global proprietary map",
                         {
                             {RPCResult::Type::OBJ, "", "",
@@ -1134,6 +1145,16 @@ static RPCMethod decodepsbt()
     PartiallySignedTransaction psbtx = *psbt_res;
 
     UniValue result(UniValue::VOBJ);
+    if (psbtx.m_lab_split) {
+        UniValue split(UniValue::VOBJ);
+        split.pushKV("version", psbtx.m_lab_split->version);
+        split.pushKV("activation_height", static_cast<uint64_t>(psbtx.m_lab_split->activation_height));
+        split.pushKV("anchor_hash", psbtx.m_lab_split->anchor.GetHex());
+        split.pushKV("chain_id", psbtx.m_lab_split->chain_id.GetHex());
+        result.pushKV("lab_split", std::move(split));
+        result.pushKV("unsigned_txid", CHECK_NONFATAL(psbtx.GetUnsignedTx())->GetHash().GetHex());
+        result.pushKV("psbt_unique_id", CHECK_NONFATAL(psbtx.GetUniqueID())->GetHex());
+    }
 
     if (psbtx.GetVersion() < 2) {
         // Add the decoded tx
@@ -1699,6 +1720,7 @@ static RPCMethod finalizepsbt()
     }
     PartiallySignedTransaction psbtx = *psbt_res;
 
+    CheckActiveLabSplitPSBT(psbtx, EnsureAnyNodeContext(request.context));
     bool extract = request.params[1].isNull() || (!request.params[1].isNull() && request.params[1].get_bool());
 
     CMutableTransaction mtx;
@@ -1760,7 +1782,9 @@ static RPCMethod createpsbt()
     if (psbt_version != 2 && psbt_version != 0) {
         throw JSONRPCError(RPC_INVALID_PARAMETER, "The PSBT version can only be 2 or 0");
     }
-    PartiallySignedTransaction psbtx(rawTx, psbt_version);
+    const auto lab_context = ActiveLabSplitPSBTContext(EnsureAnyNodeContext(request.context));
+    if (lab_context) rawTx.split_domain = lab_context->chain_id;
+    PartiallySignedTransaction psbtx(rawTx, psbt_version, lab_context);
 
     // Serialize the PSBT
     DataStream ssTx{};
@@ -1829,7 +1853,8 @@ static RPCMethod converttopsbt()
     if (psbt_version != 2 && psbt_version != 0) {
         throw JSONRPCError(RPC_INVALID_PARAMETER, "The PSBT version can only be 2 or 0");
     }
-    PartiallySignedTransaction psbtx(tx, psbt_version);
+    const auto lab_context = ActiveLabSplitPSBTContext(EnsureAnyNodeContext(request.context));
+    PartiallySignedTransaction psbtx(tx, psbt_version, lab_context);
 
     // Serialize the PSBT
     DataStream ssTx{};
@@ -1927,6 +1952,14 @@ static RPCMethod joinpsbts()
         if (psbtx.GetVersion() != 0) {
             throw JSONRPCError(RPC_INVALID_PARAMETER, "joinpsbts only operates on version 0 PSBTs");
         }
+        if (psbtx.m_lab_split != psbtxs.front().m_lab_split) throw JSONRPCError(RPC_INVALID_PARAMETER, "Cannot join different lab split PSBT contexts");
+        if (psbtx.m_lab_split) {
+            for (const auto& input : psbtx.inputs) {
+                if (!input.partial_sigs.empty() || PSBTInputSigned(input) || !input.m_tap_key_sig.empty() || !input.m_tap_script_sigs.empty() || !input.m_musig2_pubnonces.empty() || !input.m_musig2_partial_sigs.empty()) {
+                    throw JSONRPCError(RPC_INVALID_PARAMETER, "Private PSBT join requires unsigned inputs without MuSig2 nonce state");
+                }
+            }
+        }
         // Choose the highest version number
         if (psbtx.tx_version > best_version) {
             best_version = psbtx.tx_version;
@@ -1942,7 +1975,8 @@ static RPCMethod joinpsbts()
     CMutableTransaction tx;
     tx.version = best_version;
     tx.nLockTime = best_locktime;
-    PartiallySignedTransaction merged_psbt(tx, psbtxs.at(0).GetVersion());
+    if (psbtxs.front().m_lab_split) tx.split_domain = psbtxs.front().m_lab_split->chain_id;
+    PartiallySignedTransaction merged_psbt(tx, psbtxs.at(0).GetVersion(), psbtxs.front().m_lab_split);
 
     // Merge
     for (auto& psbt : psbtxs) {
diff --git a/src/test/labsplit_tests.cpp b/src/test/labsplit_tests.cpp
index 597182b56409a3a81a805461f1549ba9ce3eebf1..bf67902ed5bce77a8486033a8978eba08335f1e3 100644
--- a/src/test/labsplit_tests.cpp
+++ b/src/test/labsplit_tests.cpp
@@ -140,7 +140,7 @@ BOOST_AUTO_TEST_CASE(activation_and_anchor)
     BOOST_CHECK(LabSplitAncestorValid(params, &anchor));
 }
 
-BOOST_AUTO_TEST_CASE(reject_domain_psbt_conversion)
+BOOST_AUTO_TEST_CASE(reject_domain_psbt_without_context)
 {
     auto tx = ExampleTx();
     tx.split_domain = DOMAIN;
@@ -148,6 +148,153 @@ BOOST_AUTO_TEST_CASE(reject_domain_psbt_conversion)
     BOOST_CHECK_THROW(PartiallySignedTransaction(tx, 2), std::ios_base::failure);
 }
 
+BOOST_AUTO_TEST_CASE(private_psbt_versions_roundtrip_and_identity)
+{
+    const LabSplitPSBTContext context{1, 104, uint256::ONE, DOMAIN};
+    auto tx = ExampleTx();
+    tx.split_domain = DOMAIN;
+    for (const uint32_t version : {0, 2}) {
+        PartiallySignedTransaction original(tx, version, context);
+        DataStream stream;
+        stream << original;
+        BOOST_CHECK_EQUAL(std::to_integer<unsigned char>(stream[0]), 'l');
+        BOOST_CHECK_EQUAL(std::to_integer<unsigned char>(stream[4]), 0xff);
+        PartiallySignedTransaction decoded(deserialize, stream);
+        BOOST_CHECK(stream.empty());
+        BOOST_REQUIRE(decoded.m_lab_split == context);
+        BOOST_REQUIRE(decoded.GetUnsignedTx());
+        BOOST_CHECK(CTransaction(*decoded.GetUnsignedTx()).Equals(CTransaction(tx)));
+        BOOST_CHECK(decoded.GetUniqueID() == original.GetUniqueID());
+        PartiallySignedTransaction copied = decoded;
+        BOOST_CHECK(copied.m_lab_split == context);
+        auto changed = copied;
+        changed.m_lab_split->chain_id = uint256::ONE;
+        BOOST_CHECK(changed.GetUniqueID() != original.GetUniqueID());
+    }
+    DataStream context_bytes;
+    context_bytes << context;
+    BOOST_CHECK_EQUAL(context_bytes.size(), 69);
+    BOOST_CHECK_EQUAL(std::to_integer<unsigned char>(context_bytes[1]), 104);
+    BOOST_CHECK_EQUAL(std::to_integer<unsigned char>(context_bytes[5]), 1);
+}
+
+BOOST_AUTO_TEST_CASE(private_psbt_magic_context_and_reserved_namespace)
+{
+    const LabSplitPSBTContext context{1, 104, uint256::ONE, DOMAIN};
+    auto tx = ExampleTx();
+    tx.split_domain = DOMAIN;
+    for (const uint32_t version : {0, 2}) {
+        PartiallySignedTransaction original(tx, version, context);
+        DataStream encoded;
+        encoded << original;
+        std::vector<std::byte> bytes(encoded.begin(), encoded.end());
+        for (size_t i = 0; i < 5; ++i) bytes[i] = std::byte{PSBT_MAGIC_BYTES[i]};
+        SpanReader downgraded{bytes};
+        BOOST_CHECK_THROW(PartiallySignedTransaction(deserialize, downgraded), std::ios_base::failure);
+
+        DataStream context_field;
+        context_field << LAB_PSBT_CONTEXT_KEY;
+        SerializeToVector(context_field, context);
+        bytes.assign(encoded.begin(), encoded.end());
+        const auto location = std::search(bytes.begin(), bytes.end(), context_field.begin(), context_field.end());
+        BOOST_REQUIRE(location != bytes.end());
+        bytes.erase(location, location + context_field.size());
+        SpanReader missing_context{bytes};
+        BOOST_CHECK_THROW(PartiallySignedTransaction(deserialize, missing_context), std::ios_base::failure);
+
+        bytes.assign(encoded.begin(), encoded.end());
+        auto key_location = std::search(bytes.begin(), bytes.end(), context_field.begin(), context_field.begin() + 24);
+        BOOST_REQUIRE(key_location != bytes.end());
+        *(key_location + 23) = std::byte{2}; // Unknown subtype in the reserved namespace.
+        SpanReader unknown_subtype{bytes};
+        BOOST_CHECK_THROW(PartiallySignedTransaction(deserialize, unknown_subtype), std::ios_base::failure);
+
+        bytes.assign(encoded.begin(), encoded.end());
+        auto value_location = std::search(bytes.begin(), bytes.end(), context_field.begin(), context_field.end());
+        *(value_location + 25) = std::byte{2}; // Unsupported context version.
+        SpanReader bad_version{bytes};
+        BOOST_CHECK_THROW(PartiallySignedTransaction(deserialize, bad_version), std::ios_base::failure);
+    }
+    auto bad_context = context;
+    bad_context.activation_height = 2147483647U;
+    BOOST_CHECK_THROW(PartiallySignedTransaction(tx, 0, bad_context), std::ios_base::failure);
+    bad_context = context;
+    bad_context.anchor.SetNull();
+    BOOST_CHECK_THROW(PartiallySignedTransaction(tx, 2, bad_context), std::ios_base::failure);
+}
+
+BOOST_AUTO_TEST_CASE(private_psbt_merge_context_is_atomic)
+{
+    const LabSplitPSBTContext context{1, 104, uint256::ONE, DOMAIN};
+    auto tx = ExampleTx();
+    tx.split_domain = DOMAIN;
+    for (const uint32_t version : {0, 2}) {
+        PartiallySignedTransaction original(tx, version, context);
+        PartiallySignedTransaction other = original;
+        other.unknown.emplace(std::vector<unsigned char>{0x70}, std::vector<unsigned char>{1});
+        other.m_lab_split->activation_height++;
+        BOOST_CHECK(original.GetUniqueID() == other.GetUniqueID());
+        BOOST_CHECK(!original.Merge(other));
+        BOOST_CHECK(original.unknown.empty());
+        BOOST_CHECK(original.m_lab_split == context);
+        other.m_lab_split = context;
+        other.m_lab_split->anchor = DOMAIN;
+        BOOST_CHECK(!original.Merge(other));
+        BOOST_CHECK(original.unknown.empty());
+        other.m_lab_split = context;
+        BOOST_CHECK(original.Merge(other));
+        BOOST_CHECK_EQUAL(original.unknown.size(), 1);
+    }
+}
+
+BOOST_AUTO_TEST_CASE(private_psbt_funding_evidence_consistency)
+{
+    const LabSplitPSBTContext context{1, 104, uint256::ONE, DOMAIN};
+    auto funding = ExampleTx();
+    auto tx = ExampleTx();
+    tx.split_domain = DOMAIN;
+    tx.vin[0].prevout = COutPoint{funding.GetHash(), 0};
+    for (const uint32_t version : {0, 2}) {
+        PartiallySignedTransaction psbt(tx, version, context);
+        psbt.inputs[0].non_witness_utxo = MakeTransactionRef(funding);
+        psbt.inputs[0].witness_utxo = funding.vout[0];
+        BOOST_CHECK(psbt.CheckLabSplitConsistency());
+        psbt.inputs[0].witness_utxo.nValue++;
+        BOOST_CHECK(!psbt.CheckLabSplitConsistency());
+        BOOST_CHECK(!psbt.GetUnsignedTx());
+        psbt.inputs[0].witness_utxo = funding.vout[0];
+        psbt.inputs[0].prev_out++;
+        BOOST_CHECK(!psbt.CheckLabSplitConsistency());
+        psbt.inputs[0].prev_out = 0;
+        auto foreign_funding = funding;
+        foreign_funding.split_domain = uint256::ONE;
+        psbt.inputs[0].prev_txid = foreign_funding.GetHash();
+        psbt.inputs[0].non_witness_utxo = MakeTransactionRef(foreign_funding);
+        BOOST_CHECK(!psbt.CheckLabSplitConsistency());
+        foreign_funding.split_domain = DOMAIN;
+        psbt.inputs[0].prev_txid = foreign_funding.GetHash();
+        psbt.inputs[0].non_witness_utxo = MakeTransactionRef(foreign_funding);
+        BOOST_CHECK(psbt.CheckLabSplitConsistency());
+    }
+}
+
+BOOST_AUTO_TEST_CASE(private_psbt_invalid_final_script_is_not_complete)
+{
+    const LabSplitPSBTContext context{1, 104, uint256::ONE, DOMAIN};
+    auto funding = ExampleTx();
+    funding.vout[0].scriptPubKey = CScript{} << OP_FALSE;
+    auto tx = ExampleTx();
+    tx.split_domain = DOMAIN;
+    tx.vin[0].prevout = COutPoint{funding.GetHash(), 0};
+    for (const uint32_t version : {0, 2}) {
+        PartiallySignedTransaction psbt(tx, version, context);
+        psbt.inputs[0].non_witness_utxo = MakeTransactionRef(funding);
+        psbt.inputs[0].final_script_sig = CScript{} << OP_TRUE;
+        CMutableTransaction result;
+        BOOST_CHECK(!FinalizeAndExtractPSBT(psbt, result));
+    }
+}
+
 BOOST_AUTO_TEST_CASE(legacy_empty_input_psbt_roundtrip)
 {
     for (const uint32_t version : {0, 2}) {
diff --git a/src/wallet/rpc/spend.cpp b/src/wallet/rpc/spend.cpp
index c179e14f704f17a43e65431c5ecabfd715a894ea..8b3af30125e8b43c796d04f0c5cd105dd8492fa2 100644
--- a/src/wallet/rpc/spend.cpp
+++ b/src/wallet/rpc/spend.cpp
@@ -10,6 +10,7 @@
 #include <policy/policy.h>
 #include <policy/truc_policy.h>
 #include <rpc/rawtransaction_util.h>
+#include <rpc/labsplit_psbt.h>
 #include <rpc/util.h>
 #include <script/script.h>
 #include <util/rbf.h>
@@ -95,6 +96,8 @@ std::set<int> InterpretSubtractFeeFromOutputInstructions(const UniValue& sffo_in
 
 static UniValue FinishTransaction(const std::shared_ptr<CWallet> pwallet, const UniValue& options, CMutableTransaction& rawTx)
 {
+    const auto lab_context = ActiveLabSplitPSBTContext(pwallet->chain());
+    if (lab_context || !rawTx.split_domain.IsNull()) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split send/sendall is unsupported; use walletcreatefundedpsbt and walletprocesspsbt");
     bool can_anti_fee_snipe = !options.exists("locktime");
 
     for (const CTxIn& tx_in : rawTx.vin) {
@@ -170,6 +173,7 @@ static void PreventOutdatedOptions(const UniValue& options)
 
 UniValue SendMoney(CWallet& wallet, const CCoinControl &coin_control, std::vector<CRecipient> &recipients, std::optional<std::string> comment, std::optional<std::string> comment_to, bool verbose)
 {
+    if (ActiveLabSplitPSBTContext(wallet.chain())) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split automatic sending is unsupported; use walletcreatefundedpsbt and walletprocesspsbt");
     EnsureWalletIsUnlocked(wallet);
 
     // This function is only used by sendtoaddress and sendmany.
@@ -1036,6 +1040,7 @@ static RPCMethod bumpfee_helper(std::string method_name)
 {
     std::shared_ptr<CWallet> const pwallet = GetWalletForJSONRPCRequest(request);
     if (!pwallet) return UniValue::VNULL;
+    if (ActiveLabSplitPSBTContext(pwallet->chain())) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split fee bumping is unsupported; construct a new fork-aware PSBT explicitly");
 
     if (pwallet->IsWalletFlagSet(WALLET_FLAG_DISABLE_PRIVATE_KEYS) && !pwallet->IsWalletFlagSet(WALLET_FLAG_EXTERNAL_SIGNER) && !want_psbt) {
         throw JSONRPCError(RPC_WALLET_ERROR, "bumpfee is not available with wallets that have private keys disabled. Use psbtbumpfee instead.");
@@ -1265,6 +1270,7 @@ RPCMethod send()
         {
             std::shared_ptr<CWallet> const pwallet = GetWalletForJSONRPCRequest(request);
             if (!pwallet) return UniValue::VNULL;
+    if (ActiveLabSplitPSBTContext(pwallet->chain())) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split send/sendall is unsupported; use walletcreatefundedpsbt and walletprocesspsbt");
 
             UniValue options{request.params[4].isNull() ? UniValue::VOBJ : request.params[4]};
             InterpretFeeEstimationInstructions(/*conf_target=*/request.params[1], /*estimate_mode=*/request.params[2], /*fee_rate=*/request.params[3], options);
@@ -1378,6 +1384,7 @@ RPCMethod sendall()
         {
             std::shared_ptr<CWallet> const pwallet{GetWalletForJSONRPCRequest(request)};
             if (!pwallet) return UniValue::VNULL;
+    if (ActiveLabSplitPSBTContext(pwallet->chain())) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split send/sendall is unsupported; use walletcreatefundedpsbt and walletprocesspsbt");
             // Make sure the results are valid at least up to the most recent block
             // the user could have gotten from another RPC command prior to now
             pwallet->BlockUntilSyncedToCurrentChain();
@@ -1635,6 +1642,7 @@ RPCMethod walletprocesspsbt()
         throw JSONRPCError(RPC_DESERIALIZATION_ERROR, strprintf("TX decode failed %s", util::ErrorString(psbt_res).original));
     }
     PartiallySignedTransaction psbtx = *psbt_res;
+    CheckActiveLabSplitPSBT(psbtx, wallet.chain());
 
     // Get the sighash type
     std::optional<int> nHashType = ParseSighashString(request.params[2]);
@@ -1645,6 +1653,7 @@ RPCMethod walletprocesspsbt()
     bool finalize = request.params[4].isNull() ? true : request.params[4].get_bool();
     bool complete = true;
 
+    if (sign && psbtx.m_lab_split && wallet.IsWalletFlagSet(WALLET_FLAG_EXTERNAL_SIGNER)) throw JSONRPCError(RPC_INVALID_PARAMETER, "Private lab split PSBT external signing is unsupported");
     if (sign) EnsureWalletIsUnlocked(*pwallet);
 
     const auto err{wallet.FillPSBT(psbtx, {.sign = sign, .sighash_type = nHashType, .finalize = finalize, .bip32_derivs = bip32derivs}, complete)};
@@ -1769,6 +1778,11 @@ RPCMethod walletcreatefundedpsbt()
     const UniValue &replaceable_arg = options["replaceable"];
     const bool rbf{replaceable_arg.isNull() ? wallet.m_signal_rbf : replaceable_arg.get_bool()};
     CMutableTransaction rawTx = ConstructTransaction(request.params[0], request.params[1], request.params[2], rbf, coin_control.m_version);
+    const auto lab_context = ActiveLabSplitPSBTContext(wallet.chain());
+    if (lab_context) {
+        rawTx.split_domain = lab_context->chain_id;
+        coin_control.m_split_domain = lab_context->chain_id;
+    }
     UniValue outputs(UniValue::VOBJ);
     outputs = NormalizeOutputs(request.params[1]);
     std::vector<CRecipient> recipients = CreateRecipients(
@@ -1793,7 +1807,7 @@ RPCMethod walletcreatefundedpsbt()
         throw JSONRPCError(RPC_INVALID_PARAMETER, "The PSBT version can only be 2 or 0");
     }
 
-    PartiallySignedTransaction psbtx(CMutableTransaction(*txr.tx), psbt_version);
+    PartiallySignedTransaction psbtx(CMutableTransaction(*txr.tx), psbt_version, lab_context);
 
     // Fill transaction with out data but don't sign
     bool bip32derivs = request.params[4].isNull() ? true : request.params[4].get_bool();
diff --git a/test/functional/feature_labsplit.py b/test/functional/feature_labsplit.py
index 38f488af420c08735385b847a8705de178789fec..392550ed4fa72aaac215f663dcc34a0a1f9b2c41 100644
--- a/test/functional/feature_labsplit.py
+++ b/test/functional/feature_labsplit.py
@@ -198,13 +198,14 @@ class LabSplitTest(BitcoinTestFramework):
             unsigned.split_domain = int(self.domain, 16)
             funded = wallet.fundrawtransaction(unsigned.serialize().hex(), {"add_inputs": False, "fee_rate": 1})
             assert_equal(split.decoderawtransaction(funded["hex"])["split_domain"], self.domain)
-            assert_raises_rpc_error(-1, "PSBT conversion is unsupported", split.converttopsbt, funded["hex"])
+            converted = split.converttopsbt(funded["hex"])
+            assert_equal(split.decodepsbt(converted)["lab_split"]["chain_id"], self.domain)
             signed = wallet.signrawtransactionwithwallet(funded["hex"])
             assert_equal(signed["complete"], True)
             assert_equal(split.testmempoolaccept([signed["hex"]])[0]["allowed"], True)
             signed_txids.append(split.sendrawtransaction(signed["hex"]))
             self.record(f"native_raw_wallet_{mode}")
-        self.record("psbt_domain_conversion_refused")
+        self.record("psbt_domain_conversion_preserves_context")
         last_hash = self.generatetodescriptor(split, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)[0]
         self.results["wallet_spends"] = signed_txids
         self.results["final_block_before_reorg"] = last_hash
@@ -258,7 +259,7 @@ class LabSplitTest(BitcoinTestFramework):
         self.results["success"] = True
         self.results["final_height"] = self.nodes[1].getblockcount()
         self.results["final_tip"] = self.nodes[1].getbestblockhash()
-        self.results["limitations"] = ["Private regtest only; no Bitcoin mainnet history imported", "No external pool/IPC or domain PSBT support", "No universal semantic replay guarantee for inherited signature-free scripts"]
+        self.results["limitations"] = ["Private regtest only; no Bitcoin mainnet history imported", "No external pool/IPC or standard-tool private PSBT interoperability", "No universal semantic replay guarantee for inherited signature-free scripts"]
         self.record("all_assertions_passed")
 
 
diff --git a/test/functional/feature_labsplit_psbt.py b/test/functional/feature_labsplit_psbt.py
new file mode 100644
index 0000000000000000000000000000000000000000..f24dbaafe8488ba6d137760b57d3d40a0d5a2ef7
--- /dev/null
+++ b/test/functional/feature_labsplit_psbt.py
@@ -0,0 +1,355 @@
+#!/usr/bin/env python3
+# Copyright (c) 2026 The Bitcoin Innovation Lab contributors
+# Distributed under the MIT software license, see the accompanying COPYING.
+"""Native private PSBT v0/v2 workflows on owned loopback regtest nodes only."""
+
+import base64
+import copy
+import hashlib
+import json
+import struct
+import subprocess
+from pathlib import Path
+
+from feature_labsplit import HEIGHT, LabSplitTest
+from test_framework.descriptors import descsum_create
+from test_framework.messages import CTransaction, COIN, tx_from_hex
+from test_framework.psbt import (
+    PSBT, PSBT_GLOBAL_UNSIGNED_TX, PSBT_IN_NON_WITNESS_UTXO,
+    PSBT_IN_WITNESS_UTXO, PSBT_IN_FINAL_SCRIPTSIG,
+)
+from test_framework.util import assert_equal, assert_raises_rpc_error
+from test_framework.wallet_util import bytes_to_wif, get_generate_key
+
+
+CONTEXT_KEY = b"\xfc\x14BitcoinInnovationLab\x01"
+PRIVATE_MAGIC = b"lpsb\xff"
+
+
+def unpack_private(value):
+    raw = base64.b64decode(value, validate=True)
+    assert_equal(raw[:5], PRIVATE_MAGIC)
+    return PSBT.from_base64(base64.b64encode(b"psbt\xff" + raw[5:]).decode())
+
+
+def pack_private(value):
+    return base64.b64encode(PRIVATE_MAGIC + value.serialize()[5:]).decode()
+
+
+class LabSplitPSBTTest(LabSplitTest):
+    def set_test_params(self):
+        super().set_test_params()
+        self.results["scope"] = "actual private regtest fork-aware PSBT v0/v2 workflows"
+
+    def vector(self, name, value):
+        raw = base64.b64decode(value, validate=True)
+        binary = self.vector_dir / (name + ".lpsbt")
+        binary.write_bytes(raw)
+        (self.vector_dir / (name + ".base64.txt")).write_text(value + "\n")
+        self.results.setdefault("vectors", []).append({"name": name, "path": str(binary), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
+        import psbt_review
+        import split_manifest
+        review = psbt_review.review_binary(raw, self.results["manifest"], expected_manifest_digest=split_manifest.digest(self.results["manifest"]))
+        native = self.nodes[1].decodepsbt(value)
+        assert_equal(review["transaction"]["unsigned_txid"], native["unsigned_txid"])
+        assert_equal(review["transaction"]["psbt_unique_id"], native["psbt_unique_id"])
+        (self.vector_dir / (name + ".review.json")).write_text(json.dumps(review, indent=2) + "\n")
+
+    def check_context(self, psbt):
+        decoded = self.nodes[1].decodepsbt(psbt)
+        assert_equal(decoded["lab_split"], {"version": 1, "activation_height": HEIGHT, "anchor_hash": self.anchor, "chain_id": self.domain})
+        value = unpack_private(psbt).g.map[CONTEXT_KEY]
+        assert_equal(value, b"\x01" + struct.pack("<I", HEIGHT) + bytes.fromhex(self.anchor)[::-1] + bytes.fromhex(self.domain)[::-1])
+        return decoded
+
+    def run_test(self):
+        base, split, wrong = self.nodes
+        self.vector_dir = Path(self.options.report).with_name(Path(self.options.report).stem + "-vectors")
+        self.vector_dir.mkdir(exist_ok=False)
+        (self.vector_dir / "manifest.json").write_text(json.dumps(self.results["manifest"], indent=2) + "\n")
+        self.results["vector_directory"] = str(self.vector_dir)
+        split.createwallet("psbt_owner")
+        owner = split.get_wallet_rpc("psbt_owner")
+        segwit_address = owner.getnewaddress("", "bech32")
+        taproot_address = owner.getnewaddress("", "bech32m")
+        change_address = owner.getnewaddress()
+
+        # Separate signing wallets each hold one independently generated lab key.
+        key_a, key_b = get_generate_key(), get_generate_key()
+        public_descriptors = [descsum_create(f"wsh(multi(2,{key_a.pubkey},{key_b.pubkey}))"), descsum_create(f"wsh(multi(2,{key_b.pubkey},{key_a.pubkey}))")]
+        private_a = [descsum_create(f"wsh(multi(2,{key_a.privkey},{key_b.pubkey}))"), descsum_create(f"wsh(multi(2,{key_b.pubkey},{key_a.privkey}))")]
+        private_b = [descsum_create(f"wsh(multi(2,{key_a.pubkey},{key_b.privkey}))"), descsum_create(f"wsh(multi(2,{key_b.privkey},{key_a.pubkey}))")]
+        split.createwallet("psbt_watch", disable_private_keys=True, blank=True)
+        split.createwallet("psbt_signer_a", blank=True)
+        split.createwallet("psbt_signer_b", blank=True)
+        watch = split.get_wallet_rpc("psbt_watch")
+        signer_a = split.get_wallet_rpc("psbt_signer_a")
+        signer_b = split.get_wallet_rpc("psbt_signer_b")
+        for wallet, descriptors in [(watch, public_descriptors), (signer_a, private_a), (signer_b, private_b)]:
+            for result in wallet.importdescriptors([{"desc": descriptor, "timestamp": "now"} for descriptor in descriptors]):
+                assert_equal(result["success"], True)
+        multisig_addresses = [split.deriveaddresses(descriptor)[0] for descriptor in public_descriptors]
+
+        coinbase_id = base.getblock(base.getblockhash(1), 2)["tx"][0]["txid"]
+        inherited = {"txid": coinbase_id, "vout": 0}
+        historical_raw = base.getrawtransaction(coinbase_id, False, base.getblockhash(1))
+        historical = split.createpsbt([inherited], {change_address: 49}, psbt_version=0)
+        assert_equal(base64.b64decode(historical)[:5], b"psbt\xff")
+        assert "lab_split" not in split.decodepsbt(historical)
+        assert "lab_split" not in base.decodepsbt(historical)
+        historical2 = split.createpsbt([inherited], {change_address: 49}, psbt_version=2)
+        assert_equal(base.decodepsbt(historical2)["psbt_version"], 2)
+        self.record("historical_standard_psbt_v0_v2_preserved")
+
+        # Establish the exact checkpoint and prospective activation context.
+        anchor_raw = base.getblock(self.anchor, 0)
+        assert_equal(split.submitblock(anchor_raw), None)
+        assert_equal(wrong.submitblock(anchor_raw), None)
+        assert_raises_rpc_error(-8, "context differs", owner.walletprocesspsbt, historical)
+        assert_raises_rpc_error(-8, "context differs", split.finalizepsbt, historical)
+        assert_raises_rpc_error(-8, "ancestry is not established", wrong.createpsbt, [inherited], {change_address: 49})
+        self.record("active_height_and_anchor_signing_policy")
+
+        outputs = [{segwit_address: 10}, {taproot_address: 10}, {multisig_addresses[0]: 10}, {multisig_addresses[1]: 10}, {change_address: 9.99}]
+        if self.naza_payload is not None:
+            outputs.append({"data": self.naza_payload.hex()})
+        inherited_psbt = split.createpsbt([inherited], outputs, psbt_version=0)
+        supplied = unpack_private(inherited_psbt)
+        supplied.i[0].map[PSBT_IN_NON_WITNESS_UTXO] = bytes.fromhex(historical_raw)
+        inherited_psbt = pack_private(supplied)
+        self.check_context(inherited_psbt)
+        assert_raises_rpc_error(-22, "Invalid PSBT magic", base.decodepsbt, inherited_psbt)
+        legacy_descriptor = descsum_create(f"pk({bytes_to_wif((1).to_bytes(32, 'big'))})")
+        processed = split.descriptorprocesspsbt(inherited_psbt, [legacy_descriptor])
+        assert_equal(processed["complete"], True)
+        finalized = split.finalizepsbt(processed["psbt"])
+        assert_equal(finalized["complete"], True)
+        assert_equal(split.decoderawtransaction(finalized["hex"])["split_domain"], self.domain)
+        assert_equal(split.testmempoolaccept([finalized["hex"]])[0]["allowed"], True)
+        fork_txid = split.sendrawtransaction(finalized["hex"])
+        fork_block = self.generatetodescriptor(split, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)[0]
+        self.results["inherited_psbt_spend"] = {"txid": fork_txid, "blockhash": fork_block, "height": HEIGHT}
+        self.vector("inherited-legacy-v0", processed["psbt"])
+        self.record("inherited_legacy_psbt_signed_and_mined")
+        self.record("baseline_rejects_private_container_magic")
+
+        # Exercise default-funded native single-owner signing for both versions.
+        funded_vectors = {}
+        signed_vectors = {}
+        txids = []
+        for version, vout, label in [(0, 0, "segwit-v0"), (2, 1, "taproot-v2")]:
+            funded = owner.walletcreatefundedpsbt(
+                [{"txid": fork_txid, "vout": vout}], {owner.getnewaddress(): 9},
+                options={"add_inputs": False, "fee_rate": 2, "changeAddress": change_address}, psbt_version=version)
+            self.check_context(funded["psbt"])
+            funded_vectors[version] = funded["psbt"]
+            self.vector("funded-" + label, funded["psbt"])
+            if version == 2 and self.options.naza_python:
+                import split_manifest
+                self.intent_advisory_dir = self.vector_dir / "intent-advisory"
+                self.intent_common = ["--encoding", "base64", "--manifest", str(self.vector_dir / "manifest.json"),
+                                      "--expected-manifest-digest", split_manifest.digest(self.results["manifest"]),
+                                      "--height", str(split.getblockcount())]
+                command = [self.options.naza_python, str(Path(self.options.project_root) / "psbt_advisory.py"), "demo",
+                           "--input", str(self.vector_dir / "funded-taproot-v2.base64.txt"), *self.intent_common,
+                           "--expires-height", str(split.getblockcount() + 144), "--output-dir", str(self.intent_advisory_dir)]
+                subprocess.run(command, check=True, capture_output=True, text=True, timeout=120)
+                self.intent_report = json.loads((self.intent_advisory_dir / "report.json").read_text())
+                assert_equal(self.intent_report["success"], True)
+            updated = split.utxoupdatepsbt(funded["psbt"])
+            self.check_context(updated)
+            result = owner.walletprocesspsbt(updated, finalize=False)
+            assert_equal(result["complete"], False)
+            signed_vectors[version] = result["psbt"]
+            self.vector("signed-" + label, result["psbt"])
+            if version == 2 and self.options.naza_python:
+                command = [self.options.naza_python, str(Path(self.options.project_root) / "psbt_advisory.py"), "verify",
+                           "--input", str(self.vector_dir / "signed-taproot-v2.base64.txt"), *self.intent_common,
+                           "--trusted-registry-digest", self.intent_report["trusted_registry_digest"]]
+                for field in ["certificate", "record", "registry", "context"]:
+                    command.extend(["--" + field, str(self.intent_advisory_dir / (field + ".json"))])
+                verified = json.loads(subprocess.run(command, check=True, capture_output=True, text=True, timeout=120).stdout)
+                assert_equal(verified["unsigned_intent_digest"], self.intent_report["unsigned_intent_digest"])
+                assert verified["container_sha256"] != self.intent_report["verification"]["container_sha256"]
+                (self.intent_advisory_dir / "signed-verification.json").write_text(json.dumps(verified, indent=2) + "\n")
+                self.results["intent_advisory"] = {"directory": str(self.intent_advisory_dir), "report": self.intent_report, "signed_verification": verified}
+                self.record("hybrid_advisory_survives_owner_signatures_without_authority")
+            combined = split.combinepsbt([funded["psbt"], result["psbt"]])
+            self.check_context(combined)
+            finalized = split.finalizepsbt(combined)
+            assert_equal(finalized["complete"], True)
+            assert_equal(split.decoderawtransaction(finalized["hex"])["split_domain"], self.domain)
+            assert_equal(split.testmempoolaccept([finalized["hex"]])[0]["allowed"], True)
+            txids.append(split.sendrawtransaction(finalized["hex"]))
+            raw_unsigned = tx_from_hex(finalized["hex"])
+            for txin in raw_unsigned.vin:
+                txin.scriptSig = b""
+            raw_unsigned.wit.vtxinwit = []
+            for target_version in [0, 2]:
+                converted = split.converttopsbt(raw_unsigned.serialize().hex(), psbt_version=target_version)
+                assert_equal(self.check_context(converted)["psbt_version"], target_version)
+            self.record("native_wallet_" + label + "_fund_sign_finalize")
+        self.record("raw_conversion_preserves_domain_v0_v2")
+
+        # Both signers receive the same unsigned statement, then their independently
+        # produced partial signatures are combined and actually accepted by the node.
+        for version, vout in [(0, 2), (2, 3)]:
+            funded = watch.walletcreatefundedpsbt(
+                [{"txid": fork_txid, "vout": vout}], {owner.getnewaddress(): 9},
+                options={"add_inputs": False, "fee_rate": 2, "changeAddress": change_address}, psbt_version=version)
+            a = signer_a.walletprocesspsbt(funded["psbt"], finalize=False)
+            b = signer_b.walletprocesspsbt(funded["psbt"], finalize=False)
+            assert_equal(a["complete"], False)
+            assert_equal(b["complete"], False)
+            assert_equal(split.finalizepsbt(a["psbt"])["complete"], False)
+            assert_equal(split.finalizepsbt(b["psbt"])["complete"], False)
+            combined = split.combinepsbt([a["psbt"], b["psbt"]])
+            self.check_context(combined)
+            finalized = split.finalizepsbt(combined)
+            assert_equal(finalized["complete"], True)
+            assert_equal(split.testmempoolaccept([finalized["hex"]])[0]["allowed"], True)
+            txids.append(split.sendrawtransaction(finalized["hex"]))
+            self.vector(f"multisig-v{version}-combined", combined)
+            self.record(f"two_wallet_multisig_v{version}_combine_finalize")
+
+        self.log.info("Exercise private-container context, metadata and final-script refusals")
+        for version, funded in funded_vectors.items():
+            original = unpack_private(funded)
+            for offset in [1, 5, 37]:
+                altered = copy.deepcopy(original)
+                context = bytearray(altered.g.map[CONTEXT_KEY])
+                context[offset] ^= 1
+                altered.g.map[CONTEXT_KEY] = bytes(context)
+                if version == 2 and offset == 37:
+                    for item in altered.i:
+                        item.map.pop(PSBT_IN_NON_WITNESS_UTXO, None)
+                # v0 embeds C as well; let the parser reject contradictory domains.
+                error = -22 if version == 0 and offset == 37 else -8
+                message = "domain differs" if error == -22 else "context differs"
+                value = pack_private(altered)
+                assert_raises_rpc_error(error, message, owner.walletprocesspsbt, value)
+                assert_raises_rpc_error(error, message, split.finalizepsbt, value)
+            altered = copy.deepcopy(original)
+            del altered.g.map[CONTEXT_KEY]
+            assert_raises_rpc_error(-22, "requires lab split context", split.decodepsbt, pack_private(altered))
+            stripped_magic = base64.b64encode(b"psbt\xff" + base64.b64decode(funded)[5:]).decode()
+            assert_raises_rpc_error(-22, "Standard PSBT cannot carry", split.decodepsbt, stripped_magic)
+            changed_anchor = copy.deepcopy(original)
+            context = bytearray(changed_anchor.g.map[CONTEXT_KEY])
+            context[5] ^= 1
+            changed_anchor.g.map[CONTEXT_KEY] = bytes(context)
+            assert_raises_rpc_error(-8, "not compatible", split.combinepsbt, [funded, pack_private(changed_anchor)])
+            mismatch = copy.deepcopy(original)
+            prior_raw = split.getrawtransaction(fork_txid, False, fork_block)
+            mismatch.i[0].map[PSBT_IN_NON_WITNESS_UTXO] = bytes.fromhex(prior_raw)
+            witness = bytearray(tx_from_hex(prior_raw).vout[0 if version == 0 else 1].serialize())
+            witness[0] ^= 1
+            mismatch.i[0].map[PSBT_IN_WITNESS_UTXO] = bytes(witness)
+            assert_raises_rpc_error(-22, "UTXO data", split.decodepsbt, pack_private(mismatch))
+        self.record("wrong_height_anchor_chain_and_mixed_context_rejected")
+        self.record("context_removal_and_magic_downgrade_rejected")
+        self.record("contradictory_utxo_metadata_rejected")
+
+        # Joining is available only for unsigned v0 containers with identical context.
+        first = split.createpsbt([{"txid": fork_txid, "vout": 0}], {owner.getnewaddress(): 1}, psbt_version=0)
+        second = split.createpsbt([{"txid": fork_txid, "vout": 1}], {owner.getnewaddress(): 1}, psbt_version=0)
+        joined = split.joinpsbts([first, second])
+        assert_equal(len(self.check_context(joined)["inputs"]), 2)
+        assert_raises_rpc_error(-8, "unsigned inputs", split.joinpsbts, [signed_vectors[0], second])
+        altered = unpack_private(second)
+        context = bytearray(altered.g.map[CONTEXT_KEY])
+        context[5] ^= 1
+        altered.g.map[CONTEXT_KEY] = bytes(context)
+        assert_raises_rpc_error(-8, "different lab split", split.joinpsbts, [first, pack_private(altered)])
+        self.vector("joined-unsigned-v0", joined)
+        self.record("unsigned_join_retains_context_and_refuses_signed_or_mixed")
+
+        fake_final = unpack_private(funded_vectors[0])
+        fake_final.i[0].map[PSBT_IN_FINAL_SCRIPTSIG] = b"\x51"
+        assert_equal(split.finalizepsbt(pack_private(fake_final))["complete"], False)
+        self.record("invalid_final_script_cannot_extract_complete_transaction")
+        assert_raises_rpc_error(-8, "automatic sending is unsupported", owner.sendtoaddress, change_address, 1)
+        assert_raises_rpc_error(-8, "fee bumping is unsupported", owner.psbtbumpfee, txids[0])
+        self.record("unsupported_automatic_wallet_paths_fail_explicitly")
+
+        if self.options.naza_python:
+            # Review a transaction, then anchor its certificate in a separate spend.
+            # The certificate does not commit to a transaction containing its own hash.
+            intent_certificate_hash = hashlib.sha256((self.intent_advisory_dir / "certificate.json").read_bytes()).digest()
+            intent_payload = b"NZAR" + intent_certificate_hash
+            funded = owner.walletcreatefundedpsbt(
+                [{"txid": fork_txid, "vout": 4}], [{owner.getnewaddress(): 9}, {"data": intent_payload.hex()}],
+                options={"add_inputs": False, "fee_rate": 2, "changeAddress": change_address}, psbt_version=2)
+            signed = owner.walletprocesspsbt(funded["psbt"])
+            assert_equal(signed["complete"], True)
+            extracted = split.finalizepsbt(signed["psbt"])
+            assert_equal(extracted["complete"], True)
+            assert_equal(split.testmempoolaccept([extracted["hex"]])[0]["allowed"], True)
+            self.intent_anchor_txid = split.sendrawtransaction(extracted["hex"])
+            txids.append(self.intent_anchor_txid)
+            self.vector("intent-advisory-anchor-v2", signed["psbt"])
+            self.results["intent_advisory"]["certificate_sha256"] = intent_certificate_hash.hex()
+            self.results["intent_advisory"]["anchor_txid"] = self.intent_anchor_txid
+            self.record("separate_psbt_commits_unsigned_intent_advisory_certificate")
+
+        last_block = self.generatetodescriptor(split, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)[0]
+        for txid in txids:
+            assert_equal(split.getrawtransaction(txid, True, last_block)["confirmations"], 1)
+        self.results["psbt_transactions"] = txids
+        self.record("all_psbt_wallet_transactions_mined")
+
+        # Returning below activation makes the same private signing context ineligible.
+        split.invalidateblock(fork_block)
+        split.invalidateblock(self.anchor)
+        assert_equal(split.getblockcount(), HEIGHT - 2)
+        assert_raises_rpc_error(-8, "context differs", owner.walletprocesspsbt, funded_vectors[0])
+        assert_raises_rpc_error(-8, "context differs", split.finalizepsbt, signed_vectors[2])
+        split.reconsiderblock(self.anchor)
+        split.reconsiderblock(fork_block)
+        assert_equal(split.getbestblockhash(), last_block)
+        self.record("reorg_across_activation_rechecks_signing_context")
+        self.restart_node(1, extra_args=self.split_args + ["-reindex-chainstate"])
+        self.wait_until(lambda: self.nodes[1].getbestblockhash() == last_block)
+        for txid in txids:
+            assert_equal(self.nodes[1].getrawtransaction(txid, True, last_block)["confirmations"], 1)
+        self.record("psbt_spends_survive_reindex_and_restart")
+        self.record("independent_parser_matches_native_transaction_identities")
+
+        if self.naza_payload is not None:
+            proof = self.nodes[1].gettxoutproof([fork_txid], fork_block)
+            assert_equal(self.nodes[1].verifytxoutproof(proof), [fork_txid])
+            observed = self.nodes[1].getrawtransaction(fork_txid, True, fork_block)
+            expected_script = "6a24" + self.naza_payload.hex()
+            assert_equal(sum(out["value"] == 0 and out["scriptPubKey"]["hex"] == expected_script for out in observed["vout"]), 1)
+            receipt = {"schema": "bitcoin-innovation-lab/naza-private-psbt-anchor/v1", "chain_id": self.domain,
+                       "certificate_sha256": self.results["naza"]["certificate_sha256"], "txid": fork_txid,
+                       "blockhash": fork_block, "height": HEIGHT, "script_pubkey": expected_script,
+                       "txoutproof": proof, "active_chain_verified_after_reindex": True, "physical_claim_verified": False}
+            receipt_path = self.vector_dir / "naza-anchor-receipt.json"
+            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
+            self.results["naza"]["anchor_receipt"] = str(receipt_path)
+            self.record("hybrid_advisory_anchor_via_native_psbt")
+            proof = self.nodes[1].gettxoutproof([self.intent_anchor_txid], last_block)
+            assert_equal(self.nodes[1].verifytxoutproof(proof), [self.intent_anchor_txid])
+            observed = self.nodes[1].getrawtransaction(self.intent_anchor_txid, True, last_block)
+            expected_script = "6a24" + intent_payload.hex()
+            assert_equal(sum(out["value"] == 0 and out["scriptPubKey"]["hex"] == expected_script for out in observed["vout"]), 1)
+            receipt = {"schema": "bitcoin-innovation-lab/naza-private-psbt-intent-anchor/v1", "chain_id": self.domain,
+                       "certificate_sha256": intent_certificate_hash.hex(), "unsigned_intent_digest": self.intent_report["unsigned_intent_digest"],
+                       "reviewed_transaction": txids[1], "anchor_transaction": self.intent_anchor_txid,
+                       "blockhash": last_block, "height": HEIGHT + 1, "script_pubkey": expected_script,
+                       "txoutproof": proof, "active_chain_verified_after_reindex": True, "spending_authority": False, "physical_claim_verified": False}
+            receipt_path = self.intent_advisory_dir / "anchor-receipt.json"
+            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
+            self.results["intent_advisory"]["anchor_receipt"] = str(receipt_path)
+            self.record("intent_advisory_anchor_verified_after_reorg_reindex")
+
+        self.results["success"] = True
+        self.results["final_height"] = self.nodes[1].getblockcount()
+        self.results["final_tip"] = self.nodes[1].getbestblockhash()
+        self.results["limitations"] = ["Private regtest only", "Private lpsb dialect requires fork-aware software", "No hardware wallet or external pool integration", "All signer wallets run on one local node", "No universal replay guarantee for inherited signature-free paths"]
+        self.record("all_assertions_passed")
+
+
+if __name__ == "__main__":
+    LabSplitPSBTTest(__file__).main()
```


## Atlas 12. Native fee-replacement patch

The fourth patch constrains the private fee proposal path to the selected change output and returns unsigned private PSBTs. It preserves the source identity used in the final recovery demonstration.

**Source:** [patches/0004-private-psbt-fee-replacement.patch](https://github.com/ornab74/bitcoin/blob/a22dc05892696254e11f26cea24a0c50c28eeec7/contrib/naza/bitcoin-lab/patches/0004-private-psbt-fee-replacement.patch). SHA-256: `49a677350d09055ec6c610d3422163514e09fc91c2922e62aead54470c96fa0e`. 639 source lines.

```diff
diff --git a/src/wallet/feebumper.cpp b/src/wallet/feebumper.cpp
index 12197165be0bb8d473569240e3dbf06e9372e35e..9984565d12421848d7e60b8943a56eb5db93ef33 100644
--- a/src/wallet/feebumper.cpp
+++ b/src/wallet/feebumper.cpp
@@ -179,11 +179,39 @@ Result CreateRateBumpTransaction(CWallet& wallet, const Txid& txid, const CCoinC
     const CWalletTx& wtx = it->second;
     const CTransactionRef& tx = wtx.GetTx();
 
+    // A fee bump may never erase or introduce a chain domain. Private callers
+    // supply C from an independently configured, currently eligible context.
+    if (tx->split_domain != new_coin_control.m_split_domain) {
+        errors.emplace_back(Untranslated("Original transaction domain differs from the requested fee replacement context"));
+        return Result::INVALID_PARAMETER;
+    }
+    const bool lab_split = !tx->split_domain.IsNull();
+    if (lab_split) {
+        if (!coin_control.m_feerate || !original_change_index) {
+            errors.emplace_back(Untranslated("Lab split fee replacement requires explicit fee_rate and original_change_index"));
+            return Result::INVALID_PARAMETER;
+        }
+        if (!outputs.empty() || coin_control.HasSelected() || coin_control.m_signal_bip125_rbf == false) {
+            errors.emplace_back(Untranslated("Lab split fee replacement forbids output overrides, extra preset inputs and sequence changes"));
+            return Result::INVALID_PARAMETER;
+        }
+        if (!wallet.chain().isInMempool(txid)) {
+            errors.emplace_back(Untranslated("Original lab split transaction is not in the mempool"));
+            return Result::WALLET_ERROR;
+        }
+        new_coin_control.m_version = tx->version;
+        new_coin_control.m_locktime = tx->nLockTime;
+    }
+
     // Make sure that original_change_index is valid
     if (original_change_index.has_value() && original_change_index.value() >= tx->vout.size()) {
         errors.emplace_back(Untranslated("Change position is out of range"));
         return Result::INVALID_PARAMETER;
     }
+    if (lab_split && !wallet.IsMine(tx->vout[*original_change_index])) {
+        errors.emplace_back(Untranslated("Designated lab split change output does not belong to this wallet"));
+        return Result::INVALID_PARAMETER;
+    }
 
     // Retrieve all of the UTXOs and add them to coin control
     // While we're here, calculate the input amount
@@ -201,6 +229,7 @@ Result CreateRateBumpTransaction(CWallet& wallet, const Txid& txid, const CCoinC
             return Result::MISC_ERROR;
         }
         PreselectedInput& preset_txin = new_coin_control.Select(txin.prevout);
+        if (lab_split) preset_txin.SetSequence(txin.nSequence);
         if (!wallet.IsMine(txin.prevout)) {
             preset_txin.SetTxOut(coin.out);
         }
@@ -274,7 +303,7 @@ Result CreateRateBumpTransaction(CWallet& wallet, const Txid& txid, const CCoinC
 
         // Add change as recipient with SFFO flag enabled, so fees are deduced from it.
         // If the output differs from the original tx output (because the user customized it) a new change output will be created.
-        recipients.emplace_back(CRecipient{new_coin_control.destChange, new_outputs_value, /*fSubtractFeeFromAmount=*/true});
+        recipients.emplace_back(CRecipient{new_coin_control.destChange, lab_split ? input_value : new_outputs_value, /*fSubtractFeeFromAmount=*/true});
         new_coin_control.destChange = CNoDestination();
     }
 
@@ -308,18 +337,54 @@ Result CreateRateBumpTransaction(CWallet& wallet, const Txid& txid, const CCoinC
     for (const auto& inputs : tx->vin) {
         new_coin_control.Select(COutPoint(inputs.prevout));
     }
-    new_coin_control.m_allow_other_inputs = true;
+    new_coin_control.m_allow_other_inputs = !lab_split;
 
     // We cannot source new unconfirmed inputs(bip125 rule 2)
     new_coin_control.m_min_depth = 1;
 
-    auto res = CreateTransaction(wallet, recipients, /*change_pos=*/std::nullopt, new_coin_control, false);
+    auto res = CreateTransaction(wallet, recipients, lab_split ? original_change_index : std::nullopt, new_coin_control, false);
     if (!res) {
-        errors.emplace_back(Untranslated("Unable to create transaction.") + Untranslated(" ") + util::ErrorString(res));
+        errors.emplace_back(Untranslated(lab_split ? "Unable to create lab split fee replacement from the designated change without adding inputs." : "Unable to create transaction.") + Untranslated(" ") + util::ErrorString(res));
         return Result::WALLET_ERROR;
     }
 
     const auto& txr = *res;
+    if (lab_split) {
+        const auto& replacement = *txr.tx;
+        bool same_intent = replacement.split_domain == tx->split_domain
+                           && replacement.version == tx->version
+                           && replacement.nLockTime == tx->nLockTime
+                           && replacement.vin.size() == tx->vin.size()
+                           && txr.fee > old_fee;
+        for (size_t i = 0; same_intent && i < tx->vin.size(); ++i) {
+            same_intent = replacement.vin[i].prevout == tx->vin[i].prevout
+                          && replacement.vin[i].nSequence == tx->vin[i].nSequence
+                          && replacement.vin[i].scriptSig.empty()
+                          && replacement.vin[i].scriptWitness.IsNull();
+        }
+        const size_t change = *original_change_index;
+        if (replacement.vout.size() == tx->vout.size()) {
+            for (size_t i = 0; same_intent && i < tx->vout.size(); ++i) {
+                same_intent = i == change
+                    ? replacement.vout[i].scriptPubKey == tx->vout[i].scriptPubKey && replacement.vout[i].nValue < tx->vout[i].nValue
+                    : replacement.vout[i] == tx->vout[i];
+            }
+        } else if (replacement.vout.size() + 1 == tx->vout.size()) {
+            for (size_t i = 0; same_intent && i < tx->vout.size(); ++i) {
+                if (i != change) same_intent = replacement.vout[i < change ? i : i - 1] == tx->vout[i];
+            }
+        } else {
+            same_intent = false;
+        }
+        if (!same_intent) {
+            errors.emplace_back(Untranslated("Lab split fee replacement would change data outside the designated change output"));
+            return Result::WALLET_ERROR;
+        }
+        if (!wallet.chain().isInMempool(txid)) {
+            errors.emplace_back(Untranslated("Original lab split transaction is no longer in the mempool"));
+            return Result::WALLET_ERROR;
+        }
+    }
     // Write back new fee if successful
     new_fee = txr.fee;
 
diff --git a/src/wallet/rpc/spend.cpp b/src/wallet/rpc/spend.cpp
index 8b3af30125e8b43c796d04f0c5cd105dd8492fa2..76a252ef919c42c85ba04734a93399c31971484e 100644
--- a/src/wallet/rpc/spend.cpp
+++ b/src/wallet/rpc/spend.cpp
@@ -976,6 +976,11 @@ static RPCMethod bumpfee_helper(std::string method_name)
         "It may add a new change output if one does not already exist.\n"
         "All inputs in the original transaction will be included in the replacement transaction.\n"
         "The command will fail if the wallet or mempool contains a transaction that spends one of T's outputs.\n"
+        + std::string(want_psbt ? "For an active private lab split, fee_rate and original_change_index are required.\n"
+                                 "The original must be in the current mempool, and the designated change must belong to this wallet.\n"
+                                 "Private replacements preserve all inputs, sequences, version, locktime and other outputs;\n"
+                                 "only designated change is reduced or removed. No new inputs or output overrides are allowed.\n"
+                                 "The result is unsigned and must be reviewed and authorized again by the owners.\n" : "") +
         "By default, the new fee will be calculated automatically using the estimatesmartfee RPC.\n"
         "The user can specify a confirmation target for estimatesmartfee.\n"
         "Alternatively, the user can specify a fee rate in " + CURRENCY_ATOM + "/vB for the new transaction.\n"
@@ -1040,7 +1045,7 @@ static RPCMethod bumpfee_helper(std::string method_name)
 {
     std::shared_ptr<CWallet> const pwallet = GetWalletForJSONRPCRequest(request);
     if (!pwallet) return UniValue::VNULL;
-    if (ActiveLabSplitPSBTContext(pwallet->chain())) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split fee bumping is unsupported; construct a new fork-aware PSBT explicitly");
+    if (!want_psbt && ActiveLabSplitPSBTContext(pwallet->chain())) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split automatic fee bumping is unsupported; use psbtbumpfee and owner signing");
 
     if (pwallet->IsWalletFlagSet(WALLET_FLAG_DISABLE_PRIVATE_KEYS) && !pwallet->IsWalletFlagSet(WALLET_FLAG_EXTERNAL_SIGNER) && !want_psbt) {
         throw JSONRPCError(RPC_WALLET_ERROR, "bumpfee is not available with wallets that have private keys disabled. Use psbtbumpfee instead.");
@@ -1111,6 +1116,15 @@ static RPCMethod bumpfee_helper(std::string method_name)
 
     LOCK(pwallet->cs_wallet);
 
+    const auto lab_context = ActiveLabSplitPSBTContext(pwallet->chain());
+    if (lab_context) {
+        if (!want_psbt) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split automatic fee bumping is unsupported; use psbtbumpfee and owner signing");
+        if (!coin_control.m_feerate || !original_change_index) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split fee replacement requires explicit fee_rate and original_change_index");
+        if (!outputs.empty()) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split fee replacement does not allow output overrides");
+        if (coin_control.m_signal_bip125_rbf == false) throw JSONRPCError(RPC_INVALID_PARAMETER, "Lab split fee replacement preserves input sequences; replaceable=false is unsupported");
+        coin_control.m_split_domain = lab_context->chain_id;
+    }
+
     EnsureWalletIsUnlocked(*pwallet);
 
 
@@ -1156,11 +1170,18 @@ static RPCMethod bumpfee_helper(std::string method_name)
 
         result.pushKV("txid", txid.GetHex());
     } else {
-        PartiallySignedTransaction psbtx(mtx, psbt_version);
+        PartiallySignedTransaction psbtx(mtx, psbt_version, lab_context);
         bool complete = false;
-        const auto err{pwallet->FillPSBT(psbtx, {.sign = false, .bip32_derivs = true}, complete)};
+        const auto err{pwallet->FillPSBT(psbtx, {.sign = false, .finalize = !lab_context.has_value(), .bip32_derivs = true}, complete)};
         CHECK_NONFATAL(!err);
         CHECK_NONFATAL(!complete);
+        if (lab_context) {
+            CheckActiveLabSplitPSBT(psbtx, pwallet->chain());
+            if (!pwallet->chain().isInMempool(hash)) throw JSONRPCError(RPC_WALLET_ERROR, "Original lab split transaction is no longer in the mempool");
+            for (const auto& input : psbtx.inputs) {
+                if (input.HasSignatures() || !input.m_musig2_pubnonces.empty()) throw JSONRPCError(RPC_WALLET_ERROR, "Lab split fee replacement must be unsigned and contain no MuSig2 nonce state");
+            }
+        }
         DataStream ssTx{};
         ssTx << psbtx;
         result.pushKV("psbt", EncodeBase64(ssTx.str()));
diff --git a/src/wallet/test/feebumper_tests.cpp b/src/wallet/test/feebumper_tests.cpp
index 017d2bbeddbcea244d46de7c975ce7352e39fab4..30c5f5c0cbf577ef09f81db388cade33896b98ce 100644
--- a/src/wallet/test/feebumper_tests.cpp
+++ b/src/wallet/test/feebumper_tests.cpp
@@ -7,12 +7,17 @@
 #include <primitives/transaction.h>
 #include <script/script.h>
 #include <util/strencodings.h>
+#include <util/translation.h>
+#include <wallet/coincontrol.h>
 #include <wallet/feebumper.h>
 #include <wallet/test/util.h>
 #include <wallet/test/wallet_test_fixture.h>
 
 #include <boost/test/unit_test.hpp>
 
+#include <array>
+#include <utility>
+
 namespace wallet {
 namespace feebumper {
 BOOST_FIXTURE_TEST_SUITE(feebumper_tests, WalletTestingSetup)
@@ -51,6 +56,66 @@ BOOST_AUTO_TEST_CASE(external_max_weight_test)
     CheckMaxWeightComputation("", {"3042021f5c4c29e6b686aae5b6d0751e90208592ea96d26bc81d78b0d3871a94a21fa8021f74dc2f971e438ccece8699c8fd15704c41df219ab37b63264f2147d15c34d801", "01", "6321024cf55e52ec8af7866617dc4e7ff8433758e98799906d80e066c6f32033f685f967029000b275210214827893e2dcbe4ad6c20bd743288edad21100404eb7f52ccd6062fd0e7808f268ac"}, "002089e84892873c679b1129edea246e484fd914c2601f776d4f2f4a001eb8059703", 318);
 }
 
+BOOST_AUTO_TEST_CASE(private_replacement_domain_requires_explicit_match)
+{
+    constexpr uint256 domain{"72ac0cbf6254aa893347d27393edeb10af28b14fc4184ae874be032192ac7850"};
+    LOCK(m_wallet.cs_wallet);
+    for (const auto& [original, requested] : std::array<std::pair<uint256, uint256>, 3>{{
+             {domain, uint256{}}, {uint256{}, domain}, {domain, uint256::ONE}}}) {
+        CMutableTransaction tx;
+        tx.split_domain = original;
+        tx.vin.emplace_back(COutPoint{Txid::FromUint256(uint256::ONE), 0});
+        tx.vout.emplace_back(1000, CScript{} << OP_TRUE);
+        const auto ref = MakeTransactionRef(tx);
+        m_wallet.mapWallet.try_emplace(ref->GetHash(), ref, TxStateInactive{});
+        CCoinControl control;
+        control.m_split_domain = requested;
+        control.m_feerate = CFeeRate(10000);
+        std::vector<bilingual_str> errors;
+        CAmount old_fee = -1, new_fee = -1;
+        CMutableTransaction candidate;
+        candidate.nLockTime = 17;
+        const auto result = CreateRateBumpTransaction(m_wallet, ref->GetHash(), control, errors, old_fee, new_fee, candidate, false, {}, 0);
+        BOOST_CHECK(result == Result::INVALID_PARAMETER);
+        BOOST_REQUIRE_EQUAL(errors.size(), 1U);
+        BOOST_CHECK_EQUAL(errors.front().original, "Original transaction domain differs from the requested fee replacement context");
+        BOOST_CHECK_EQUAL(candidate.nLockTime, 17U);
+        BOOST_CHECK(candidate.vin.empty());
+        BOOST_CHECK_EQUAL(old_fee, -1);
+        BOOST_CHECK_EQUAL(new_fee, -1);
+    }
+}
+
+BOOST_AUTO_TEST_CASE(private_replacement_requires_explicit_fee_change_and_live_original)
+{
+    constexpr uint256 domain{"72ac0cbf6254aa893347d27393edeb10af28b14fc4184ae874be032192ac7850"};
+    LOCK(m_wallet.cs_wallet);
+    CMutableTransaction tx;
+    tx.split_domain = domain;
+    tx.vin.emplace_back(COutPoint{Txid::FromUint256(uint256::ONE), 0});
+    tx.vout.emplace_back(1000, CScript{} << OP_TRUE);
+    const auto ref = MakeTransactionRef(tx);
+    m_wallet.mapWallet.try_emplace(ref->GetHash(), ref, TxStateInactive{});
+    CCoinControl control;
+    control.m_split_domain = domain;
+    std::vector<bilingual_str> errors;
+    CAmount old_fee = -1, new_fee = -1;
+    CMutableTransaction candidate;
+    auto result = CreateRateBumpTransaction(m_wallet, ref->GetHash(), control, errors, old_fee, new_fee, candidate, false, {}, 0);
+    BOOST_CHECK(result == Result::INVALID_PARAMETER);
+    BOOST_CHECK_EQUAL(errors.front().original, "Lab split fee replacement requires explicit fee_rate and original_change_index");
+    control.m_feerate = CFeeRate(10000);
+    result = CreateRateBumpTransaction(m_wallet, ref->GetHash(), control, errors, old_fee, new_fee, candidate, false, {});
+    BOOST_CHECK(result == Result::INVALID_PARAMETER);
+    BOOST_CHECK_EQUAL(errors.front().original, "Lab split fee replacement requires explicit fee_rate and original_change_index");
+    result = CreateRateBumpTransaction(m_wallet, ref->GetHash(), control, errors, old_fee, new_fee, candidate, false, {}, 0);
+    BOOST_CHECK(result == Result::WALLET_ERROR);
+    BOOST_CHECK_EQUAL(errors.front().original, "Original lab split transaction is not in the mempool");
+    BOOST_CHECK(candidate.vin.empty());
+    BOOST_CHECK_EQUAL(old_fee, -1);
+    BOOST_CHECK_EQUAL(new_fee, -1);
+}
+
 BOOST_AUTO_TEST_SUITE_END()
 } // namespace feebumper
 } // namespace wallet
diff --git a/test/functional/feature_labsplit_fee.py b/test/functional/feature_labsplit_fee.py
new file mode 100644
index 0000000000000000000000000000000000000000..76c5cf70782d3610f4be08f8deeeeb6c2876ade5
--- /dev/null
+++ b/test/functional/feature_labsplit_fee.py
@@ -0,0 +1,350 @@
+#!/usr/bin/env python3
+# Copyright (c) 2026 The Bitcoin Innovation Lab contributors
+# Distributed under the MIT software license, see the accompanying COPYING.
+"""Exercise bounded private fee proposals on owned loopback regtest nodes."""
+
+import base64
+import copy
+import hashlib
+import json
+import subprocess
+from decimal import Decimal
+from pathlib import Path
+
+from feature_labsplit import HEIGHT
+from feature_labsplit_psbt import LabSplitPSBTTest, pack_private, unpack_private, CONTEXT_KEY
+from test_framework.descriptors import descsum_create
+from test_framework.messages import COIN, tx_from_hex
+from test_framework.psbt import PSBT_IN_NON_WITNESS_UTXO
+from test_framework.util import assert_equal, assert_raises_rpc_error
+from test_framework.wallet_util import bytes_to_wif
+
+
+SIGNING_TYPES = {0x02, 0x07, 0x08, 0x13, 0x14, 0x1B, 0x1C}
+
+
+class LabSplitFeeTest(LabSplitPSBTTest):
+    def set_test_params(self):
+        super().set_test_params()
+        self.results["scope"] = "actual private regtest bounded unsigned PSBT fee replacement"
+
+    def full_parent(self, value):
+        """Add the exact known funding transaction as public input evidence."""
+        parsed = unpack_private(value)
+        for item in parsed.i:
+            item.map[PSBT_IN_NON_WITNESS_UTXO] = bytes.fromhex(self.funding_raw)
+        enriched = pack_private(parsed)
+        self.check_context(enriched)
+        return enriched
+
+    def save_vector(self, name, value):
+        self.vector(name, value)
+        return json.loads((self.vector_dir / (name + ".review.json")).read_text())
+
+    def assert_unsigned(self, value):
+        for item in unpack_private(value).i:
+            assert not any((key if isinstance(key, int) else key[0]) in SIGNING_TYPES for key in item.map)
+        assert_equal(self.nodes[1].finalizepsbt(value)["complete"], False)
+
+    def advisory_demo(self, name, vector_name):
+        import split_manifest
+        directory = self.vector_dir / name
+        command = [self.options.naza_python, str(Path(self.options.project_root) / "psbt_advisory.py"), "demo",
+                   "--input", str(self.vector_dir / (vector_name + ".base64.txt")), "--encoding", "base64",
+                   "--manifest", str(self.vector_dir / "manifest.json"),
+                   "--expected-manifest-digest", split_manifest.digest(self.results["manifest"]),
+                   "--height", str(self.nodes[1].getblockcount()), "--expires-height", str(HEIGHT + 144),
+                   "--output-dir", str(directory)]
+        subprocess.run(command, check=True, capture_output=True, text=True, timeout=120)
+        report = json.loads((directory / "report.json").read_text())
+        assert_equal(report["success"], True)
+        assert_equal(report["source_provenance"], "SIMULATED")
+        assert_equal(report["spending_authority"], False)
+        assert_equal(report["consensus_authority"], False)
+        assert_equal(report["private_keys_saved"], False)
+        return directory, report
+
+    def advisory_verify(self, directory, report, vector_name, *, rejected=False):
+        import split_manifest
+        command = [self.options.naza_python, str(Path(self.options.project_root) / "psbt_advisory.py"), "verify",
+                   "--input", str(self.vector_dir / (vector_name + ".base64.txt")), "--encoding", "base64",
+                   "--manifest", str(self.vector_dir / "manifest.json"),
+                   "--expected-manifest-digest", split_manifest.digest(self.results["manifest"]),
+                   "--height", str(self.nodes[1].getblockcount()),
+                   "--trusted-registry-digest", report["trusted_registry_digest"]]
+        for field in ["certificate", "record", "registry", "context"]:
+            command.extend(["--" + field, str(directory / (field + ".json"))])
+        process = subprocess.run(command, capture_output=True, text=True, timeout=120)
+        if rejected:
+            assert_equal(process.returncode, 1)
+            assert "WRONG_CONTEXT" in process.stderr, process.stderr
+            refusal = {"exit_code": 1, "error": "WRONG_CONTEXT", "stderr": process.stderr,
+                       "old_advisory_rejected": True, "replacement_vector": vector_name}
+            (directory / "replacement-refusal.json").write_text(json.dumps(refusal, indent=2) + "\n")
+            return refusal
+        assert_equal(process.returncode, 0)
+        verified = json.loads(process.stdout)
+        assert_equal(verified["status"], "AUTHENTICATED_INTENT_ADVISORY")
+        assert_equal(verified["unsigned_intent_digest"], report["unsigned_intent_digest"])
+        assert_equal(verified["spending_authority"], False)
+        assert_equal(verified["consensus_authority"], False)
+        (directory / "signed-verification.json").write_text(json.dumps(verified, indent=2) + "\n")
+        return verified
+
+    def original(self, *, version, inputs, recipient, amount, name):
+        owner, split = self.owner, self.nodes[1]
+        funded = owner.walletcreatefundedpsbt(
+            inputs, {recipient: amount}, locktime=101,
+            options={"add_inputs": False, "fee_rate": 2, "changeAddress": owner.getrawchangeaddress(), "changePosition": 1},
+            psbt_version=version)
+        assert_equal(funded["changepos"], 1)
+        funded["psbt"] = self.full_parent(funded["psbt"])
+        review = self.save_vector(name + "-original-funded", funded["psbt"])
+        signed = owner.walletprocesspsbt(funded["psbt"], finalize=False)
+        signed_value = self.full_parent(signed["psbt"])
+        self.save_vector(name + "-original-signed", signed_value)
+        finalized = split.finalizepsbt(signed_value)
+        assert_equal(finalized["complete"], True)
+        txid = split.sendrawtransaction(finalized["hex"])
+        assert txid in split.getrawmempool()
+        assert_equal(owner.gettransaction(txid)["confirmations"], 0)
+        return {"funded": funded, "signed": signed_value, "review": review, "txid": txid, "hex": finalized["hex"]}
+
+    def inspect_fee(self, original, proposed, change_index, *, name):
+        import fee_review
+        import split_manifest
+        review = fee_review.review_base64(
+            original["funded"]["psbt"], proposed, self.results["manifest"],
+            expected_manifest_digest=split_manifest.digest(self.results["manifest"]),
+            expected_original_intent_digest=original["review"]["unsigned_intent_digest"],
+            original_change_index=change_index, maximum_additional_fee_sats=100000, maximum_total_fee_sats=200000)
+        assert_equal(review["status"], "FEE_REPLACEMENT_REVIEWED")
+        assert_equal(review["approved"], True)
+        assert_equal(review["passes_selected_review_policy"], True)
+        assert_equal(review["authority"]["spending_authority"], False)
+        assert_equal(review["authority"]["consensus_authority"], False)
+        (self.vector_dir / (name + ".fee-review.json")).write_text(json.dumps(review, indent=2) + "\n")
+        return review
+
+    def run_test(self):
+        base, split, wrong = self.nodes
+        self.vector_dir = Path(self.options.report).with_name(Path(self.options.report).stem + "-vectors")
+        self.vector_dir.mkdir(exist_ok=False)
+        (self.vector_dir / "manifest.json").write_text(json.dumps(self.results["manifest"], indent=2) + "\n")
+        self.results["vector_directory"] = str(self.vector_dir)
+        self.results["input_evidence"] = {
+            "native_proposals_retained_exactly": True,
+            "review_containers_enriched_with_full_funding_transaction": True,
+            "enrichment_source": "Exact locally validated funding transaction; same parent supplied for each referenced output",
+            "unsigned_intent_unchanged_by_enrichment": True,
+            "native_taproot_rpc_full_previous_transaction_guaranteed": False,
+        }
+        split.createwallet("fee_owner")
+        split.createwallet("fee_recipient")
+        wrong.createwallet("wrong_fee_context")
+        self.owner = split.get_wallet_rpc("fee_owner")
+        receiver = split.get_wallet_rpc("fee_recipient")
+        wrong_wallet = wrong.get_wallet_rpc("wrong_fee_context")
+        funding_destinations = [self.owner.getnewaddress("", kind) for kind in ["bech32", "bech32m", "bech32", "bech32", "bech32", "bech32"]]
+        assert_equal(split.submitblock(base.getblock(self.anchor, 0)), None)
+        assert_equal(wrong.submitblock(base.getblock(self.anchor, 0)), None)
+
+        # Spend an inherited, mature legacy coin into independent wallet UTXOs.
+        coinbase_id = base.getblock(base.getblockhash(1), 2)["tx"][0]["txid"]
+        historical_raw = base.getrawtransaction(coinbase_id, False, base.getblockhash(1))
+        outputs = [{address: amount} for address, amount in zip(funding_destinations, [10, 10, Decimal("0.005"), Decimal("0.005"), 10, Decimal("19.98")])]
+        if self.naza_payload is not None:
+            outputs.append({"data": self.naza_payload.hex()})
+        funding = split.createpsbt([{"txid": coinbase_id, "vout": 0}], outputs, psbt_version=0)
+        supplied = unpack_private(funding)
+        supplied.i[0].map[PSBT_IN_NON_WITNESS_UTXO] = bytes.fromhex(historical_raw)
+        descriptor = descsum_create(f"pk({bytes_to_wif((1).to_bytes(32, 'big'))})")
+        processed = split.descriptorprocesspsbt(pack_private(supplied), [descriptor])
+        assert_equal(processed["complete"], True)
+        self.funding_raw = split.finalizepsbt(processed["psbt"])["hex"]
+        funding_id = split.sendrawtransaction(self.funding_raw)
+        funding_block = self.generatetodescriptor(split, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)[0]
+        self.results["funding"] = {"txid": funding_id, "blockhash": funding_block, "height": HEIGHT}
+        self.results["fee_reviews"] = []
+        self.results["fee_cases"] = []
+        replacements = []
+
+        for version, vout, label in [(0, 0, "segwit-v0"), (2, 1, "taproot-v2")]:
+            original = self.original(version=version, inputs=[{"txid": funding_id, "vout": vout, "sequence": 0xFFFFFFFC}],
+                                     recipient=receiver.getnewaddress(), amount=1, name=label)
+            txid = original["txid"]
+            options = {"fee_rate": 10, "original_change_index": 1, "psbt_version": version}
+            for missing in [{}, {"fee_rate": 10}, {"original_change_index": 1}]:
+                assert_raises_rpc_error(-8, "requires explicit fee_rate and original_change_index", self.owner.psbtbumpfee, txid, missing)
+            assert_raises_rpc_error(-8, "does not allow output overrides", self.owner.psbtbumpfee, txid, {**options, "outputs": [{receiver.getnewaddress(): 1}]})
+            assert_raises_rpc_error(-8, "does not belong to this wallet", self.owner.psbtbumpfee, txid, {**options, "original_change_index": 0})
+            assert_raises_rpc_error(-8, "Change position is out of range", self.owner.psbtbumpfee, txid, {**options, "original_change_index": 100})
+            assert_raises_rpc_error(-8, "preserves input sequences", self.owner.psbtbumpfee, txid, {**options, "replaceable": False})
+            assert_raises_rpc_error(-8, "Insufficient total fee", self.owner.psbtbumpfee, txid, {**options, "fee_rate": 1})
+            assert_raises_rpc_error(-8, "automatic fee bumping is unsupported", self.owner.bumpfee, txid, {"fee_rate": 10})
+            assert_raises_rpc_error(-8, "ancestry is not established", wrong_wallet.psbtbumpfee, txid, options)
+            pool_before = split.getrawmempool()
+            proposal = self.owner.psbtbumpfee(txid, options)
+            assert_equal(split.getrawmempool(), pool_before)
+            assert_equal(proposal["errors"], [])
+            self.check_context(proposal["psbt"])
+            self.assert_unsigned(proposal["psbt"])
+            native_review = self.save_vector(label + "-native-proposal", proposal["psbt"])
+            proposal["psbt"] = self.full_parent(proposal["psbt"])
+            replacement_review = self.save_vector(label + "-replacement-unsigned", proposal["psbt"])
+            assert_equal(native_review["unsigned_intent_digest"], replacement_review["unsigned_intent_digest"])
+            fee_review = self.inspect_fee(original, proposal["psbt"], 1, name=label)
+            self.results["fee_reviews"].append({"psbt_version": version, "review": fee_review})
+            assert_equal(int(proposal["origfee"] * COIN), fee_review["fees"]["original_conditional_fee_sats"])
+            assert_equal(int(proposal["fee"] * COIN), fee_review["fees"]["replacement_conditional_fee_sats"])
+            assert proposal["fee"] > proposal["origfee"]
+
+            # Copying ordinary ALL/DEFAULT signatures from the old intent cannot
+            # finalize this changed output. No universal sighash claim is made.
+            copied, previous = unpack_private(proposal["psbt"]), unpack_private(original["signed"])
+            copied_signatures = 0
+            for new_input, old_input in zip(copied.i, previous.i):
+                for key, value in old_input.map.items():
+                    if (key if isinstance(key, int) else key[0]) in SIGNING_TYPES:
+                        new_input.map[key] = value
+                        copied_signatures += 1
+            assert copied_signatures > 0
+            assert_equal(split.finalizepsbt(pack_private(copied))["complete"], False)
+
+            altered = copy.deepcopy(unpack_private(proposal["psbt"]))
+            context = bytearray(altered.g.map[CONTEXT_KEY]); context[5] ^= 1
+            altered.g.map[CONTEXT_KEY] = bytes(context)
+            assert_raises_rpc_error(-8, "context differs", self.owner.walletprocesspsbt, pack_private(altered))
+            if version == 2 and self.options.naza_python:
+                old_directory, old_report = self.advisory_demo("original-intent-advisory", label + "-original-funded")
+                refusal = self.advisory_verify(old_directory, old_report, label + "-replacement-unsigned", rejected=True)
+                new_directory, new_report = self.advisory_demo("replacement-intent-advisory", label + "-replacement-unsigned")
+                assert old_report["unsigned_intent_digest"] != new_report["unsigned_intent_digest"]
+
+            signed = self.owner.walletprocesspsbt(proposal["psbt"], finalize=False)
+            signed_value = self.full_parent(signed["psbt"])
+            signed_review = self.save_vector(label + "-replacement-signed", signed_value)
+            assert_equal(signed_review["unsigned_intent_digest"], replacement_review["unsigned_intent_digest"])
+            assert signed_review["container"]["sha256"] != replacement_review["container"]["sha256"]
+            if version == 2 and self.options.naza_python:
+                verified = self.advisory_verify(new_directory, new_report, label + "-replacement-signed")
+                self.results["fee_advisory"] = {"old_advisory_rejected": refusal["old_advisory_rejected"], "old_error": refusal["error"],
+                                                "original_report": old_report, "replacement_report": new_report, "signed_verification": verified,
+                                                "original_directory": str(old_directory), "replacement_directory": str(new_directory)}
+                self.record("old_intent_advisory_rejected_for_replacement")
+                self.record("fresh_replacement_advisory_verified_after_signing")
+                self.new_advisory_directory = new_directory
+            finalized = split.finalizepsbt(signed_value)
+            assert_equal(finalized["complete"], True)
+            decoded = split.decoderawtransaction(finalized["hex"])
+            assert_equal(decoded["split_domain"], self.domain)
+            assert_equal(split.testmempoolaccept([finalized["hex"]])[0]["allowed"], True)
+            replacement_id = split.sendrawtransaction(finalized["hex"])
+            assert replacement_id in split.getrawmempool()
+            assert txid not in split.getrawmempool()
+            assert_raises_rpc_error(-4, "not in the mempool", self.owner.psbtbumpfee, txid, options)
+            replacements.append(replacement_id)
+            self.results["fee_cases"].append({"name": label, "psbt_version": version, "original_txid": txid, "replacement_txid": replacement_id,
+                                               "original_change_index": 1, "replacement_change_index": 1, "requested_fee_rate_sat_vb": 10,
+                                               "original_fee_sats": int(proposal["origfee"] * COIN), "replacement_fee_sats": int(proposal["fee"] * COIN),
+                                               "recipient_output_preserved": True, "original_in_mempool_after_replacement": False})
+            self.record(f"private_fee_psbt_v{version}")
+
+        # Two ordered inputs with different nondefault sequences exercise the
+        # bounded-selection branch; an economical remainder is removed as change.
+        removal_inputs = [{"txid": funding_id, "vout": 3, "sequence": 0xFFFFFFFC}, {"txid": funding_id, "vout": 2, "sequence": 0xFFFFFFFD}]
+        removal_recipient = receiver.getnewaddress()
+        probe = self.owner.walletcreatefundedpsbt(removal_inputs, {removal_recipient: Decimal("0.0099")}, locktime=101,
+                                                  options={"add_inputs": False, "fee_rate": 2, "changePosition": 1}, psbt_version=0)
+        estimated_size = int(probe["fee"] * COIN) // 2
+        budget = estimated_size * 10 + 100
+        payment = Decimal(1000000 - budget) / COIN
+        removal = self.original(version=0, inputs=removal_inputs, recipient=removal_recipient, amount=payment, name="change-removal-v0")
+        removal_options = {"fee_rate": 10, "original_change_index": 1, "psbt_version": 0}
+        assert_raises_rpc_error(-4, "without adding inputs", self.owner.psbtbumpfee, removal["txid"], {**removal_options, "fee_rate": 40})
+        proposed_removal = self.owner.psbtbumpfee(removal["txid"], removal_options)
+        native_removal_review = self.save_vector("change-removal-v0-native-proposal", proposed_removal["psbt"])
+        proposed_removal["psbt"] = self.full_parent(proposed_removal["psbt"])
+        self.assert_unsigned(proposed_removal["psbt"])
+        removal_review = self.save_vector("change-removal-v0-replacement-unsigned", proposed_removal["psbt"])
+        assert_equal(native_removal_review["unsigned_intent_digest"], removal_review["unsigned_intent_digest"])
+        assert_equal(len(removal_review["transaction"]["outputs"]), 1)
+        assert_equal([item["vout"] for item in removal_review["transaction"]["inputs"]], [3, 2])
+        assert_equal([item["sequence"] for item in removal_review["transaction"]["inputs"]], [0xFFFFFFFC, 0xFFFFFFFD])
+        self.results["change_removal_review"] = self.inspect_fee(removal, proposed_removal["psbt"], 1, name="change-removal-v0")
+        signed_removal = self.owner.walletprocesspsbt(proposed_removal["psbt"], finalize=False)
+        self.save_vector("change-removal-v0-replacement-signed", self.full_parent(signed_removal["psbt"]))
+        final_removal = split.finalizepsbt(signed_removal["psbt"])
+        assert_equal(final_removal["complete"], True)
+        removal_id = split.sendrawtransaction(final_removal["hex"])
+        replacements.append(removal_id)
+        self.results["change_removal"] = {"original_txid": removal["txid"], "replacement_txid": removal_id,
+                                           "original_change_index": 1, "replacement_change_index": None,
+                                           "original_fee_sats": int(proposed_removal["origfee"] * COIN), "replacement_fee_sats": int(proposed_removal["fee"] * COIN)}
+        self.record("multi_input_order_and_change_deletion_exercised")
+
+        if self.options.naza_python:
+            certificate_hash = hashlib.sha256((self.new_advisory_directory / "certificate.json").read_bytes()).digest()
+            payload = b"NZAR" + certificate_hash
+            anchor = self.owner.walletcreatefundedpsbt([{"txid": funding_id, "vout": 4}], [{self.owner.getnewaddress(): 9}, {"data": payload.hex()}],
+                                                       options={"add_inputs": False, "fee_rate": 2}, psbt_version=2)
+            signed = self.owner.walletprocesspsbt(anchor["psbt"])
+            finalized = split.finalizepsbt(signed["psbt"])
+            assert_equal(finalized["complete"], True)
+            anchor_id = split.sendrawtransaction(finalized["hex"])
+            self.save_vector("replacement-advisory-anchor-v2", self.full_parent(signed["psbt"]))
+            self.results["fee_advisory"]["certificate_sha256"] = certificate_hash.hex()
+            self.results["fee_advisory"]["anchor_txid"] = anchor_id
+
+        last_block = self.generatetodescriptor(split, 1, self.base_wallet.get_descriptor(), sync_fun=self.no_op)[0]
+        for txid in replacements:
+            assert_equal(split.getrawtransaction(txid, True, last_block)["confirmations"], 1)
+            assert_raises_rpc_error(-4, "not in the mempool", self.owner.psbtbumpfee, txid, {"fee_rate": 20, "original_change_index": 1})
+        self.results["replacement_txids"] = replacements
+        self.results["replacement_block"] = last_block
+
+        split.invalidateblock(funding_block)
+        split.invalidateblock(self.anchor)
+        assert_equal(split.getblockcount(), HEIGHT - 2)
+        assert_raises_rpc_error(-8, "domain differs", self.owner.psbtbumpfee, replacements[0], {"fee_rate": 20, "original_change_index": 1})
+        split.reconsiderblock(self.anchor)
+        split.reconsiderblock(funding_block)
+        assert_equal(split.getbestblockhash(), last_block)
+        self.restart_node(1, extra_args=self.split_args + ["-reindex-chainstate"])
+        self.wait_until(lambda: self.nodes[1].getbestblockhash() == last_block)
+        split = self.nodes[1]
+        for txid in replacements:
+            assert_equal(split.getrawtransaction(txid, True, last_block)["confirmations"], 1)
+        if self.options.naza_python:
+            proof = split.gettxoutproof([anchor_id], last_block)
+            assert_equal(split.verifytxoutproof(proof), [anchor_id])
+            observed = split.getrawtransaction(anchor_id, True, last_block)
+            script = "6a24" + payload.hex()
+            assert_equal(sum(out["value"] == 0 and out["scriptPubKey"]["hex"] == script for out in observed["vout"]), 1)
+            receipt = {"schema": "bitcoin-innovation-lab/naza-fee-replacement-anchor/v1", "chain_id": self.domain,
+                       "certificate_sha256": certificate_hash.hex(), "reviewed_replacement_txid": replacements[1], "anchor_txid": anchor_id,
+                       "unsigned_intent_digest": self.results["fee_advisory"]["replacement_report"]["unsigned_intent_digest"],
+                       "blockhash": last_block, "height": HEIGHT + 1, "script_pubkey": script, "txoutproof": proof,
+                       "active_chain_verified_after_reindex": True, "spending_authority": False, "physical_claim_verified": False}
+            receipt_path = self.new_advisory_directory / "anchor-receipt.json"
+            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
+            self.results["fee_advisory"]["anchor_receipt"] = str(receipt_path)
+            self.record("fresh_replacement_advisory_anchor_verified_after_reindex")
+
+        for name in ["explicit_rate_and_change_required", "recipient_override_and_nonowned_change_rejected", "insufficient_fee_and_change_rejected",
+                     "exact_context_and_unsigned_proposal", "original_inputs_sequences_version_locktime_preserved", "only_designated_change_reduced_or_removed",
+                     "proposal_does_not_sign_or_broadcast", "default_all_owner_signatures_invalid_for_replacement", "replacement_signed_admitted_and_mined",
+                     "stale_and_confirmed_original_rejected", "wrong_context_and_inactive_context_rejected", "automatic_bumpfee_still_refused",
+                     "independent_parser_matches_native_identities", "independent_fee_review_passed", "reindex_preserves_replacement_chain"]:
+            self.record(name)
+        self.results["success"] = True
+        self.results["final_height"] = split.getblockcount()
+        self.results["final_tip"] = split.getbestblockhash()
+        self.results["limitations"] = ["Private regtest only", "Current-mempool original required", "Caller-selected wallet-owned change is not proof of original change intent",
+                                       "No new inputs or changed recipients", "No automatic signing or broadcast", "Default ALL/DEFAULT signature test does not cover every sighash mode",
+                                       "NAZA fixture simulated; actual hybrid signatures; all test wallets and reviewer identities local"]
+        self.record("all_assertions_passed")
+
+
+if __name__ == "__main__":
+    LabSplitFeeTest(__file__).main()
diff --git a/test/functional/feature_labsplit_psbt.py b/test/functional/feature_labsplit_psbt.py
index f24dbaafe8488ba6d137760b57d3d40a0d5a2ef7..277579373a46fcbdaca67e3e973f03644e7840b4 100644
--- a/test/functional/feature_labsplit_psbt.py
+++ b/test/functional/feature_labsplit_psbt.py
@@ -269,7 +269,7 @@ class LabSplitPSBTTest(LabSplitTest):
         assert_equal(split.finalizepsbt(pack_private(fake_final))["complete"], False)
         self.record("invalid_final_script_cannot_extract_complete_transaction")
         assert_raises_rpc_error(-8, "automatic sending is unsupported", owner.sendtoaddress, change_address, 1)
-        assert_raises_rpc_error(-8, "fee bumping is unsupported", owner.psbtbumpfee, txids[0])
+        assert_raises_rpc_error(-8, "requires explicit fee_rate and original_change_index", owner.psbtbumpfee, txids[0])
         self.record("unsupported_automatic_wallet_paths_fail_explicitly")
 
         if self.options.naza_python:
```

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "supreme-independent-verification-record.schema.json"
RECORD_DIR = ROOT / "generated" / "independent-verification-records"
OUT = ROOT / "generated" / "supreme-independent-verification-ledger.json"
TARGET_CONFIG = ROOT / "config" / "independent-verification-target.json"

def target_value():
    data = json.loads(TARGET_CONFIG.read_text(encoding="utf-8"))
    target = int(data["verification_target"])
    if target <= 0:
        raise RuntimeError("verification_target must be positive")
    return target

STATES = {"REGISTERED", "UNVERIFIED", "REVIEW", "VERIFIED", "BLOCKED"}
REQUIRED = [
    "record_id", "source_record_id", "claim_or_result", "verification_scope",
    "evidence_refs", "independent_verifier", "verification_method",
    "reviewed_at", "verification_state", "limitations"
]
AUTOMATED_REVIEWER_MARKERS = ("gpt", "chatgpt", "automission", " ai ", "bot", "system")

def load_schema():
    data = json.loads(SCHEMA.read_text(encoding="utf-8"))
    if data.get("required") != REQUIRED:
        raise RuntimeError("Verification schema required keys changed unexpectedly.")
    if set(data.get("properties", {}).get("verification_state", {}).get("enum", [])) != STATES:
        raise RuntimeError("Verification state contract changed unexpectedly.")
    return data

def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())

def validate_record(record, schema):
    errors = []
    required = set(schema["required"])
    properties = set(schema.get("properties", {}))
    if not isinstance(record, dict):
        return ["record must be an object"]
    if not required.issubset(record):
        errors.append("record is missing required schema keys")
    if not set(record).issubset(properties):
        errors.append("record contains properties outside the schema")

    for key in REQUIRED:
        if key in record and key != "evidence_refs" and key != "limitations":
            if not _nonblank(record[key]):
                errors.append(key + " must be a non-empty, non-whitespace string")

    evidence = record.get("evidence_refs")
    if not isinstance(evidence, list) or not evidence or not all(_nonblank(item) for item in evidence):
        errors.append("evidence_refs must be a non-empty array of non-empty strings")

    limitations = record.get("limitations")
    if not isinstance(limitations, list) or not all(_nonblank(item) for item in limitations):
        errors.append("limitations must be an array of non-empty strings")

    reviewed_at = record.get("reviewed_at")
    if _nonblank(reviewed_at):
        try:
            parsed = datetime.fromisoformat(reviewed_at.replace("Z", "+00:00"))
            if parsed.tzinfo is None or parsed.utcoffset() is None:
                errors.append("reviewed_at must include an explicit timezone")
        except ValueError:
            errors.append("reviewed_at must be a valid ISO-8601 timestamp")

    state = record.get("verification_state")
    if state not in STATES:
        errors.append("invalid verification_state: " + repr(state))

    if state == "VERIFIED":
        for key in ["source_record_id", "claim_or_result", "verification_scope",
                    "independent_verifier", "verification_method", "reviewed_at"]:
            if not _nonblank(record.get(key)):
                errors.append("VERIFIED record missing " + key)

        reviewer_type = record.get("reviewer_type")
        if reviewer_type not in {"HUMAN", "EXTERNAL_AUDITOR"}:
            errors.append("VERIFIED record requires HUMAN or EXTERNAL_AUDITOR reviewer_type")

        attestation_ref = record.get("reviewer_attestation_ref")
        if not _nonblank(attestation_ref):
            errors.append("VERIFIED record requires reviewer_attestation_ref")

        attestation_hash = record.get("reviewer_attestation_sha256")
        if not isinstance(attestation_hash, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", attestation_hash):
            errors.append("VERIFIED record requires a 64-character SHA-256 reviewer attestation digest")

        reviewer_name = str(record.get("independent_verifier", "")).lower()
        if any(marker in reviewer_name for marker in AUTOMATED_REVIEWER_MARKERS):
            errors.append("automated or AI reviewer identity cannot independently attest VERIFIED")

    return errors

def main():
    started = datetime.now(timezone.utc)
    schema = load_schema()
    target = target_value()
    RECORD_DIR.mkdir(parents=True, exist_ok=True)

    counts = {state: 0 for state in sorted(STATES)}
    blockers = []
    records_seen = 0

    for path in sorted(RECORD_DIR.glob("*.json")):
        records_seen += 1
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            blockers.append(path.name + ": invalid JSON: " + str(exc))
            continue
        errors = validate_record(record, schema)
        if errors:
            blockers.extend(path.name + ": " + error for error in errors)
            continue
        counts[record["verification_state"]] += 1

    verified = counts["VERIFIED"]
    completion = round((verified / target) * 100, 6)
    status = "PASS" if not blockers else "BLOCKED"
    if not blockers and verified == 0:
        status = "AWAITING_INDEPENDENT_EVIDENCE"

    report = {
        "event_id": "supreme-independent-verification-" + started.strftime("%Y%m%dT%H%M%SZ"),
        "timestamp": started.isoformat(),
        "repository": "rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-",
        "status": status,
        "target_verified_records": target,
        "records_seen": records_seen,
        "state_counts": counts,
        "verified_count": verified,
        "verification_completion_percent": completion,
        "remaining_to_target": max(target - verified, 0),
        "blockers": blockers,
        "provenance": ["verification-record directory", "supreme-independent-verification-record.schema.json", "deterministic ledger audit"],
        "independence_boundary": "Automation validates structure and declared attestations; it does not authenticate reviewer identity or independently establish the underlying claims."
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

    if blockers:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
